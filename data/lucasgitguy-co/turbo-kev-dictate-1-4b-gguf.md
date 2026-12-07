# Lucasgitguy-co/Turbo-Kev-Dictate-1.4B-GGUF

## Resumen

Turbo-Kev-Dictate-1.4B-GGUF es la distribucion en formato GGUF del modelo multimodal Turbo-Kev-Dictate-1.4B, desarrollado por el usuario independiente Lucasgitguy-co. Se trata de un modelo de reconocimiento automatico del habla (ASR) orientado a dictado: recibe audio y devuelve texto limpio, eliminando muletillas y ruido conversacional. Combina un encoder de audio basado en Whisper-turbo con un modelo de lenguaje de aproximadamente 772 millones de parametros, empaquetado como un par texto + proyector multimodal (mmproj) para su uso con llama.cpp.

El modelo es relevante principalmente como caso de estudio de publicacion transparente: su propia model card declara que no supera el control de calidad de lanzamiento (release gate FAILED). En pruebas retenidas rinde peor que Whisper-turbo simple en habla leida limpia (FLEURS 8,81 frente a 5,74 de WER) y en grabaciones largas (30,85 frente a 11,64), y solo transcribe el 64,95% de las preguntas dictadas en lugar de responderlas. El autor lo publica tal cual para que el resultado pueda inspeccionarse.

