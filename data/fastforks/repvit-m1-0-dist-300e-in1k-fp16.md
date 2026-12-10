# fastforks/repvit-m1-0-dist-300e-in1k-fp16

## Resumen

repvit-m1-0-dist-300e-in1k-fp16 es una conversión a precisión reducida del modelo de clasificación de imágenes timm/repvit_m1_0.dist_300e_in1k, publicada por el proyecto fastforks. No se trata de un modelo nuevo ni reentrenado: es el mismo checkpoint RepViT-M1.0 (un transformer visual híbrido con convoluciones) distribuido en float16 y con las capas BatchNorm plegadas en las convoluciones y capas lineales precedentes. El objetivo es ofrecer una versión más ligera (22,7 MB frente a 29,5 MB del original) que mantenga la equivalencia numérica con el modelo base.

RepViT (Revisiting Vision Transformer) es una arquitectura de visión que combina bloques de atención con operaciones convolucionales para lograr una buena relación entre precisión y coste computacional en clasificación de imágenes. La variante M1.0 es la de menor tamaño de la familia y fue entrenada con destilación desde un modelo mayor durante 300 épocas sobre ImageNet-1k (etiqueta dist_300e_in1k).

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue, no de un modelo de propósito general. Es útil para quien quiera ejecutar RepViT-M1.0 en pipelines de inferencia con menor huella de memoria y con las BatchNorm ya integradas, siempre que use el runtime de fastforks o sea consciente de que las capas de normalización han sido eliminadas del fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT (vision transformer hibrido con bloques convolucionales), variante M1.0 |
| Parametros totales | no disponible (el autor no publica el recuento; el fichero pesa 22,7 MB en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | float16 (34 de 425 tensores en float16; el resto se mantiene en float32) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repvit-m1-0-dist-300e-in1k-fp16.safetensors, 22.667.280 bytes) |

## Arquitectura y entrenamiento

El modelo base es RepViT-M1.0, una red de clasificación de imágenes que combina bloques tipo transformer con operaciones de convolución y que en timm se distribuye bajo el nombre repvit_m1_0.dist_300e_in1k. El sufijo dist_300e_in1k indica que el checkpoint se obtuvo mediante destilación desde un modelo profesor y se entrenó durante 300 épocas sobre ImageNet-1k. No se dispone en la información proporcionada del número exacto de parámetros, del detalle de la composición del dataset más allá de ImageNet-1k, ni de si se aplicaron técnicas de ajuste fino adicionales.

La conversión realizada por fastforks no reentrena el modelo. Primero pliega 60 capas BatchNorm en la convolución o capa lineal inmediatamente anterior, en float32, aplicando la fórmula w' = w · gamma / sqrt(var + eps) y b' = (b − mean) · gamma / sqrt(var + eps) + beta, y elimina los tensores de BatchNorm del fichero (quedan registrados en los metadatos fastforks_folded_bn). Después convierte a float16 solo 34 de los 425 tensores de coma flotante; mantiene en float32 las estadísticas de normalización, los embeddings de posición y de tokens, los tensores de dimensión 0 y 1, las matrices que float16 alteraría de forma apreciable (|x| > 65504 o error relativo > 1e-3) y todos los tensores bajo prefijos concretos como head., stages.0.blocks.0.*, stages.1.*, stages.2.* y stages.3.* que el runtime de fastforks calcula en float32. Los nombres de claves, las formas y los tensores enteros no cambian.

El autor verifica que, cargando el fichero en float16 sobre CUDA, todos los tensores que maneja el runner (parámetros, buffers y copias plegadas y reempaquetadas para kernels) son idénticos byte a byte a los que produciría la conversión del original float32. El proceso es determinista y se documenta con los scripts tools/fp16_autokeep.py y tools/convert_fp16.py del repositorio fastforks.

## Capacidades

