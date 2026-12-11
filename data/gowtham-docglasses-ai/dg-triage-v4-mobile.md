# Gowtham-Docglasses-AI/dg-triage-v4-mobile

## Resumen

DG Triage v4 mobile pack es un paquete de inferencia en dispositivo (on-device) orientado a la triage en tiempo real de conversaciones medico-paciente en ingles. Lo desarrolla Gowtham-Docglasses-AI y se distribuye como prototipo de investigacion, no como dispositivo medico. El paquete combina un encoder bidireccional derivado de LFM2.5-350M con cabezas de puntero de campo y polaridad, un decodificador de preguntas de seguimiento afinado a partir de Gemma-3 270M y una base de conocimiento de 1.054 enfermedades con codigos ICD-10.

El sistema resuelve un problema concreto: convertir un dialogo clinico en una estructura util (extraccion de campos, libro de sesion, diagnostico diferencial con ICD-10, siguiente pregunta y nota SOAP) sin enviar audio ni texto a la nube. Para ello exporta los pesos a ONNX con cuantizacion dinamica int8 y a GGUF en Q8_0, de forma que el conjunto quepa en un movil y se ejecute con latencia de cientos de milisegundos.

El modelo total declarado suma 268.098.176 parametros, repartidos entre el encoder y el decodificador. La relevancia actual esta en su enfoque de pipeline clinico completo empaquetado para Android, con una implementacion de referencia en Python que sirve de especificacion para el port en Dart que usa la aplicacion SarvaDoc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional derivado de LFM2.5-350M con cabezas de field pointer y polaridad; decodificador de preguntas derivado de Gemma-3 270M; SSM selectivo para el diagnostico diferencial sobre la KB |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluacion del encoder llega a 700 tokens) |
| Tipos de cuantizacion | int8 dinamico (ONNX) y Q8_0 (GGUF); pesos SSM en float32 little-endian |
| Idiomas soportados | ingles (conversaciones medico-paciente) |
| Licencia | other (KB derivada de StatPearls con CC BY-NC-ND; solo investigacion interna) |
| Formato de pesos | ONNX (`dg_encoder_int8.onnx`), GGUF (`dg_decoder_q8.gguf`), binario float32 LE (`dg_ssm.bin`), tokenizer JSON |

## Arquitectura y entrenamiento

El pack no es un unico modelo monolitico, sino una cadena de componentes. El encoder, DG-Encoder v4, parte de LFM2.5-350M en configuracion bidireccional y anade cabezas de puntero de campo y de polaridad; sus entradas son `ids[1,L]`, `mean_w[1,F,L]`, `last[1,F]`, `bt` e `il`, y produce `start[F,L]`, `null[F]`, `pol[F,3]`, `qa[F,256]`, `mb[L,256]` y `k[L,256]`, calculandose los logits de fin en el dispositivo. El decodificador de preguntas de seguimiento es un fine-tune de Gemma-3 270M exportado a GGUF Q8_0. El diagnostico diferencial se resuelve con un SSM selectivo cuyos pesos se distribuyen aparte y cuyo layout se describe en `dg_kb.json`, junto con slots, priors y pesos del ranker.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona scripts de exportacion, alineamiento y evaluacion en `runtime/`, y una implementacion de referencia en Python (`dg_ref.py`) que actua como especificacion del port en Dart. Los datos de demostracion son 20 grabaciones OSCE de Kaggle (Fareez et al. 2022, CC BY 4.0).

## Capacidades

- Extraccion de campos clinicos a partir de conversaciones medico-paciente en ingles.
- Construccion de un libro de sesion (session ledger) que acumula la informacion de la consulta.
- Generacion de diagnostico diferencial con codificacion ICD-10 sobre una base de 1.054 enfermedades StatPearls.
- Seleccion de la siguiente pregunta clinica mediante el decodificador de preguntas.
- Generacion de nota SOAP a partir de la sesion.
- Inferencia completamente en dispositivo, sin llamadas a servicios externos.
- Soporte de ejecucion en Android mediante el runtime de la aplicacion SarvaDoc.
- No se documenta soporte de tool calling, agentes multi-paso, vision ni audio como capacidades del modelo (el audio solo aparece como material de demo).

## Casos de uso

