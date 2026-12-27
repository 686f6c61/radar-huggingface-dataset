# classla/xlm-r-rogsent-ctx-si

## Resumen

`classla/xlm-r-rogsent-ctx-si` es un modelo de regresión de sentimiento para esloveno desarrollado por Ivan Porupski en el Instituto Jožef Stefan, construido mediante ajuste fino de `classla/xlm-r-parlasent` sobre el corpus ROG-Dialog v2 de diálogo hablado en esloveno. El modelo predice un escalar continuo en el rango `[0, 5]` correspondiente a la escala ordinal ParlaSent, donde los valores bajos indican sentimiento negativo, los altos positivo y la zona central neutro. La particularidad técnica es que incorpora contexto conversacional causal: la entrada puede unirse a los turnos previos de la misma conversación mediante el separador `</s>` de XLM-R, con una ventana de aproximadamente 40 palabras de contexto anterior.

Con 559,9 millones de parámetros en pesos y arquitectura XLM-Roberta (`xlm-roberta`), es un modelo base de tamaño medio, derivado de la familia XLM-R y orientado exclusivamente a análisis de sentimiento en esloveno. Su relevancia reside en que modela el sentimiento turno a turno en transcripciones y diálogos reales, manteniendo la causalidad (solo turnos anteriores, nunca futuros), lo que permite su despliegue en agentes en vivo, transcripción en streaming y asistentes de reunión. La versión "context" (`ctx`) complementa a su hermano `classla/xlm-r-rogsent-si`, que puntúa enunciados aislados sin historial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-Roberta (`xlm-roberta`, transformer encoder) con cabeza de regresión escalar |
| Parámetros totales | 559.891.457 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | No se especifica en la model card; la ventana de contexto previo usada en entrenamiento es de ~40 palabras (W=40) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Esloveno (`sl`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | `classla/xlm-r-parlasent` |
| Tamaño del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-Roberta (`xlm-roberta`) sobre el que se añade una cabeza de regresión que produce un escalar continuo en `[0, 5]` sobre la escala ordinal ParlaSent. La entrada no es un único enunciado: cada objetivo de entrenamiento se renderiza conjuntamente con los turnos previos de la misma sesión. Un acumulador recorre hacia atrás desde el turno objetivo hasta alcanzar los 40 tokens-palabra acumulados, conservando los turnos completos. Los turnos previos se unen al objetivo con el separador `</s>` de XLM-R, y el turno objetivo se marca con prefijos del tipo `A: `, `B: `, etc., para que el modelo sepa qué turno debe puntuar. El renderizado es causal: solo se incluyen turnos anteriores, nunca posteriores, lo que lo hace apto para escenarios en los que el siguiente turno aún no está disponible.

El ajuste fino se realizó sobre ROG-Dialog v2 (Verdonik et al.), un corpus de diálogo hablado en esloveno con anotaciones de sentimiento ordinal en 6 clases por enunciado. La distribución de etiquetas está sesgada hacia neutral y el positivo está infrarrepresentado. El corpus se divide en 10.558 enunciados de entrenamiento, 1.323 de desarrollo y 2.233 de test, para un total de 14.114. ParlaSent-test y ParlaSpeech-SI-matched se reservaron como fuentes de evaluación held-out; la variante Chirp-3 ASR de ROG es también solo de evaluación. El checkpoint publicado corresponde a la semilla 42, y la model card agrega una estimación de ruido a 5 semillas (`mean ± σ`) para la métrica F1_3. No se documenta la composición exacta del dataset ni si hubo RLHF o DPO (en un modelo de clasificación pura no es lo esperable).

## Capacidades

- Regresión de sentimiento escalar en esloveno sobre la escala ordinal ParlaSent `[0, 5]`.
- Clasificación ordinal con colapso opcional a 3 clases (`negative`, `neutral`, `positive`) y a 6 clases en la escala completa.
- Incorporación de contexto multi-turno causal: incluye únicamente turnos previos al objetivo, hasta ~40 palabras.
- Funcionamiento también sobre enunciados aislados sin historial (aunque con pérdida de precisión).
- Marcado del turno objetivo mediante prefijos `A:`, `B:`, etc., para indicar qué intervención hay que puntuar.
- Uso en transcripciones ASR (evaluado sobre la variante Chirp-3 de ROG-Dialog).
- No dispone de capacidades de generación de texto, tool calling, razonamiento en múltiples pasos ni visión: es un clasificador/regresor.

## Casos de uso

- **Análisis de sentimiento en transcripciones de reuniones y parlamentos**: el modelo puntúa cada intervención usando hasta 40 palabras de contexto previo, útil para medir el tono de debates grabados donde cada turno depende del anterior.
- **Asistentes de reunión en tiempo real**: al ser causal (solo turnos anteriores), puede ejecutarse a medida que llegan transcripciones en streaming sin esperar el turno siguiente.
- **Transcripción ASR en streaming**: evalúa directamente la variante ASR de ROG-Dialog, por lo que puede integrarse en pipelines de reconocimiento de voz en esloveno para etiquetar el sentimiento al vuelo.
- **Análisis de diálogos de atención al cliente en esloveno**: permite detectar escalada de tono negativo en turnos sucesivos usando el historial inmediato como contexto.
- **Investigación sobre la dinámica del sentimiento en la conversación**: la ventana de contexto y el renderizado causal permiten estudiar cómo evoluciona el tono turno a turno en corpus anotados.
- **Etiquetado de corpus para entrenamiento**: útil como anotador automático de sentimiento en esloveno para generar conjuntos etiquetados de forma escalable.

## Benchmarks y rendimiento

Resultados declarados por el autor en su model card (todas las evaluaciones ROG usan renderizado de contexto prev-only con W=40; ParlaSent se evalúa en modo aislado). El checkpoint publicado corresponde a la semilla 42; `F1_3 mean ± σ` agrega 5 semillas.

| Eval set | n | ρ_3 (s42) | F1_3 (s42) | ρ_6 (s42) | F1_6 (s42) | F1_3 mean ± σ (n=5) |
|---|---:|---:|---:|---:|---:|---:|
| ROG-gold-full (CTX) | 2233 | 0.402 | 0.565 | 0.453 | 0.243 | 0.578 ± 0.018 |
| ROG-gold-2s (CTX) | 434 | 0.478 | 0.633 | 0.585 | 0.267 | 0.652 ± 0.016 |
| ROG-asr-full (CTX, dev) | 2233 | 0.298 | 0.496 | 0.350 | 0.223 | 0.507 ± 0.017 |

Advertencias de lectura: ρ_3 y F1_3 corresponden a la escala colapsada a 3 clases; ρ_6 y F1_6 a la escala ordinal completa de 6 clases. La métrica principal declarada es Spearman ρ_3 en ROG-asr-full (0.298). El F1_3 en la escala de 6 clases cae a 0.243 en ROG-gold-full, lo que indica que el modelo discrimina bien el orden general pero no las tonalidades finas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: alrededor de 2,3 GB en fp32 (coincide con el tamaño del repositorio); el modelo se ejecuta cómodamente en GPU de consumo.
- **GPU recomendadas**: ningún requisito mínimo declarado; cabe con holgura en RTX 3060/4060, RTX 4090, A100 o H100 indistintamente.
- **Cabe en GPU de consumo**: sí, en cualquier GPU con al menos ~3–4 GB de VRAM disponible.
- **Opciones de despliegue**: Hugging Face `transformers`, `text-embeddings-inference` (la model card lo marca `endpoints_compatible` y `text-embeddings-inference`), y despliegues estándar con vLLM/TGI para clasificación aunque no se documenta configuración específica. No se menciona GGUF/Ollama.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `classla/xlm-r-rogsent-ctx-si` | 559,9 M | ~40 palabras de contexto previo | Regresión de sentimiento en esloveno con contexto causal | CC BY-SA 4.0 | Hugging Face |
| `classla/xlm-r-rogsent-si` (hermano) | no disponible | sin contexto (enunciado aislado) | Regresión de sentimiento en esloveno sin contexto | no disponible en la información | Hugging Face |
| `classla/xlm-r-parlasent` (base) | no disponible | no disponible | Sentimiento parlamentario en esloveno | no disponible en la información | Hugging Face |

Comparativa limitada: los dos modelos comparables son de la misma familia y del mismo autor, por lo que la diferencia principal es el contexto causal (el modelo `ctx` frente al aislado `si`). No se dispone de otros modelos comparables de tamaño similar en esloveno en la información disponible.

## Limitaciones y advertencias

- **Restricción de idioma**: solo esloveno (`sl`); no se garantiza comportamiento en otros idiomas.
- **Necesita contexto para rendir**: la model card advierte de pérdida de precisión sin historial previo; para enunciados aislados recomienda `classla/xlm-r-rogsent-si`.
- **Distribución de etiquetas sesgada**: el corpus ROG-Dialog v2 tiene mayor proporción de neutral y poco positivo, lo que sesga las predicciones hacia el centro de la escala.
- **Desempeño bajo en tonalidades finas**: el F1_6 cae a 0.243 en ROG-gold-full, por lo que la escala ordinal de 6 clases no es fiable.
- **Métricas no verificadas**: la model card marca las métricas como `verified: false`.
- **Licencia share-alike**: CC BY-SA 4.0 exige que las obras derivadas mantengan la misma licencia; importante si se va a usar en producto comercial.
- **No genera texto** ni ofrece tool calling, agentes o visión; es únicamente un clasificador/regresor de sentimiento.
- **Riesgo de alucinación**: no aplica como generador, pero sí hay riesgo de clasificación errónea en casos ambiguos especialmente en tono neutro o mixto.
- **Contexto truncado a ~40 palabras**: no captura contexto más allá de esa ventana.

## Enlaces

- Hugging Face: https://huggingface.co/classla/xlm-r-rogsent-ctx-si
- Modelo hermano sin contexto: https://huggingface.co/classla/xlm-r-rogsent-si
- Modelo base: https://huggingface.co/classla/xlm-r-parlasent
- Corpus ROG-Dialog v2 (CLARIN.SI): https://www.clarin.si/repository/xmlui/handle/11356/2637
- Referencia arXiv en tags: https://arxiv.org/abs/2309.09783
