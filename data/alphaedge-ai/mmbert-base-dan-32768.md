# alphaedge-ai/mmBERT-base-dan-32768

## Resumen

mmBERT-base-dan-32768 es una version recortada (trimmed) del codificador multilingue jhu-clsp/mmBERT-base, publicada por alphaedge-ai y optimizada especificamente para danes. El proceso de trimming reduce el vocabulario original de 256.000 a 32.768 tokens eliminando los tokens poco frecuentes en danes, lo que disminuye el numero de parametros de 306.939.648 a 135.497.472 (un 55,86% menos) y reduce el tamano del repositorio a unos 0,5 GB. El modelo conserva la arquitectura ModernBERT del original y se distribuye con licencia MIT.

La relevancia de esta variante radica en su eficiencia: al mantener solo los tokens utiles para danes, el modelo ofrece un consumo de memoria mucho menor y una inferencia mas rapida que el mmBERT-base completo, con un rendimiento esperado similar en tareas de danes. Esta pensado para tareas de extraccion de caracteristicas (embeddings) y fill-mask en ese idioma, no como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag quantized hace referencia al recorte de vocabulario, no a cuantizacion numerica) |
| Idiomas soportados | danes (da) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingue presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). Sobre ese modelo se aplico la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en danes y se recorto el vocabulario de 256.000 a 32.768 tokens, eliminando el 87,20% de las entradas. Como consecuencia, se redujo el numero de parametros en un 55,86%.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni sobre si se aplicaron tecnicas de RLHF o DPO (poco habituales en encoders). Tampoco se detallan innovaciones tecnicas adicionales mas alla del propio recorte de vocabulario.

## Capacidades

- Extraccion de caracteristicas y generacion de embeddings para texto en danes (pipeline feature-extraction).
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Representaciones contextuales utiles para tareas downstream como clasificacion, NER o similitud semantica.
- Soporte multilingue limitado: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del danes puede degradarse.
- No dispone de generacion de texto autoregresiva, tool calling ni capacidades de agente, al tratarse de un encoder.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion de textos en danes: usar los embeddings del modelo como entrada para un clasificador ligero (por ejemplo, regresion logistica o una cabeza de clasificacion) en tareas de analisis de sentimiento o deteccion de spam, aprovechando su menor huella de memoria.
- Busqueda semantica y recuperacion: generar embeddings de documentos y consultas en danes para un motor de busqueda vectorial; el modelo reducido permite indexar grandes volumenes con menos recursos.
- Extraccion de entidades nombradas (NER): afinar el modelo con un dataset etiquetado en danes para identificar personas, organizaciones y lugares en textos administrativos o periodisticos.
- Moderacion de contenido: clasificar comentarios o publicaciones en danes para detectar toxicidad o contenido inapropiado en plataformas con trafico danes.
- Relleno de mascaras para asistencia de escritura: utilizar el pipeline fill-mask para sugerir palabras en contextos incompletos en herramientas de edicion en danes.
- Agrupamiento y deduplicacion de documentos: calcular embeddings de articulos o tickets en danes para agrupar temas similares o detectar duplicados en bases documentales.
- Sistemas de recomendacion basados en contenido: representar items textuales en danes (titulos, descripciones) como vectores para calcular similitud y generar recomendaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision completa (fp32) para los pesos; en fp16 o bf16 alrededor de 0,3 GB, mas el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU para cargas moderadas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), vLLM no aplica para encoders de este tipo, TGI con soporte de embeddings, ONNX Runtime y llama.cpp no son la via principal para un encoder ModernBERT aunque existen conversiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-dan-32768 | 135.497.472 | 32.768 | no disponible | MIT | Recorte especifico para danes |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | MIT | Modelo base multilingue completo |
| Modelos BERT daneses (p. ej. variantes de Danish BERT) | no disponible | no disponible | no disponible | no disponible | Alternativas especificas para danes; datos no verificados en esta ficha |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas: el rendimiento en idiomas distintos del danes puede degradarse significativamente.
- Al ser un encoder, no genera texto ni soporta conversaciones multi-turno; no debe usarse para tareas generativas.
- Riesgo de alucinacion bajo en tareas de representacion, pero los embeddings pueden reflejar sesgos presentes en los datos de entrenamiento originales.
- La licencia MIT permite uso comercial sin restricciones significativas, pero conviene verificar las condiciones del modelo base y del dataset de minado.
- No se han publicado benchmarks que validen el rendimiento tras el recorte; se recomienda evaluar en el dominio concreto antes de usar en produccion.
- La longitud de contexto no esta documentada en la informacion disponible; no asumir valores del modelo base sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-dan-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
