# manoj45232/moda-fashion-distilled-512d-vision-only

## Resumen

MODA Fashion Distilled 512D — Vision Only es un checkpoint derivado de `HopitAI/moda-fashion-distilled-512d`, publicado por el usuario manoj45232, que conserva unicamente el codificador visual y la proyeccion lineal aprendida del modelo original. Su funcion es convertir una imagen de moda en un embedding de 512 dimensiones normalizado en L2, listo para busqueda por similitud coseno en bases de datos vectoriales. El modelo resuelve el problema de la recuperacion visual de producto en catalogos de moda (image-to-image), un caso de uso muy comun en e-commerce.

Tecnicamente se apoya en un backbone ViT-B/16 SigLIP con entrada de 224 × 224 pixeles, que produce una caracteristica visual de 768 dimensiones, seguida de una proyeccion lineal 768 → 512 sin sesgo y una normalizacion L2 final. El checkpoint retiene aproximadamente 93,3 millones de parametros en precision FP32 y formato Safetensors, con un tamano de repositorio de 0,4 GB. Al eliminar los pesos del codificador de texto, el autor reduce el peso del artefacto y limita el modelo a inferencia puramente visual.

La relevancia actual del modelo es acotada pero clara: es un artefacto ligero y especializado para indexar catalogos de moda y construir APIs de busqueda visual sin necesidad de cargar la torre de texto. La licencia MIT facilita su integracion comercial, aunque el modelo tiene un numero muy bajo de descargas (15) y un solo like, lo que sugiere poca validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 SigLIP (encoder visual) + proyeccion lineal 768 → 512 |
| Parametros totales | 93.277.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 × 224 pixeles) |
| Tipos de cuantizacion | no disponible (distribuido en FP32; no se documentan variantes GGUF, INT8 ni FP16) |
| Idiomas soportados | no disponible (modelo vision-only, sin torre de texto) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo es un transformer de vision tipo ViT-B/16 con inicializacion SigLIP, es decir, el backbone visual de la familia OpenCLIP. La imagen de entrada se redimensiona a 224 × 224 y se procesa con el preprocesado estandar de OpenCLIP; la salida del encoder es un vector de 768 dimensiones que pasa por una capa lineal aprendida de 768 a 512 sin sesgo (`proj.weight`, forma `[512, 768]`) y se normaliza con norma L2. El checkpoint contiene 162 tensores `visual.*` y un unico tensor `proj.weight`, y omite deliberadamente todos los pesos de la torre de texto.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni el procedimiento exacto de destilacion aplicado en el modelo base `HopitAI/moda-fashion-distilled-512d`. La model card solo indica que el checkpoint deriva de ese modelo base y que se han eliminado los parametros no necesarios para inferencia de imagen. No se documentan innovaciones tecnicas adicionales como atencion lineal, decodificacion especulativa ni modos de pensamiento.

## Capacidades

