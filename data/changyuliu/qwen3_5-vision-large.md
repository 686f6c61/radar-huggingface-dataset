# ChangyuLiu/qwen3_5-vision-large

## Resumen

Qwen3.5 Vision (Large) es un codificador de imagenes independiente (image encoder) extraido del modelo multimodal Qwen/Qwen3.5-397B-A17B y empaquetado en BF16 por el usuario ChangyuLiu. No se trata de un modelo generativo completo, sino de la torre de vision aislada del modelo base, publicada como `Qwen3_5VisionModel` en Transformers con el pipeline `image-feature-extraction`. Su funcion es convertir imagenes en representaciones vectoriales (features) reutilizables para tareas de vision por computador o para reconstruir pipelines multimodales.

El encoder consta de 27 capas, procesa la imagen en parches de 16 x 16 pixeles y devuelve features de 1152 dimensiones por token espacial. El merger original de parches 2 x 2 produce ademas features espaciales de 4096 dimensiones a traves de `pooler_output`. El repositorio pesa 1,8 GB y el checkpoint en safetensors contiene 456.010.480 parametros.

Su relevancia es practica: permite reutilizar la torre de vision de un modelo frontier de 397B parametros sin cargar el modelo completo, algo util para extraccion de embeddings visuales, retrieval multimodal o investigacion sobre representaciones internas. La licencia Apache 2.0 facilita su uso comercial, aunque al derivar de Qwen3.5 conviene verificar las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (encoder de Qwen3.5), 27 capas, parches 16 x 16 |
| Parametros totales | 456.010.480 |
| Parametros activos | no disponible (no es MoE; el modelo base si lo es) |
| Longitud de contexto | no disponible (es un encoder de imagen, no de texto) |
| Tipos de cuantizacion | BF16 (pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas propias) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Dimension de features | 1152 (por parche); 4096 (pooler_output tras merger 2 x 2) |
| Modelo base | Qwen/Qwen3.5-397B-A17B |
| Tamano del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

El modelo es la torre de vision del Qwen3.5-397B-A17B, extraida y publicada de forma independiente. Se trata de un vision transformer de 27 capas que divide la imagen en parches de 16 x 16 pixeles y genera un token por parche con embeddings de 1152 dimensiones. Incluye un merger de parches 2 x 2 que agrupa cuatro tokens espaciales en una representacion de 4096 dimensiones, accesible como `pooler_output` y pensada para integrarse en el pipeline multimodal original.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de imagenes o tokens procesados, ni sobre si hubo etapas de alineacion (por ejemplo, contrastive image-text) o ajuste fino. La model card unicamente documenta el proceso de empaquetado en BF16 y la API de uso, no la receta de entrenamiento. Al derivar del modelo base Qwen3.5, se asume que hereda el preentrenamiento multimodal de este, pero no se aportan detalles verificables.

## Capacidades

- Extraccion de features de imagen: devuelve `last_hidden_state` con forma `(num_tokens, 1152)` para una imagen de entrada.
- Features espaciales agregadas: `pooler_output` de 4096 dimensiones mediante el merger 2 x 2.
- Procesamiento de imagenes RGB con `AutoImageProcessor` y `grid_thw` para manejar resoluciones variables.
- Integracion nativa con Transformers (`AutoModel`, `AutoImageProcessor`).
- No incluye cabeza de texto, generacion, tool calling ni agentes: es exclusivamente un encoder visual.
- Capacidades multilingues: no aplicables (no procesa texto).
- No dispone de modo thinking, audio ni otras modalidades.

## Casos de uso

- Embeddings visuales para retrieval multimodal: usar `pooler_output` (4096 dimensiones) como vector de imagen para indexar en bases vectoriales y hacer busqueda imagen-texto o imagen-imagen.
- Reconstruccion de pipelines multimodales: sustituir o inspeccionar la torre de vision de Qwen3.5 en entornos de investigacion sin cargar los 397B parametros del modelo completo.
- Clasificacion de imagenes con cabeza lineal: congelar el encoder y entrenar un clasificador ligero sobre `last_hidden_state` para tareas de dominio especifico (medico, industrial, satelital).
- Deteccion y segmentacion con adaptadores: alimentar los tokens espaciales de 1152 dimensiones a cabezas tipo DETR o segmentadores ligeros.
- Analisis de representaciones internas: estudiar que informacion capturan las 27 capas del encoder de un modelo frontier, util para interpretabilidad y probing.
- Preprocesado en pipelines de vision industrial: extraer features de imagenes en lote para control de calidad o deteccion de anomalias con modelos downstream mas pequenos.
- Investigacion en destilacion: usar las features del encoder grande como profesor para entrenar encoders mas pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1 GB para los pesos (456M parametros) mas memoria de activaciones segun resolucion y tamano de lote.
- Cabe holgadamente en GPUs consumer: RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090, e incluso en GPUs con 4-6 GB para lotes pequenos.
- GPU recomendadas para produccion: A10, L4, A100 o H100 si se procesan lotes grandes o imagenes de alta resolucion.
- Despliegue: Transformers nativo; compatible con vLLM/TGI solo si se integra en un pipeline multimodal completo; para uso aislado basta con PyTorch y `AutoModel`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto/dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChangyuLiu/qwen3_5-vision-large | 456M | Encoder de vision aislado | 1152 dim por parche; 4096 pooler | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-397B-A17B | 397B (MoE) | Modelo multimodal completo | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 | ~428M | Encoder vision-texto | 768 dim | MIT (segun variante) | Amplia |
| SigLIP So400m | ~400M | Encoder vision-texto | 1152 dim | Apache 2.0 | Amplia |

La comparativa con CLIP y SigLIP es orientativa por tamano; este modelo no incluye torre de texto ni entrenamiento contrastivo documentado, por lo que no es directamente equivalente para tareas zero-shot de imagen-texto.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni respuestas; solo features visuales.
- No se documenta el dataset de entrenamiento ni posibles sesgos heredados del modelo base Qwen3.5.
- Al ser un extracto del modelo base, puede no reproducir exactamente el comportamiento de la torre de vision original si el empaquetado introduce diferencias.
- No hay benchmarks publicados que permitan validar su calidad frente a alternativas.
- La licencia declarada es Apache 2.0, pero al derivar de Qwen3.5 conviene revisar las condiciones del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion comunitaria.
- No soporta texto ni instrucciones; cualquier uso multimodal requiere emparejarlo con un LLM y un proyector.
- Riesgo de alucinacion no aplicable directamente, pero las features pueden amplificar sesgos del preentrenamiento en tareas downstream.

## Enlaces

- Hugging Face: https://huggingface.co/ChangyuLiu/qwen3_5-vision-large
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3.5-397B-A17B/tree/8472618112abcbd45acbcdc58436aff4233c23f7
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
