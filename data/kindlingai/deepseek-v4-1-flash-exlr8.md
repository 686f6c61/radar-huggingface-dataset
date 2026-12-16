# kindlingai/deepseek-v4.1-flash-exlr8

## Resumen

DeepSeek-V4.1-Flash-1017 exlr8 es una redistribución cuantizada del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario kindlingai en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un empaquetado en el formato exlr8 v2 que reorganiza los pesos oficiales del modelo base (arquitectura MoE, con expertos enrutados y compartidos) y añade codificaciones trellis de 2, 3 y 4 bits por peso para los expertos de determinadas capas, manteniendo el resto de matrices en FP8 o BF16.

El interés de esta ficha radica en que el formato exlr8 divide cada proyección de experto en unidades de 128 canales intermedios con un propietario fijo para cada tamaño de tensor-parallel, lo que permite descargar solo la porción correspondiente mediante peticiones HTTP range. El repositorio ocupa 839,7 GB e incluye manifiestos (`k3`, `k4`, `native`) que seleccionan qué almacén de pesos usar por capa, de modo que una única descarga sirve para varias configuraciones de memoria.

La relevancia actual es de tipo práctico: facilita el despliegue de un MoE de gran tamaño en hardware con memoria limitada (el manifiesto `k3` se dimensiona, según el autor, para dos cajas GB10) sin renunciar a los pesos oficiales cuando se necesita la versión nativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capas principales 0-39 y etapas MTP 40-42; atención, router, engram y mHC en matrices densas |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (expertos enrutados), FP8 E4M3 (experto compartido), trellis exlr8 de 4 bits (k4), 3 bits (k3) y 2 bits (k2) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con layout exlr8 v2 (ficheros densos, ficheros de expertos por capa e índices de unidades) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo MoE con 40 capas principales más 3 etapas de predicción multi-token (MTP, capas 40-42). Cada capa contiene expertos enrutados y un experto compartido (experto 384 en las capas principales, 128 en las MTP), además de tensores de atención, router, engram y mHC almacenados como matrices densas. El repositorio incluye también un tower de visión y un aligner (`exlr8-extra-vision.safetensors`), lo que indica capacidades multimodales en el modelo original.

La innovación técnica de esta redistribución es el formato exlr8 v2: cada proyección de experto se corta en unidades de 128 canales intermedios, y la unidad u del experto e en la capa L pertenece al rango `(18·e + u + L) mod N` para un tensor-parallel de tamaño N. Los slices de índice existen para TP = 1 a 8 y para todos los almacenes (`mxfp4`, `fp8b32`, `k2`, `k3`, `k4`). Las codificaciones trellis usan dos codebooks: `pmcgx` (trellis de pares, dos pesos comparten un estado de 20 bits) y `mul1` (un peso por estado). Todas las codificaciones de una capa comparten rotación Hadamard 128×128, signos de capa y escalas por canal y por bloque. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que esta ficha describe una cuantización y no un entrenamiento.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un MoE de propósito general; no hay detalles publicados en la información disponible sobre benchmarks o modos de razonamiento.
- Capacidades multimodales: el repositorio incluye un tower de visión y un aligner, por lo que el modelo base soporta entrada de imágenes.
- Predicción multi-token (MTP): las capas 40-42 implementan etapas MTP, lo que habilita decodificación especulativa o generación multi-token.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE grande en clústeres de memoria limitada: el manifiesto `k3` reduce los pesos a 425 GB (o 222 GB si las tablas Engram se leen de disco), lo que permite ejecutar el modelo en dos cajas GB10 sin cargar los pesos oficiales completos.
- Inferencia con tensor-parallel en varios nodos: los slices de índice para TP = 1 a 8 permiten que cada rango descargue solo las unidades que le corresponden mediante HTTP range requests, evitando transferir el repositorio completo de 839,7 GB.
- Evaluación comparativa de cuantizaciones: al conservar todos los almacenes (`mxfp4`, `fp8b32`, `k2`, `k3`, `k4`) en un mismo repositorio, se puede medir el impacto de 2, 3 y 4 bits por peso sobre la misma arquitectura sin descargar variantes separadas.
- Investigación sobre formatos de compresión trellis: el formato exlr8 v2 con codebooks `pmcgx` y `mul1` y rotación Hadamard 128×128 es un caso de estudio para técnicas de cuantización de expertos MoE.
- Servicio multimodal en producción: el tower de visión incluido permite procesar imágenes junto con texto, siempre que el motor de inferencia soporte el layout exlr8.
- Generación multi-token acelerada: las etapas MTP (capas 40-42) pueden aprovecharse para decodificación especulativa en motores que las soporten.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 839,7 GB; el manifiesto `k3` requiere 425 GB de pesos (222 GB con las tablas Engram leídas de disco) y el manifiesto `k4` requiere 506 GB. El manifiesto `native` carga los pesos oficiales y su tamaño no está detallado en la información disponible.
- GPU recomendadas: el autor dimensiona `k3` para dos cajas GB10; no se especifican otras GPU en la información proporcionada.
- Cabe en GPU de consumo: no disponible; los tamaños de peso indicados superan la memoria de cualquier GPU de consumo individual.
- Opciones de despliegue: el soporte para las capas trellis está en desarrollo en `kindlingai/gr8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 exlr8 (este) | no disponible | no disponible | no disponible | MIT | Hugging Face, 839,7 GB, 76.360 descargas |
| DeepSeek-V4.1-Flash-1017 (oficial) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como origen de los pesos) |
| kindlingai/deepseek-v4.1-flash-exlr8-native | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base de esta cuantización) |

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una cuantización de un modelo base, hereda los sesgos del modelo original, que no se documentan en la información proporcionada.
- Riesgo de alucinación: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no obstante, los pesos derivan del modelo oficial DeepSeek-V4.1-Flash-1017 y deben verificarse las condiciones de la licencia del modelo original.
- Caveats para producción: el soporte de motor para las capas trellis está en progreso en `kindlingai/gr8`, por lo que no hay un motor de inferencia maduro documentado; ningún manifiesto carga todavía los ficheros de 2 bits de las capas 8-9 y 38-39; las capas 8-9 fueron codificadas por voluntarios en quant.kindlingai.dev; el tamaño del repositorio (839,7 GB) exige almacenamiento y ancho de banda considerables; el pipeline no está definido en la información de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kindlingai/deepseek-v4.1-flash-exlr8
- Modelo base (exlr8-native): https://huggingface.co/kindlingai/deepseek-v4.1-flash-exlr8-native
- Modelo oficial de origen: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Especificación del formato exlr8 v2: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Motor de inferencia gr8: https://github.com/kindlingai/gr8
- Plataforma de cuantización comunitaria: quant.kindlingai.dev
