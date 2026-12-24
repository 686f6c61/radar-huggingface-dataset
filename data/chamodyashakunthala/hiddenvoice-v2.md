# chamodyashakunthala/hiddenvoice-v2

## Resumen

HiddenVoice v2 es un modelo de clasificación de texto en inglés desarrollado por el usuario chamodyashakunthala, consistente en un fine-tuning de `roberta-base` con una cabeza multi-etiqueta. Su tarea es estimar la intención pragmática real de un hablante: recibe un contexto conversacional breve junto con una frase objetivo y devuelve puntuaciones independientes para cuatro categorías (`literal`, `sarcasm_irony`, `indirect_criticism`, `indirect_request_refusal`).

El modelo aborda el problema de la interpretación pragmática en conversaciones cortas, donde el significado literal puede diferir de la intención comunicativa. La versión 2 refuerza las etiquetas indirectas (`indirect_criticism` e `indirect_request_refusal`) e incorpora aumentación de datos orientada a errores de transcripción de voz a texto, aunque sacrifica algo de rendimiento en las etiquetas `literal` y `sarcasm_irony` respecto a v1.

Con 124,6 millones de parámetros y una longitud de entrada máxima de 128 tokens en el ejemplo de uso, el modelo es ligero y desplegable en hardware consumer. Es un proyecto de estudiante que, según su propia model card, no debe usarse para juzgar a personas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) con cabeza multi-etiqueta de clasificación |
| Parametros totales | 124.648.708 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el ejemplo de uso aplica `max_length=128` con `truncation="only_first"` |
| Tipos de cuantizacion | no disponible (pesos en safetensors; conversión a otras precisiones no documentada) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

HiddenVoice v2 parte de `roberta-base` y añade una cabeza de clasificación multi-etiqueta (`AutoModelForSequenceClassification`), de modo que cada etiqueta se predice de forma independiente mediante sigmoide sobre los logits. La tarea se plantea como par (contexto, frase objetivo) introducido en el tokenizador con truncamiento sobre el primer segmento.

El entrenamiento incorpora datos de MUStARD y SARC más ejemplos escritos a mano: 52 nuevos ejemplos en v2 hasta llegar a 166 filas manuales en total. Una diferencia clave respecto a v1 es que las filas literales de MUStARD y SARC ahora cuentan como negativas para las etiquetas `indirect_criticism` e `indirect_request_refusal`. Además se aplicó aumentación de datos con minúsculas aleatorias, eliminación de puntuación y eliminación ocasional de palabras para robustecer el modelo frente a errores de reconocimiento automático de voz. No se documenta uso de RLHF ni DPO.

## Capacidades

- Clasificación multi-etiqueta de texto: `literal`, `sarcasm_irony`, `indirect_criticism`, `indirect_request_refusal`.
- Lectura de contexto conversacional breve junto con una frase objetivo.
- Puntuaciones independientes por etiqueta con umbral de 0,5; si ninguna etiqueta alcanza 0,5, el resultado debe tratarse como UNCERTAIN.
- Robustez parcial ante minúsculas, pérdida de puntuación y palabras omitidas, gracias a la aumentación de entrenamiento.
- Detección de sarcasmo e ironía.
- Detección de crítica indirecta.
- Detección de petición o rechazo indirectos.
- No dispone de generación de texto, tool calling, capacidades de agente ni multimodalidad.

## Casos de uso

- Clasificación de muestras de diálogo para investigación en pragmática: el modelo permite etiquetar pares contexto-frase con probabilidades por categoría y analizar la proporción de usos indirectos en corpus conversacionales.
- Preprocesado de transcripciones de voz a texto en asistentes: al haberse entrenado con minúsculas aleatorias, ausencia de puntuación y palabras eliminadas, es adecuado para detectar sarcasmo o peticiones indirectas en transcripciones ruidosas antes de aplicar reglas de negocio.
- Análisis de reseñas o comentarios: la etiqueta `indirect_criticism` permite señalizar opiniones negativas expresadas de forma encubierta en lugar de criticas explícitas.
- Filtrado previo de mensajes en moderación: la señal de `sarcasm_irony` y de `indirect_request_refusal` puede usarse como indicador auxiliar para encolar mensajes en revisión humana.
- Evaluación de sistemas de diálogo: permite medir si las respuestas generadas por un chatbot se interpretan como literales o como contenido indirecto, comparando anotaciones humanas y predicciones del modelo.
- Anotación asistida en proyectos de etiquetado: las puntuaciones por etiqueta con umbral 0,5 sirven como propuesta inicial para anotadores humanos, con la categoría UNCERTAIN marcando los casos que requieren revisión.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test original (429 filas), con las reglas de puntuación aplicadas de forma idéntica a v1 y v2. Las dos etiquetas indirectas se puntúan sobre 234 filas (25 escritas a mano más filas literales ordinarias), con 11 y 9 positivos respectivamente.

| Etiqueta | v1 | v2 |
|---|---|---|
| literal | 0,697 | 0,634 |
| sarcasm_irony | 0,636 | 0,612 |
| indirect_criticism | 0,182 | 0,917 |
| indirect_request_refusal | 0,700 | 0,875 |
| macro F1 | 0,554 | 0,760 |

Además, sobre 24 frases difíciles escritas a mano (usadas durante el desarrollo de v2, por lo que la puntuación es optimista), v1 obtuvo 18/24 y v2 obtuvo 23/24. No hay comparación con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,5 GB para pesos (124,6 M de parámetros) más overhead de activaciones y batch; holgadamente por debajo de 2 GB en la práctica.
- En float16 o bfloat16 la huella de pesos baja a unos 250 MB.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; el modelo cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Compatibilidad con despliegue: transformers con PyTorch (según el ejemplo de la model card); no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiddenVoice v2 | 124,6 M | 128 tokens en el ejemplo de uso | macro F1 0,760 en test propio (429 filas) | no disponible | Hugging Face |
| roberta-base (modelo base) | 124,6 M | 512 tokens estándar en RoBERTa | no aplica a esta tarea | MIT (según el modelo base) | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos directamente comparables en la misma tarea pragmática multi-etiqueta en la documentación proporcionada.

## Limitaciones y advertencias

- Solo inglés: no procesa otros idiomas.
- Analiza el texto, no la entonación ni el tono de voz; la model card lo indica explícitamente.
- v2 es ligeramente peor que v1 en las etiquetas `literal` (0,634 frente a 0,697) y `sarcasm_irony` (0,612 frente a 0,636).
- Las etiquetas indirectas se apoyan en datos escritos a mano muy pequeños: 11 y 9 positivos en test, lo que hace las métricas de esas categorías poco estables.
- La evaluación en 24 frases difíciles está sesgada al alza porque se usaron durante el desarrollo de v2.
- Riesgo de alucinación no aplicable como tal (es un clasificador, no generativo), pero sí existe riesgo de etiquetas falsas positivas en contextos conversacionales ambiguos.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Es un proyecto de estudiante; la model card advierte que no debe usarse para juzgar a personas reales.
- Sin resultados de benchmarks externos ni validación independiente; las cifras son las reportadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chamodyashakunthala/hiddenvoice-v2
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset MUStARD: no disponible en la información proporcionada
- Dataset SARC: no disponible en la información proporcionada
- Paper o blog asociado: no disponible
