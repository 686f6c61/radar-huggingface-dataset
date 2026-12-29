# fastforks/image-text

## Resumen

`fastforks/image-text` es una ficha de catálogo del proyecto fastforks que agrupa plusieurs variantes de modelos de embeddings conjuntos imagen-texto: CLIP de OpenAI (ViT-B/32, ViT-B/16 y ViT-L/14), BioCLIP y BioCLIP 2 (orientados a nombres de taxones) y SigLIP 2 (ViT-B/16 y ViT-L/16 a 256 px). El repositorio no contiene pesos: actúa como tarjeta de modelo que describe las variantes, enlaza los repositorios de los autores originales y verifica los ficheros descargados mediante SHA-256.

La tarea principal es la recuperación (retrieval): el modelo produce un descriptor global de imagen con norma L2 unitaria mediante `encode_image` y un vector en el mismo espacio para una lista de textos mediante `encode_text`, de modo que el producto escalar equivale a la similitud coseno imagen-texto. Sobre esa base se construyen búsqueda texto-a-imagen, clasificación zero-shot (softmax para CLIP, sigmoide por etiqueta para SigLIP 2) y ranking de descriptores almacenados para reconocimiento visual de lugares.

Es relevante porque unifica en una sola interfaz varias familias de codificadores de imagen-texto con licencias permisivas (MIT en las variantes CLIP y BioCLIP), incluye backends `portable` y `kernels`, y expone utilidades GPU (`top_k`, `pairs`) para búsqueda vectorial. El nivel declarado es experimental y el número de descargas del repositorio es bajo (39).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificadores de imagen y texto tipo transformer (familia CLIP, BioCLIP y SigLIP 2) que proyectan a un espacio latente conjunto |
| Parámetros totales | No disponible de forma agregada; las variantes son ViT-B/32, ViT-B/16, ViT-L/14 (CLIP), BioCLIP, BioCLIP 2 y ViT-B/16, ViT-L/16 (SigLIP 2), sin recuento explícito en la ficha |
| Parámetros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No aplica (modelo de embeddings); preprocesado de imagen: CLIP con redimensionado bicúbico por lado corto y recorte central; SigLIP 2 con la imagen completa reescalada a 256 x 256 |
| Tipos de cuantización | No disponible (no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles (el texto se codifica con el vocabulario y los merges de CLIP B/32 de OpenAI) |
| Licencia | Mixta, véase tabla de variantes (`mixed-see-variant-table`); las variantes CLIP y BioCLIP figuran con licencia MIT y uso comercial permitido |
| Formato de pesos | safetensors (`bioclip_2_open_clip_model.safetensors`, `clip-l14-openai.model.safetensors`) y PyTorch binario (`.pytorch_model.bin`, `bioclip_open_clip_pytorch_model.bin`) |

## Arquitectura y entrenamiento

Cada variante empareja un codificador visual (ViT) con un codificador de texto que comparten un espacio de embedding. La imagen se preprocesa según el procesador original: en las variantes CLIP se redimensiona por el lado corto con interpolación bicúbica y se aplica recorte central; en SigLIP 2 se deforma la imagen completa a 256 x 256. La salida es un descriptor global `[D]` normalizado a L2 unitaria, y la similitud imagen-texto se calcula como producto escalar. Para clasificación zero-shot se aplica softmax en CLIP y un sigmoide independiente por etiqueta en SigLIP 2, lo que refleja la formulación de pérdida diferente de ambas familias.

BioCLIP y BioCLIP 2 están especializados en vocabulario taxonómico (nombres de taxones), mientras que las variantes CLIP de OpenAI cubren dominios generales y SigLIP 2 aporta un codificador más reciente con resoluciones de 256 px. No se detallan en la información disponible el número de tokens de entrenamiento, la composición de los datasets ni si hubo fases de RLHF o DPO, que en estos modelos corresponden a los entrenamientos originales de OpenAI, el laboratorio de imageomics y Google, no a este repositorio.

En el plano de implementación, fastforks declara dos backends: `portable` y `kernels` (con librerías de kernels publicadas en `fastforks/kernel-libs`). El código reutiliza la implementación de `transformers` fijada en el commit `c4c4605f9618`. La verificación de integridad se hace por SHA-256 de cada variante; en la card los hashes están truncados a 12 dígitos hexadecimales y los completos residen en `card.toml`.

## Capacidades

- Extracción de descriptores globales de imagen (`encode_image`), normalizados L2, para recuperación y reconocimiento visual de lugares.
- Codificación de texto (`encode_text`) en el mismo espacio latente para búsqueda texto-a-imagen.
- Clasificación zero-shot: `zero_shot` convierte similitudes en probabilidades (softmax para CLIP, sigmoide por etiqueta para SigLIP 2).
- Búsqueda y ranking sobre descriptores previamente almacenados (`search`) mediante similitud coseno.
- Búsqueda vectorial en GPU: `fastforks.retrieval.top_k` y `pairs` encuentran las imágenes más cercanas.
- Especialización taxonómica en BioCLIP y BioCLIP 2 (nombres de taxones).
- Soporte de backend `kernels` además del backend `portable`.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Búsqueda texto-a-imagen en catálogos: indexar los descriptores de todas las imágenes de un catálogo con `encode_image` y ejecutar consultas en lenguaje natural con `encode_text` y `top_k`; la normalización L2 permite usar producto escalar sobre índices vectoriales.
- Clasificación zero-shot sin reentrenamiento: definir etiquetas en texto y obtener probabilidades con `zero_shot` (softmax en CLIP B/32, B/16 o L/14), útil para moderación de contenido o triaje de imágenes nuevas.
- Reconocimiento visual de lugares: la etiqueta `visual-place-recognition` apunta al uso de descriptores globales para emparejar fotografías de un mismo sitio; el ranking por similitud coseno con `pairs` permite construir matchers de imagen a imagen.
- Anotación taxonómica de imágenes biológicas: las variantes BioCLIP y BioCLIP 2 codifican nombres de taxones, de modo que una foto de flora o fauna puede asignarse a una especie candidata comparando su descriptor con el texto del taxón.
- Deduplicación y búsqueda de imágenes similares: ejecutar `top_k` sobre descriptores ya calculados permite detectar duplicados o variantes de una misma imagen sin recodificar todo el corpus.
- Filtrado de datasets de entrenamiento: cribar corpus enormes por consultas textuales (por ejemplo, para separar dominios) usando descriptores calculados una sola vez y guardados.
- Sistemas de recomendación visual: combinar la consulta del usuario en texto con los descriptores de los ítems para recomendar productos o contenidos similares con bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por tamaño típico de las variantes, los ViT-B rondan el rango de cientos de millones de parámetros y los ViT-L el doble, pero la ficha no ofrece recuentos ni consumo medido.
- GPU recomendadas: no disponible; la implementación usa CUDA y PyTorch y ofrece búsqueda vectorial en GPU con `top_k` y `pairs`.
- Ajuste en GPU de consumo: no confirmado en la documentación; dado el tamaño de los codificadores ViT-B/ViT-L de CLIP y SigLIP 2, es razonable esperar que quepan en GPUs de consumo, pero no hay medición publicada en esta información.
- Opciones de despliegue: librería `fastforks` con backends `portable` y `kernels` (kernels en `huggingface.co/fastforks/kernel-libs`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/image-text` (metacard) | No disponible (variantes ViT-B/32, B/16, L/14, BioCLIP, BioCLIP 2, SigLIP 2 B/16 y L/16) | No aplica; entrada de imagen según procesador de cada variante | No disponible | Mixta por variante (CLIP y BioCLIP con MIT) | Descarga de pesos desde repositorios de autores, verificados por SHA-256 |
| `openai/clip-vit-base-patch32` | No disponible en la información | No disponible | No disponible | MIT | Hugging Face (usado como fuente de pesos y tokenizador) |
| `imageomics/bioclip-2` | No disponible en la información | No disponible | No disponible | MIT | Hugging Face (usado como fuente de pesos) |
| `google/siglip2-base-patch16-256` | No disponible en la información | Entrada de imagen 256 x 256 | No disponible | No disponible en la información | Hugging Face (usado como fuente de pesos) |

## Limitaciones y advertencias

- El repositorio no aloja pesos: solo contiene la ficha y los enlaces a los repositorios de los autores; es necesario descargar cada variante aplicando la verificación SHA-256.
- La licencia es mixta y remite a la licencia de cada variante; no se debe asumir uso comercial sin comprobar la fila correspondiente de la tabla de variantes.
- Tier declarado como experimental: no hay garantías de estabilidad de API ni de rendimiento en producción.
- La discriminación fina (fragmentos pequeños, texto en imagen, objetos concretos) suele degradarse en modelos CLIP de grano grueso; el preprocesado de SigLIP 2 deforma la imagen completa a 256 x 256, con posible pérdida de detalle en imágenes no cuadradas.
- No hay información sobre sesgos del modelo, alucinación de etiquetas en clasificación zero-shot ni cobertura de idiomas en texto; los vocabularios citados son los de CLIP B/32 de OpenAI.
- Los idiomas soportados no están declarados, por lo que la codificación de texto en idiomas distintos del inglés no está garantizada.
- No se proporcionan benchmarks ni mediciones de latencia, de modo que cualquier decisión de despliegue debe basarse en pruebas propias.
- Si se reutiliza el tokenizador de CLIP B/32 con variantes como BioCLIP o SigLIP 2, conviene validar que corresponda al codificador de esa variante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/image-text
- Código de fastforks: https://github.com/kleinicke/fastforks
- Fichero de definición de variantes y hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/retrieval/models/image_text/card.toml
- Librerías de kernels: https://huggingface.co/fastforks/kernel-libs
- Código original de referencia (transformers, commit `c4c4605f9618`): https://github.com/huggingface/transformers
- Pesos de SigLIP 2 base: https://huggingface.co/google/siglip2-base-patch16-256
- Pesos de SigLIP 2 large: https://huggingface.co/google/siglip2-large-patch16-256
- Pesos de BioCLIP: https://huggingface.co/imageomics/bioclip
- Pesos y licencia de BioCLIP 2: https://huggingface.co/imageomics/bioclip-2
- Pesos de CLIP ViT-B/32: https://huggingface.co/openai/clip-vit-base-patch32
- Pesos de CLIP ViT-B/16: https://huggingface.co/openai/clip-vit-base-patch16
- Pesos de CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
