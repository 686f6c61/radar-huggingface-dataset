# litetune/whisper-small-onnx-genai

## Resumen

Whisper small es el modelo de reconocimiento automático de voz de OpenAI incluido en la familia Whisper, entrenado con 680.000 horas de audio etiquetado. Esta versión, publicada por litetune, convierte y cuantiza `openai/whisper-small` (244 millones de parámetros) a ONNX Runtime GenAI, con variantes específicas para ejecución en CPU y en GPU mediante WebGPU, en precisiones fp32, fp16 e int8. El objetivo es facilitar la inferencia on-device en aplicaciones de escritorio, móviles, web y Flutter sin depender de servidores externos.

El modelo transcribe clips de audio de hasta 30 segundos, en mono a 16 kHz, en el idioma indicado mediante un token en el prompt (por ejemplo, `en` o `de`). La principal relevancia de esta conversión es que ofrece versiones reducidas (hasta 265 MB en int8 para WebGPU) sin degradar de forma clara la tasa de error respecto al modelo original en las pruebas realizadas por el autor sobre FLEURS en ocho idiomas.

La licencia es Apache 2.0 y la librería de referencia es `onnxruntime-genai` (probado con la versión 0.20.0). No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue optimizado sobre el modelo base de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 244 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | clips de audio de hasta 30 segundos; sin contexto de texto adicional |
| Tipos de cuantizacion | fp32, fp16, int8 |
| Idiomas soportados | No listados en la model card; la propia model card describe transcripcion en multiples idiomas (probados ingles, espanol, aleman, frances, italiano, ruso, chino y japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ONNX Runtime GenAI), carpetas separadas por backend y precision |

Disponibles las siguientes carpetas de descarga:

| Carpeta | Backend | Tamano |
|---|---|---|
| `cpu-fp32/` | CPU | 971 MB |
| `cpu-fp16/` | CPU | 488 MB |
| `cpu-int8/` | CPU | 280 MB |
| `webgpu-fp32/` | GPU via WebGPU | 971 MB |
| `webgpu-fp16/` | GPU via WebGPU | 488 MB |
| `webgpu-int8/` | GPU via WebGPU | 265 MB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `openai/whisper-small`, un transformer encoder-decoder para reconocimiento de voz entrenado por OpenAI con 680.000 horas de audio etiquetado. El modelo consume spectrogramas de audio de hasta 30 segundos y genera la transcripcion de forma autorregresiva mediante tokens especiales de inicio de transcripcion, idioma, tarea y control de marcas de tiempo.

Esta publicacion no entrena el modelo: parte de `openai/whisper-small` en la revision `973afd24`, la convierte a formato ONNX Runtime GenAI y la cuantiza a fp32, fp16 e int8 mediante la herramienta `litetune convert onnx`. En la version int8, los pesos se almacenan en int8 y las activaciones se cuantizan en tiempo de ejecucion. La validacion se realiza con `litetune verify`, y las pruebas se ejecutaron en un Apple M5 Pro con ONNX Runtime GenAI 0.20.0 y `onnxruntime-ep-webgpu` 0.6.0.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) sobre clips de hasta 30 segundos.
- Transcripcion en el idioma seleccionado mediante tokens especiales en el prompt (por ejemplo, `en`, `de`).
- Modo de transcripcion sin marcas de tiempo (`notimestamps`) en el prompt de ejemplo.
- Decodificacion greedy con `do_sample=False`.
- Compatible con ejecucion en CPU y en GPU a traves de WebGPU.
- Integracion en aplicaciones Android, iOS, web y Flutter (documentacion proporcionada por litetune).
- No dispone de tool calling, modos de razonamiento extendido, vision ni capacidades de agente.

## Casos de uso

- Transcripcion local en aplicaciones de escritorio: el modelo cabe en `cpu-int8` (280 MB) o `webgpu-int8` (265 MB), permitiendo transcribir notas de voz sin enviar audio a servicios externos.
- Dictado por voz en aplicaciones moviles: las variantes ONNX Runtime GenAI pueden integrarse en apps Android, iOS o Flutter mediante la guia de litetune, con latencia reducida al aprovechar el backend disponible en el dispositivo.
- Subtitulado de clips cortos en la web: la variante `webgpu-int8` puede ejecutarse en un navegador compatible con WebGPU para transcribir audio de hasta 30 segundos.
- Procesamiento por lotes de grabaciones cortas en servidor: con `cpu-fp32` o `cpu-fp16` se puede ejecutar en entornos sin GPU y procesar archivos FLEURS-like con error comparable al modelo original.
- Investigacion de modelos de voz on-device: util como referencia reproducible para estudiar el impacto de la cuantizacion en WER/CER comparada con `openai/whisper-small` en Transformers.
- Prototipado de asistentes por voz en entornos con privacidad estricta: al ejecutarse completamente en el dispositivo, evita el envio de audio fuera del entorno del usuario.

## Benchmarks y rendimiento

Pruebas realizadas por el autor sobre FLEURS (`google/fleurs`) en ocho idiomas, clips transcritos en su propio idioma con decodificacion greedy. Se mide WER en idiomas con separacion de palabras y CER en chino y japones. La propia model card indica que, en las celdas sin marca, la diferencia esta dentro de la incertidumbre estadistica (el intervalo al 95 % de la diferencia emparejada incluye cero).

CPU, 400 clips (50 por idioma):

