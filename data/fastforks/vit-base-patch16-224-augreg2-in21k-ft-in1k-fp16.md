# fastforks/vit-base-patch16-224-augreg2-in21k-ft-in1k-fp16

## Resumen

`fastforks/vit-base-patch16-224-augreg2-in21k-ft-in1k-fp16` es una conversión a float16 del checkpoint `timm/vit_base_patch16_224.augreg2_in21k_ft_in1k`, un Vision Transformer base preentrenado en ImageNet-21k y afinado en ImageNet-1k, mantenido por el proyecto timm (Ross Wightman y colaboradores). El modelo original es un clasificador de imágenes de 86 millones de parámetros con parches de 16x16 y resolución de entrada de 224x224. La versión que nos ocupa no introduce ningún cambio arquitectónico ni de pesos: es el mismo modelo, con la mitad de los tensores flotantes almacenados en float16 y el resto conservados en float32.

El interés de esta ficha es doble. Por un lado, documenta un ViT base estándar de referencia para clasificación de imágenes, ampliamente utilizado como backbone en pipelines de visión por computador. Por otro lado, ejemplifica una práctica creciente en el ecosistema Hugging Face: la publicación de variantes cuantizadas o convertidas de modelos existentes por parte de terceros, con verificación de equivalencia numérica frente al original.

