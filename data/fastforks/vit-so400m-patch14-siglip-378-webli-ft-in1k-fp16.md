# fastforks/vit-so400m-patch14-siglip-378-webli-ft-in1k-fp16

## Resumen

`vit-so400m-patch14-siglip-378-webli-ft-in1k-fp16` es una conversión a float16 del checkpoint de clasificación de imágenes `timm/vit_so400m_patch14_siglip_378.webli_ft_in1k`, publicada por el proyecto fastforks. No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo conjunto de pesos de timm (ViT-SO400M con parches de 14x14, preentrenado con SigLIP sobre WebLI y afinado en ImageNet-1k a 378x378 píxeles) recodificado a media precisión para reducir el tamaño en disco de 1717,5 MB a 861,3 MB.

El interés práctico es doble. Por un lado, permite desplegar un clasificador ViT de gama alta (aproximadamente 400 millones de parámetros) ocupando la mitad de memoria y ancho de banda de almacenamiento. Por otro, la conversión es selectiva: solo 116 de los 344 tensores en coma flotante pasan a float16, mientras que estadísticas de normalización, embeddings de posición y de tokens y cualquier matriz que float16 alteraría de forma apreciable se mantienen en float32. El autor documenta que la salida es byte a byte idéntica a la del original casteado a float16 en CUDA.

