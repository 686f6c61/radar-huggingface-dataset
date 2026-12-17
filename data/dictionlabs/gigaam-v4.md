# DictionLabs/GigaAM-v4

## Resumen

GigaAM-v4 es un modelo fundacional de reconocimiento automático del habla (ASR) desarrollado por DictionLabs, basado en la arquitectura Zapformer y entrenado con 7 millones de horas de audio no etiquetado en preentrenamiento y 58.000 horas de audio supervisado. Con 239 millones de parámetros totales, el modelo ofrece reconocimiento de voz en ruso e inglés con soporte tanto de contexto completo como de streaming con latencias de 160 ms, 320 ms y 640 ms.

El modelo se publica en tres revisiones: una base auto-supervisada (`ssl`), una versión ASR con doble cabeza RNN-T (`rnnt`, rama `main`) y una versión ASR con CTC (`ctc`). Ambas variantes ASR comparten el encoder y producen transcripciones en formato crudo (`raw`) y con formato de extremo a extremo (`e2e`), incluyendo tokenizadores SentencePiece emparejados en la revisión RNN-T.

Su relevancia actual radica en que, con solo 238 millones de parámetros, supera en WER medio en ruso (5,99 %) a modelos mucho más grandes como Whisper large-v3 (16,01 %), Nemotron 30B-A4B (14,48 %), Parakeet Ultra (12,84 %) y Qwen3-ASR 1.7B (19,20 %), manteniendo además capacidad de streaming y exportación a ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder compartido con doble cabeza ASR en revisiones rnnt y ctc) |
| Parametros totales | 239.446.811 (238M en RNN-T; 234M en CTC; 222M en v3 RNN-T como referencia) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio completa o streaming con contexto futuro de 160/320/640 ms) |
| Tipos de cuantizacion | no disponible (exportacion a ONNX disponible; fp16 del encoder soportado en carga) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, custom_code) y exportacion a ONNX |

## Arquitectura y entrenamiento

GigaAM-v4 emplea una arquitectura Zapformer con un encoder compartido y dos cabezas de decodificacion ASR (RNN-T y CTC) en las revisiones ASR. El preentrenamiento se realizo sobre 7 millones de horas de audio no etiquetado, seguido de un entrenamiento supervisado con 58.000 horas de audio etiquetado. El modelo soporta dos modos de operacion: contexto completo (full-context) y streaming, con ventanas de contexto futuro configurables de 160 ms, 320 ms y 640 ms.

Una innovacion destacable es la doble salida: el modelo genera transcripciones `raw` (texto sin formato) y `e2e` (texto formateado de extremo a extremo) desde el mismo encoder. La revision RNN-T incluye tokenizadores SentencePiece emparejados. Ademas, el modelo permite exportacion directa a grafos ONNX, tanto para inferencia de contexto completo como para streaming con estado (`create_onnx_stream`). No se dispone de informacion sobre el uso de RLHF, DPO ni sobre la composicion detallada del dataset de entrenamiento.

## Capacidades

