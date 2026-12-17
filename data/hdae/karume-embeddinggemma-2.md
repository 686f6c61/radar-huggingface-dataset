# hdae/karume-embeddinggemma-2

## Resumen

Karume EmbeddingGemma 2 es una conversión no oficial de `google/embeddinggemma-2` realizada por el usuario `hdae`, empaquetada en el formato de contenedor `.krm` del runtime de inferencia WebGPU Karume. No se trata de un modelo nuevo ni de un ajuste fino: los pesos del checkpoint original se reexpresan como grafos ejecutables en navegador, Node y Deno, incorporando las torres de texto, visión y audio del modelo base con su pooling por media y normalización L2. El resultado es un modelo de extracción de características que acepta texto, imágenes y audio en cualquier combinación y devuelve un vector unitario de 768 dimensiones.

La relevancia de esta distribución es de despliegue: permite ejecutar un modelo de embeddings multimodal íntegramente en el cliente mediante WebGPU, sin servidor, y con cuantización int8 opcional. La ventana de contexto es de 8.192 tokens (la del modelo original) y el vector de salida admite truncado Matryoshka a 512, 256 o 128 dimensiones. El repositorio ocupa 2,3 GB e incluye tokenizador y prompts junto con los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torres de texto, visión y audio del modelo base (transformer con atención de ventana deslizante en texto y atención local en audio), reexpresadas como grafos Karume |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens, incluyendo `<bos>` y `<eos>`; el texto más largo se rechaza, nunca se trunca |
| Tipos de cuantizacion | `bf16` (pesos del checkpoint sin cambios) e `i8` (tabla de tokens y capas lineales a int8 con una escala f32 por fila) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace adicional a la licencia de Gemma) |
| Formato de pesos | Contenedor Karume `.krm` (secuencia de partes; la primera lleva el grafo y los descriptores del modelo), manifiesto `karume.json` (`karume/6`) |
| Dimension de salida | 768 valores, con truncado Matryoshka a 512 / 256 / 128 |
| Modalidades de entrada | Texto, imagen (RGB8 de cualquier tamaño, hasta 280 soft tokens; 256 en imagen cuadrada) y audio (mono f32 a 16.000 Hz, 1 soft token por 40 ms, hasta 750 = 30 s) |
| Libreria | karume (no compatible con transformers ni sentence-transformers) |
| Exportador | `karume/0.24.0` |

## Arquitectura y entrenamiento

No hay entrenamiento ni ajuste fino en esta distribución: los pesos provienen del checkpoint `google/embeddinggemma-2` en el commit `f9972ac22e696a105c482202646979e33e4b5a1e` y se conservan sin cambios en el preset `bf16`. La conversión extrae la torre de texto y la reexpresa, junto con el pooling por media y la normalización L2, como un único grafo en el formato Karume; la máscara de atención de ventana deslizante se declara como una banda sobre la atención y se aplica a partir de las posiciones de los tokens.

La torre de visión y su proyección se reexpresan como un segundo grafo que lee los parches reales de la imagen, colocando los parches de un mismo soft token uno al lado del otro, con el embedding rotatorio bidimensional plegado en tablas que se indexan por la posición del parche. La torre de audio y su proyección forman un tercer grafo que consume los fotogramas log-mel calculados en el host junto con su máscara de fotogramas, con atención local sobre una ventana de 12 claves por consulta. En el preset `i8`, las dos convoluciones de submuestreo de audio mantienen sus valores bf16 porque, redondeadas, desplazaban soft tokens individuales de habla lejos del original. Toda la inferencia se calcula en f32 sobre los pesos almacenados en bf16 o int8.

## Capacidades

- Generación de embeddings de texto con pooling por media y normalización L2, con salida de 768 dimensiones truncable a 512, 256 o 128 mediante Matryoshka Representation Learning.
- Embeddings de imagen con reescalado que preserva la relación de aspecto y hasta 280 soft tokens por imagen (256 en imágenes cuadradas).
- Embeddings de audio a partir de muestras mono f32 a 16.000 Hz, con un soft token por cada 40 ms y un máximo de 750 soft tokens (30 segundos).
- Entrada multimodal combinada: partes de texto, imagen y audio pueden mezclarse en el orden indicado.
- Tokenizador y prompts incluidos en los pesos; la función `embed()` antepone el prefijo del prompt seleccionado y tokeniza en el host.
- Ejecución en navegador, Node (con una implementación de WebGPU proporcionada) y Deno.
- No soporta vídeo: el vídeo no puede embeberse y un texto que contenga el token de marcador de imagen, audio o vídeo se rechaza.

