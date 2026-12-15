# alphaedge-ai/mmBERT-base-mri-16384

## Resumen

mmBERT-base-mri-16384 es una versión podada (*trimmed*) del codificador multilingüe jhu-clsp/mmBERT-base, especializada en maorí (código ISO `mi`). El autor del espacio en Hugging Face es alphaedge-ai y el modelo se ha obtenido reduciendo el vocabulario original de 256.000 tokens a 16.384, lo que elimina el 93,60 % de las entradas léxicas y reduce el total de parámetros un 59,96 % (de 306.939.648 a 122.914.560). El resultado es un modelo de extracción de características y *fill-mask* con una huella de memoria mucho menor, pensado para despliegues en entornos con recursos limitados.

La poda se realizó con el método de *trimming* descrito en el blog de Hugging Face, usando como corpus de minería 158.804 textos del conjunto de datos lbourdois/fineweb-2-trimming para identificar los tokens relevantes en maorí. Al conservar únicamente los tokens útiles para ese idioma, el modelo mantiene un comportamiento esperado similar al original en maorí, pero pierde cobertura en el resto de idiomas que soportaba mmBERT.

Es relevante ahora porque demuestra una técnica práctica para adaptar codificadores multilingües de gran vocabulario a idiomas de bajos recursos: sin reentrenar desde cero, se obtiene un modelo un 60 % más pequeño con licencia MIT y compatible con la librería `transformers`, lo que facilita su uso en investigación y en producción sobre hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,5 GB) |
| Idiomas soportados | maorí (`mi`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de jhu-clsp/mmBERT-base, un codificador de tipo ModernBERT presentado en el artículo «mmBERT: A Modern Multilingual Encoder with Annealed Language Learning» (arXiv:2509.06888). ModernBERT es un transformer bidireccional con mejoras de eficiencia respecto a BERT clásico, orientado a tareas de comprensión y representación de texto.

Sobre ese modelo base no se ha realizado un entrenamiento nuevo completo, sino una poda de vocabulario: se minaron 158.804 textos en maorí del conjunto lbourdois/fineweb-2-trimming para determinar qué tokens del vocabulario original de 256.000 son relevantes en ese idioma, y se recortó la matriz de embeddings y la capa de salida a 16.384 entradas. La relación con el modelo base es de cuantización/poda (`base_model_relation: quantized`). No se dispone de información sobre el número de tokens de entrenamiento del modelo original, la composición de su dataset, ni si hubo RLHF o DPO; al tratarse de un encoder, estos datos no son aplicables en la misma medida que en un modelo generativo.

## Capacidades

- Extracción de características (*feature-extraction*): genera representaciones vectoriales de texto en maorí para tareas descendentes.
- Relleno de máscaras (*fill-mask*): predice tokens enmascarados, útil para evaluación de conocimiento léxico y contextual.
- Codificación bidireccional de contexto: adecuada para clasificación de texto, *reranking* y búsqueda semántica.
- Soporte multilingüe limitado: el vocabulario podado conserva principalmente tokens de maorí, por lo que el rendimiento en otros idiomas se degrada.
- No dispone de generación de texto autoregresiva, *tool calling*, modo de razonamiento ni capacidades de visión o audio.
- Compatible con la librería `transformers` y con *endpoints* del Hub (`endpoints_compatible`).

## Casos de uso

- Clasificación de texto en maorí: usar los embeddings del modelo como entrada a un clasificador ligero (regresión logística o una cabeza lineal) para tareas como detección de temática o moderación de contenido en corpus en maorí.
- Búsqueda semántica y recuperación de documentos: calcular embeddings de fragmentos y consultas en maorí para un motor de búsqueda vectorial, aprovechando la reducción de memoria para indexar grandes colecciones en servidores modestos.
- Relleno de huecos y corrección léxica: emplear la cabeza *fill-mask* para sugerir tokens enmascarados en herramientas de asistencia de escritura o en la validación de corpus.
- *Reranking* en pipelines RAG: puntuar pares consulta-documento en maorí para reordenar resultados de un recuperador inicial, con un coste de inferencia bajo gracias a los 122,9 millones de parámetros.
- Investigación lingüística computacional: analizar representaciones contextuales del maorí para estudios de similitud semántica o de evolución léxica, con un modelo ligero y de licencia permisiva.
- Despliegue en entornos con recursos limitados: servir el modelo en CPU o en GPU de gama de entrada para prototipos y demos, ya que el repositorio completo ocupa 0,5 GB.
- Evaluación comparativa de técnicas de poda: usar este modelo como referencia en experimentos sobre el impacto del *trimming* de vocabulario en idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 122,9 millones de parámetros, los pesos en `float32` ocupan aproximadamente 0,49 GB y en `float16`/`bfloat16` unos 0,25 GB; el consumo real depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; funcionan bien GPU de gama de entrada (GTX 1650, RTX 3050) y también A100, H100 o RTX 4090 para lotes grandes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (con `AutoModel` y `AutoTokenizer`), servidores de inferencia compatibles con modelos de `transformers` (por ejemplo, TGI) y exportación a ONNX; no se indica soporte específico de llama.cpp u Ollama, orientados a modelos generativos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-mri-16384 | 122.914.560 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| mBERT (bert-base-multilingual-cased) | 177.000.000 aprox. | 119.547 aprox. | 512 | Apache 2.0 | Hugging Face |

El modelo podado es un 59,96 % más pequeño que su base y aproximadamente un 30 % menor que mBERT, a costa de una cobertura multilingüe muy reducida. Frente al mmBERT-base original, mantiene la arquitectura ModernBERT y el rendimiento esperado en maorí, pero no es adecuado para otros idiomas.

## Limitaciones y advertencias

- Rendimiento degradado fuera del maorí: los tokens no frecuentes en ese idioma se eliminaron del vocabulario, por lo que el modelo no debe usarse para otras lenguas sin validación previa.
- Sesgos: al derivar de un modelo entrenado con datos web multilingües y podarse con un corpus concreto, pueden persistir sesgos del modelo base; no se documentan análisis específicos de sesgo.
- Riesgo de alucinación: al ser un encoder de *fill-mask*, las predicciones de tokens enmascarados pueden ser incorrectas o poco contextualizadas; no es un modelo generativo y no debe evaluarse con métricas de generación.
- Limitaciones de contexto: la longitud máxima de contexto no está documentada en la información disponible; conviene verificarla en la configuración del modelo antes de usarlo con secuencias largas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligación habitual de conservar el aviso de copyright y la licencia.
- Caveat para producción: el modelo tiene un número muy bajo de descargas (28) y ningún *like*, por lo que no cuenta con validación comunitaria extensa; se recomienda evaluarlo en el dominio concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-mri-16384
- Modelo base jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Artículo mmBERT (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
- Blog de introducción al *trimming*: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Conjunto de datos de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
