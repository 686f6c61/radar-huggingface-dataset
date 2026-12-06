# beespin/beto-sentimiento-es

## Resumen

beto-sentimiento-es es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning de dccuchile/bert-base-spanish-wwm-cased, el conocido como BETO, un BERT base entrenado especificamente para espanol por el grupo DCC de la Universidad de Chile. El autor del ajuste es el usuario beespin, que lo publica en Hugging Face bajo el pipeline de text-classification. El modelo resuelve la tarea de analisis de sentimiento, aunque la model card no explicita el conjunto de etiquetas ni el dataset empleado.

Tecnicamente se trata de un transformer encoder de tipo BERT con 109.852.418 parametros (aproximadamente 110 millones), arquitectura estandar de 12 capas, atencion multi-cabeza completa y tokenizacion WordPiece con whole word masking y distincion de mayusculas y minusculas (cased). Su longitud de contexto heredada del modelo base es de 512 tokens, el maximo habitual en la familia BERT.

La relevancia del modelo es limitada pero clara: ofrece un punto de partida ligero y rapido para tareas de sentimiento en espanol, ejecutable en CPU o en GPU de consumo, con un accuracy declarado de 0.9161 en validacion. No obstante, la documentacion es muy escasa (la model card indica "More information needed" en varias secciones), no se declara licencia y no hay resultados de benchmarks publicados en el model-index, por lo que debe tratarse como un experimento o prototipo mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base_model: dccuchile/bert-base-spanish-wwm-cased) |
| Parametros totales | 109.852.418 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada del modelo base BERT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion dinamica estandar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base esta entrenado en espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 1.3 GB, incluye tambien configuracion de transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo (no LoRA ni adaptadores) de BETO, un BERT base con 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, preentrenado con objetivos de masked language modeling y next sentence prediction sobre un corpus en espanol y con tokenizacion WordPiece cased. Sobre esa base se anade una cabeza de clasificacion para la tarea de sentimiento, con un numero de etiquetas no especificado en la informacion disponible.

El entrenamiento se realizo con el Trainer de transformers durante 3 epocas, con learning rate 2e-05, batch size de 32 en entrenamiento y evaluacion, semilla 42, optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-08, y scheduler lineal. El dataset de entrenamiento no se identifica ("unknown dataset" en la model card). La evolucion registrada es: epoca 1 con validation loss 0.3226 y accuracy 0.8; epoca 2 con loss 0.1658 y accuracy 0.9161; epoca 3 con loss 0.1969 y accuracy 0.9161, lo que sugiere un ligero sobreajuste a partir de la segunda epoca. No se documenta RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Clasificacion de texto: prediccion de sentimiento sobre fragmentos de hasta 512 tokens.
- Analisis de polaridad en castellano: hereda del modelo base el conocimiento lexico y morfologico del espanol.
- Clasificacion por lotes: al ser un encoder de 110 millones de parametros, permite procesar grandes volumenes de texto con alto throughput.
- Extraccion de representaciones: los pesos del encoder pueden reutilizarse como embeddings de frase o como base para otras tareas de clasificacion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues no documentadas; el modelo base es monolingue en espanol.

## Casos de uso

- Analisis de sentimiento en resenas de producto: clasificar opiniones de clientes en positivo, negativo o neutro (segun las etiquetas reales del modelo) para alimentar dashboards de satisfaccion; el tamano de 110 millones permite procesar miles de resenas por minuto en una sola GPU.
- Monitorizacion de redes sociales: detectar la polaridad de menciones y comentarios en espanol en tiempo casi real, con un coste de inferencia bajo y despliegue en CPU si el volumen es moderado.
- Enrutamiento de tickets de soporte: usar el sentimiento como senal auxiliar para priorizar conversaciones con clientes molestos, combinando el modelo con reglas de negocio.
- Analisis de encuestas abiertas: clasificar respuestas de NPS o encuestas de satisfaccion en lotes para agregar resultados por segmento.
- Moderacion de comentarios: como primera capa de filtrado de toxicidad o negatividad, siempre con revision humana posterior dada la escasez de documentacion del modelo.
- Prototipado rapido en investigacion: servir como baseline de sentimiento en espanol para comparar contra modelos mas grandes o contra LLMs generativos, gracias a su bajo coste de ejecucion y su integracion directa con transformers y text-embeddings-inference.

## Benchmarks y rendimiento

El model-index del autor no contiene resultados publicados (lista vacia). Los unicos datos disponibles son los del conjunto de evaluacion registrados durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Validation loss (epoca 3) | 0.1969 |
| Accuracy (epoca 3) | 0.9161 |
| Accuracy (epoca 2) | 0.9161 |
| Validation loss (epoca 2) | 0.1658 |
| Accuracy (epoca 1) | 0.8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes de clasificacion) en la informacion disponible, ni comparaciones con otros modelos de sentimiento en espanol.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 450 MB para los pesos (110 millones de parametros x 4 bytes), mas overhead de activaciones y tokenizador; en la practica, menos de 1 GB.
- VRAM estimada en fp16: aproximadamente 220 MB de pesos.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas o en CPU.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para uso individual basta una GPU de gama media.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference (soportado segun los tags), endpoints compatibles, y exportacion a ONNX si se desea optimizar la latencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU (miles de secuencias cortas por segundo en lote) y decenas de secuencias por segundo en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beespin/beto-sentimiento-es | 109,8 M | 512 | Clasificacion de sentimiento | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | 109,8 M | 512 | Modelo base (MLM) | no disponible en la informacion | Hugging Face |
| pysentimiento/robertuito-base-uncased | no disponible | 512 | Sentimiento y otras tareas en espanol | no disponible en la informacion | Hugging Face |
| finiteautomata/beto-sentiment-analysis | no disponible | 512 | Sentimiento en espanol | no disponible en la informacion | Hugging Face |

La comparacion con alternativas especializadas en sentimiento en espanol es cualitativa: el modelo de beespin es un fine-tuning reciente y poco documentado, mientras que otras alternativas de la comunidad cuentan con model cards mas completas y conjuntos de datos identificados. No hay datos de rendimiento comparables en la informacion disponible para establecer una jerarquia objetiva.

## Limitaciones y advertencias

- Dataset de entrenamiento no identificado: la model card indica "unknown dataset", por lo que se desconoce la composicion, el dominio y el equilibrio de clases.
- Etiquetas no documentadas: no se especifica el conjunto de clases (positivo/negativo, tres clases, escalas de estrellas, etc.), lo que impide saber que predice realmente el modelo sin inspeccionar la configuracion.
- Licencia no disponible: no se puede garantizar el uso comercial; es imprescindible contactar con el autor o verificar el repositorio antes de cualquier despliegue en produccion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en dominios alejados del entrenamiento, especialmente en textos ironicos, sarcasticos o con negaciones complejas.
- Contexto limitado a 512 tokens: los documentos largos deben truncarse o dividirse, lo que puede perder informacion relevante.
- Idiomas: el modelo base es monolingue en espanol; no se declaran capacidades multilingues.
- Sobreajuste probable: la validation loss sube de 0.1658 a 0.1969 entre las epocas 2 y 3 mientras el accuracy se estanca, senal de que el modelo no generaliza mejor con mas entrenamiento.
- Documentacion incompleta: secciones de descripcion, usos previstos y datos de entrenamiento marcadas como "More information needed"; no hay benchmarks estandar publicados.
- Sin garantias de mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beespin/beto-sentimiento-es
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Repositorio de BETO (DCC, Universidad de Chile): https://github.com/dccuchile/beto
- Documentacion de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Documentacion de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
