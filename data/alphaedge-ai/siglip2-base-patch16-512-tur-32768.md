# alphaedge-ai/siglip2-base-patch16-512-tur-32768

## Resumen

`siglip2-base-patch16-512-tur-32768` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai`. El modelo aplica una reducción drástica del vocabulario del tokenizador —de 256.000 a 32.768 tokens— orientada al turco, lo que elimina los tokens poco relevantes para ese idioma y reduce el tamaño del modelo un 45,62 % (de 375.823.874 a 204.381.698 parámetros).

El modelo está pensado para tareas de clasificación de imágenes zero-shot y para calcular similitudes texto-imagen mediante embeddings, usando la librería `sentence-transformers`. Al conservar la arquitectura SigLIP 2 con parches de 16x16 y resolución de entrada de 512 píxeles, mantiene el comportamiento del modelo original en turco con una huella de memoria notablemente menor, lo que facilita su despliegue en entornos con recursos limitados.

Su relevancia radica en que demuestra una técnica práctica de optimización de modelos multimodal: el recorte de vocabulario permite reducir el tamaño del checkpoint y los requisitos de memoria sin reentrenar desde cero, a costa de degradar el rendimiento en idiomas distintos del turco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder basado en transformer) |
| Parámetros totales | 204.381.698 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; depende de la longitud de texto y del número de parches de imagen) |
| Tipos de cuantización | no disponible (el repo distribuye pesos en safetensors; no se documentan cuantizaciones GGUF/ONNX) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-base-patch16-512`: un codificador de imágenes con parches de 16x16 a resolución 512 y un codificador de texto, entrenados conjuntamente con una función de pérdida sigmoidea (SigLIP) para alinear representaciones imagen-texto. La innovación de esta variante no está en la arquitectura, sino en el proceso de *trimming*: se reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens, eliminando los tokens menos frecuentes en turco, y se recortan las filas correspondientes de la matriz de embeddings del codificador de texto.

El proceso de selección de tokens se realizó mediante minería sobre 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming`. Según la model card, el modelo recortado debería comportarse de forma similar al original en turco, pero puede degradarse en otros idiomas porque se eliminaron tokens poco usados en el idioma objetivo. No se documenta en la información disponible si hubo reentrenamiento posterior al recorte, ni detalles sobre RLHF/DPO (no aplica a un modelo de embeddings).

## Capacidades

- Clasificación de imágenes zero-shot: permite asignar etiquetas de texto en turco a una imagen y obtener puntuaciones de similitud.
- Cálculo de embeddings de imagen y de texto para búsqueda y recuperación multimodal.
- Similitud texto-imagen mediante `SentenceTransformer.similarity`.
- Procesamiento de imágenes a resolución 512 con parches de 16x16.
- Soporte multilingüe limitado al turco (el vocabulario recortado está optimizado para ese idioma).
- Integración con `transformers` (pipeline `zero-shot-image-classification`) y con `sentence-transformers`.
- No dispone de generación de texto, tool calling ni capacidades de agente: es un modelo de representación, no un modelo generativo.

## Casos de uso

- Clasificación automática de imágenes en turco: etiquetar productos, fotos o contenidos en un catálogo usando etiquetas candidatas en turco, aprovechando la reducción de memoria del checkpoint.
- Búsqueda semántica multimodal: indexar imágenes y consultas textuales en turco como embeddings y recuperar las más similares mediante similitud coseno.
- Moderación de contenido visual: clasificar imágenes en categorías predefinidas en turco con un modelo ligero que cabe en GPUs modestas.
- Filtrado de imágenes en pipelines de datos: descartar o etiquetar imágenes en conjuntos de datos turcos antes de entrenar otros modelos.
- Sistemas de recomendación visual: calcular similitud entre descripciones textuales en turco y elementos visuales de un catálogo.
- Prototipado rápido en entornos con poca VRAM: al ser un 45,62 % más pequeño que el original, permite experimentar con clasificación zero-shot en estaciones de trabajo consumer.
- Análisis de accesibilidad o etiquetado asistido: generar etiquetas descriptivas en turco para imágenes sin necesidad de un modelo generativo pesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa aproximadamente 0,8 GB en safetensors (204 M de parámetros). En fp32 serían unos 0,8 GB de pesos; en fp16/bf16 alrededor de 0,4 GB, más el overhead de activaciones y del codificador de imagen.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. En entornos de servidor, A100/H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, en la mayoría de GPUs consumer modernas (incluso integradas con suficiente memoria compartida, aunque con mayor latencia).
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`; no se documentan conversiones a GGUF, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-tur-32768` | 204.381.698 | 32.768 | turco | Apache 2.0 | no disponible |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | multilingüe | Apache 2.0 (según modelo base) | no disponible |
| Otros modelos SigLIP 2 recortados | no disponible | no disponible | según recorte | Apache 2.0 | no disponible |

La comparativa principal es frente al modelo original: la variante turca reduce parámetros un 45,62 % y vocabulario un 87,20 %, a cambio de perder cobertura multilingüe. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado está optimizado para turco; el rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens poco frecuentes en el idioma objetivo.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación en clasificación zero-shot: las etiquetas candidatas deben estar en turco y bien formuladas; etiquetas ambiguas o fuera de dominio pueden dar puntuaciones poco fiables.
- La model card no documenta evaluación cuantitativa del impacto del recorte en precisión; conviene validar en el caso de uso concreto antes de producción.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribución del modelo base `google/siglip2-base-patch16-512` y de los datos de minería.
- El modelo tiene pocas descargas (18) y 0 likes en el Hub, lo que sugiere poca validación comunitaria; tratar con cautela en producción.
- No se documentan cuantizaciones oficiales (GGUF, ONNX) ni soporte en motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-tur-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