- Triage en consulta presencial: el encoder procesa la transcripcion de la conversacion y extrae sintomas, antecedentes y duracion para alimentar el libro de sesion, con latencia de 211 ms a 250 tokens en CPU x86 de 4 hilos.
- Sugerencia de diagnostico diferencial: el SSM selectivo consulta la KB de 1.054 enfermedades y devuelve candidatos con codigo ICD-10 y priors, util como apoyo a la documentacion clinica.
- Guiado de anamnesis: el decodificador Gemma-3 270M propone la siguiente pregunta segun los huecos de informacion detectados, reduciendo omisiones en la entrevista.
- Generacion de notas SOAP: a partir del libro de sesion se redacta la nota estructurada, lo que ahorra tiempo de documentacion al profesional.
- Investigacion en entornos simulados: con las 20 grabaciones OSCE incluidas se puede evaluar el pipeline completo de extraccion a nota sin datos reales de pacientes.
- Despliegue en dispositivos sin conectividad: al ejecutarse en local con ONNX int8 y GGUF Q8_0, es adecuado para entornos rurales o con requisitos de privacidad estrictos.
- Prototipado de asistentes clinicos en Android: la implementacion de referencia en Python y el port en Dart permiten validar el comportamiento antes de integrar en la app SarvaDoc.

## Benchmarks y rendimiento

La model card solo publica latencias del encoder medidas en CPU x86 de servidor con 4 hilos e int8:

| Longitud (tokens) | Topics | Latencia encoder |
|---|---|---|
| 250 | 24 | 211 ms |
| 450 | 24 | 392 ms |
| 700 | 48 | 629 ms |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las latencias en telefono se indican como visibles en vivo en la aplicacion, pero no se proporcionan cifras.

## Requisitos de hardware

- VRAM/RAM estimada: el pack completo ocupa aproximadamente 0,7 GB en disco (encoder ONNX int8 de 360 MB, decodificador GGUF Q8_0 de 291 MB, tokenizer de 4,7 MB, KB de 0,7 MB y SSM de 7,7 MB); en memoria se requiere un espacio del mismo orden.
- GPU recomendadas: no disponible; el diseno apunta a CPU (las latencias publicadas son en CPU x86 con 4 hilos).
- Cabe en GPU de consumo: no se documenta soporte GPU; el objetivo es ejecucion en dispositivo movil Android.
- Opciones de despliegue: runtime propio de la app SarvaDoc (`lib/dg_triage`), con instalacion via `adb push` a `/sdcard/Android/data/ai.sarvadoc.app/files/dg_pack/`; ONNX Runtime para el encoder y un runtime GGUF para el decodificador.
- Latencia y throughput: 211 ms a 250 tokens, 392 ms a 450 tokens y 629 ms a 700 tokens en CPU x86 de 4 hilos con int8; no se publica throughput ni latencia en movil.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de triage clinico on-device ni datos de rendimiento que permitan una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- Prototipo de investigacion: la model card indica explicitamente que no es un dispositivo medico.
- Licencia restrictiva: la KB derivada de StatPearls es CC BY-NC-ND y el uso queda limitado a investigacion interna; el autor pide mantener el repositorio privado.
- Idioma unico: solo se documenta ingles, sin soporte multilingue declarado.
- Ambito clinico acotado: la KB cubre 1.054 enfermedades, lo que limita la cobertura del diferencial fuera de ese conjunto.
- Riesgo de alucinacion y de extraccion erronea de campos en conversaciones con ruido, solapamiento de hablantes o terminologia no estandar.
- Sin datos publicados de evaluacion de calidad clinica, sensibilidad o especificidad; no hay benchmarks que respalden su uso mas alla de la demo.
- Longitud de contexto no declarada; las latencias medidas llegan a 700 tokens, por lo que conversaciones largas pueden requerir troceado.
- Ausencia de cifras de latencia en telefono, pese a que el objetivo es on-device.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Gowtham-Docglasses-AI/dg-triage-v4-mobile
- Documentacion de la app: `docs/DG_TRIAGE.md` en el repositorio de SarvaDoc (referenciado en la model card, sin URL publica)
- Implementacion de referencia: `runtime/dg_ref.py` dentro del repositorio del modelo
- Dataset de demo: grabaciones OSCE de Kaggle, Fareez et al. 2022 (CC BY 4.0), incluidas en `audio/*.m4a`
