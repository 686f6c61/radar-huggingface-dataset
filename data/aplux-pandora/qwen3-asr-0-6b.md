# APLUX-Pandora/Qwen3-ASR-0.6B

## Resumen

APLUX-Pandora/Qwen3-ASR-0.6B es una adaptacion del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-0.6B, publicada por el usuario APLUX-Pandora en Hugging Face el 27 de noviembre de 2026. El objetivo de la adaptacion es ejecutar transcripcion multilingue en los NPU de Qualcomm (SoCs de la familia QCS) mediante el formato propietario AIDEM y el SDK Pandora, en lugar de los pesos estandar del modelo original.

El repositorio no contiene pesos en safetensors ni GGUF, sino artefactos compilados y cifrados (extension `.pnpu`) para dos backends, PNPU y QNN, con variantes por SoC: QCS8550, QCS9075, QCS8625 y QCS8275. La variante PNPU empaqueta el modelo de lenguaje en Q4_K_M y el codificador de audio (`mmproj`) en Q8_0, lo que apunta a un despliegue en dispositivo con huella de memoria reducida.

Su relevancia es acotada pero especifica: es una de las pocas distribuciones de un modelo ASR de Qwen preparada para aceleracion NPU de Qualcomm fuera del ecosistema habitual de GPUs, lo que interesa a desarrolladores de dispositivos embebidos, edge computing y sistemas de voz en local. El modelo tiene 0 descargas y 1 like en el momento de la consulta, y el tamano total del repositorio es de 6,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo base Qwen3-ASR-0.6B con codificador de audio (`mmproj`) y modelo de lenguaje, compilado para NPU Qualcomm |
| Parametros totales | 0,6B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje en PNPU) y Q8_0 (`mmproj` de audio); el resto de variantes dependen del target QNN |
| Idiomas soportados | No disponible de forma oficial; la demo muestra ingles, chino, japones y frances con deteccion automatica de idioma |
| Licencia | `other` con `license_name: aplux-pandora-model-adaptations` (acuerdo Pandora Model SDK); los ficheros originales del modelo base, tokenizer y configuracion conservan Apache-2.0 |
| Formato de pesos | AIDEM (`.pnpu` cifrado, backends PNPU y QNN); no hay safetensors ni GGUF |
| Pipeline | automatic-speech-recognition |
| Modelo base | Qwen/Qwen3-ASR-0.6B |
| Tamano del repositorio | 6,3 GB |
| Backends | PNPU y QNN |
| SoCs soportados | QCS8550, QCS9075, QCS8625, QCS8275 (no soportado en QCS6490) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento de la adaptacion. Se indica unicamente que el modelo deriva de Qwen/Qwen3-ASR-0.6B mediante fine-tuning y que se distribuye como artefactos AIDEM para NPU de Qualcomm. La estructura observable en los ficheros es la tipica de un sistema ASR de tipo modulo de lenguaje con adaptador multimodal: un modelo de lenguaje cuantizado a Q4_K_M y un codificador de audio (`mmproj`) cuantizado a Q8_0 en el backend PNPU.

Tampoco se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Como innovacion tecnica destacable, la adaptacion incluye compilacion cifrada para NPU con un unico par de ficheros `.pnpu` compartido entre QCS8550, QCS8625, QCS8275 y QCS9075, y requiere el runtime Aidlux LMS (`sudo lms check` debe devolver true) sin instalacion separada de QNN. La demo de 32 segundos en QCS8625 muestra deteccion automatica de idioma y transcripcion de clips en ingles, chino, japones y frances.

## Capacidades

- Reconocimiento automatico del habla multilingue con deteccion automatica de idioma, segun la demo publicada.
- Transcripcion de audio en formato WAV, como en el ejemplo `zh_short.wav` de la API de Python.
- Exposicion mediante SDK Python (`pandora_qwen3_asr`) con clase `ASRModel`, metodo `transcribe` y campos `text` y `finish_reason` en la respuesta.
- Ejecucion en dispositivo (on-device) sobre NPU de Qualcomm, sin dependencia de GPU dedicada.
- Posible uso en modo privado mediante autenticacion previa con `hf auth login`.
- Generacion de texto general, razonamiento, tool calling, vision o agentes: no documentado en la informacion disponible.

## Casos de uso

