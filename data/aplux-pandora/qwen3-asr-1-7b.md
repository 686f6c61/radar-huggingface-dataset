# APLUX-Pandora/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automatico del habla (ASR) multilingue publicado por APLUX-Pandora como adaptacion del modelo base Qwen/Qwen3-ASR-1.7B de Alibaba Qwen. La contribucion de APLUX-Pandora no es un reentrenamiento del modelo en si, sino un empaquetado y adaptacion de los pesos al formato AIDEM para su ejecucion sobre la NPU Hexagon de SoCs Qualcomm de la gama QCS (QCS8550, QCS9075, QCS8625 y QCS8275), con un SDK propio en Python y una demo web.

El modelo resuelve el problema de llevar un ASR multilingue de 1.700 millones de parametros a inferencia on-device en hardware embebido con aceleracion NPU, sin necesidad de instalar el stack QNN por separado: basta con que el dispositivo tenga Aidlux LMS operativo. La transcripcion se realiza con deteccion automatica de idioma, segun la demo publicada con clips en ingles, chino, japones y frances.

Es relevante para desarrolladores que trabajan en dispositivos edge (kioscos, wearables, electrodomesticos, automocion) y necesitan ASR local con privacidad de datos y sin dependencia de la nube. El repositorio ocupa 6,2 GB e incluye pesos compartidos mas carpetas especificas por SoC. No se dispone de informacion publica sobre arquitectura interna, contexto de audio o datos de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR; pesos en formato AIDEM para NPU Qualcomm) |
| Parametros totales | 1.700 millones (1.7B, segun nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos precompilados por target de SoC: qcs8550_qnn248, qcs9075_qnn248, qcs8625_qnn248, qcs8275_qnn248) |
| Idiomas soportados | multilingue con deteccion automatica de idioma; demo con ingles, chino, japones y frances; lista completa no disponible |
| Licencia | aplux-pandora-model-adaptations (los ficheros originales del modelo, tokenizer y configuracion conservan Apache-2.0) |
| Formato de pesos | AIDEM (cargados por el SDK pandora_qwen3_asr); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base Qwen3-ASR-1.7B ni los datos de entrenamiento (numero de tokens, composicion del corpus, si hubo RLHF o DPO). Lo unico verificable es que se trata de un ASR de 1.700 millones de parametros derivado del modelo de Alibaba Qwen, y que APLUX-Pandora lo ha adaptado al formato AIDEM para ejecucion sobre la NPU Hexagon de los SoC Qualcomm QCS8550, QCS9075, QCS8625 y QCS8275, compilado contra QNN 2.48.

La innovacion tecnica destacable no esta en el modelo sino en el pipeline de despliegue: los pesos se empaquetan por target de hardware, el SDK `pandora_qwen3_asr` expone una API Python minima (`ASRModel.from_pretrained` y `model.transcribe`) y la inferencia requiere Aidlux LMS en el dispositivo (`sudo lms check` debe devolver true), sin instalacion separada de QNN. La demo web incluida permite probar la transcripcion en el propio dispositivo.

## Capacidades

- Reconocimiento automatico del habla multilingue con deteccion automatica de idioma.
- Transcripcion de clips de audio cortos (la demo muestra clips en ingles, chino, japones y frances).
- Inferencia on-device sobre NPU Qualcomm (Hexagon) en SoC de la familia QCS.
- API Python sincrona que devuelve el texto transcrito y un `finish_reason`.
- Ejecucion local sin conexion a servicios en la nube, con los datos de audio sin salir del dispositivo.
- Soporte de demo web servida desde el propio dispositivo.
- No se documentan capacidades de traduccion, diarizacion de hablantes, timestamps por palabra, tool calling ni modo de razonamiento.

## Casos de uso