| Carpeta | EN (WER) | ES (WER) | DE (WER) | FR (WER) | IT (WER) | RU (WER) | ZH (CER) | JA (CER) | Todos, WER | Todos, CER |
|---|---|---|---|---|---|---|---|---|---|---|
| Original | 8.8 % | 8.1 % | 10.6 % | 13.9 % | 10.0 % | 10.7 % | 27.0 % | 14.5 % | 10.4 % | 5.0 % |
| `cpu-fp32` | 8.9 % | 8.0 % | 10.6 % | 13.8 % | 10.0 % | 10.7 % | 26.9 % | 14.5 % | 10.4 % | 5.0 % |
| `cpu-fp16` | 8.9 % | 8.0 % | 10.6 % | 13.9 % | 10.0 % | 10.7 % | 26.8 % | 14.5 % | 10.4 % | 5.0 % |
| `cpu-int8` | 8.8 % | 8.0 % | 11.0 % | 13.4 % | 9.8 % | 10.4 % | 26.9 % | 14.6 % | 10.3 % | 5.0 % |

WebGPU, 200 clips (25 por idioma):

| Carpeta | EN (WER) | ES (WER) | DE (WER) | FR (WER) | IT (WER) | RU (WER) | ZH (CER) | JA (CER) | Todos, WER | Todos, CER |
|---|---|---|---|---|---|---|---|---|---|---|
| Original | 9.1 % | 9.5 % | 11.1 % | 13.2 % | 10.5 % | 11.7 % | 22.9 % | 13.9 % | 10.9 % | 4.9 % |
| `webgpu-fp32` | 9.2 % | 9.3 % | 11.1 % | 13.1 % | 10.5 % | 11.7 % | 22.9 % | 13.9 % | 10.9 % | 4.8 % |
| `webgpu-fp16` | 9.1 % | 9.2 % | 11.3 % | 13.4 % | 10.5 % | 11.7 % | 22.9 % | 13.9 % | 10.9 % | 4.9 % |

WebGPU, 400 clips:

| Carpeta | EN (WER) | ES (WER) | DE (WER) | FR (WER) | IT (WER) | RU (WER) | ZH (CER) | JA (CER) | Todos, WER | Todos, CER |
|---|---|---|---|---|---|---|---|---|---|---|
| Original | 8.8 % | 8.1 % | 10.6 % | 13.9 % | 10.0 % | 10.7 % | 27.0 % | 14.5 % | 10.4 % | 5.0 % |
| `webgpu-int8` | 9.0 % | 8.0 % | 10.9 % | 13.8 % | 10.0 % | 10.8 % | 26.8 % | 14.5 % | 10.5 % | 5.0 % |

## Requisitos de hardware

- VRAM / memoria necesaria estimada: aproximadamente 265 MB (int8 WebGPU), 280 MB (int8 CPU), 488 MB (fp16) y 971 MB (fp32) de pesos; el uso real depende del runtime y del backend.
- GPU compatibles: cualquier GPU con soporte WebGPU funcional. La model card indica pruebas en la GPU integrada de un Apple M5 Pro; no se enumeran modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo y en CPU: la variante de 265 MB (int8 WebGPU) deberia ejecutarse en GPUs integradas y portatiles actuales; las variantes CPU funcionan sin GPU.
- Opciones de despliegue: `onnxruntime-genai` (probado con 0.20.0), `onnxruntime-ep-webgpu` (0.6.0) para WebGPU, y flujo de integracion en apps Android, iOS, web y Flutter segun documentacion de litetune.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Verificaciones realizadas: Apple M5 Pro, ONNX Runtime GenAI 0.20.0, `onnxruntime-ep-webgpu` 0.6.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (FLEURS, todos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `litetune/whisper-small-onnx-genai` | 244 M | Hasta 30 s de audio | WER 10.3–10.5 %, CER 5.0 % | Apache 2.0 | ONNX Runtime GenAI (CPU/WebGPU) |
| `openai/whisper-small` | 244 M | Hasta 30 s de audio | WER 10.4 %, CER 5.0 % | Apache 2.0 | Transformers (fp32) |
| `litetune/whisper-small-litert-lm` | 244 M | Hasta 30 s de audio | no disponible en esta ficha | Apache 2.0 (heredada del base) | LiteRT (Android) |

## Limitaciones y advertencias

- La model card no documenta sesgos especificos del modelo; al heredar `openai/whisper-small`, los sesgos del modelo base podrian persistir, aunque no se detallan.
- Riesgo de alucinacion en transcripciones: los modelos Whisper pueden inventar texto cuando el audio contiene silencios largos, ruido o habla muy baja; esta informacion no se detalla en la model card de litetune, pero es un comportamiento conocido del modelo base.
- La entrada esta limitada a clips de hasta 30 segundos; audios mas largos deben segmentarse previamente.
- Los errores son notablemente mas altos en chino (CER 27.0 %) y japones (CER 14.5 %) que en idiomas europeos (WER entre 8.1 % y 13.9 %).
- El autor somete las pruebas a un conjunto limitado (400 clips, 50 por idioma) y a un unico dispositivo de referencia (Apple M5 Pro); no hay datos de latencia ni throughput en hardware diverso.
- Las variantes `webgpu-*` requieren un navegador o runtime con soporte WebGPU operativo.
- No hay informacion disponible sobre uso comercial especifico mas alla de la licencia Apache 2.0 del modelo base.
- La libreria `onnxruntime-genai` se ha probado en la version 0.20.0; versiones distintas pueden requerir ajustes.

## Enlaces

- Hugging Face: https://huggingface.co/litetune/whisper-small-onnx-genai
- Modelo base: https://huggingface.co/openai/whisper-small
- Version LiteRT: https://huggingface.co/litetune/whisper-small-litert-lm
- Pagina del modelo en litetune.dev: https://litetune.dev/models/speech/whisper-small
- Repositorio de litetune: https://github.com/DenisovAV/litetune
- Guia de uso en apps (Android, iOS, web, Flutter): https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Documentacion de formatos: https://github.com/DenisovAV/litetune/blob/main/docs/formats.md
- Sitio: https://litetune.dev
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs
