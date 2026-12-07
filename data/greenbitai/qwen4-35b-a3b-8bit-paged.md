# GreenBitAI/Qwen4-35B-A3B-8bit-paged

## Resumen

Qwen4-35B-A3B-8bit-paged es una cuantización en 8 bits del modelo mixto de expertos Qwen4-35B-A3B desarrollado por Alibaba Qwen, empaquetada por GreenBitAI para su ejecución en el runtime propietario `gbx_lm`. El modelo base combina 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B), e incorpora una ventana de contexto de hasta 1 millón de tokens según la model card. Esta versión cuantizada está pensada para ejecutarse en Apple Silicon (macOS 15 o superior) y en NVIDIA DGX Spark (GB10), con paginación de expertos desde disco cuando la memoria es insuficiente.

La propuesta diferencial es el "expert paging": el contenedor separa los expertos enrutados (31,88 GiB en 8 bits con grupo 64), el tronco del transformer con la torre de visión (3,65 GiB) y una tabla de n-gramas de 20,27 GiB, de modo que el runtime carga en memoria lo que cabe y lee el resto desde disco según los tokens lo requieren. Esto permite ejecutar un modelo de 35B en máquinas con 16 GB de RAM, a costa de latencia adicional cuando hay paginación activa.

El modelo es multimodal (image-text-to-text), soporta vídeo, dispone de cabecera de borrador MTP para decodificación especulativa y expone un modo de razonamiento opcional mediante `reasoning_effort`. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal, expertos compartidos, hyper-connections y torre de visión |
| Parámetros totales | 3.271.923.603 (según safetensors del repo); la model card declara 35B totales / 3B activos |
| Parámetros activos | ~3B (modelo MoE, sufijo A3B) |
| Longitud de contexto | 1.000.000 tokens (según model card) |
| Tipos de cuantización | 8 bits, grupo 64 (expertos, tronco, tabla n-gramas y cabecera de borrador); torre de visión en BF16; caché de sesión a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tronco) + `experts.bin` + `ple-q4.rows` + `mtp/`; contenedor propio de `gbx_lm`, no compatible con `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención lineal en parte de sus capas, expertos compartidos y hyper-connections, además de una torre de visión para entrada de imágenes y vídeo. La model card de esta cuantización no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO, por lo que esos datos deben consultarse en la model card del modelo base original. El repositorio incluye una cabecera de borrador MTP (multi-token prediction) que habilita decodificación especulativa, y una tabla de n-gramas ("ple-q4.rows", aunque las filas están en 8 bits) que presumiblemente acelera la predicción de tokens frecuentes.

La innovación técnica principal de este contenedor es la paginación de expertos: los expertos enrutados se almacenan en un fichero separado y el runtime los lee desde disco cuando no caben en memoria. En Macs con memoria suficiente, tanto el modelo como la tabla de n-gramas se mantienen residentes y se ejecuta a velocidad plena; en Macs con menos memoria que el modelo, los expertos se paginan. En un DGX Spark con 128 GB el modelo se mantiene completo en memoria. La caché de sesión se guarda a 4 bits: una conversación de 1M tokens ocupa unos 10 GiB, más ~1,5 GiB para la caché de la cabecera de borrador.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" opcional, activado mediante `reasoning_effort` con valores `low`, `high` o `xhigh`; la salida de razonamiento se devuelve en `reasoning_content` separada de la respuesta.
- Comprensión de imágenes: acepta `image_url` en formato OpenAI, tanto URL http(s) como `data:` en base64, y también mediante `--images` en CLI.
- Comprensión de vídeo: acepta `video_url` estilo vLLM o el formato `video` propio de Qwen (URL o lista de frames con `fps`); muestreo a 2 fps con un máximo de 32 frames.
- Soporte de tool calling / function calling a través de la API compatible con OpenAI que sirve el runtime en el puerto 11688.
- Decodificación especulativa mediante cabecera de borrador MTP incluida en el contenedor.
- Capacidades multilingües: no disponible en la información proporcionada.
- Ejecución local sin Python: el binario `gbx_lm` es autónomo y lleva sus propias dependencias.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: con 1M de tokens de contexto y decodificación especulativa, se puede mantener un repositorio completo en la ventana y consultar el modelo sin enviar código a la nube, algo relevante para equipos con requisitos de confidencialidad.
- Análisis de documentos largos con imágenes intercaladas: la combinación de contexto de 1M tokens y entrada multimodal permite procesar informes, contratos o papers con figuras en una sola pasada, usando la API OpenAI-compatible del runtime.
- Atención al cliente automatizada: la ventana de 1M tokens permite conversaciones multi-turno muy largas y el soporte de tool calling facilita la integración con sistemas de ticketing o CRM.
- Procesamiento de vídeo para moderación o descripción: el modelo acepta clips (GIF, WebP, APNG y mp4 con ffmpeg instalado) muestreados a 2 fps, útil para etiquetado automático o generación de descripciones de contenido audiovisual.
- Prototipado de agentes multi-paso en una DGX Spark: con 128 GB el modelo se mantiene completo en memoria y el servidor OpenAI-compatible permite conectarlo a frameworks de agentes sin infraestructura adicional.
- Inferencia en Macs de 16 GB: gracias a la paginación de expertos, un portátil con memoria limitada puede ejecutar un modelo de 35B para tareas de baja concurrencia, como resumen o generación asistida, aceptando la penalización de latencia por lectura de disco.
- Evaluación comparativa de cuantizaciones: el contenedor 8 bits sirve como referencia para medir la deriva de la versión 4 bits (KL de 0,03 y 0,08 tras 4.000 y 32.000 tokens de contexto, respectivamente), útil en pipelines de validación de cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una comparación de divergencia KL entre esta versión 8 bits y la versión 4 bits (0,03 tras 4.000 tokens de contexto y 0,08 tras 32.000 tokens), alimentando 128 tokens después de código fuente como contexto.

## Requisitos de hardware

- VRAM/RAM estimada: el contenedor completo ocupa 56,7 GiB (expertos 31,88 GiB, tronco y torre de visión 3,65 GiB, tabla n-gramas 20,27 GiB, cabecera de borrador 0,85 GiB). El mínimo declarado para Mac es 16 GB, con paginación de expertos y tabla n-gramas desde disco.
- Caché de sesión: ~10 GiB para 1M tokens a 4 bits, más ~1,5 GiB para la caché del borrador.
- GPU recomendadas: NVIDIA DGX Spark (GB10) con 128 GB, donde el modelo cabe entero. En Mac, cualquier chip Apple Silicon (arm64); no hay build para Intel.
- Consumer GPU: no hay soporte declarado para GPUs de consumo NVIDIA (RTX 4090, etc.) en esta versión; el runtime solo soporta DGX Spark en Linux.
- Opciones de despliegue: exclusivamente `gbx_lm` v0.8.9 o superior (binario firmado y notarizado en macOS, tarball para Linux arm64). No es compatible con vLLM, llama.cpp, Ollama, TGI ni `mlx-lm`.
- Latencia y throughput: no disponibles. La paginación introduce latencia adicional por lectura de disco cuando el modelo no cabe en memoria; con `GBX_PAGING=off` se fuerzan los expertos en memoria a costa de mayor consumo de RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime |
|---|---|---|---|---|---|
| GreenBitAI/Qwen4-35B-A3B-8bit-paged | 35B totales / 3B activos | 1M | 8 bits (grupo 64) | Apache 2.0 | gbx_lm (Mac, DGX Spark) |
| GreenBitAI/Qwen4-35B-A3B-4bit-paged | 35B totales / 3B activos | 1M | 4 bits | Apache 2.0 | gbx_lm (Mac, DGX Spark) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | BF16 | Apache 2.0 | vLLM, TGI, mlx-lm, etc. |

La versión 4 bits ocupa 31,5 GiB frente a los 56,7 GiB de esta, con una divergencia KL de 0,03-0,08 respecto a la 8 bits en las pruebas citadas. El modelo base en BF16 ofrece la referencia de calidad pero requiere hardware mucho mayor y no incluye la paginación de expertos. No se dispone de datos de benchmarks para comparar rendimiento absoluto con otras alternativas.

## Limitaciones y advertencias

- El runtime `gbx_lm` es un binario propietario de GreenBitAI; no es software de código abierto y no se puede inspeccionar ni modificar. La licencia Apache 2.0 aplica a los pesos, no necesariamente al runtime.
- El contenedor no es un formato que `mlx-lm` lea; no hay `pip install` posible y la portabilidad a otros stacks es nula.
- En Linux, solo está soportado NVIDIA DGX Spark (GB10) con arm64 y glibc 2.39 o superior; no hay soporte para GPUs NVIDIA convencionales ni para x86.
- La paginación de expertos introduce latencia dependiente del almacenamiento; en Macs con 16 GB el rendimiento puede degradarse notablemente frente a máquinas con memoria suficiente.
- El procesamiento de vídeo mp4 requiere `ffmpeg` instalado en el sistema, que no se distribuye con el runtime; los ficheros locales y dominios web están deshabilitados por defecto y deben habilitarse con variables de entorno.
- El modo thinking consume tokens de `max_tokens`, por lo que hay que dimensionar el límite generosamente cuando está activo.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; debe evaluarse con el modelo base Qwen4-35B-A3B.
- Idiomas soportados no declarados en esta ficha; verificar en la model card del modelo base.
- La información de parámetros es contradictoria: safetensors reporta 3.271.923.603 parámetros totales mientras la model card declara 35B totales / 3B activos; probablemente el recuento de safetensors corresponde solo al tronco, pero no se puede confirmar con los datos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-8bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión 4 bits: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-4bit-paged
- Repositorio del runtime: https://github.com/GreenBitAI/gbx-lm
- Releases del runtime: https://github.com/GreenBitAI/gbx-lm/releases/latest
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
