# alphaedge-ai/siglip2-so400m-patch16-512-som-32768

## Resumen

`siglip2-so400m-patch16-512-som-32768` es una version recortada (trimmed) del encoder vision-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por el usuario `alphaedge-ai`. El ajuste consiste en reducir el vocabulario del tokenizador de 256.000 a 32.768 tokens, seleccionando los tokens mas relevantes para el idioma somali (`so`), lo que reduce el numero de parametros del modelo de 1.136.555.698 a 879.392.434 (un 22,63% menos) y el tamano del repositorio a 3,5 GB.

El modelo mantiene la tarea original de SigLIP 2: clasificacion de imagenes zero-shot y calculo de similitud texto-imagen mediante embeddings conjuntos. La reduccion de vocabulario lo hace especialmente adecuado para despliegues en entornos con recursos limitados que operen exclusivamente en somali, aunque el propio autor advierte de que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens poco frecuentes en la lengua objetivo.

Su relevancia actual radica en que demuestra una tecnica de compresion sencilla y reproducible (trimming de vocabulario) aplicada a un encoder multimodal moderno, con licencia Apache 2.0 y soporte directo en `sentence-transformers` y `transformers`, lo que facilita su integracion en pipelines de recuperacion multimodal y clasificacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje tipo transformer, patch size 16, resolucion 512) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el recorte de vocabulario actua como compresion estructural) |
| Idiomas soportados | somali (`so`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google, un encoder vision-lenguaje que combina un vision transformer con un encoder de texto y se entrena con una funcion de perdida sigmoidea sobre pares imagen-texto. La version base `so400m-patch16-512` corresponde a la variante "shape-optimized" de 400M de parametros con parches de 16x16 y resolucion de entrada de 512x512.

Sobre esa base, `alphaedge-ai` aplica la tecnica de trimming descrita en el blog de Hugging Face: se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes en somali y se recorta el vocabulario de 256.000 a 32.768 entradas (una reduccion del 87,20%). No se indica que se haya realizado un reentrenamiento adicional tras el recorte; el modelo resultante conserva los pesos de la capa de embeddings para los tokens retenidos. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset de SigLIP 2 ni si hubo fases de RLHF o DPO (en un encoder de este tipo no es lo habitual).

## Capacidades

- Clasificacion de imagenes zero-shot mediante etiquetas candidatas en somali.
- Calculo de embeddings conjuntos de imagen y texto para similitud coseno.
- Recuperacion texto-imagen y imagen-texto (image-text retrieval).
- Soporte de multiples imagenes y textos por lotes via `sentence-transformers`.
- Integracion con el pipeline `zero-shot-image-classification` de `transformers`.
- Capacidad multilingue limitada al somali; el rendimiento en otras lenguas no esta garantizado.
- No es un modelo generativo: no produce texto, codigo ni razonamiento multi-paso.
- No soporta tool calling ni uso como agente.

## Casos de uso

- Clasificacion automatica de imagenes en somali: el modelo permite etiquetar imagenes con categorias definidas por el usuario en somali sin necesidad de entrenamiento adicional, usando el pipeline de zero-shot image classification.
- Recuperacion multimodal en buscadores locales: se pueden indexar embeddings de imagenes y consultar con descripciones textuales en somali, aprovechando la similitud coseno entre embeddings.
- Moderacion de contenido visual con etiquetas en somali: clasificacion rapida de imagenes contra un conjunto de etiquetas candidatas definidas por el equipo de moderacion.
- Organizacion automatica de archivos fotograficos: agrupacion de imagenes por similitud semantica con descripciones en somali para catalogos o archivos personales.
- Sistemas de accesibilidad para hablantes de somali: generacion de descripciones o etiquetas en somali asociadas a imagenes para lectores de pantalla o interfaces asistivas.
- Despliegue en entornos con recursos limitados: al reducir un 22,63% los parametros y un 87,20% el vocabulario, el modelo ocupa menos memoria y es viable en GPUs de gama media o en CPU para inferencia por lotes.
- Investigacion sobre compresion de modelos multimodales: sirve como referencia reproducible para evaluar el impacto del trimming de vocabulario en tareas de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y no incluye metricas de precision en tareas como ImageNet zero-shot, COCO retrieval o similares.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,5 GB de pesos mas overhead de activaciones, en torno a 4-5 GB.
- VRAM estimada en fp16/bf16: aproximadamente 1,8 GB de pesos, en torno a 2,5-3 GB con activaciones.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM, como RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo es pequeno para su categoria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; tambien es viable en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y potencialmente `optimum` o exportacion a ONNX; no se mencionan integraciones con vLLM, llama.cpp u Ollama (no aplican a un encoder de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-som-32768` | 879.392.434 | 32.768 | somali | Apache 2.0 | Zero-shot image classification / embeddings |
| `google/siglip2-so400m-patch16-512` | 1.136.555.698 | 256.000 | multilingue | Apache 2.0 | Zero-shot image classification / embeddings |
| Otros modelos SigLIP 2 trimados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base de Google: el trimado reduce parametros y vocabulario a costa de perder cobertura multilingue. No se dispone de datos de rendimiento comparado en benchmarks.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para somali; el rendimiento en otros idiomas puede degradarse significativamente al haberse eliminado tokens de sus vocabularios.
- Al ser un modelo de embeddings y no generativo, no puede producir texto, codigo ni razonamiento; su uso se limita a similitud y clasificacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir clasificaciones erroneas cuando las etiquetas candidatas no se corresponden con el contenido de la imagen.
- No se han publicado benchmarks que respalden el rendimiento tras el trimming; conviene validar en el dominio concreto antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al somali.
- El modelo tiene solo 24 descargas y 0 likes en el Hub, lo que indica una validacion comunitaria muy limitada.
- No se especifica si el trimming se acompano de reentrenamiento; los pesos de la capa de embeddings para tokens retenidos podrian no estar perfectamente alineados con la nueva distribucion del vocabulario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-som-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