Es relevante para quienes trabajan con pipelines de visión por computador en producción y quieren servir este backbone de timm con menor huella de memoria sin tocar el código de carga, siempre que usen el runner de fastforks o acepten que `load_state_dict` haga el casteo al dtype del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con parches 14x14, backbone SigLIP SO400M |
| Parametros totales | no disponible (repo de 0,9 GB en fp16; el original pesa 1717,5 MB en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual; resolución de entrada 378x378) |
| Tipos de cuantizacion | float16 (conversión selectiva; 116 de 344 tensores fp convertidos, resto en float32) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`vit-so400m-patch14-siglip-378-webli-ft-in1k-fp16.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Vision Transformer de la familia SO400M, con tokenización por parches de 14x14 y resolución de entrada de 378x378 píxeles. El preentrenamiento original emplea SigLIP (Sigmoide Loss for Language-Image Pretraining) sobre el dataset WebLI, seguido de un afinamiento supervisado en ImageNet-1k (`webli_ft_in1k`). Es un modelo puramente de visión, sin cabecera generativa ni componentes multimodales de lenguaje.

Esta publicación no entrena nada: aplica una conversión determinista de float32 a float16 sobre el `model.safetensors` original. La política de conversión mantiene en float32 los tensores que float16 degradaría (valores con magnitud superior a 65504, error relativo mayor que 1e-3, tensores de dimensión 0 y 1, embeddings y estadísticas de normalización). Los nombres de claves, las formas y los tensores enteros no cambian. El script de conversión (`convert_fp16.py`, commit `8041d39f4`) es reproducible y la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.

## Capacidades

- Clasificación de imágenes: salida de logits sobre las clases del dataset de afinamiento (ImageNet-1k), con 378x378 de resolución de entrada.
- Extracción de características visuales: al ser un backbone ViT, puede usarse como extractor de embeddings para tareas posteriores (búsqueda, clustering, fine-tuning).
- Extracción de embeddings alineados con texto en su origen SigLIP: el preentrenamiento SigLIP sobre WebLI produce un espacio imagen-texto, aunque esta versión afinada en ImageNet-1k está orientada a clasificación.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica.
- Capacidades especiales: ninguna más allá de la clasificación y la extracción de características; no hay modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en producción: servir el modelo con el runner de fastforks en CUDA en float16 para etiquetar imágenes en 378x378 con un backbone ViT-SO400M, reduciendo a la mitad el peso en disco y el ancho de banda de carga respecto al checkpoint fp32.
- Moderación de contenido visual: usar los logits de clasificación como señal auxiliar en un pipeline de filtrado de imágenes, aprovechando que el modelo ya está afinado en un dataset de clases amplio.
- Extracción de embeddings para búsqueda visual: emplear la salida del encoder ViT como vector de características para indexar y recuperar imágenes similares en un motor vectorial.
- Fine-tuning sobre dominios específicos: partir de este checkpoint fp16 como inicialización para tareas de clasificación custom (medicina, industria, retail), con menor coste de almacenamiento y de transferencia entre nodos.
- Preprocesado en pipelines de datos: generar etiquetas o embeddings en lote sobre grandes corpus de imágenes antes de entrenar modelos mayores, con menor presión de memoria en GPU.
- Evaluación comparativa de backbones: usar esta versión fp16 como referencia de un ViT-SO400M SigLIP en experimentos de ablation, dado que la salida es idéntica a la del original casteado a fp16.
- Despliegue en hardware con memoria limitada: servir el clasificador en GPUs de consumo (por ejemplo, RTX 5060 Ti, usada en la verificación) donde el checkpoint fp32 de 1,7 GB resulta más costoso de cargar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificación numérica de la conversión:

| Modo | Este archivo: error medio / máximo (logits) | Original: error medio / máximo (logits) | Salida este archivo vs original | Resultado |
|---|---|---|---|---|
| portable | 0,002029 / 0,007004 (cota 0,02 / 0,08) | 0,002029 / 0,007004 (cota 0,02 / 0,08) | idéntica | PASS |
| kernels | 0,002325 / 0,007454 (cota 0,02 / 0,08) | 0,002325 / 0,007454 (cota 0,02 / 0,08) | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 861,3 MB; en GPU en float16 se necesita espacio para pesos, activaciones y buffers, del orden de 2-3 GB en función del tamaño de lote y de la resolución de entrada (378x378).
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM para lotes pequeños; la verificación se hizo en una NVIDIA GeForce RTX 5060 Ti.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 5060 Ti, entre otras).
- Opciones de despliegue: runner de fastforks (carga el archivo en float16 en CUDA de forma nativa); fuera de fastforks, es un safetensors estándar que se carga con `load_state_dict` y se castea al dtype del modelo. También es compatible con el ecosistema timm para el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vit-so400m-patch14-siglip-378-webli-ft-in1k-fp16 (este) | SO400M (no disponible en cifra exacta) | 378x378 | no aplica | Apache-2.0 | safetensors fp16 selectivo | Hugging Face, 0 descargas |
| timm/vit_so400m_patch14_siglip_378.webli_ft_in1k (original) | SO400M | 378x378 | no aplica | Apache-2.0 | safetensors fp32 | Hugging Face (timm) |
| Otros ViT de timm con preentrenamiento SigLIP | variable | variable | no aplica | variable por checkpoint | safetensors | Hugging Face (timm) |

No se dispone de datos de rendimiento comparativo entre estos checkpoints en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso; cualquier uso en esos escenarios es inadecuado.
- La clasificación está limitada a las clases del dataset de afinamiento (ImageNet-1k); fuera de ese vocabulario los logits no son interpretables como etiquetas útiles.
- La conversión a float16 es selectiva y está pensada para el runner de fastforks; fuera de él, el archivo es un safetensors normal y `load_state_dict` hará el casteo, pero no se garantiza el mismo comportamiento byte a byte.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Sesgos: no documentados en la información disponible; al derivar de WebLI e ImageNet-1k, hereda los sesgos de esos datasets.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el copyright permanece con los autores originales; la conversión es de los mantenedores de fastforks y el repositorio incluye `NOTICE` describiendo el cambio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- La fecha de creación indicada (2026-12-07) es posterior a la de esta ficha; conviene verificar la integridad del artefacto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/vit-so400m-patch14-siglip-378-webli-ft-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/vit_so400m_patch14_siglip_378.webli_ft_in1k/tree/efb07b5711bda4e3eb24630db9879e0832615ad4
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` del repositorio fastforks (commit `8041d39f4`)
