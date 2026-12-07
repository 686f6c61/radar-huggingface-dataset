# cominder/iwin-base-patch4-window12-384

## Resumen

Iwin Transformer (variante base, entrenada en ImageNet-1K a 384×384) es un transformer de visión jerárquico desarrollado por Simin Huo y Ning Li (organización Cominder) que elimina por completo los embeddings posicionales. El modelo se presenta en el artículo arXiv:2507.18405 y se distribuye en Hugging Face bajo licencia MIT con 91,2 millones de parámetros y pesos en safetensors.

El problema que aborda es la dependencia de los embeddings posicionales (absolutos o relativos) en los vision transformers jerárquicos, que limita la generalización a resoluciones distintas de las vistas en entrenamiento. Iwin lo resuelve mediante ventanas intercaladas (interleaved windows) que codifican la información espacial implícitamente en la propia arquitectura, sin parámetros posicionales añadidos.

Es relevante para desarrolladores que necesitan un backbone de clasificación de imágenes con licencia permisiva (MIT), código de entrenamiento público y un pipeline estándar de `transformers` con `trust_remote_code=True`. El checkpoint reporta un top-1 de 84,9 en ImageNet-1K a resolución 384×384, un valor competitivo para su rango de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Iwin Transformer, vision transformer jerárquico con ventanas intercaladas y sin embeddings posicionales |
| Parámetros totales | 91.241.576 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384×384) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin variantes GGUF/ONNX documentadas) |
| Idiomas soportados | no disponible (modelo de visión; etiquetas de ImageNet-1K en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Iwin Transformer es un transformer de visión jerárquico que construye representaciones multiescala, al estilo de las familias Swin o PVT, pero sustituye el mecanismo habitual de atención por ventanas desplazadas por un esquema de ventanas intercaladas. La innovación central es la ausencia total de embeddings posicionales: la información de localización espacial se introduce a través de la estructura de las ventanas y de las operaciones de atención, no mediante tablas de posición aprendidas o relativas. El checkpoint corresponde a la variante base con parche de tamaño 4 y ventana de 12, ajustada a una resolución de entrada de 384×384.

El entrenamiento se realizó sobre ImageNet-1K, el conjunto de referencia de clasificación de imágenes con 1.000 clases. La model card no detalla el número de tokens de imagen procesados, la composición exacta del dataset más allá de ImageNet-1K, ni si se aplicaron fases de ajuste adicionales. Tampoco se documentan técnicas de aumento de datos o regularización específicas. El código de entrenamiento y evaluación está publicado en el repositorio GitHub del autor, lo que permite reproducir o adaptar el pipeline.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K mediante `AutoModelForImageClassification`.
- Extracción de características visuales jerárquicas multiescala, aprovechable como backbone en tareas posteriores.
- Procesamiento de imágenes a resolución 384×384 con el procesador incluido (`AutoImageProcessor`).
- Funcionamiento sin embeddings posicionales, lo que facilita en principio la transferencia a resoluciones distintas de la de entrenamiento.
- Integración con el ecosistema `transformers` mediante código remoto (`trust_remote_code=True`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente discriminativo de visión.
- No dispone de modo thinking, capacidades de audio ni generación multimodal.

## Casos de uso

- Clasificación automática de imágenes en catálogos de producto: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen, útil como primer filtro taxonómico en pipelines de e-commerce antes de un clasificador específico de dominio.
- Moderación de contenido visual por categorías gruesas: detección de clases como armas, animales peligrosos u objetos no permitidos en plataformas con gran volumen de subidas, usando el modelo como etapa de triaje de bajo coste.
- Backbone para fine-tuning en dominios verticales: con 91 millones de parámetros y licencia MIT, es viable reentrenar la cabeza de clasificación sobre datasets médicos, industriales o agrícolas sin restricciones comerciales.
- Etiquetado semiautomático de datasets: generar pseudoetiquetas ImageNet sobre imágenes no anotadas para acelerar la curación de corpus de entrenamiento de otros modelos.
- Extracción de features para búsqueda visual: usar las representaciones internas del transformer jerárquico como embeddings de imagen en sistemas de similitud o recuperación.
- Control de calidad en líneas de producción: clasificación de defectos o categorías de objeto en imágenes de cámara industrial, desplegando el modelo en GPU de gama media gracias a su tamaño contenido.
- Investigación en arquitecturas sin embeddings posicionales: servir de referencia reproducible para comparar con Swin, PVT y otros transformers jerárquicos en experimentos académicos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 | 84,9 | Reportado en la model card, resolución 384×384, variante base |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones numéricas directas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4 GB solo para pesos (91,2 M de parámetros), más activaciones; en la práctica cabe holgadamente en 2 GB.
- VRAM estimada en FP16/BF16: alrededor de 0,2 GB para pesos, con margen amplio para activaciones a 384×384.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090, así como A100/H100 para despliegues por lotes de alto throughput.
- Cabe en GPU consumer: sí, en cualquier tarjeta con 4 GB o más de VRAM, e incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requisito), servidores de inferencia basados en PyTorch como TorchServe o FastAPI, y exportación a ONNX/TensorRT no documentada oficialmente. No hay pesos GGUF publicados para llama.cpp/Ollama, que además están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | ImageNet-1K top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iwin Transformer base (este) | 91,2 M | 384×384 | 84,9 | MIT | Hugging Face, código remoto |
| Swin Transformer base (aprox.) | ~88 M | 224×224 (ajustable) | ~83,5 en 224 | MIT/Apache según checkpoint | Hugging Face, integrado en transformers |
| DeiT III base | ~86 M | 224×224 | ~83,8 | Apache 2.0 | Hugging Face, integrado en transformers |
| ConvNeXt base | ~89 M | 224×224 | ~83,8 | MIT | Hugging Face, integrado en transformers |

Los valores de los modelos alternativos son cifras de referencia publicadas por sus autores y pueden variar según la resolución y el protocolo de evaluación; no se dispone de una comparación ejecutada bajo el mismo pipeline que Iwin.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Entrenado solo en ImageNet-1K; el rendimiento en dominios fuera de distribución (imágenes médicas, satelitales, industriales) puede degradarse de forma notable sin fine-tuning.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del autor del repositorio; conviene auditar el código antes de usarlo en producción.
- No está integrado en el núcleo de `transformers`, por lo que puede romperse con actualizaciones de la librería.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de clasificaciones erróneas con alta confianza en clases ambiguas o imágenes ruidosas.
- Sesgos heredados de ImageNet-1K: desequilibrios de clase, sesgos geográficos y culturales en las categorías, y etiquetas limitadas a la taxonomía del dataset.
- La model card no documenta sesgos específicos, evaluación de robustez ni comportamiento ante imágenes corruptas o adversariales.
- Licencia MIT permite uso comercial sin restricciones adicionales, pero no se ofrece garantía ni soporte del autor.
- La resolución de entrada está fijada en 384×384 en este checkpoint; usar otras resoluciones sin ajuste puede alterar el rendimiento.
- El modelo tiene 35 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido y poca validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/cominder/iwin-base-patch4-window12-384
- Colección de checkpoints Iwin Transformer: https://huggingface.co/collections/cominder/iwin-transformer
- Artículo: https://arxiv.org/abs/2507.18405
- Código de entrenamiento y evaluación: https://github.com/Cominder/Iwin-Transformer
