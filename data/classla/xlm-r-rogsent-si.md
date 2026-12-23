# classla/xlm-r-rogsent-si

## Resumen

`classla/xlm-r-rogsent-si` es un modelo de regresión de sentimiento para esloveno desarrollado por Ivan Porupski en el Instituto Jožef Stefan (CLARIN.SI). Toma una única intervención de diálogo o frase en esloveno y devuelve un valor escalar en el rango [0, 5] sobre la escala ordinal de sentimiento de ParlaSent, donde los valores bajos indican sentimiento negativo y los altos positivo. Redondeando el escalar a entero se obtiene una etiqueta ordinal de 6 clases, que puede colapsarse a 3 clases (negativo, neutro, positivo).

El modelo se construye mediante fine-tuning de `classla/xlm-r-parlasent` (un XLM-RoBERTa base con 559.891.457 parámetros) sobre ROG-Dialog v2, un corpus de diálogo hablado en esloveno con anotaciones de sentimiento por intervención. Su relevancia radica en que cubre un nicho poco atendido: el análisis de sentimiento en habla transcrita eslovena, con evaluación explícita tanto sobre transcripciones doradas como sobre transcripciones ASR (Chirp-3).

Arquitectura transformer encoder (XLM-RoBERTa) con cabeza de clasificación/regresión, ventana de contexto de 128 tokens según el ejemplo de uso de la model card, licencia CC BY-SA 4.0 y pesos en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) con cabeza de secuencia para clasificación/regresión |
| Parámetros totales | 559.891.457 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (valor usado en el ejemplo de inferencia de la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | esloveno (sl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `classla/xlm-r-parlasent`, un checkpoint XLM-RoBERTa afinado previamente para sentimiento parlamentario en esloveno, y se ajusta sobre ROG-Dialog v2 (Verdonik et al., CLARIN.SI handle 11356/2637), un corpus de diálogo hablado con anotaciones ordinales de sentimiento en 6 clases por intervención. La tarea formulada es de regresión escalar sobre la escala [0, 5] de ParlaSent; en evaluación el escalar se redondea a entero y se colapsa a 3 clases.

Los datos de entrenamiento suman 14.114 intervenciones: 10.558 de entrenamiento, 1.323 de desarrollo y 2.233 de test. La distribución de etiquetas está sesgada hacia neutro, con positivo infrarrepresentado. El único input de entrenamiento fue la transcripción dorada `rog_dia_full`; el autor documenta que mezclar transcripciones doradas con ASR empeoró el rendimiento en el anclaje de despliegue (ROG-asr-full F1_3: 0.467 con solo dorado frente a 0.445 con mezcla y 0.460 con solo ASR). ParlaSent-test, ParlaSpeech-SI-matched y la variante ASR Chirp-3 de ROG se reservaron como conjuntos de evaluación. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación; el checkpoint publicado corresponde a la semilla 42, seleccionada como mejor de 5 semillas en el anclaje principal.

## Capacidades

- Predicción de sentimiento escalar en [0, 5] para una única intervención o frase en esloveno.
- Conversión directa a etiqueta ordinal de 6 clases (redondeo) o a 3 clases (negativo, neutro, positivo).
- Procesamiento de texto procedente de habla transcrita (evaluado sobre ASR Chirp-3), no solo de texto dorado.
- Clasificación de sentimiento a nivel de turno de diálogo (una intervención, un hablante).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto, solo una puntuación.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento.

## Casos de uso

- Análisis de sentimiento en transcripciones de reuniones o sesiones parlamentarias: el modelo puntúa cada intervención individual con un escalar [0, 5], lo que permite construir series temporales de tono por hablante o por sesión a partir de transcripciones ASR.
- Monitorización de calidad en atención al cliente telefónica: aplicado sobre transcripciones de llamadas en esloveno, permite detectar turnos negativos y agregar métricas de satisfacción por agente o por tramo de conversación.
- Investigación en lingüística de corpus: anotación automática de sentimiento a nivel de turno en corpus de diálogo esloveno, aprovechando la escala ordinal de 6 clases para estudios de gradación afectiva.
- Análisis de debates y discurso público: clasificación de intervenciones en positivo, neutro o negativo para medir polarización o evolución del tono en sesiones parlamentarias, un dominio para el que el modelo base ParlaSent ya estaba ajustado.
- Filtrado previo en pipelines de moderación de contenido: detección de intervenciones con sentimiento marcadamente negativo para priorizar revisión humana en foros o sistemas de comentarios en esloveno.
- Evaluación comparativa de sistemas ASR: al disponer de evaluación tanto sobre transcripción dorada como sobre ASR Chirp-3, el modelo sirve para medir cómo degrada la transcripción automática las tareas posteriores de análisis de sentimiento.
- Análisis de encuestas abiertas o respuestas de texto libre en esloveno: conversión de respuestas breves a una puntuación ordinal continua que facilita el cálculo de medias y correlaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el Hub). ρ_3 y F1_3 corresponden a la escala colapsada a 3 clases; ρ_6 y F1_6 a la escala ordinal de 6 clases. La columna final agrega la media de F1_3 sobre 5 semillas.

| Conjunto de evaluación | n | ρ_3 (s42) | F1_3 (s42) | ρ_6 (s42) | F1_6 (s42) | F1_3 media ± σ (n=5) |
|---|---:|---:|---:|---:|---:|---:|
| ROG-gold-full | 2233 | 0.285 | 0.487 | 0.271 | 0.206 | 0.453 ± 0.037 |
| ROG-gold-2s | 434 | 0.384 | 0.591 | 0.447 | 0.250 | 0.547 ± 0.072 |
| ROG-asr-full (dev) | 2233 | 0.243 | 0.467 | 0.223 | 0.210 | 0.437 ± 0.024 |
| ParlaSent-test | 366 | 0.529 | 0.538 | 0.669 | 0.219 | 0.543 ± 0.061 |
| ParlaSpeech-matched | 295 | 0.686 | 0.690 | 0.826 | 0.343 | 0.700 ± 0.060 |

Advertencia del autor sobre ParlaSpeech-matched: las etiquetas de ese conjunto fueron generadas por el propio `classla/xlm-r-parlasent`, por lo que las métricas de cualquier descendiente de ParlaSent en esa columna miden la cercanía al modelo base, no la generalización independiente. La métrica principal declarada es Spearman ρ_3 en ROG-asr-full (0.243 con la semilla 42), la superficie de despliegue para sentimiento sobre habla transcrita.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos (559,9 M de parámetros), más overhead de activaciones para lotes pequeños.
- VRAM estimada en fp16/bf16: aproximadamente 1,1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en lotes pequeños; tarjetas como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas. El modelo cabe en GPU de consumo.
- Opciones de despliegue: transformers (según el ejemplo de la model card), text-embeddings-inference (etiqueta presente en el Hub), endpoints compatibles; no se documenta soporte GGUF ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| classla/xlm-r-rogsent-si | 559,9 M | 128 tokens (uso declarado) | Regresión de sentimiento en esloveno, nivel de turno | CC BY-SA 4.0 | Hugging Face |
| classla/xlm-r-parlasent (modelo base) | no disponible | no disponible | Sentimiento parlamentario en esloveno | no disponible | Hugging Face |
| classla/xlm-r-rogsent-ctx-si (hermano) | no disponible | no disponible | Sentimiento en esloveno con contexto de turnos previos | no disponible | Hugging Face |

El hermano `classla/xlm-r-rogsent-ctx-si` está entrenado para leer turnos previos del diálogo junto con el turno objetivo, por lo que es la alternativa natural cuando el contexto conversacional importa; `xlm-r-rogsent-si` procesa una única intervención aislada. No se dispone de datos comparativos de rendimiento entre ambos ni con el modelo base en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento moderado en los conjuntos principales: ρ_3 de 0.285 en ROG-gold-full y 0.243 en ROG-asr-full, con F1 macro de 0.487 y 0.467 respectivamente. El modelo ordena el sentimiento mejor de lo que clasifica con precisión, y el F1_6 (0.206 en ROG-gold-full) indica poca fiabilidad en la gradación fina de 6 clases.
- Sesgo de etiquetas: el corpus de entrenamiento es mayoritariamente neutro con positivo infrarrepresentado, lo que puede sesgar las predicciones hacia la clase neutra.
- Evaluación sobre ParlaSpeech-matched contaminada: las etiquetas provienen del modelo base ParlaSent, por lo que las métricas altas en ese conjunto (ρ_3 = 0.686) no deben interpretarse como generalización independiente.
- Entrada limitada a una única intervención: no modela el contexto de turnos previos; para eso existe el modelo hermano `xlm-r-rogsent-ctx-si`.
- Dominio restringido: entrenado sobre diálogo hablado esloveno de ROG-Dialog v2; su comportamiento en otros registros (prensa, redes sociales, texto formal) no está documentado.
- Monolingüe: solo esloveno.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir derivados bajo la misma licencia, lo que puede condicionar su integración en productos propietarios.
- Riesgo de alucinación no aplicable en el sentido generativo (no produce texto), pero sí existe riesgo de predicciones erróneas en intervenciones ambiguas o sarcásticas.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/classla/xlm-r-rogsent-si
- Modelo hermano con contexto: https://huggingface.co/classla/xlm-r-rogsent-ctx-si
- Modelo base: https://huggingface.co/classla/xlm-r-parlasent
- Corpus ROG-Dialog v2 (CLARIN.SI): https://www.clarin.si/repository/xmlui/handle/11356/2637
- Artículo arXiv referenciado en las etiquetas: https://arxiv.org/abs/2309.09783