- Kioscos y terminales de atencion al publico: transcripcion local de las intervenciones del usuario en la NPU del terminal, sin enviar audio a la nube, lo que simplifica el cumplimiento de RGPD en espacios con grabacion de voz.
- Domotica y asistentes de voz embebidos: integracion del SDK en un dispositivo con QCS8625 para convertir comandos de voz en texto antes de pasarlos a un motor de intenciones local.
- Automocion y transporte: transcripcion de notas de voz o comandos en cabina sobre SoC Qualcomm, con la ventaja de que el modelo ya esta compilado para el target QNN 2.48 correspondiente.
- Wearables y dispositivos portatiles: dictado de notas de voz en hardware de bajo consumo donde no cabe un ASR en la CPU pero si en la NPU Hexagon.
- Electrodomesticos conectados: control por voz multilingue en productos destinados a varios mercados, aprovechando la deteccion automatica de idioma de la demo.
- Prototipado rapido en laboratorio: uso de la demo web y del SDK Python para validar la calidad de transcripcion en un SoC QCS antes de comprometerse con un despliegue de produccion.
- Investigacion en ASR on-device: banco de pruebas para comparar la calidad de un ASR de 1.7B ejecutado en NPU frente a alternativas en CPU o GPU en el mismo dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoCs Qualcomm QCS8550, QCS9075, QCS8625 y QCS8275 con NPU Hexagon y QNN 2.48. No se documenta soporte para GPU de escritorio, CPU x86 ni Apple Silicon.
- Software en el dispositivo: Aidlux LMS operativo (`sudo lms check` debe devolver true); no se requiere instalacion separada de QNN.
- VRAM/RAM estimada: no disponible. El repositorio completo ocupa 6,2 GB, pero el espacio real necesario en el dispositivo depende del target descargado (los ficheros compartidos mas una carpeta `targets/<soc>_qnn248`).
- Cabe en GPU de consumo: no aplica; el modelo esta empaquetado para NPU Qualcomm, no para CUDA.
- Opciones de despliegue: SDK `pandora_qwen3_asr` (Python) y demo web del repositorio de GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La unica referencia es la duracion de la demo (32 segundos) para varios clips cortos en cuatro idiomas, sin desglose por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-ASR-1.7B | 1.7B | no disponible | multilingue (demo: en, zh, ja, fr) | aplux-pandora-model-adaptations (base Apache-2.0) | NPU Qualcomm QCS via SDK AIDEM |
| Qwen/Qwen3-ASR-1.7B (modelo base) | 1.7B | no disponible | no disponible | Apache-2.0 | GPU/CPU segun stack estandar de Qwen |
| Whisper large-v3 (OpenAI) | 1.55B | ventana de audio de 30 s | ~99 idiomas | MIT | CPU, GPU, llama.cpp, faster-whisper |
| Whisper large-v3-turbo | 809M | ventana de audio de 30 s | ~99 idiomas | MIT | CPU, GPU, llama.cpp, faster-whisper |

La comparativa con Whisper se ofrece como referencia de categoria (ASR de ~1B-1.5B parametros), no como equivalencia de rendimiento: no hay benchmarks publicados que permitan comparar la calidad de transcripcion de esta adaptacion con Whisper. La diferencia practica principal es el publico objetivo: esta version esta pensada exclusivamente para NPU Qualcomm, mientras que Whisper se ejecuta en practicamente cualquier plataforma.

## Limitaciones y advertencias

- No hay informacion publica sobre sesgos del modelo, tasas de alucinacion ni calidad por idioma mas alla de los cuatro idiomas de la demo.
- La lista completa de idiomas soportados no esta disponible; no se debe asumir cobertura de un idioma concreto sin probarlo.
- El modelo esta empaquetado para NPU Qualcomm QCS con QNN 2.48; no es portable a GPU NVIDIA, CPU x86 ni otros aceleradores sin un reempaquetado que no se documenta.
- La licencia `aplux-pandora-model-adaptations` es distinta de Apache-2.0 y debe revisarse antes de uso comercial: los ficheros originales conservan Apache-2.0, pero el acuerdo Pandora se aplica a las contribuciones de APLUX. El texto completo esta en `LICENSES/Pandora-Model-SDK.en.txt`.
- Dependencia de Aidlux LMS en el dispositivo; sin el, el SDK no puede cargar los pesos.
- No se documentan marcas de tiempo, diarizacion ni puntuacion; el resultado es texto plano mas un `finish_reason`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso en produccion ni de validacion independiente.
- La fecha de creacion del repositorio (2026-12-10) es posterior a la fecha habitual de publicacion de modelos Qwen3; conviene verificar la procedencia y el estado del modelo base antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/qwen3-asr-1.7b-demo
- API Python del SDK: https://github.com/APLUX-Pandora/qwen3-asr-1.7b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/qwen3-asr-1.7b-demo/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-1.7B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Licencia Apache-2.0 de los ficheros originales: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-1.7B/blob/main/LICENSES/Apache-2.0.txt
- Video de demo: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-1.7B/resolve/main/media/bb3fc867af34a481a42ee2f706653ad79d6b3efa044ae92d1b3bed274244f87c.mp4
