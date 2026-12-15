# alphaedge-ai/mmBERT-small-amh-32768

## Resumen

mmBERT-small-amh-32768 es una version recortada (trimmed) del encoder multilingue jhu-clsp/mmBERT-small, adaptada especificamente al amharico mediante reduccion del vocabulario. Lo publica el usuario alphaedge-ai en Hugging Face y conserva la licencia MIT del modelo original. El modelo pasa de 256.000 tokens de vocabulario a 32.768 y de 140.493.696 parametros a 54.772.608, lo que supone una reduccion del 87,20% en vocabulario y del 61,01% en numero de parametros.

La relevancia de esta variante es practica: mantiene la arquitectura ModernBERT del modelo base y un comportamiento esperado similar en amharico, pero con una huella de memoria mucho menor (el repositorio ocupa 0,2 GB), lo que facilita su despliegue en entornos con recursos limitados para tareas de feature extraction y fill-mask. El precio a pagar es que el vocabulario eliminado contiene tokens poco frecuentes en amharico, por lo que el rendimiento en otros idiomas puede degradarse.

Se trata de un encoder (no un modelo generativo) orientado a representaciones y prediccion de tokens enmascarados, no a generacion de texto libre ni a razonamiento conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no la especifica; el sufijo 32768 corresponde al tamano de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag base_model:quantized se refiere a la reduccion de vocabulario, no a cuantizacion numerica) |
| Idiomas soportados | amharico (am) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-small, un encoder transformer multilingue presentado en el paper mmBERT (arXiv:2509.06888), orientado a tareas de comprension y representacion. Sobre ese base se aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens y se recortan las filas correspondientes de la matriz de embeddings y de la capa de salida, lo que explica la caida de parametros de 140.493.696 a 54.772.608.

El proceso de minado del vocabulario utilizo 200.000 textos del dataset lbourdois/fineweb-2-trimming, seleccionados para identificar los tokens relevantes en amharico. No se dispone de informacion sobre el numero de tokens de entrenamiento adicional, la composicion completa del dataset ni si hubo ajuste fino posterior (RLHF/DPO no aplica a un encoder de este tipo). La model card no documenta innovaciones tecnicas adicionales mas alla del propio recorte de vocabulario.

## Capacidades

- Extraccion de caracteristicas (feature extraction): genera embeddings de texto para clasificacion, similitud semantica, recuperacion y clustering.
- Fill-mask: predice tokens enmascarados en una secuencia, util para tareas de comprension y para evaluacion de modelos de lenguaje enmascarado.
- Procesamiento de texto en amharico: el vocabulario esta optimizado para este idioma.
- No soporta generacion de texto autoregresiva, tool calling, function calling ni razonamiento multi-paso, al ser un encoder.
- No dispone de modo de vision, audio ni etiquetas think.
- Capacidad multilingue muy limitada: los tokens de otros idiomas fueron eliminados del vocabulario, por lo que el rendimiento fuera del amharico puede degradarse.

## Casos de uso

- Clasificacion de texto en amharico: usar los embeddings del encoder como entrada para un clasificador (por ejemplo, analisis de sentimiento o deteccion de spam) en un pipeline de transformers; el modelo es adecuado porque conserva la arquitectura ModernBERT con un vocabulario especifico del idioma y un coste de memoria bajo.
- Busqueda semantica y recuperacion: generar embeddings de documentos y consultas en amharico para un motor de busqueda vectorial; la reduccion de parametros (54,7 M) permite indexar y servir el modelo en CPU o en GPUs modestas.
- Sistemas de preguntas y respuestas extractivas: combinar el encoder con una cabeza de QA para localizar respuestas en pasajes en amharico, aprovechando su naturaleza de modelo de comprension.
- Etiquetado de secuencias (NER, POS): afinar el modelo para tareas token-level en amharico; el vocabulario reducido a 32.768 tokens mantiene los subtokens relevantes del idioma.
- Evaluacion de modelos de lenguaje enmascarado: usar la tarea fill-mask para medir la calidad de representaciones en amharico en experimentos de investigacion.
- Despliegue en entornos con recursos limitados: al ocupar 0,2 GB el repositorio, es viable ejecutarlo en dispositivos edge o en contenedores pequenos para inferencia de embeddings en produccion.
- Filtrado y moderacion de contenido en amharico: clasificar textos de usuario en tiempo real con un modelo ligero que no requiere GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54,7 M de parametros en safetensors (aproximadamente 0,2 GB en el repositorio), la inferencia en fp32 requiere del orden de 0,2-0,3 GB de memoria; en fp16 o bf16, alrededor de 0,1-0,15 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (AutoModel y AutoTokenizer, segun la model card), y en general servidores de inferencia compatibles con modelos de transformers; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-amh-32768 | 54.772.608 | 32.768 | amharico (am) | MIT | Version trimmed del base, optimizada para amharico |
| jhu-clsp/mmBERT-small | 140.493.696 | 256.000 | multilingue | no disponible en la informacion | Modelo base original, mayor huella de memoria |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas en la informacion proporcionada |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en amharico, por lo que el rendimiento en otros idiomas puede degradarse significativamente; no debe usarse como modelo multilingue general.
- Al ser un encoder, no genera texto ni mantiene conversaciones; no es adecuado para tareas generativas o de agentes.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la prediccion fill-mask puede producir tokens plausibles incorrectos; conviene validar en tareas criticas.
- La longitud de contexto no esta documentada en la model card; no debe asumirse que el sufijo 32768 indique la ventana de contexto.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no aparece en la informacion proporcionada.
- El modelo tiene 28 descargas y 0 likes en el Hub, lo que indica una validacion comunitaria muy limitada; no hay benchmarks publicados que respalden su calidad.
- El tag base_model:quantized se refiere a la reduccion de vocabulario, no a una cuantizacion numerica de los pesos; no confundir con versiones GGUF o int8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-amh-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
