# alphaedge-ai/mmBERT-base-cat-16384

## Resumen

mmBERT-base-cat-16384 es una version recortada (trimming) del encoder multilingue jhu-clsp/mmBERT-base, especializada en catalan y publicada por alphaedge-ai. El recorte consiste en reducir el vocabulario del tokenizador de 256.000 a 16.384 tokens, lo que disminuye el numero de parametros de 306.939.648 a 122.914.560 (un 59,96% menos) y reduce el tamano del repositorio a 0,5 GB. El modelo mantiene la arquitectura ModernBERT original y se distribuye en formato safetensors para transformers.

La relevancia de esta version radica en que permite desplegar un encoder multilingue de calidad en entornos con memoria limitada o en tareas especificas de catalan, con una huella mucho menor que el modelo base. Al eliminar los tokens poco frecuentes en catalan, el modelo conserva el rendimiento esperado para esa lengua, aunque pierde capacidad para otras. Es un modelo de extraccion de caracteristicas y fill-mask, no un generador de texto, por lo que su uso principal es la representacion de texto y tareas derivadas como clasificacion, NER o similitud semantica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | catalan (ca) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingue presentado en el paper mmBERT: A Modern Multilingual Encoder with Annealed Language Learning (arXiv:2509.06888). No se ha reentrenado desde cero: la adaptacion consiste en un recorte de vocabulario (trimming) aplicado al tokenizador y a la matriz de embeddings, de modo que el modelo resultante conserva los pesos del original para los tokens que se mantienen.

El proceso de trimming se realizo con el metodo descrito en el blog de Hugging Face "Introduction to Trimming" y utilizo 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar que tokens del vocabulario original son relevantes en catalan. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo fases de RLHF o DPO, ya que el modelo es un encoder y no un modelo generativo.

## Capacidades

- Extraccion de caracteristicas y representaciones de texto en catalan (feature-extraction).
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Clasificacion de texto, analisis de sentimiento y deteccion de temas mediante fine-tuning sobre las representaciones.
- Reconocimiento de entidades nombradas (NER) y etiquetado de secuencias.
- Similitud semantica y recuperacion de informacion (embeddings de frases y documentos).
- Procesamiento de texto en catalan con un vocabulario reducido y especifico para esa lengua.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Clasificacion de documentos en catalan: el modelo puede fine-tunearse para categorizar noticias, correos o tickets de soporte en catalan con una huella de memoria reducida, adecuado para entornos con GPU limitada.
- Busqueda semantica y recuperacion de informacion: sus embeddings permiten indexar y recuperar documentos en catalan en sistemas RAG o motores de busqueda interna.
- Reconocimiento de entidades nombradas: util para extraer nombres de personas, organizaciones y lugares de textos en catalan en pipelines de procesamiento documental.
- Analisis de sentimiento en resenas y redes sociales: el modelo puede adaptarse para monitorizar opiniones en catalan con un coste de inferencia bajo.
- Moderacion de contenido: clasificacion de textos en catalan para detectar contenido toxico o inapropiado en plataformas con presencia de esa lengua.
- Extraccion de caracteristicas para modelos downstream: uso como encoder congelado o fine-tuneado en arquitecturas de clasificacion, regresion o ranking.
- Procesamiento de formularios y documentos administrativos: etiquetado de campos y extraccion de informacion estructurada en catalan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision FP32 (122,9 M de parametros); alrededor de 0,25 GB en FP16/BF16; menos de 0,2 GB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 1 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria principal), ONNX Runtime, y potencialmente llama.cpp/Ollama si se convierte a GGUF, aunque no se documenta soporte nativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-cat-16384 | 122,9 M | no disponible | catalan | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306,9 M | no disponible | multilingue | MIT | Hugging Face |
| BERT-base-cased (multilingue) | 178 M | 512 | multilingue | Apache 2.0 | Hugging Face |

El modelo recortado ofrece un 59,96% menos de parametros que el mmBERT-base original a cambio de perder cobertura multilingue. Frente a BERT-base multilingue, tiene menos parametros y un vocabulario mucho mas reducido, pero esta especializado en catalan.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en catalan, por lo que el rendimiento en otras lenguas puede degradarse significativamente.
- Al ser un encoder, no genera texto ni soporta conversaciones, tool calling o razonamiento multi-paso.
- No se han publicado benchmarks que verifiquen el rendimiento tras el trimming; la afirmacion de que "deberia rendir de forma similar" al original no esta cuantificada.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir predicciones erroneas en fill-mask o clasificacion.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset utilizado para el trimming.
- El modelo tiene pocas descargas (24) y 0 likes, lo que sugiere una validacion comunitaria muy limitada.
- No se dispone de informacion sobre la longitud de contexto soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-cat-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