- Extraccion de caracteristicas visuales de imagenes de moda y generacion de embeddings de 512 dimensiones normalizados en L2.
- Busqueda por similitud imagen-imagen mediante producto escalar o similitud coseno.
- Coincidencia de producto (product matching) y deteccion de duplicados y casi duplicados visuales.
- Indexacion de catalogos de moda en bases de datos vectoriales.
- Clustering de productos por similitud visual.
- Recomendacion visual basada en vecinos mas cercanos en el espacio de embeddings.
- Inferencia por lotes (batch) para procesar catalogos completos.
- No soporta busqueda texto-imagen, embeddings de texto, consultas en lenguaje natural ni clasificacion zero-shot por texto, al no incluir la torre de texto.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Busqueda visual en e-commerce: el usuario sube una foto de una prenda y el sistema calcula su embedding de 512 dimensiones para recuperar los productos mas similares del catalogo mediante similitud coseno en una base vectorial.
- Coincidencia de producto entre proveedores: se indexan las imagenes de cada proveedor y se detectan pares con similitud alta para unificar fichas de producto duplicadas.
- Deteccion de duplicados y casi duplicados en catalogo: se comparan embeddings por producto escalar para marcar imagenes repetidas o variantes de la misma referencia antes de publicar.
- Recomendacion visual "mas como esto": en la ficha de un producto se consultan los k vecinos mas cercanos en el espacio de embeddings para generar un carrusel de articulos visualmente similares.
- Clustering de catalogo: se agrupan las imagenes por similitud para organizar colecciones, detectar categorias emergentes o auditar la coherencia de una taxonomia existente.
- API de busqueda visual: se expone un endpoint que recibe una imagen, aplica el preprocesado de OpenCLIP, ejecuta el encoder y devuelve el embedding para consultar un indice tipo FAISS, Milvus o Qdrant.
- Moderacion y control de calidad de imagenes de producto: se detectan imagenes fuera de dominio comparando su embedding con el centroide de la coleccion, aunque esta capacidad no esta validada en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa aproximadamente 373 MB en FP32 (unos 93,3 millones de parametros). Con activaciones y preprocesado, la inferencia en FP32 requiere del orden de 0,5-1 GB de VRAM; en FP16, aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. Funciona en A100, H100, L4, T4 y en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU discreta moderna e incluso en CPU para volumenes moderados.
- Opciones de despliegue: PyTorch con `open_clip_torch` y `safetensors` (flujo documentado por el autor); al ser un modelo de vision sin torre de texto, no aplican directamente vLLM, TGI o llama.cpp. Es posible exportar el encoder a ONNX o TensorRT para servir en produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al tratarse de un ViT-B/16 a 224 × 224, se espera un coste por imagen bajo en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manoj45232/moda-fashion-distilled-512d-vision-only | 93,3 M | imagen 224 × 224 | 512 (L2) | MIT | Hugging Face, 15 descargas |
| HopitAI/moda-fashion-distilled-512d (modelo base) | no disponible | imagen 224 × 224 | 512 | no disponible | Hugging Face |
| CLIP ViT-B/32 (OpenAI) | no disponible en la informacion | imagen 224 × 224 | 512 | no disponible en la informacion | Hugging Face / OpenCLIP |
| SigLIP base (Google) | no disponible en la informacion | imagen 224 × 224 | no disponible | no disponible en la informacion | Hugging Face |

La comparativa se limita a referencias de categoria; no se dispone de datos de rendimiento ni de parametros exactos de los alternativas en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El checkpoint no incluye la torre de texto: no sirve para busqueda texto-imagen, consultas en lenguaje natural ni clasificacion zero-shot por texto.
- El dominio esta restringido a moda; su comportamiento fuera de ese dominio no esta documentado ni validado.
- No se han publicado benchmarks ni evaluaciones de recuperacion (recall@k, mAP), por lo que el rendimiento real en produccion es desconocido.
- El modelo tiene muy poca traccion (15 descargas, 1 like) y no hay evidencia de validacion por terceros.
- No se documentan sesgos conocidos, pero al derivar de un dataset de moda puede heredar sesgos de representacion de genero, etnia, talla o estilo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos en la coincidencia de producto por similitud visual.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base `HopitAI/moda-fashion-distilled-512d` antes de desplegar en produccion.
- El snippet de la model card referencia el repositorio `DexterCodeDev/moda-fashion-distilled-512d-vision-only`, distinto del ID publicado (`manoj45232/...`), lo que puede provocar errores al copiar el codigo.
- La carga requiere `strict=False` porque faltan los pesos de texto; un uso incorrecto puede dejar parametros sin inicializar de forma silenciosa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manoj45232/moda-fashion-distilled-512d-vision-only
- Modelo base: https://huggingface.co/HopitAI/moda-fashion-distilled-512d
- Repositorio referenciado en el codigo de la model card: https://huggingface.co/DexterCodeDev/moda-fashion-distilled-512d-vision-only
- Libreria open_clip: https://github.com/mlfoundations/open_clip
