# alphaedge-ai/siglip2-base-patch16-512-fra-32768

## Resumen

`siglip2-base-patch16-512-fra-32768` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512` de Google, publicada por `alphaedge-ai`. El modelo aplica la técnica de trimming de vocabulario para reducir el vocabulario del tokenizador de 256.000 a 32.768 tokens, especializándolo en francés. El resultado es un modelo un 45,62 % más pequeño en parámetros (204,4 M frente a 375,8 M) y con una huella en disco de 0,8 GB.

La técnica de trimming elimina del vocabulario los tokens poco frecuentes en el idioma objetivo, manteniendo el resto de la arquitectura y los pesos del modelo original. Esto permite conservar el comportamiento del SigLIP 2 original para francés con un coste de memoria y almacenamiento sensiblemente menor, a cambio de degradar el rendimiento en otros idiomas cuyos tokens hayan sido eliminados.

El modelo se distribuye bajo licencia Apache 2.0, se carga con `sentence-transformers` o `transformers`, y está pensado para tareas de clasificación de imágenes zero-shot y similitud texto-imagen en francés. Es relevante para despliegues en producción donde el ahorro de memoria y el tamaño del artefacto importan, y donde el dominio lingüístico está acotado al francés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje, transformer de dos torres) |
| Parámetros totales | 204.381.698 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | safetensors (pesos en el repo); no se documentan cuantizaciones GGUF/ONNX |
| Idiomas soportados | fr (francés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-base-patch16-512`: un codificador de visión con parches de 16×16 a resolución 512 y un codificador de texto, entrenados de forma conjunta con una función de pérdida sigmoide (SigLIP) en lugar de softmax contrastivo. El modelo base fue desarrollado por Google y presentado en el paper arXiv:2502.14786 ("SigLIP 2: Multilingual Vision-Language Encoders...").

La modificación respecto al original es exclusivamente de vocabulario: se aplicó trimming para reducir el vocabulario de 256.000 a 32.768 tokens (una reducción del 87,20 %), lo que reduce el número de parámetros del modelo en un 45,62 %. El proceso de selección de tokens se realizó con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, según indica la model card. No se documenta un reentrenamiento adicional más allá del ajuste de las capas de embedding al nuevo vocabulario; la model card afirma que el modelo recortado "debería comportarse de forma similar al original" en francés. No se dispone de información sobre datos de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO), al no estar incluida en la información proporcionada.

## Capacidades

- Clasificación de imágenes zero-shot: el pipeline `zero-shot-image-classification` permite asignar etiquetas candidatas en francés a una imagen.
- Similitud texto-imagen: mediante `sentence-transformers` se pueden generar embeddings de imágenes y textos y calcular similitudes coseno.
- Búsqueda y recuperación multimodal: los embeddings permiten indexar imágenes y recuperarlas a partir de consultas textuales en francés.
- Procesamiento de imágenes a resolución 512×512 con parches de 16×16.
- Soporte multilingüe limitado al francés: los tokens de otros idiomas fueron eliminados del vocabulario, por lo que el rendimiento fuera del francés no está garantizado.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión generativa ni audio.

## Casos de uso

- Clasificación automática de imágenes en catálogos: usar el pipeline de zero-shot para etiquetar productos con categorías en francés sin entrenar un clasificador específico, aprovechando que el vocabulario reducido abarata el despliegue.
- Moderación de contenido visual: clasificar imágenes entrantes contra etiquetas candidatas en francés (por ejemplo, categorías de contenido sensible) en un servicio con presupuesto de memoria limitado.
- Búsqueda visual en aplicaciones en francés: indexar un corpus de imágenes con embeddings del modelo y recuperar resultados a partir de consultas textuales en francés mediante similitud coseno.
- Sistemas de recomendación visual: calcular similitudes entre imágenes y descripciones textuales en francés para sugerir productos o contenidos relacionados.
- Etiquetado de datasets para entrenamiento: generar etiquetas zero-shot en francés sobre grandes volúmenes de imágenes para preanotar datasets antes de una revisión humana.
- Despliegue en entornos con recursos restringidos: al ser un 45,62 % más pequeño que el original, es adecuado para servir en contenedores o dispositivos con VRAM/RAM limitada donde el modelo completo no cabe.
- Filtrado de imágenes por relevancia temática: comparar cada imagen contra un conjunto de descripciones en francés para decidir si pertenece a un dominio concreto antes de pasarla a un pipeline posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" en francés, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,8 GB en safetensors con 204,4 M de parámetros; en fp32 serían aproximadamente 0,8 GB de pesos, y en fp16/bf16 alrededor de 0,4 GB, más el overhead de activaciones (no cuantificado en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un codificador de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-fra-32768` | 204,4 M | 32.768 | fr | apache-2.0 | Versión recortada para francés |
| `google/siglip2-base-patch16-512` | 375,8 M | 256.000 | multilingüe | apache-2.0 | Modelo base original |
| `google/siglip-base-patch16-512` | no disponible | no disponible | multilingüe | apache-2.0 | Generación anterior de SigLIP |

La comparativa se limita al modelo base y a la generación anterior de SigLIP, ya que no se dispone de datos de otros modelos recortados comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de SigLIP 2, hereda los sesgos del modelo base.
- Riesgo de alucinación: al ser un codificador de similitud y no un modelo generativo, no produce texto; el riesgo se limita a clasificaciones erróneas en zero-shot.
- Limitaciones de idioma: el vocabulario se redujo para francés; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no frecuentes en francés.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se documentan restricciones adicionales.
- Caveats para producción: no se han publicado benchmarks que validen la equivalencia con el modelo original; la model card solo afirma que "debería" comportarse de forma similar. No se documenta la longitud de contexto ni el comportamiento con textos largos. El modelo no es generativo: no debe usarse para tareas de generación de texto o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-fra-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
