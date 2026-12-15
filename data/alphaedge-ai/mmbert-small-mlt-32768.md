# alphaedge-ai/mmBERT-small-mlt-32768

## Resumen

mmBERT-small-mlt-32768 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada específicamente para el idioma maltés. El proceso de trimming reduce el vocabulario original de 256.000 tokens a 32.768, lo que disminuye el tamaño del modelo de 140.493.696 a 54.772.608 parámetros (un 61,01 % menos) y reduce el espacio de memoria necesario para el embedding de tokens.

El modelo mantiene la arquitectura ModernBERT del modelo base y está orientado a tareas de extracción de características y fill-mask en maltés. Su relevancia radica en que permite desplegar un encoder multilingüe en entornos con recursos limitados, sacrificando cobertura de otros idiomas a cambio de un menor consumo de memoria y un vocabulario especializado.

El recorte se realizó mediante minería sobre 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming, eliminando los tokens poco frecuentes en maltés. El modelo se distribuye bajo licencia MIT en formato safetensors y es compatible con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | maltes (mt) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer multilingüe presentado en el artículo arXiv:2509.06888 (mmBERT: A Modern Multilingual Encoder with Annealed Language Learning). No se ha entrenado desde cero: es un derivado cuantizado en vocabulario del modelo original.

El proceso de trimming consistió en reducir el vocabulario de 256.000 a 32.768 tokens (una reducción del 87,20 %), seleccionando los tokens más relevantes para el maltés mediante minería sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Extracción de características (feature-extraction) para representaciones de texto en maltés.
- Rellenado de máscaras (fill-mask) para predicción de tokens enmascarados.
- Procesamiento de texto en maltés como idioma principal.
- Integración con la librería transformers mediante AutoModel y AutoTokenizer.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Clasificación de texto en maltés: el modelo puede generar embeddings de documentos malteses para alimentar clasificadores de sentimiento, tópicos o spam, aprovechando su vocabulario especializado y su menor huella de memoria.
- Búsqueda semántica en corpus malteses: los embeddings del encoder permiten construir índices vectoriales para recuperación de información en maltés con un coste de almacenamiento reducido.
- Rellenado de máscaras para corrección ortográfica: la tarea fill-mask permite sugerir tokens faltantes o corregir errores en textos malteses.
- Sistemas de preguntas y respuestas extractivas: el modelo puede servir como encoder para localizar respuestas en pasajes de texto maltés.
- Análisis de opiniones en redes sociales maltesas: su tamaño reducido facilita el despliegue en entornos con GPU consumer para procesar volúmenes moderados de texto.
- Preprocesamiento en pipelines de NLP para maltés: como encoder base para tareas downstream (NER, POS tagging) cuando se necesita un modelo ligero y específico de idioma.
- Despliegue en dispositivos con memoria limitada: al ocupar aproximadamente 0,2 GB en el repositorio, es adecuado para entornos edge o contenedores con restricciones de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB para los pesos en safetensors (tamaño del repositorio); la VRAM real dependerá del batch y de la longitud de secuencia.
- GPU recomendadas: no se especifican; por su tamaño reducido, cabe en GPUs consumer como RTX 3060, RTX 4090 o incluso CPU.
- Cabe en GPU consumer: sí, dado su tamaño de 54,7 millones de parámetros.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mlt-32768 | 54.772.608 | no disponible | maltes | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140.493.696 | no disponible | multilingue | no disponible | Hugging Face |
| Modelos comparables adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo trimmed reduce un 61,01 % los parámetros respecto a su base jhu-clsp/mmBERT-small, a cambio de perder cobertura de idiomas distintos del maltés.

## Limitaciones y advertencias

- El modelo puede rendir peor en idiomas distintos del maltés, ya que se eliminaron tokens poco frecuentes en el idioma seleccionado.
- No se dispone de información sobre sesgos conocidos ni sobre riesgo de alucinación (es un encoder, no un generador).
- La longitud de contexto no está documentada en la información disponible.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base jhu-clsp/mmBERT-small.
- Al ser un modelo derivado mediante trimming, su rendimiento puede diferir del original en tareas que requieran vocabulario amplio.
- No se han publicado benchmarks que permitan validar su calidad frente al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mlt-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
