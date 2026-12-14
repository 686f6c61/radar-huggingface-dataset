# classla/xlm-r-rogsent-ctx-si

## Resumen

xlm-r-rogsent-ctx-si es un modelo de clasificación de texto desarrollado por Ivan Porupski (Jožef Stefan Institute) y publicado bajo el usuario classla. Se trata de un regresor escalar de sentimiento para esloveno, afinado sobre el modelo base classla/xlm-r-parlasent, que asigna a cada turno de diálogo un valor continuo en el rango [0, 5] de la escala ordinal ParlaSent. Su particularidad es que incorpora contexto conversacional causal: el modelo recibe el turno objetivo junto con hasta unas 40 palabras de turnos previos de la misma conversación, lo que permite resolver casos de sentimiento dependiente del contexto en diálogos hablados.

El modelo está pensado para escenarios de diálogo en vivo, transcripción en streaming y asistentes de reuniones, donde solo se dispone de los turnos anteriores y nunca de los posteriores. Está afinado sobre el corpus ROG-Dialog v2 (14.114 enunciados en esloveno con anotación ordinal de 6 clases) y emplea la arquitectura XLM-RoBERTa con 559.891.457 parámetros. La licencia es CC BY-SA 4.0, heredada de los recursos de origen.

Su relevancia radica en que cubre una tarea poco habitual: análisis de sentimiento en esloveno sobre diálogo hablado con contexto multi-turno causal, un escenario donde los modelos genéricos multilingües rinden peor por la falta de contexto y la naturaleza oral del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | 559.891.457 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de entrenamiento de ~40 palabras de contexto previo; longitud máxima del encoder no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Esloveno (sl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de classla/xlm-r-parlasent, un checkpoint basado en XLM-RoBERTa, y se afina como regresor escalar sobre la escala ordinal de 6 clases de ParlaSent (valores 0 a 5). La entrada se construye concatenando el turno objetivo con los turnos previos de la misma conversación mediante el separador `</s>` de XLM-R, marcando el turno a puntuar con prefijos del tipo `A: `, `B: `, etc. El renderizado es causal: un acumulador recorre hacia atrás desde el turno objetivo hasta alcanzar 40 palabras acumuladas, preservando turnos completos. Los turnos previos son opcionales, pero el modelo pierde precisión sin historial.

El entrenamiento se realizó sobre ROG-Dialog v2, un corpus de diálogo hablado en esloveno con anotación ordinal de sentimiento por enunciado: 10.558 enunciados de entrenamiento, 1.323 de desarrollo y 2.233 de test (14.114 en total). La distribución de etiquetas está sesgada hacia el neutro, con la clase positiva subrepresentada. ParlaSent-test, ParlaSpeech-SI-matched y la variante Chirp-3 ASR de ROG se reservaron como conjuntos de evaluación. No se indica en la información disponible si hubo RLHF, DPO u otras técnicas de ajuste por preferencias.

## Capacidades

- Regresión de sentimiento en esloveno: devuelve un escalar continuo en [0, 5] sobre la escala ParlaSent (bajo = negativo, alto = positivo, centro = neutro).
- Clasificación de sentimiento con colapso a 3 clases (negativo, neutro, positivo) mediante redondeo del escalar y agrupación de las 6 clases ordinales.
- Procesamiento de contexto multi-turno causal: incorpora hasta ~40 palabras de turnos previos de la misma conversación.
- Funcionamiento sobre enunciados aislados: puede puntuar un turno sin historial, aunque con menor precisión.
- Manejo de texto procedente de ASR (transcripción automática), con evaluación específica sobre la variante Chirp-3 ASR.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis de sentimiento en transcripción en streaming: el modelo puede puntuar cada turno a medida que llega la transcripción ASR, ya que solo necesita los turnos anteriores y no los posteriores, lo que lo hace apto para pipelines en vivo.
- Asistentes de reuniones: permite generar métricas de tono emocional por participante y por tramo de la reunión, usando el contexto previo para desambiguar turnos neutros que dependen de lo dicho antes.
- Monitorización de atención al cliente en esloveno: clasificación automática de llamadas o chats para detectar escalado de negatividad a lo largo de la conversación.
- Análisis de diálogo parlamentario o institucional: seguimiento del tono en intervenciones y debates, aprovechando la escala ordinal ParlaSent para comparar intensidad de sentimiento.
- Investigación en lingüística computacional: generación de anotaciones automáticas de sentimiento con contexto en corpus de diálogo esloveno, como paso previo a estudios de polaridad conversacional.
- Sistemas de enrutamiento de conversaciones: detección temprana de turnos negativos en un chat para escalar a un operador humano, usando el historial reciente como contexto causal.
- Evaluación de calidad de transcripción ASR: comparar la predicción de sentimiento sobre texto gold frente a texto ASR para estimar el impacto de errores de transcripción en tareas posteriores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card. F1_3 es el macro F1 tras redondear el escalar y colapsar las 6 clases ordinales a 3 (negativo, neutro, positivo). La columna s42 corresponde al checkpoint publicado (seed 42); la columna mean ± σ agrega 5 semillas.

| Conjunto de evaluacion | n | F1_3 mean ± σ (n=5) | F1_3 (s42) | Spearman ρ (s42) |
|---|---:|---:|---:|---:|
| ROG-gold-full (CTX) | 2233 | 0.578 ± 0.018 | 0.565 | 0.433 |
| ROG-gold-2s (CTX) | 434 | 0.652 ± 0.016 | 0.633 | 0.541 |
| ROG-asr-full (CTX, dev) | 2233 | 0.507 ± 0.017 | 0.496 | 0.358 |
| ParlaSent-test (bare) | 366 | 0.467 ± 0.015 | 0.451 | 0.711 |
| ParlaSpeech-matched (CTX) | 295 | 0.544 ± 0.016 | 0.536 | 0.587 |

Nota del autor: el checkpoint publicado es la semilla 42; reentrenar con la misma semilla en otra máquina puede derivar aproximadamente la σ de 5 semillas mostrada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo de pesos (559,9 M de parámetros), más overhead de activaciones y tokenizador; en fp16/bf16 bajaría a unos 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes. Para despliegue en producción con alto throughput, A10, L4, A100 o H100.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas con 4 GB o más.
- Opciones de despliegue: transformers (librería declarada), text-embeddings-inference (etiqueta endpoints_compatible), y en general cualquier runtime compatible con safetensors y XLM-RoBERTa. No se indica soporte explícito de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| classla/xlm-r-rogsent-ctx-si | 559,9 M | ~40 palabras de contexto previo | Regresion de sentimiento en esloveno con contexto causal | CC BY-SA 4.0 | Hugging Face |
| classla/xlm-r-rogsent-si | no disponible | Sin contexto (enunciado aislado) | Regresion de sentimiento en esloveno | no disponible | Hugging Face |
| classla/xlm-r-parlasent | no disponible | no disponible | Clasificacion de sentimiento en esloveno | no disponible | Hugging Face |

El hermano classla/xlm-r-rogsent-si está diseñado para puntuar enunciados aislados y es la opción recomendada por el autor cuando no hay historial disponible. classla/xlm-r-parlasent es el modelo base sobre el que se afina este checkpoint.

## Limitaciones y advertencias

- Sesgo de etiquetas: la distribución de ROG-Dialog v2 está dominada por la clase neutra y la positiva está subrepresentada, lo que puede sesgar las predicciones hacia el centro de la escala.
- Dependencia del contexto: el modelo pierde precisión sin turnos previos; para enunciados aislados el autor recomienda usar el hermano classla/xlm-r-rogsent-si.
- Solo esloveno: no está entrenado ni evaluado en otros idiomas.
- Rendimiento moderado: el macro F1_3 en el conjunto de test principal es 0,565 y en la variante ASR baja a 0,496, lo que indica margen de mejora y una degradación notable con texto transcrito.
- Riesgo de alucinación de etiquetas: al ser un regresor escalar, puede producir valores intermedios poco fiables en turnos ambiguos; el colapso a 3 clases mitiga parcialmente este efecto.
- Restricción de licencia: CC BY-SA 4.0 exige atribución y compartir igual; para uso comercial hay que revisar las obligaciones de la licencia y las de los recursos de origen (ROG-Dialog v2, ParlaSent 1.0, ParlaSpeech-SI v4).
- Caveat de evaluación: en ParlaSpeech-matched las etiquetas fueron producidas por classla/xlm-r-parlasent, por lo que la evaluación no es completamente independiente.
- Nondeterminismo: el reentrenamiento con la misma semilla puede variar dentro de la σ de 5 semillas debido al orden de shuffle del dataloader y al desempate de mejor época en HF Trainer.
- No se dispone de información sobre cuantización, latencia ni throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/classla/xlm-r-rogsent-ctx-si
- Modelo hermano (sin contexto): https://huggingface.co/classla/xlm-r-rogsent-si
- Modelo base: https://huggingface.co/classla/xlm-r-parlasent
- Corpus ROG-Dialog v2 (CLARIN.SI): https://www.clarin.si/repository/xmlui/handle/11356/2637
- Paper de referencia (arXiv:2309.09783): https://arxiv.org/abs/2309.09783
