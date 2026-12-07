# GreenBitAI/Qwen4-35B-A3B-4bit-paged

## Resumen

Qwen4-35B-A3B-4bit-paged es una cuantización de 4 bits del modelo mixto de expertos Qwen4-35B-A3B desarrollado por Alibaba Qwen, empaquetada por GreenBitAI para ejecutarse en Apple Silicon y en NVIDIA DGX Spark mediante el runtime propietario `gbx_lm`. El modelo base combina 35.000 millones de parámetros totales con 3.000 millones activos por token y una ventana de contexto de 1 millón de tokens, lo que lo sitúa en la categoría de MoE de gran contexto orientado a cargas multimodales.

La innovación principal de este empaquetado es el *expert paging*: los expertos enrutados y la tabla n-gram se leen desde disco bajo demanda, de modo que el modelo puede ejecutarse en equipos con tan solo 16 GB de memoria unificada, algo imposible con los pesos completos. El trunk (atención, atención lineal, expertos compartidos, embeddings, hiper-conexiones, indexer) se mantiene a 8 bits porque, según el autor, las proyecciones de hiper-conexión a 4 bits son la principal fuente de degradación de calidad.

El resultado es un contenedor de 31,5 GiB que preserva la multimodalidad (imagen y vídeo), el modo de razonamiento con etiquetas think y la decodificación especulativa mediante un draft head propio de Qwen. Es relevante ahora porque demuestra que modelos MoE de 35B con contexto de 1M pueden desplegarse en hardware de consumo y en estaciones compactas como la DGX Spark, sin GPU de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal e hiper-conexiones, torre de visión y draft head MTP |
| Parametros totales | 35B (3.271.923.603 según safetensors del repo cuantizado, cifra parcial del trunk) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 4-bit grupo 64 (expertos enrutados), 8-bit (trunk), 4-bit (output head, tabla n-gram, draft head), BF16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + contenedores propios (`experts.bin`, `ple-q4.rows`, `mtp/`), no compatible con mlx-lm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. Incorpora atención lineal junto a atención estándar, hiper-conexiones (hyper-connections) para el flujo residual y un indexer asociado al mecanismo de atención, además de una torre de visión para entrada image-text-to-text. Dispone de un draft head MTP (multi-token prediction) que habilita decodificación especulativa nativa, y de una tabla n-gram (PLE, *paged lookup embeddings*) usada para predicción asistida.

El empaquetado de GreenBitAI cuantiza los expertos enrutados a 4 bits con grupo de 64, mantiene el trunk a 8 bits por decisión de calidad medida sobre la misma arquitectura, y deja la torre de visión en BF16 tal como se publicó. La tabla n-gram ocupa 10,73 GiB a 4 bits y el draft head 0,45 GiB. El autor reporta que, alimentado con 128 tokens tras 4.000 y 32.000 tokens de código fuente, la divergencia KL de las predicciones respecto al build de 8 bits (56,7 GiB) es de 0,03 y 0,08 respectivamente. No se detalla en la información disponible la composición del dataset de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo *thinking* desactivable: `reasoning_effort` admite `low`, `high` y `xhigh`, con etiquetas think en la salida.
- Comprensión de imágenes mediante partes `image_url` (URL http(s) o data URL base64) y CLI con `--images`.
- Comprensión de vídeo mediante `video_url` o parte `video` de Qwen; muestreo a 2 fps con máximo de 32 fotogramas; soporte directo de GIF, WebP y APNG, y mp4/otros vía ffmpeg.
- Decodificación especulativa con draft head MTP propio.
- Predicción asistida por tabla n-gram paginada.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) en el puerto 11688.
- Contexto largo de hasta 1M tokens con caché de sesión a 4 bits (unos 10 GiB para una conversación de 1M tokens, más 1,5 GiB para la caché del draft head).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos en local: con 1M tokens de contexto, un Mac con 16 GB puede procesar contratos, informes o bases de código completas sin trocear, manteniendo los expertos paginados desde disco.
- Asistente de código con contexto de repositorio: el modelo puede ingerir decenas de miles de tokens de código fuente (el autor valida precisamente con 32.000 tokens) y generar parches o explicaciones, con el draft head acelerando la generación.
- Procesamiento de imágenes en flujo de trabajo de escritorio: clasificación, descripción y extracción de información de capturas o fotografías enviadas como `image_url`, útil en herramientas de accesibilidad o catalogación.
- Análisis de vídeo ligero: resumen de clips cortos muestreados a 2 fps y 32 fotogramas para vigilancia, moderación de contenido o documentación técnica.
- Razonamiento multi-paso con esfuerzo configurable: activando `reasoning_effort: high` o `xhigh` para tareas de planificación, depuración lógica o matemáticas donde conviene sacrificar latencia por precisión.
- Despliegue en estación DGX Spark: con 128 GB el modelo se mantiene íntegro en memoria, sirviendo una API OpenAI-compatible para un equipo pequeño de desarrollo sin GPU de centro de datos.
- Prototipado de agentes con contexto largo: la ventana de 1M tokens y el servidor compatible permiten integrar el modelo en frameworks de agentes que acumulan historial extenso y observaciones multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta métricas de fidelidad de cuantización: divergencia KL de 0,03 y 0,08 frente al build de 8 bits tras 4.000 y 32.000 tokens de código, respectivamente.