- Transcripcion local en dispositivos industriales o de campo basados en QCS8550/QCS9075: el modelo se ejecuta sobre la NPU del SoC y puede transcribir audio sin enviar datos a la nube, lo que resulta adecuado para entornos con conectividad limitada o requisitos de privacidad.
- Sistemas de voz para terminales y robots autonomos con QCS8625/QCS8275: la variante PNPU empaqueta LM en Q4_K_M y `mmproj` en Q8_0 en un unico par de ficheros, lo que simplifica el despliegue en hardware con memoria restringida.
- Subtitulado o transcripcion offline de clips multilingues en edge: la demo publicada procesa audio en ingles, chino, japones y frances con deteccion automatica de idioma, util para kioscos o grabadores portatiles.
- Asistentes de voz embebidos con deteccion de idioma: el modelo puede integrarse en un pipeline de captura de microfono y transcripcion en el propio dispositivo antes de pasar el texto a un componente de dialogo local.
- Prototipado con la API de Python: desarrolladores que necesitan validar rapido flujos ASR sobre Qualcomm pueden usar `ASRModel.from_pretrained` con backend `pnpu` o `qnn` y el metodo `transcribe`.
- Evaluacion de despliegue NPU en aplicaciones de accesibilidad: transcripcion de voz a texto en dispositivos personales con SoC Qualcomm, aprovechando que no requiere instalacion de QNN por separado si Aidlux LMS ya esta presente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoCs Qualcomm QCS8550, QCS9075, QCS8625 y QCS8275. QCS6490 no esta soportado.
- Runtime: Aidlux LMS con `sudo lms check` devolviendo true; no hace falta instalacion independiente de QNN.
- VRAM o memoria: no se indica una cifra de memoria NPU requerida. El repo pesa 6,3 GB e incluye variantes para cuatro SoCs; la variante PNPU contiene LM Q4_K_M y `mmproj` Q8_0.
- GPU de escritorio: no disponible; la distribucion esta orientada a NPU, no a CUDA.
- Opciones de despliegue documentadas: backends PNPU y QNN cargados desde el SDK Pandora del repositorio de demo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- API de inferencia: `pandora_qwen3_asr.ASRModel.from_pretrained(...)` y `model.transcribe(...)`.
- Latencia y throughput: no disponibles; la demo de QCS8625 dura 32 segundos pero no se reportan metricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-ASR-0.6B | 0,6B (segun nombre) | No disponible | AIDEM `.pnpu` (PNPU/QNN) | Acuerdo Pandora Model SDK, ficheros base Apache-2.0 | NPU Qualcomm via SDK Pandora | Adaptacion fina del modelo Qwen; demo multilingue en QCS8625 |
| Qwen/Qwen3-ASR-0.6B | 0,6B | No disponible | Pesos originales del modelo base (no detallado aqui) | Apache-2.0 (segun NOTICE del repo) | Ecosistema general de Qwen | Modelo base sin cuantizacion ni empaquetado NPU |
| Otras distribuciones ASR sobre NPU Qualcomm | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Licencia no estandar: los ficheros originales conservan Apache-2.0, pero el acuerdo Pandora Model SDK se aplica a las contribuciones que APLUX esta autorizada a licenciar; conviene revisar `LICENSES/Pandora-Model-SDK.en.txt` y `NOTICE` antes de uso comercial.
- Hardware restringido: no funciona en QCS6490 y requiere un SoC de la lista permitida mas Aidlux LMS activo. No hay soporte documentado para GPU CUDA, CPU generica ni Apple Silicon.
- Ficheros cifrados en formato AIDEM: la carga depende del SDK Pandora del repositorio de demo, lo que limita la portabilidad y la inspeccion de los pesos.
- Los artefactos PNPU estan en Q4_K_M, por lo que cabe esperar mayor error de transcripcion que con pesos de mayor precision, aunque no se publican datos.
- Idiomas soportados no documentados oficialmente; la demo cubre ingles, chino, japones y frances, pero no se detalla la cobertura real ni la calidad por idioma.
- Sin benchmarks publicados: riesgo de alucinacion y calidad real en dominios ruidosos no verificables con los datos disponibles.
- Repositorio con 0 descargas y 1 like; se trata de una publicacion reciente y poco validada por la comunidad.
- No se documenta la longitud de contexto del modelo de lenguaje ni la duracion maxima de audio procesable en una transcripcion.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/qwen3-asr-0.6b-demo
- API de Python: https://github.com/APLUX-Pandora/qwen3-asr-0.6b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/qwen3-asr-0.6b-demo/blob/main/examples/README.md
- Licencia Pandora Model SDK: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-0.6B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Demo en video: https://huggingface.co/APLUX-Pandora/Qwen3-ASR-0.6B/resolve/main/media/bb3fc867af34a481a42ee2f706653ad79d6b3efa044ae92d1b3bed274244f87c.mp4