## Casos de uso

- Búsqueda semántica en el navegador: el modelo puede indexar y consultar documentos directamente en el cliente vía WebGPU, sin enviar texto a un servidor, gracias a su ventana de 8.192 tokens y a los vectores de 768 dimensiones normalizados.
- Búsqueda multimodal de productos: combinando partes de imagen y texto en una misma llamada se pueden generar embeddings de catálogo y de consultas mixtas ("zapatilla roja con suela blanca") en un único espacio vectorial.
- Recuperación aumentada en aplicaciones offline: al ejecutarse en Node o Deno con WebGPU, puede integrarse en pipelines de RAG locales que no dispongan de GPU dedicada ni de acceso a red.
- Clasificación y agrupamiento de audio corto: con hasta 30 segundos por clip y un soft token por 40 ms, es adecuado para deduplicar o agrupar grabaciones de voz y sonidos ambientales.
- Filtrado de contenido en el cliente: la normalización L2 y el truncado Matryoshka a 128 dimensiones permiten comparaciones de similitud rápida en dispositivos con memoria limitada.
- Sistemas de recomendación por similitud: el vector unitario de 768 valores sirve como representación compacta para vecinos más cercanos en índices en memoria, con la opción de reducir a 256 o 128 dimensiones para ahorrar almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 2,3 GB e incluye las torres de texto, visión y audio en bf16 e i8. Las torres de visión y audio solo se descargan si el pipeline se construye con `vision: true` y `audio: true`.
- GPU recomendadas: no disponible. El runtime objetivo es WebGPU, por lo que se ejecuta sobre cualquier GPU con soporte WebGPU (navegadores basados en Chromium, Node con implementación WebGPU, Deno).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el requisito es soporte WebGPU, no un modelo de GPU concreto.
- Opciones de despliegue: exclusivamente el runtime Karume (navegador, Node, Deno). No es legible por transformers ni sentence-transformers.
- Latencia y throughput: no disponibles.
- Precisión numérica: la model card del modelo base advierte de ejecutar en bfloat16 o float32 y no usar float16, porque el rango de activaciones de EmbeddingGemma 2 excede el rango dinámico de float16 y produce NaN o degradación silenciosa. Esta distribución calcula en f32 sobre pesos bf16 o int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| Karume EmbeddingGemma 2 (esta ficha) | no disponible | 8.192 tokens | Texto, imagen, audio | Apache 2.0 | Contenedor Karume `.krm` (WebGPU) |
| google/embeddinggemma-2 | no disponible | 8.192 tokens | Texto, imagen, audio | Apache 2.0 | Checkpoint original (transformers) |
| Otros modelos de embeddings multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada en la información disponible es con el modelo base `google/embeddinggemma-2`, del que esta distribución es una conversión sin cambios de pesos. No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Google.
- No es legible por transformers ni sentence-transformers; requiere un pipeline que implemente `embeddinggemma/1`.
- El texto que supere los 8.192 tokens se rechaza en lugar de truncarse; el audio de más de 30 segundos o con una frecuencia de muestreo distinta de 16.000 Hz también se rechaza, sin remuestreo.
- El vídeo no puede embeberse y un texto con el token de marcador de imagen, audio o vídeo se rechaza.
- En el preset `i8`, las dos convoluciones de submuestreo de audio conservan valores bf16 por pérdida de calidad observada al redondearlas.
- No usar float16: el rango de activaciones del modelo base excede el rango dinámico de float16 y provoca NaN o degradación silenciosa.
- La licencia declarada es Apache 2.0, pero el campo `license_link` apunta a la licencia de Gemma; conviene revisar ambas antes de un uso comercial.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.
- Número de descargas y likes: cero en el momento de la consulta, lo que indica una distribución sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hdae/karume-embeddinggemma-2
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Model card del modelo base (commit de referencia): https://huggingface.co/google/embeddinggemma-2/blob/f9972ac22e696a105c482202646979e33e4b5a1e/README.md
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Enlace de licencia declarado por el autor: https://ai.google.dev/gemma/docs/gemma_4_license
