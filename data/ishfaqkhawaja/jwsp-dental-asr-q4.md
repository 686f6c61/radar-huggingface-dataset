# IshfaqKhawaja/jwsp-dental-asr-q4

## Resumen

`IshfaqKhawaja/jwsp-dental-asr-q4` es un modelo de reconocimiento automatico del habla (ASR) derivado de `ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large`, especializado en conversaciones con cambio de codigo hindi-ingles (hinglish) en el ambito odontologico. Lo publica el usuario IshfaqKhawaja bajo el proyecto JWSP y se distribuye como pesos ONNX cuantizados en int8/4-bit, con un tamano de repositorio de aproximadamente 0,1 GB, lo que lo hace apto para inferencia en navegador mediante `onnxruntime-web`.

El modelo hereda la arquitectura Conformer con decodificacion hibrida CTC y RNNT del modelo base de AI4Bharat, y esta pensado para transcribir grabaciones de consultas dentales donde los hablantes mezclan hindi y terminos clinicos en ingles. Su relevancia practica reside en la combinacion de tres factores: cuantizacion agresiva para despliegue en cliente, soporte explicito de code-switching y una licencia MIT que facilita su integracion en productos.

La ficha se elabora con la informacion disponible en la model card y los metadatos de Hugging Face; no se han publicado detalles sobre el dataset de ajuste, el numero de tokens de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer hibrido CTC + RNNT (transducer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 y 4-bit (GPTQ), pesos ONNX |
| Idiomas soportados | hindi (hi), ingles (en), con cambio de codigo hinglish |
| Licencia | MIT |
| Formato de pesos | ONNX (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large`, un Conformer de AI4Bharat que combina codificacion convolucional local con auto-atencion global y decodificacion hibrida: una cabeza CTC y una cabeza RNNT sobre la misma red troncal. Esta configuracion permite elegir entre decodificacion rapida y sin dependencias (CTC) o decodificacion mas precisa con modelo de lenguaje y alineamiento (RNNT), lo que resulta util en entornos con recursos limitados como el navegador.

Sobre el modelo base se ha aplicado cuantizacion a int8 y 4-bit (etiquetado como GPTQ) y exportacion a ONNX para su ejecucion con `onnxruntime-web`. No se ha publicado informacion sobre el corpus de ajuste fino, el volumen de tokens de entrenamiento, la composicion del dataset dental ni si hubo tecnicas de regularizacion o adaptacion especificas. Tampoco hay datos sobre innovaciones tecnicas adicionales mas alla de la cuantizacion y el empaquetado ONNX.

## Capacidades

- Reconocimiento automatico del habla en hindi, ingles y conversaciones con cambio de codigo hinglish.
- Transcripcion orientada a terminologia odontologica y clinica en ingles dentro de enunciados en hindi.
- Decodificacion hibrida CTC y RNNT, seleccionable segun el equilibrio entre latencia y precision.
- Inferencia en navegador mediante `onnxruntime-web` gracias al formato ONNX y a la cuantizacion int8/4-bit.
- Ejecucion en entornos con memoria reducida, dado el tamano de 0,1 GB del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripcion de consultas dentales en clinica: el modelo convierte grabaciones de voz de paciente y odontologo en texto, manejando enunciados que mezclan hindi con terminos clinicos en ingles como nombres de piezas dentales o procedimientos.
- Historia clinica asistida por voz en navegador: al ejecutarse con `onnxruntime-web`, permite dictar notas de consulta directamente en una aplicacion web sin enviar audio a servidores externos, lo que reduce riesgos de privacidad en datos de salud.
- Aplicaciones moviles o web para pacientes hispanohablantes de hindi: la cuantizacion int8/4-bit y el peso de 0,1 GB permiten descargar el modelo en dispositivos con recursos limitados y transcribir sintomas o preguntas frecuentes.
- Sistemas de triaje telefonico en clinicas: el modelo puede transcribir llamadas entrantes en hinglish para clasificar urgencias dentales y enrutar la llamada, siempre que se combine con un modulo de comprension posterior.
- Generacion de subtitulos para videos de educacion odontologica: la decodificacion CTC ofrece una ruta de baja latencia para subtitulado casi en tiempo real de contenido en hinglish.
- Investigacion en code-switching medico: sirve como punto de partida cuantizado para experimentos de ASR en dominios clinicos con mezcla de idiomas, al ser un checkpoint ligero y con licencia MIT.
- Integracion en asistentes de documentacion clinica: la salida de transcripcion puede alimentar un pipeline posterior de extraccion de entidades (procedimiento, pieza dental, diagnostico) para rellenar formularios estructurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de WER, CER ni comparativas con otros modelos en la model card ni en los metadatos de Hugging Face.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 0,1 GB, por lo que la huella en memoria es del orden de cientos de megabytes segun el backend y el tamano de lote.
- GPU recomendadas: no se especifican. Al estar en formato ONNX, puede ejecutarse en CPU, en GPU con `onnxruntime` y en navegador con `onnxruntime-web` (WebGPU o WASM).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, dado el tamano del artefacto; no hay mediciones publicadas.
- Opciones de despliegue: `onnxruntime` (Python, C++, C#), `onnxruntime-web` (navegador), y conversiones a otros runtimes ONNX compatibles. No se documenta soporte directo para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a modelos ASR Conformer.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IshfaqKhawaja/jwsp-dental-asr-q4 | Conformer CTC+RNNT, ONNX int8/4-bit | no disponible | no disponible | hi, en (hinglish) | MIT | Hugging Face (gated) |
| ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large | Conformer CTC+RNNT | no disponible | no disponible | hi, en | no disponible en esta ficha | Hugging Face |
| Whisper large-v3 (OpenAI) | Transformer encoder-decoder | ~1550 M | 30 s de audio | multilingue (incluye hi, en) | MIT | Hugging Face / OpenAI |
| Whisper small (OpenAI) | Transformer encoder-decoder | ~244 M | 30 s de audio | multilingue | MIT | Hugging Face / OpenAI |

La comparativa con Whisper es orientativa: el modelo de este repositorio esta especializado en hinglish odontologico y cuantizado para navegador, mientras que Whisper es un modelo generalista multilingue sin ajuste al dominio clinico. No hay datos de rendimiento que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No hay resultados publicados de WER/CER, por lo que se desconoce la precision real en el dominio dental y en hinglish.
- El ajuste al dominio odontologico no esta documentado: no se especifica el corpus, el numero de horas ni el procedimiento de anotacion, lo que impide evaluar su generalizacion.
- La cuantizacion a 4-bit puede degradar la precision frente al modelo base en nombres propios, dosis y terminos clinicos poco frecuentes.
- El acceso al repositorio es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que anade una dependencia operativa para su uso en produccion.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base `ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large`, cuya licencia no se detalla en la informacion proporcionada.
- Riesgo de alucinacion en segmentos con ruido, solapamiento de hablantes o silencios largos, comun en modelos ASR de tipo transducer.
- No se documentan sesgos conocidos ni evaluaciones por genero, acento o dialecto hindi.
- El modelo esta limitado a hindi e ingles; no cubre otras lenguas oficiales de India ni castellano.
- No se especifica la longitud maxima de audio soportada ni el comportamiento con audios largos.
- En produccion sanitaria, las transcripciones deben revisarse por personal cualificado antes de incorporarse a historiales clinicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IshfaqKhawaja/jwsp-dental-asr-q4
- Modelo base: https://huggingface.co/ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- AI4Bharat: https://ai4bharat.iitm.ac.in/