A pesar de esas limitaciones, el artefacto es tecnicamente interesante: cuantizaciones evaluadas una a una con criterios explicitos de aceptacion, un bundle de un solo fichero con desempaquetado verificable por sha256, y una separacion limpia entre modelo de texto y proyector de audio. La licencia es Apache-2.0, con el encoder Whisper interno bajo MIT de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal audio-texto: encoder de audio Whisper-turbo + proyector + modelo de lenguaje transformer (familia Ultravox) |
| Parametros totales | 772.845.888 (pesos safetensors del modelo base); el nombre comercial indica 1.4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de llama-server de la model card) |
| Tipos de cuantizacion | Texto: BF16, Q8_0, Q6_K, Q5_K_M (recomendada), Q4_K_M (no admitida). Audio/proyector: f16, q8_0 (recomendada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0; encoder Whisper interno bajo MIT de OpenAI |
| Formato de pesos | GGUF (para llama.cpp); repo de 7,1 GB con ficheros individuales y bundle |

## Arquitectura y entrenamiento

La arquitectura sigue el patron Ultravox: un encoder de audio (derivado de Whisper-turbo de OpenAI) extrae representaciones acusticas que un proyector adapta al espacio de embeddings de un modelo de lenguaje, de modo que el LLM recibe audio como si fueran tokens de entrada y genera texto. En este repo el encoder y el proyector se distribuyen por separado en ficheros `mmproj` (f16 de 1.367 MB o q8_0 de 736 MB), mientras que el modelo de texto se ofrece en varias cuantizaciones (BF16 de 1.558 MB hasta Q4_K_M de 542 MB). llama.cpp requiere cargar un modelo de texto y un mmproj; el bundle de un solo fichero no es cargable directamente y debe desempaquetarse con `gguf_bundle.py`.

Sobre el entrenamiento, la model card remite a la carpeta `training/` del repo para detalles de como se entreno y como afinarlo, y a `calibration/README.md` para la calibracion aplicable. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La evaluacion de cuantizaciones se hizo con llama-server sobre los conjuntos de test completos, con una regla de aceptacion explicita: una cuantizacion se publica si no hace fallar ningun gate que BF16 supere y si sus WER de G1/G2 quedan a menos de 0,5 puntos de BF16. Se probaron de mayor a menor tamano y la busqueda se detuvo en el primer fallo (Q4_K_M).

## Capacidades

- Transcripcion de audio a texto (ASR) en ingles, aceptando wav, mp3 o flac mediante `llama-mtmd-cli` o via API OpenAI-compatible (`/v1/chat/completions` con una parte `input_audio`).
- Limpieza de texto dictado: eliminacion de muletillas y ruido conversacional (el gate G1 de eliminacion de fillers pasa).
- Modo texto: enviar una transcripcion pegada como mensaje de usuario (sin audio) al mismo servidor devuelve el texto limpio.
- Generacion de texto conversacional (tag `conversational`), aunque no orientada a razonamiento complejo.
- Servido como endpoint compatible con la API de OpenAI mediante `llama-server` con `--jinja`.
- No se documentan capacidades de tool calling, agentes, vision ni audio de salida.

## Casos de uso

- Prototipado de dictado en local: cargar el par recomendado (Q5_K_M + mmproj q8_0) con llama.cpp en un portatil y transcribir notas de voz, aceptando que la calidad en habla limpia es inferior a Whisper-turbo directo.
- Limpieza de transcripciones existentes: usar el modo texto del servidor para pasar transcripciones ya generadas por otro ASR y eliminar muletillas, aprovechando que el gate G1 si se supera.
- Evaluacion comparativa de pipelines ASR: servir como linea base reproducible para medir el efecto de fusionar un LLM de limpieza con el encoder, gracias a los WER publicados por gate.
- Integracion en herramientas de escritorio via API OpenAI-compatible: desplegar `llama-server` en localhost y enviar fragmentos de audio desde un cliente de dictado, sin dependencia de la nube.
- Investigacion sobre cuantizacion de modelos multimodales: el repo documenta el efecto de Q8_0, Q6_K, Q5_K_M y Q4_K_M sobre WER, util para estudiar el punto de degradacion en modelos audio-texto pequenos.
- Docencia y auditoria de model cards: ejemplo real de publicacion con gates fallidos declarados, util para ensenar evaluacion rigurosa y trazabilidad de decisiones de release.
- Despliegue en hardware muy limitado: con 593 MB de texto y 736 MB de proyector en q8_0, el par recomendado ocupa aproximadamente 1,3 GB en disco, adecuado para entornos con poca memoria.

## Benchmarks y rendimiento

Datos publicados en la model card del repo GGUF. Los gates G1 (dictado con muletillas), G2 (FLEURS y LibriSpeech) y G3 (preguntas dictadas, porcentaje transcrito en lugar de respondido) se evaluaron con el mmproj f16 sobre los conjuntos de test completos.

| Modelo de texto | Tamano | G1 dis WER | G2 FLEURS WER | G2 LibriSpeech WER | G3 conservado | Publicado |
|---|---:|---:|---:|---:|---:|---|
| BF16 | 1558 MB | 6,37 | 8,81 | 3,42 | 64,95% | si |
| Q8_0 | 834 MB | 6,35 | 8,79 | 3,36 | 64,95% | si |
| Q6_K | 647 MB | 6,33 | 8,85 | 3,42 | 65,98% | si |
| Q5_K_M | 593 MB | 6,33 | 8,72 | 3,42 | 64,43% | si |
| Q4_K_M | 542 MB | 8,28 | 9,24 | 3,44 | 63,4% | no |
| Q5_K_M + mmproj q8_0 | 593 MB + 736 MB | 6,35 | 8,78 | 3,44 | no indicado | si |

Referencia declarada por el autor: Whisper-turbo simple obtiene 5,74 de WER en FLEURS y 11,64 en grabaciones largas, frente a 8,81 y 30,85 del modelo fusionado. No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: el par recomendado (Q5_K_M + mmproj q8_0) suma aproximadamente 1,3 GB de pesos; con contexto de 8192 tokens la huella completa deberia situarse en el rango de 2 a 4 GB, aunque no se publica una cifra oficial de VRAM.
- GPU recomendadas: al ser un modelo pequeno, cualquier GPU consumer reciente es suficiente; no se documentan recomendaciones especificas de A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` para CLI, `llama-server` con `--jinja` para API OpenAI-compatible); se instala via `brew install llama.cpp` o desde el repositorio ggml-org/llama.cpp. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el bundle de un solo fichero no es cargable directamente por llama.cpp; hay que desempaquetarlo antes con `gguf_bundle.py`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | WER FLEURS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Turbo-Kev-Dictate-1.4B (fusionado) | 772,8 M (pesos) | 8192 | ASR + limpieza | 8,81 | Apache-2.0 (Whisper MIT) | GGUF en HF |
| Whisper-turbo (referencia del autor) | no disponible | no disponible | ASR | 5,74 | MIT | OpenAI / multiples formatos |
| Whisper large-v3 | no disponible | no disponible | ASR | no disponible | MIT | OpenAI / multiples formatos |

La comparacion directa que aporta el autor es contra Whisper-turbo, que supera al modelo fusionado en habla limpia y en grabaciones largas. No se dispone de datos para comparar con otros modelos Ultravox o ASR pequenos en la informacion proporcionada.

## Limitaciones y advertencias

- Release gate fallido declarado por el propio autor: el modelo es peor que Whisper-turbo simple en FLEURS (8,81 frente a 5,74 de WER) y en grabaciones largas (30,85 frente a 11,64).
- Solo transcribe el 64,95% de las preguntas dictadas en lugar de responderlas (gate G3), lo que limita su uso como asistente por voz.
- Solo soporta ingles; no hay soporte multilingue declarado.
- La cuantizacion Q4_K_M no se publica por incumplir la regla de aceptacion (WER de G1 sube a 8,28).
- El bundle de un solo fichero no se puede cargar directamente en llama.cpp y requiere desempaquetado previo.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez ante acentos o ruido de fondo.
- La licencia Apache-2.0 permite uso comercial, pero el encoder Whisper interno esta bajo MIT de OpenAI y debe respetarse su atribucion (ver NOTICE y LICENSE-whisper-MIT.txt).
- Para dictado en produccion, el propio autor recomienda Whisper-turbo seguido de una etapa de limpieza de texto como opcion mas segura.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Turbo-Kev-Dictate-1.4B-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Turbo-Kev-Dictate-1.4B
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- llama.cpp: https://github.com/ggml-org/llama.cpp