- Reconocimiento automatico del habla en ruso e ingles con transcripcion cruda y formateada (e2e).
- Streaming en tiempo real con latencias de 160 ms, 320 ms y 640 ms mediante un objeto de stream con estado (`create_stream`, `transcribe_partial`, `flush`).
- Doble cabeza ASR: decodificacion RNN-T o CTC segun la revision cargada.
- Modelo base SSL (`revision="ssl"`) para extraccion de caracteristicas y fine-tuning.
- Exportacion a ONNX para despliegue en entornos sin PyTorch, con soporte de streaming.
- Carga en fp16 del encoder (`fp16_encoder=True`) para reducir huella de memoria.
- Soporte de audio de campo lejano (farfield), voz telefonica (callcenter), habla con trastornos y terminos tecnicos de TI, segun los conjuntos de evaluacion.
- No se menciona soporte de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de llamadas de callcenter: el modelo obtiene un WER de 6,71 % en el conjunto interno de callcenter, frente a 25,96 % de Whisper large-v3, lo que lo hace adecuado para transcripcion masiva de conversaciones telefonicas en ruso con calidad de produccion.
- Subtitulado y transcripcion en tiempo real: el modo streaming con contexto futuro de 160 ms permite generar subtitulos con latencia baja en aplicaciones de voz en vivo, usando `create_stream` y `transcribe_partial`.
- Asistentes de voz y comandos por voz: con 238M de parametros y exportacion ONNX, el modelo puede desplegarse en dispositivos con recursos limitados para reconocimiento de comandos en ruso e ingles.
- Transcripcion de audio de campo lejano: el WER de 3,62 % en Golos Farfield lo hace adecuado para reuniones y grabaciones con microfonos alejados del hablante.
- Accesibilidad y habla con trastornos: el modelo obtiene 12,88 % de WER en el conjunto de habla con trastornos, muy por debajo de Whisper large-v3 (33,69 %), lo que lo hace util en herramientas de transcripcion asistiva.
- Procesamiento de terminos tecnicos de TI: el WER de 5,07 % en el conjunto sintetico de terminos de TI lo hace adecuado para transcripcion de contenido tecnico y documentacion hablada.
- Fine-tuning como modelo base: la revision `ssl` permite adaptar el encoder a dominios especificos o idiomas adicionales mediante el repositorio de GitHub de GigaAM.

## Benchmarks y rendimiento

### Ruso: WER (%) en contexto completo E2E (menor es mejor)

| Conjunto | GigaAM-v4 RNN-T | GigaAM-v4 CTC | GigaAM-v3 RNN-T | Whisper large-v3 (auto) | Nemotron 30B-A4B (auto) | Parakeet Ultra | Qwen3-ASR 1.7B (auto) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Parametros | 238M | 234M | 222M | 1.5B | 34B (4.3B activos) | 627M | 2B |
| Golos Crowd | 4,56 | 5,05 | 7,43 | 12,22 | 4,36 | **2,86** | 13,14 |
| Golos Farfield | **3,62** | 4,07 | 4,97 | 16,11 | 8,25 | 6,47 | 20,22 |
| Russian LibriSpeech | **3,69** | 4,06 | 5,77 | 8,61 | 9,16 | 9,19 | 15,16 |
| Mozilla Common Voice 27 | 2,29 | 2,68 | **2,24** | 5,88 | 4,81 | 5,41 | 7,55 |
| Disordered Speech | 12,88 | **12,78** | 18,68 | 33,69 | 35,45 | 32,13 | 44,29 |
| Callcenter | **6,71** | 7,20 | 11,04 | 25,96 | 26,70 | 20,77 | 23,95 |
| Natural Speech | **8,32** | 8,43 | 10,37 | 16,22 | 14,26 | 13,99 | 17,53 |
| Synth IT Terms | **5,07** | 5,61 | 15,27 | 9,63 | 14,63 | 12,57 | 15,31 |
| Education | **6,80** | 7,04 | 9,83 | 15,72 | 12,71 | 12,19 | 15,65 |
| **Media** | **5,99** | 6,33 | 9,51 | 16,01 | 14,48 | 12,84 | 19,20 |

### Ingles: subconjunto publico del benchmark Open ASR (WER %)

