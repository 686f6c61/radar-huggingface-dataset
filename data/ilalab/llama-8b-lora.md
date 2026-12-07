# ilalab/llama-8b-lora

## Resumen

llama-8b-lora es un adaptador LoRA publicado por el usuario ilalab sobre el modelo base Meta-Llama-3.1-8B (en la revisión concreta de Unsloth `e9a141a2`). No se trata de un modelo de lenguaje completo, sino de un conjunto de pesos de bajo rango más una cabeza lineal de clasificación entrenada para una tarea muy específica: la clasificación del tono en chino en cuatro clases (溫和, 中性, 不滿, 酸, es decir, tono amable, neutro, de descontento y sarcástico o ácido).

El repositorio ocupa solo 0,2 GB, lo que confirma que no contiene los pesos del modelo base (8B parámetros en el caso de Llama 3.1), sino únicamente el delta LoRA y la cabeza de clasificación. El autor indica que se trata de un único modelo entrenado con semilla 3407, 3 épocas y 372 pasos de actualización sobre un conjunto de 496 ejemplos de entrenamiento, y aclara explícitamente que no es un ensemble ni una media de cinco modelos.

La relevancia de esta ficha es limitada pero concreta: sirve como ejemplo de adaptación param-efficient de un modelo de 8B a una tarea de clasificación de matiz lingüístico en chino, un caso de uso típico en moderación de comunidades, análisis de sentimiento fino o investigación de pragmática computacional. No hay información publicada sobre rendimiento, licencia propia ni idiomas más allá de la tarea descrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Meta-Llama-3.1-8B) + cabeza lineal de clasificación de 4 clases |
| Parametros totales | no disponible (el adaptador ocupa 0,2 GB; el base tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Llama 3.1, 128k tokens, aunque no confirmada para esta tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (tarea de clasificación de tono); no disponible para otros idiomas |
| Licencia | no disponible para el adaptador; el base se rige por Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador LoRA + cabeza lineal) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Meta-Llama-3.1-8B, un transformer decoder denso de 8.000 millones de parámetros con atención causal estándar y ventana de contexto de 128.000 tokens en su versión original. Sobre esa base se entrena un LoRA (adaptación de bajo rango) y, adicionalmente, una cabeza lineal de cuatro clases que sustituye o acompaña a la cabeza de lenguaje para producir una etiqueta de tono. El autor no detalla el rango del LoRA, el alpha, las capas objetivo ni la composición exacta del dataset más allá del número de ejemplos (496) y del número de pasos (372 actualizaciones en 3 épocas con semilla 3407).

No se documenta el uso de RLHF, DPO ni ningún proceso de alineación adicional; el entrenamiento parece ser un ajuste supervisado directo sobre la tarea de clasificación. Tampoco se especifica la longitud media de las secuencias de entrenamiento ni el preprocesado aplicado. La model card menciona que la ruta base, la revisión y la lista de módulos de la cabeza guardada se normalizaron para portabilidad, pero que los bytes de los pesos son idénticos al artefacto experimental.

## Capacidades

