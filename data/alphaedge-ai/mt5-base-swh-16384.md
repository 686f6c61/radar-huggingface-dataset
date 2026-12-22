# alphaedge-ai/mt5-base-swh-16384

## Resumen

`alphaedge-ai/mt5-base-swh-16384` es una version recortada (trimmed) de `google/mt5-base`, optimizada para el idioma suajili (codigo `swh`). El recorte se ha realizado mediante reduccion del vocabulario: se pasa de 250.112 tokens a 16.384, lo que elimina el 93,45% de las entradas del vocabulario y reduce el numero de parametros del modelo de 582.401.280 a 223.395.072 (un 61,64% menos). El resultado es un checkpoint de aproximadamente 0,9 GB en el repositorio, con arquitectura transformer encoder-decoder de tipo mT5 y pesos en formato safetensors.

La relevancia practica de este modelo es el ahorro de memoria y de coste computacional en despliegues centrados en suajili: al conservar solo los tokens utiles para ese idioma, la matriz de embeddings y la proyeccion de salida del vocabulario dejan de dominar el consumo de parametros, algo especialmente notable en un modelo base de tipo encoder-decoder. El modelo mantiene los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, por lo que conserva la mecanica de preentrenamiento tipo span corruption de mT5.

El modelo se publica bajo licencia Apache 2.0 y esta etiquetado en el Hub con el pipeline `fill-mask`, aunque su arquitectura subyacente es text-to-text. No se han publicado resultados de evaluacion especificos para esta version recortada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, basado en google/mt5-base) |
| Parametros totales | 223.395.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (mT5-base original: 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el tag `base_model:quantized` indica que es una version reducida del modelo base) |
| Idiomas soportados | suajili (`swh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del repositorio: tamano del repo 0,9 GB, pipeline declarado `fill-mask`, descargas 1, likes 0, creado el 2026-03-10 y actualizado el 2026-12-22.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder con preentrenamiento mediante span corruption (reemplazo de fragmentos de texto por tokens centinela `<extra_id_N>` y reconstruccion de esos fragmentos). No se ha realizado un reentrenamiento completo, sino una reduccion del vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original son relevantes para el suajili, y se conservaron los 16.384 mas frecuentes o utiles, junto con los 256 tokens de byte fallback y los 100 tokens centinela.

El efecto de esta operacion es doble: por un lado, se eliminan filas de la matriz de embeddings del encoder y del decoder, reduciendo el total de parametros en 359.006.208; por otro, se acorta la capa de salida softmax, lo que reduce el coste de calculo por token generado. No se dispone de informacion sobre si hubo ajuste fino posterior al recorte ni sobre el numero de tokens de entrenamiento empleados en esa fase.

## Capacidades

- Generacion de texto condicionada (text-to-text) en suajili, heredada del preentrenamiento de mT5.
- Relleno de mascaras y reconstruccion de texto con tokens centinela `<extra_id_N>`, coherente con el pipeline `fill-mask` declarado.
- Tareas de seq2seq: traduccion, resumen, parafraseo y respuesta a preguntas, siempre que se formulen como entrada-salida de texto.
- Capacidad multilingue limitada: el vocabulario recortado esta orientado a suajili, por lo que el rendimiento en otros idiomas no esta garantizado.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso explicito, vision ni audio.
- No se documenta un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Normalizacion y limpieza de texto en suajili: el modelo puede usarse para reconstruir fragmentos corruptos o completar texto parcial en pipelines de preprocesamiento, aprovechando la tarea de span corruption con la que fue preentrenado.
- Traduccion suajili-ingles en entornos con recursos limitados: al tener 223 millones de parametros y un vocabulario de 16.384 tokens, cabe en GPUs de gama media y permite desplegar traduccion en servidores modestos o en el borde.
- Generacion aumentada por recuperacion (RAG) en suajili: el modelo puede reformular consultas o resumir documentos recuperados en suajili, aunque su ventana de contexto efectiva debe validarse frente a los 512 tokens del mT5-base original.
- Clasificacion y etiquetado de textos en suajili: mediante formulaciones seq2seq (por ejemplo, "texto: ... etiqueta:"), puede adaptarse a tareas de moderacion o categorizacion con poco ajuste adicional.
- Prototipado academico de NLP en lenguas africanas de bajos recursos: el checkpoint sirve como base ligera para experimentos de fine-tuning en suajili sin necesidad de infraestructura de gran escala.
- Generacion de resumenes de noticias o documentos administrativos en suajili: el modelo encoder-decoder es adecuado para tareas de resumen abstractivo cuando se dispone de datos de ajuste en el idioma.
- Servicio de autocompletado o correccion de texto en aplicaciones de mensajeria en suajili: el pipeline `fill-mask` permite rellenar huecos en frases cortas con baja latencia gracias al tamano reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (perplejidad, BLEU, exact match ni comparativas) para esta version recortada frente a `google/mt5-base`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo de pesos (223,4 M de parametros x 4 bytes), mas overhead de activaciones y tokenizador; en la practica, entre 1,5 y 2,5 GB segun longitud de secuencia y batch.
- VRAM estimada en fp16/bf16: aproximadamente 0,45 GB de pesos; el modelo completo cabe comodamente en GPUs consumer de 4 GB o menos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,25 GB de pesos.
- GPUs recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; en entornos de servidor, A100 o H100 no son necesarias y el modelo quedaria infrautilizado.
- Tambien es viable la inferencia en CPU con latencias aceptables para tareas de texto corto.
- Opciones de despliegue: `transformers` (uso directo con `AutoModel` y `AutoTokenizer`, como indica la model card), y en principio cualquier runtime compatible con safetensors y arquitectura mT5 (por ejemplo, servidores de inferencia basados en transformers). No se documenta compatibilidad explicita con llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-swh-16384 | 223.395.072 | 16.384 | no disponible (base: 512) | suajili | Apache 2.0 | Version recortada de mT5-base para suajili |
| google/mt5-base | 582.401.280 | 250.112 | 512 | multilingue (101 idiomas) | Apache 2.0 | Modelo original completo |
| google/mt5-small | no disponible en la informacion proporcionada | no disponible | 512 | multilingue | Apache 2.0 | Alternativa mas pequena de la familia mT5 |
| Modelos especificos de suajili (p. ej. adaptaciones de mT5 o BERT) | no disponible | no disponible | no disponible | suajili | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La ventaja principal frente a `google/mt5-base` es el menor consumo de memoria (61,64% menos parametros) y una capa de salida mucho mas pequena; la contrapartida es la perdida de cobertura multilingue y la ausencia de evaluaciones publicadas que confirmen el rendimiento en suajili.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens no frecuentes en suajili; el modelo puede degradarse gravemente en otros idiomas, incluso en textos suajili con prestamos, nombres propios o caracteres poco comunes.
- No hay benchmarks publicados: el rendimiento real en suajili frente al modelo original no esta verificado.
- Riesgo de alucinacion inherente a los modelos generativos de tipo seq2seq; no se documenta ningun ajuste de alineacion (RLHF/DPO) en esta version.
- La longitud de contexto no se especifica en la model card; debe asumirse la del mT5-base original (512 tokens) hasta validacion.
- El pipeline declarado es `fill-mask`, pero la arquitectura es encoder-decoder; conviene usar `AutoModelForSeq2SeqLM` en lugar de cabezas de masked language modeling para tareas generativas.
- El modelo tiene 1 descarga y 0 likes en el Hub, lo que sugiere que no ha sido validado por la comunidad.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero no exime de la responsabilidad sobre sesgos y errores del modelo.
- Sesgos conocidos: no disponibles; al derivar de mT5-base, hereda los sesgos de los datos de preentrenamiento de mT5, no documentados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-swh-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