La relevancia práctica de la conversión es modesta pero concreta: reduce el tamaño del archivo de pesos de 346,3 MB a 173,7 MB, lo que facilita su distribución y su carga en memoria en entornos con restricciones de VRAM o ancho de banda. No hay reentrenamiento, ni cambio de licencia, ni modificación de nombres de claves o formas de tensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) base, parches 16x16, resolución 224x224 |
| Parametros totales | 86 millones (aproximado, derivado de la arquitectura ViT-B/16 estándar; no confirmado en la información proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual; entrada de 224x224 píxeles) |
| Tipos de cuantizacion | float16 (50 de 152 tensores flotantes); resto en float32 |
| Idiomas soportados | no disponible (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un Vision Transformer de arquitectura transformer estándar aplicada a imágenes: la entrada de 224x224 se divide en parches de 16x16, que se proyectan linealmente y se tratan como tokens. La variante `augreg2` indica que el preentrenamiento en ImageNet-21k utilizó un esquema de augmentación y regularización (AugReg) en su segunda iteración, seguido de un ajuste fino en ImageNet-1k. El checkpoint resultante es un clasificador de 1000 clases.

No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset más allá de ImageNet-21k e ImageNet-1k, ni sobre si se aplicaron técnicas de RLHF o DPO (irrelevantes en un modelo de clasificación de imágenes). La innovación técnica de esta ficha concreta no está en el modelo, sino en el proceso de conversión: el script `convert_fp16.py` de fastforks convierte de forma determinista cada valor float32 a su redondeo en float16, preservando en float32 las estadísticas de normalización, los embeddings de posición y de token, los tensores 0-d y 1-d, y cualquier matriz que float16 alteraría de forma apreciable (valores absolutos superiores a 65504 o error relativo superior a 1e-3).

La verificación reportada por el autor compara la salida del archivo convertido con la del original en dos modos (portable y kernels) sobre una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130: los logits son idénticos entre ambos archivos, con un error medio de 0,002121 y máximo de 0,00744 en modo portable, y de 0,00273 y 0,01018 en modo kernels, dentro de los límites de la prueba golden (0,02 / 0,08).

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales como backbone para tareas downstream (detección, segmentación, recuperación visual), aunque requiere cabezales adicionales.
- Funciona como codificador de imagen en pipelines multimodales que necesiten un ViT-B/16 preentrenado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües: no procesa texto.
- Sin modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la clasificación.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes en 1000 categorías con un pipeline estándar de `transformers` o `timm`, y su tamaño reducido en float16 (173,7 MB) permite desplegarlo en servidores modestos o en el borde.
- Backbone para fine-tuning en dominios específicos: se puede inicializar un clasificador custom (por ejemplo, diagnóstico médico por imagen o control de calidad industrial) sustituyendo la cabeza de 1000 clases y ajustando con un dataset propio, aprovechando el preentrenamiento en ImageNet-21k.
- Extracción de embeddings visuales para búsqueda por similitud: usar la salida del token CLS o de la capa penúltima como vector de características para indexar y recuperar imágenes en un motor vectorial.
- Filtrado y moderación de contenido visual: clasificar imágenes subidas por usuarios en categorías amplias para derivar a revisión humana o a modelos especializados.
- Prototipado rápido en investigación: al ser un checkpoint estándar de timm con conversión verificada, sirve como línea base reproducible en experimentos de visión por computador sin necesidad de descargar el original en float32.
- Docencia y demostraciones: el tamaño reducido y la licencia Apache-2.0 facilitan su uso en cursos y talleres donde el ancho de banda o el almacenamiento son limitados.
- Componente de pipelines multimodales: como codificador visual en sistemas que combinen un ViT con un modelo de lenguaje para tareas de image captioning o VQA, aunque en ese caso suele preferirse un codificador con alineación específica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la verificación de equivalencia numérica entre el archivo convertido y el original (tabla de errores de logits descrita en la sección de arquitectura), no métricas de precisión en ImageNet ni en otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en float16 (173,7 MB de pesos más activaciones y buffers), y en torno a 0,5 GB en float32 para el original.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor verificó la conversión en una NVIDIA GeForce RTX 5060 Ti.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con memoria unificada.
- Opciones de despliegue: `timm`, `transformers` (con `ViTForImageClassification`), ONNX Runtime, TensorRT, y frameworks de serving como TorchServe o Triton. No aplica llama.cpp, Ollama ni vLLM, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un ViT-B/16 a 224x224 en una GPU moderna se espera un throughput del orden de miles de imágenes por segundo en batch, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/vit-base-patch16-224-augreg2-in21k-ft-in1k-fp16 | ~86 M | 224x224 | ImageNet-21k + ImageNet-1k | Apache-2.0 | Hugging Face (repo de 0,2 GB) |
| timm/vit_base_patch16_224.augreg2_in21k_ft_in1k | ~86 M | 224x224 | ImageNet-21k + ImageNet-1k | Apache-2.0 | Hugging Face (original en float32, 346,3 MB) |
| google/vit-base-patch16-224-in21k | ~86 M | 224x224 | ImageNet-21k | Apache-2.0 | Hugging Face |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | ~307 M | 224x224 | ImageNet-21k + ImageNet-1k | Apache-2.0 | Hugging Face |

La comparación más directa es con el checkpoint original de timm, del que esta ficha es una conversión: misma arquitectura, mismos pesos (salvo el redondeo a float16), misma licencia y mismo rendimiento esperado, con la mitad de tamaño en disco. Frente a `google/vit-base-patch16-224-in21k`, la diferencia principal es que el modelo de Google no incluye el ajuste fino en ImageNet-1k, por lo que su uso como clasificador directo requiere una cabeza adicional entrenada. Frente a variantes Large, el modelo base sacrifica capacidad por velocidad y huella de memoria.

## Limitaciones y advertencias

- El modelo clasifica únicamente en las 1000 clases de ImageNet-1k; fuera de ese vocabulario su utilidad es como extractor de características, no como clasificador directo.
- Riesgo de sesgo heredado de ImageNet: las categorías y la distribución del dataset reflejan desequilibrios demográficos y culturales conocidos, con peor rendimiento en clases infrarrepresentadas.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución; no hay mecanismo de abstención.
- La conversión a float16 introduce un error de redondeo acotado (verificado con error máximo de 0,01018 en logits), pero cualquier uso que dependa de precisión numérica extrema debería emplear el original en float32.
- La licencia Apache-2.0 permite uso comercial, pero el copyright permanece con los autores originales; la conversión es obra de los mantenedores de fastforks y el repositorio incluye el texto de licencia upstream y un NOTICE que describe el cambio.
- El modelo no está afiliado a los autores originales; fastforks declara explícitamente que no tiene relación con ellos.
- Sin soporte de texto, tool calling ni agentes: no debe evaluarse con los criterios habituales de modelos de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente más allá de la verificación del autor.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/vit-base-patch16-224-augreg2-in21k-ft-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/vit_base_patch16_224.augreg2_in21k_ft_in1k
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión (commit referenciado): `tools/convert_fp16.py` en el repositorio fastforks, commit `ab4505eba`
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