- Clasificación de tono en chino en cuatro categorías: 溫和 (amable), 中性 (neutro), 不滿 (descontento) y 酸 (sarcástico o ácido).
- Salida de una etiqueta discreta por entrada, mediante cabeza lineal de cuatro clases.
- No se documenta generación de texto libre, razonamiento, código ni matemáticas como capacidades del adaptador.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe no disponible; la tarea está definida exclusivamente para chino.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Moderación de comunidades en chino: el adaptador puede clasificar comentarios de foros o redes como amables, neutros, de descontento o sarcásticos, lo que permite enrutar automáticamente las reseñas negativas a equipos de soporte y las irónicas a revisión humana.
- Análisis de sentimiento fino en reseñas de producto: a diferencia de un clasificador binario positivo/negativo, distingue entre descontento explícito y sarcasmo, lo que mejora la detección de quejas encubiertas.
- Investigación en pragmática computacional: sirve como herramienta para etiquetar corpus de habla china con matices de tono, por ejemplo en estudios de cortesía o de ironía en redes sociales.
- Enrutamiento en atención al cliente: clasificar el tono del mensaje entrante para asignar prioridad o agente especializado, usando la etiqueta de cuatro clases como señal previa a un sistema de respuesta.
- Monitorización de reputación de marca: procesar menciones en chino y agregar la distribución de tonos por producto o campaña, detectando picos de sarcasmo que un análisis de sentimiento estándar no captaría.
- Filtrado previo en pipelines de anotación: usar el adaptador como preetiquetador para reducir el coste de anotación humana en proyectos de etiquetado de tono, con revisión posterior de las clases minoritarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB, pero requiere cargar el modelo base Llama 3.1 8B para funcionar.
- VRAM estimada para inferencia en fp16: aproximadamente 16 GB para el base más el adaptador y la cabeza de clasificación.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB (estimaciones basadas en el tamaño del base, no confirmadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S para despliegue en fp16; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 o 8 bits; RTX 4060 Ti 16 GB o RTX 4070 Ti para cuantización de 4 bits.
- Cabe en GPU de consumo con cuantización de 4 u 8 bits; en fp16 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM o TGI para el base con el adaptador fusionado, llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ilalab/llama-8b-lora | 8B (base) + adaptador | no disponible | Clasificación de tono en chino (4 clases) | no disponible (base: Llama 3.1 Community License) | Hugging Face, 0 descargas |
| Adaptadores LoRA de clasificación sobre Llama 3.1 8B (genéricos) | 8B (base) + adaptador | 128k (base) | Variable según dataset | Variable | Múltiples en Hugging Face |
| Modelos de clasificación de sentimiento en chino basados en BERT (p. ej., bert-base-chinese fine-tuned) | 110M | 512 tokens | Sentimiento binario o multietiqueta | Apache 2.0 o similar | Amplia disponibilidad |
| Qwen2.5-7B-Instruct | 7B | 128k | Generación y clasificación zero-shot | Apache 2.0 | Hugging Face, amplia adopción |

La comparación directa es difícil porque el adaptador de ilalab está especializado en una taxonomía de cuatro clases muy concreta y no publica métricas. Frente a un BERT chino fine-tuned, el adaptador ofrece mayor contexto potencial (heredado del base) pero un coste de inferencia mucho mayor; frente a Qwen2.5-7B-Instruct, este último puede realizar la misma tarea zero-shot sin entrenamiento específico, aunque con menor consistencia en la etiqueta 酸.

## Limitaciones y advertencias

- El adaptador no incluye los pesos del modelo base; es necesario descargar Meta-Llama-3.1-8B desde el repositorio de Unsloth en la revisión indicada.
- El conjunto de entrenamiento es muy pequeño (496 ejemplos), lo que aumenta el riesgo de sobreajuste y de baja generalización a dominios distintos del corpus original.
- No se publican métricas de evaluación, matrices de confusión ni comparación con baselines, por lo que no es posible verificar la calidad de la clasificación.
- La licencia del adaptador no está especificada; el uso comercial queda sujeto a la Llama 3.1 Community License del modelo base, que impone restricciones (por ejemplo, umbral de 700 millones de usuarios mensuales y cláusulas de uso aceptable).
- La tarea está definida exclusivamente para chino; no hay evidencia de funcionamiento en otros idiomas.
- Riesgo de alucinación no aplica directamente al ser una cabeza de clasificación, pero la etiqueta 酸 (sarcasmo) es intrínsecamente ambigua y propensa a errores de anotación.
- El repositorio tiene 0 descargas y 0 likes, sin comunidad que haya validado el artefacto; la fecha de creación (2026-12-07) es posterior a la fecha actual, lo que sugiere que los metadatos pueden ser inconsistentes.
- No se documenta el preprocesado de entrada (longitud máxima, tokenizador, formato de prompt), lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ilalab/llama-8b-lora
- Modelo base (Unsloth): https://huggingface.co/unsloth/Meta-Llama-3.1-8B
- Licencia Llama 3.1 Community: https://llama.meta.com/llama3_1/license/
- Repositorio oficial de Llama 3.1 en Meta: https://github.com/meta-llama/llama-models
- Documentación de PEFT (carga de adaptadores LoRA): https://huggingface.co/docs/peft
