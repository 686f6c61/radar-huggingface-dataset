# alphaedge-ai/mmBERT-small-mar-32768

## Resumen

mmBERT-small-mar-32768 es una version reducida mediante trimming del modelo jhu-clsp/mmBERT-small, un encoder multilingue de la familia ModernBERT desarrollado por el grupo JHU CLSP. El modelo ha sido optimizado especificamente para marathi (idioma codigo `mr`) recortando el vocabulario original de 256.000 tokens a 32.768, lo que reduce el numero de parametros de 140.493.696 a 54.772.608 (un 61,01% menos) y el tamano del repositorio a unos 0,2 GB.

La relevancia de este lanzamiento radica en que permite desplegar un encoder multilingue moderno en entornos con recursos muy limitados, manteniendo un rendimiento cercano al original para tareas en marathi como feature extraction y fill-mask. Al eliminar los tokens poco frecuentes en marathi, el modelo pierde capacidad para otros idiomas, por lo que su uso queda restringido a pipelines monolingues en marathi.

El modelo se publica bajo licencia MIT, con pesos en formato safetensors y compatible con la libreria transformers y con endpoints de inferencia del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el Hub) |
| Idiomas soportados | marathi (`mr`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-small, un encoder transformer multilingue presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). No se ha reentrenado desde cero: la adaptacion consiste en un proceso de trimming del vocabulario, en el que se seleccionan los 32.768 tokens mas relevantes para marathi a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming, y se recortan las filas correspondientes de la matriz de embeddings.

El resultado conserva la estructura del encoder original pero con una matriz de embeddings y una capa de salida mucho mas pequenas, lo que explica la reduccion del 61,01% en parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si el proceso de trimming incluyo un ajuste fino posterior.

## Capacidades

- Extraccion de caracteristicas (feature extraction) para representaciones contextuales de texto en marathi.
- Rellenado de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Codificacion de frases y documentos para tareas downstream como clasificacion, NER o similitud semantica.
- Procesamiento de texto en marathi exclusivamente; el rendimiento en otros idiomas se degrada por la eliminacion de tokens.
- No soporta generacion de texto autoregresiva, tool calling ni razonamiento multi-paso, al ser un encoder.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de textos en marathi: el modelo puede usarse como backbone congelado o ajustado finamente para tareas de clasificacion de noticias, resenas o tickets en marathi, aprovechando su representacion contextual y su reducido tamano.
- Extraccion de entidades nombradas (NER) en marathi: al ser un encoder con salida por token, es adecuado para etiquetado secuencial en pipelines de procesamiento de documentos en marathi.
- Busqueda semantica y recuperacion en marathi: genera embeddings de frases y documentos utiles para indices vectoriales en aplicaciones de busqueda o RAG monolingues en marathi.
- Moderacion de contenido en marathi: clasificacion de comentarios o publicaciones mediante un modelo ligero que puede ejecutarse en CPU o GPU de gama baja.
- Analisis de resenas y encuestas en marathi: extraccion de sentimiento o temas a partir de textos cortos con un coste computacional minimo.
- Sistemas de atencion al cliente en marathi: clasificacion de intenciones y enrutado de consultas en un pipeline de bajo consumo, donde el tamano reducido permite despliegue en contenedores pequenos.
- Preprocesamiento para pipelines de datos: generacion de embeddings para deduplicacion o clustering de corpus en marathi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,5 GB en precision completa (fp32) para los 54,8 M de parametros, y del orden de 0,1-0,2 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problemas, aunque estas ultimas son sobredimensionadas para este tamano.
- Cabe en GPU consumer y tambien en CPU; el modelo es adecuado para inferencia en CPU en produccion.
- Opciones de despliegue: transformers (AutoModel, AutoTokenizer), y en general cualquier runtime que soporte safetensors y arquitectura ModernBERT (por ejemplo, ONNX Runtime o TorchScript tras exportacion). No se indica soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mar-32768 | 54.772.608 | no disponible | marathi | MIT | Version trimmed de mmBERT-small |
| jhu-clsp/mmBERT-small | 140.493.696 | no disponible | multilingue | no disponible | Modelo base original |
| jhu-clsp/mmBERT-base | no disponible | no disponible | multilingue | no disponible | Variante base de la familia mmBERT |

## Limitaciones y advertencias

- El modelo esta especializado en marathi; el rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens del vocabulario original.
- Al ser un encoder, no genera texto ni soporta tareas de razonamiento conversacional.
- Riesgo de alucinacion no aplica de forma directa al no ser generativo, pero las predicciones de fill-mask y las representaciones pueden ser inexactas en dominios alejados de los datos de mineria.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base jhu-clsp/mmBERT-small.
- No se dispone de informacion sobre sesgos especificos ni sobre la longitud maxima de contexto soportada.
- El proceso de trimming se basa en 200.000 textos de fineweb-2-trimming, por lo que la seleccion de tokens puede no cubrir dominios muy especializados en marathi.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mar-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