| Conjunto | GigaAM-v4 RNN-T | GigaAM-v4 CTC | Whisper large-v3 | Qwen3-ASR | Canary Flash 1B | Parakeet TDT-CTC | GigaAM-v4 RNN-T (640 ms) | Nemotron 3.5 ASR (1120 ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Parametros | 238M | 234M | 1.55B | 938M | 883M | 1.1B | 238M | 600M |
| Media | 7,28 | 7,83 | 7,70 | **6,67** | 7,96 | 7,85 | 8,49 | 9,51 |
| AMI-Cleaned | **7,47** | 11,34 | 13,66 | 9,47 | 11,76 | 12,19 | 8,47 | 12,19 |
| Earnings22-Cleaned-AA-chunked | 7,91 | 7,71 | 7,81 | 8,07 | **6,99** | 8,36 | 8,66 | 13,54 |
| Gigaspeech-Cleaned | 8,38 | 9,78 | 8,37 | **7,62** | 8,65 | 8,43 | 8,98 | 9,36 |
| SPGISpeech | 2,00 | 2,15 | 2,69 | 2,74 | **1,69** | 1,99 | 2,36 | 3,03 |
| URGENT24 | 15,57 | 14,84 | 13,65 | **11,59** | 17,66 | 14,96 | 19,11 | 18,23 |
| Voice Arena Monsoon | 4,88 | 4,44 | **3,95** | 4,13 | 4,58 | 5,10 | 7,06 | 6,33 |
| Voxpopuli-AA-Cleaned | 4,79 | 4,55 | 3,79 | **3,06** | 4,42 | 3,95 | 4,81 | 3,94 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (238M de parametros x 4 bytes) y ~0,25 GB en fp16 para el encoder; el tamano del repositorio es de 1,0 GB, por lo que la carga completa en memoria ronda 1-2 GB segun precision y overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter como A100, H100 o L4.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (libreria oficial), exportacion a ONNX con `onnxruntime` para inferencia sin PyTorch, y despliegue en CPU o GPU. No se menciona soporte nativo de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no se han publicado datos numericos de latencia o throughput; el modelo soporta streaming con contexto futuro de 160, 320 y 640 ms, lo que implica latencias de salida parcial en ese rango.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER medio ruso | WER medio ingles | Licencia | Streaming |
|---|---:|---|---:|---:|---|---|
| GigaAM-v4 RNN-T | 238M | ru, en | **5,99** | 7,28 | MIT | Si (160/320/640 ms) |
| GigaAM-v3 RNN-T | 222M | ru, en | 9,51 | no disponible | no disponible | no disponible |
| Whisper large-v3 | 1.5B | multilingue | 16,01 | 7,70 | MIT | No |
| Qwen3-ASR 1.7B | 2B | multilingue | 19,20 | **6,67** | no disponible | no disponible |
| Parakeet Ultra | 627M | ingles | 12,84 | no disponible | no disponible | no disponible |
| Nemotron 30B-A4B | 34B (4.3B activos) | multilingue | 14,48 | no disponible | no disponible | no disponible |

GigaAM-v4 destaca por ofrecer el mejor WER medio en ruso con una fraccion de los parametros de sus competidores, ademas de soporte de streaming y licencia MIT. En ingles queda ligeramente por detras de Qwen3-ASR 1.7B (7,28 frente a 6,67) pero con un modelo mucho mas pequeno.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente con datos rusos, el rendimiento en ingles es inferior al de modelos especializados en ese idioma.
- Riesgo de alucinacion: como todo modelo ASR, puede generar transcripciones incorrectas en audio ruidoso o con acentos no representados; los WER en conjuntos como URGENT24 (15,57 %) indican margen de error relevante en dominios dificiles.
- Limitaciones de contexto o idioma: solo soporta ruso e ingles; no se documentan otros idiomas. La longitud de contexto de audio no esta especificada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con atribucion.
- Caveats para produccion: requiere `trust_remote_code=True` en transformers (codigo personalizado), lo que implica revisar el codigo remoto antes de desplegar; la dependencia de `transformers<5` debe respetarse; el modelo se publica con 0 descargas y 0 likes en el momento de la consulta, por lo que su madurez en produccion no esta contrastada por la comunidad; no se dispone de datos de latencia o throughput publicados.

## Enlaces

- Hugging Face: https://huggingface.co/DictionLabs/GigaAM-v4
- Repositorio GitHub de GigaAM: https://github.com/salute-developers/GigaAM
- Revisiones del modelo: `revision="rnnt"` (rama `main`), `revision="ctc"`, `revision="ssl"` en el mismo repositorio de Hugging Face.
