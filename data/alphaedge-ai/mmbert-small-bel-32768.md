# alphaedge-ai/mmBERT-small-bel-32768

## Resumen

mmBERT-small-bel-32768 es una version recortada (trimmed) del modelo jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada especificamente para el idioma bielorruso (codigo `be`). El proceso de trimming reduce el vocabulario original de 256.000 tokens a 32.768 tokens, lo que elimina los tokens poco frecuentes en bielorruso y reduce el numero de parametros del modelo de 140.493.696 a 54.772.608, un 61,01% menos. El resultado es un encoder de tipo modernbert con una huella de memoria mucho menor y un rendimiento que, segun el autor, deberia ser similar al modelo original para el idioma objetivo.

El modelo se distribuye en formato safetensors bajo licencia MIT y esta pensado para tareas de extraccion de caracteristicas y fill-mask en bielorruso. Su relevancia actual radica en que permite desplegar un encoder multilingue moderno en entornos con recursos limitados, eliminando la mayor parte del vocabulario que no se usa en el idioma de destino. La reduccion de vocabulario tambien disminuye el tamano de la matriz de embeddings, que suele ser el componente dominante en modelos encoder pequenos.

El repositorio ocupa 0,2 GB y el modelo base es jhu-clsp/mmBERT-small, un encoder multilingue moderno presentado en el articulo arXiv:2509.06888. El proceso de trimming se documento en el blog de Hugging Face "Introduction to Trimming" y se aplico usando 200.000 textos del dataset lbourdois/fineweb-2-trimming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el nombre del modelo sugiere 32.768 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bielorruso (`be`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer multilingue disenado con atencion modernizada y entrenamiento con "annealed language learning" segun el articulo arXiv:2509.06888. No se dispone de detalles adicionales sobre el numero de capas, dimensiones ocultas o cabezas de atencion en la informacion proporcionada.

El entrenamiento del modelo recortado no parte de cero: se aplica la tecnica de trimming sobre el modelo base, que consiste en reducir el vocabulario eliminando los tokens menos relevantes para el idioma objetivo. Para determinar que tokens conservar se usaron 200.000 textos del dataset lbourdois/fineweb-2-trimming. El vocabulario pasa de 256.000 a 32.768 tokens (una reduccion del 87,20%), lo que reduce los parametros totales en un 61,01%. No se indica si hubo reentrenamiento posterior, fine-tuning adicional, RLHF o DPO; estos datos no estan disponibles.

## Capacidades

- Extraccion de caracteristicas (feature-extraction) para texto en bielorruso, adecuada para generar embeddings de frases o documentos.
- Relleno de mascaras (fill-mask): el pipeline declarado en el Hub es fill-mask.
- Procesamiento de texto bielorruso con un vocabulario especializado que reduce la fragmentacion de tokens en ese idioma.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento (thinking).
- No se declara soporte de vision, audio ni otras modalidades.
- Capacidades multilingues limitadas: el autor advierte que el modelo puede no funcionar bien en otros idiomas porque se eliminaron los tokens poco usados en bielorruso.

## Casos de uso

- Busqueda semantica en bielorruso: el modelo genera embeddings de texto que pueden indexarse en una base vectorial para recuperar documentos relevantes; su tamano reducido (54,7 M de parametros) permite ejecutarlo en CPU o GPU de gama baja.
- Clasificacion de textos bielorrusos: usando los embeddings como entrada de un clasificador ligero (regresion logistica o una cabeza MLP) para tareas como deteccion de spam, analisis de sentimiento o categorizacion de noticias.
- Relleno de huecos (fill-mask) en herramientas de asistencia de escritura: el pipeline fill-mask permite sugerir palabras en contexto para correctores o editores en bielorruso.
- Deduplicacion y agrupamiento de documentos: calcular embeddings de articulos o registros y agruparlos por similitud coseno para eliminar duplicados en corpus bielorrusos.
- Sistemas de recuperacion aumentada (RAG) para bielorruso: como encoder de recuperacion o reranking en pipelines RAG donde el idioma principal es el bielorruso y los recursos de computo son limitados.
- Extraccion de caracteristicas para modelos downstream: servir como backbone congelado o fine-tuneado para tareas de etiquetado de secuencias (NER, POS) en bielorruso, aprovechando su menor huella de memoria frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia rendir de forma similar al original" para el idioma objetivo, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54,7 M de parametros, en precision fp32 ocupa aproximadamente 0,22 GB de pesos; en fp16 unos 0,11 GB. La VRAM total depende del tamano de lote y de la longitud de secuencia, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada en el Hub), y por compatibilidad con safetensors y arquitectura ModernBERT, deberia poder exportarse a ONNX o usarse con servidores de inferencia compatibles; no se confirman opciones como vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-bel-32768 | 54.772.608 | 32.768 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (base) | 140.493.696 | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| Otros encoders bielorrusos | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base jhu-clsp/mmBERT-small es multilingue y tiene 2,56 veces mas parametros y un vocabulario 7,8 veces mayor. El modelo recortado sacrifica cobertura multilingue a cambio de una huella mucho menor y un rendimiento esperado equivalente en bielorruso. No se dispone de informacion sobre otros modelos comparables especificos para bielorruso.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para bielorruso; el autor advierte explicitamente de que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma objetivo.
- Al ser un modelo recortado, la cobertura de vocabulario es menor: palabras o subpalabras poco frecuentes en bielorruso pueden tokenizarse de forma menos eficiente o no estar representadas.
- Riesgo de alucinacion: al ser un encoder para feature-extraction y fill-mask, no genera texto libre, pero las predicciones de fill-mask pueden ser incorrectas en contextos ambiguos.
- No se han publicado benchmarks que confirmen el rendimiento real frente al modelo base; la afirmacion de rendimiento similar es una expectativa del autor.
- La licencia MIT permite uso comercial sin restricciones significativas, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-small, que no se detalla en la informacion proporcionada.
- No se especifica la longitud de contexto real del modelo en la model card; el sufijo "32768" del nombre sugiere 32.768 tokens, pero no se confirma.
- El modelo tiene muy pocas descargas (33) y ningun "like" en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-bel-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Articulo mmBERT: https://arxiv.org/abs/2509.06888