- Clasificación de imágenes en ImageNet-1k: el modelo predice una clase entre las 1000 categorías del dataset de entrenamiento.
- Extracción de características visuales: al ser un backbone de visión, puede usarse como extractor de embeddings para tareas downstream.
- Inferencia en precisión reducida: el fichero está pensado para ejecutarse en float16 sobre CUDA con el runtime de fastforks.
- Integración con timm: al derivar de un checkpoint timm, es compatible con el ecosistema de esa librería para carga y evaluación, aunque el fichero distribuido aquí tiene las BatchNorm plegadas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de clasificación.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación de imágenes en producción con requisitos de memoria ajustados: el fichero de 22,7 MB en float16 permite desplegar RepViT-M1.0 en dispositivos con poca VRAM o en entornos edge, manteniendo la equivalencia numérica con el original verificada por el autor.
- Etiquetado automático de imágenes en pipelines de datos: usar el modelo para preetiquetar grandes colecciones de imágenes con las 1000 clases de ImageNet-1k antes de una revisión humana, aprovechando la velocidad de un backbone pequeño.
- Extracción de features para búsqueda visual: emplear las activaciones del backbone como embeddings para indexar y recuperar imágenes similares en un catálogo, sustituyendo el modelo original por esta versión plegada y en float16.
- Filtrado rápido de contenido en aplicaciones móviles o embebidas: al caber en memoria de dispositivos con recursos limitados, sirve para descartar o clasificar imágenes en el propio dispositivo antes de enviarlas a un servidor.
- Componente de un sistema mayor de visión: integrar el clasificador como etapa de preprocesado o de verificación en un pipeline con detección de objetos u otras tareas, donde el bajo coste del backbone importa.
- Evaluación comparativa de conversiones: usar este checkpoint como referencia para medir el impacto de plegar BatchNorm y reducir precisión en el propio modelo base, ya que el autor documenta la equivalencia byte a byte con el original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de precisión (top-1, top-5) ni comparaciones de latencia o throughput para esta conversión; solo documenta la equivalencia numérica con el checkpoint float32 original de timm.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero de pesos ocupa 22,7 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos unos pocos cientos de MB libres, incluyendo GPUs integradas.
- GPU recomendadas: no hay una recomendación específica del autor; cualquier GPU NVIDIA compatible con CUDA y float16 es suficiente. El proceso de conversión y verificación se realizó en CUDA.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, series RTX 20/30/40) e incluso en hardware de gama baja, dado el tamaño reducido del modelo.
- Opciones de despliegue: el fichero está pensado para el runtime de fastforks, que carga el modelo en float16 sobre CUDA. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de clasificación de imágenes de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| repvit-m1-0-dist-300e-in1k-fp16 (este) | no disponible | no aplica | equivalente al original float32 segun el autor | Apache-2.0 | Hugging Face, runtime fastforks |
| timm/repvit_m1_0.dist_300e_in1k (original) | no disponible | no aplica | referencia float32 | Apache-2.0 | Hugging Face, timm |
| Otras variantes RepViT de timm (M0.9, M1.1, etc.) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face, timm |

No se dispone de datos de benchmarks ni de recuentos de parámetros en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso fuera de visión requiere adaptación.
- Restringido a las 1000 clases de ImageNet-1k: las predicciones fuera de ese vocabulario no son válidas sin un ajuste fino adicional.
- Las capas BatchNorm han sido eliminadas del fichero y plegadas en las capas precedentes: cargar el checkpoint con herramientas que esperen la estructura original de timm puede fallar o dar resultados distintos.
- Solo 34 de 425 tensores están en float16; el resto permanece en float32 por decisión del autor para preservar la equivalencia numérica. No es, por tanto, una conversión completa a media precisión.
- La equivalencia byte a byte está verificada únicamente con el runtime de fastforks en CUDA; otros runtimes pueden no reproducirla.
- Riesgo de sesgos y alucinación: no disponible en la información proporcionada, aunque al ser un clasificador de ImageNet-1k hereda los sesgos de ese dataset.
- Licencia Apache-2.0: permite uso comercial, pero el autor aclara que fastforks no está afiliado a los autores originales del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que la publicación es muy reciente o poco difundida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/repvit-m1-0-dist-300e-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/repvit_m1_0.dist_300e_in1k/tree/94445f5481b027599200e61ed5e108dbaedc0139
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de plegado y conversión: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