## Requisitos de hardware

- Memoria mínima: 16 GB en Mac; el modelo se ejecuta en unos 10 GiB con expertos y tabla n-gram paginados desde disco.
- Mac: macOS 15.0 o superior, Apple Silicon arm64 (no hay build para Intel); el binario está firmado con Developer ID y notarizado.
- Linux: exclusivamente NVIDIA DGX Spark (GB10), arm64, glibc 2.39 o superior (DGX OS / Ubuntu 24.04), driver NVIDIA con soporte CUDA 13; el binario incluye las librerías CUDA.
- En DGX Spark (128 GB) el modelo se mantiene completo en memoria y funciona a plena velocidad.
- En Macs con memoria suficiente para modelo y tabla n-gram, ambos residen en RAM; en equipos más pequeños se pagina.
- `GBX_PAGING=off` fuerza a mantener los expertos en memoria independientemente del equipo.
- Caché de sesión a 4 bits: ~10 GiB para 1M tokens más ~1,5 GiB para el draft head.
- Despliegue: exclusivamente mediante `gbx_lm` (binario único, sin `pip install`); no compatible con vLLM, llama.cpp, Ollama, TGI ni mlx-lm.
- Latencia y throughput: no disponibles en la información proporcionada (el autor remite a "las velocidades a continuación" sin que los datos estén incluidos en la información disponible).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-4bit-paged (este) | 35B | 3B | 1M | 4-bit expertos / 8-bit trunk | Apache 2.0 | gbx_lm en Apple Silicon y DGX Spark |
| Qwen4-35B-A3B-8bit-paged (GreenBitAI) | 35B | 3B | 1M | 8-bit | Apache 2.0 | gbx_lm, 56,7 GiB |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | BF16 | Apache 2.0 | Marcos estándar (vLLM, etc.) |

La comparativa con modelos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El runtime `gbx_lm` es un binario propietario y firmado; no es un formato que `mlx-lm` pueda leer y no existe instalación vía pip, lo que limita la portabilidad y la inspección del código.
- Soporte de plataforma muy restringido: solo Apple Silicon (macOS 15+) y NVIDIA DGX Spark; otras máquinas Linux no están soportadas.
- El *expert paging* desde disco introduce dependencia del almacenamiento y puede degradar la latencia en Macs con poca memoria; no se publican cifras de throughput.
- La cuantización a 4 bits de los expertos introduce una divergencia medible (KL 0,03–0,08) frente al build de 8 bits, que puede acumularse en generaciones largas.
- El vídeo requiere ffmpeg instalado aparte para mp4 y formatos similares; el acceso a archivos locales y dominios web está desactivado por defecto.
- Idiomas soportados no documentados en la información disponible; no se puede garantizar calidad multilingüe.
- No se documentan sesgos, riesgos de alucinación específicos ni evaluaciones de seguridad en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime deben evaluarse por separado; el binario `gbx_lm` no se distribuye bajo Apache 2.0.
- El dato de parámetros totales en safetensors (3.271.923.603) corresponde solo a una parte del trunk cuantizado, no al total del modelo; no debe interpretarse como el tamaño real del MoE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-4bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 8 bits: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-8bit-paged
- Repositorio del runtime: https://github.com/GreenBitAI/gbx-lm
- Releases del runtime: https://github.com/GreenBitAI/gbx-lm/releases/latest
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
