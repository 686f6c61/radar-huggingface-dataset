# agbalu/Belaid-75M

## Resumen

Belaid-75M es un modelo de clasificación de tokens de 75,1 millones de parámetros (75.147.533) desarrollado por agbalu para la restauración de puntuación y truecasing a nivel de discurso en cabileño (taqbaylit, código `kab`, escritura latina). Procesa texto sin puntuar y en minúsculas —como la salida cruda de sistemas ASR, subtítulos sin normalizar o transcripciones sin procesar— y predice simultáneamente, para cada palabra, qué signo de puntuación la sigue (`NONE`, `COMMA`, `PERIOD`, `QUESTION`, `COLON`) y el casing ortográfico exacto que requiere (`LOWER`, `UPPER_INIT`, `ALL_CAPS`).

El modelo parte de `agbalu/Masinissa-73M` y está ajustado sobre una ventana de contexto de 1.024 tokens. A diferencia de modelos a nivel de oración que procesan enunciados aislados, Belaid-75M restaura puntuación y mayúsculas a lo largo de discurso continuo multi-oración, identificando límites de cláusula, terminaciones de oración, preguntas, dos puntos, acrónimos y capitalización de clíticos con guion en pasajes extensos. La restauración es no destructiva: no modifica la ortografía subyacente de las palabras, lo que lo convierte en una etapa de post-procesado apta para transcripciones ASR.

Su relevancia radica en cubrir una tarea de infraestructura lingüística para un idioma de bajos recursos como el cabileño, donde no existen modelos de puntuación a nivel de discurso con evaluación publicada. El modelo se distribuye bajo la licencia comunitaria AƔBALU Community Model License 1.0, gratuita para uso personal no comercial, educación, investigación y comunidad, pero con acuerdo comercial de pago obligatorio para uso empresarial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tune de `agbalu/Masinissa-73M`, 20 capas, hidden 512) |
| Parámetros totales | 75.147.533 (75,1 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (subwords) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | cabileño (`kab`, taqbaylit, bereber/amazigh, escritura latina) |
| Licencia | agbalu-community-model-1.0 (uso no comercial gratuito; comercial con acuerdo) |
| Formato de pesos | safetensors (librería `transformers`, requiere `custom_code`) |

## Arquitectura y entrenamiento

Belaid-75M es un modelo de clasificación de tokens basado en un backbone transformer encoder de 20 capas y dimensión oculta 512, heredado de `agbalu/Masinissa-73M`. La cabeza de clasificación predice, para cada token de palabra, una etiqueta combinada de puntuación (5 clases) y casing (3 clases). El ajuste se realiza sobre una ventana de contexto de 1.024 subwords, lo que permite al modelo observar múltiples oraciones y cláusulas dentro de una misma ventana y resolver ambigüedades de segmentación discursiva que un modelo de utterance aislado no puede abordar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni la existencia de fases de RLHF o DPO; la model card no los detalla. La evaluación se realiza sobre un split diagnóstico held-out de discurso continuo multi-oración compuesto por 128 ventanas de contexto y 18.621 palabras procedentes de 16 géneros cabileños diversos (tesis, literatura, noticias, ensayos y habla transcrita). El modelo requiere `custom_code` en `transformers`, lo que implica que la carga necesita `trust_remote_code=True` o la inclusión del código de arquitectura en el repositorio.

## Capacidades

- Restauración de puntuación a nivel de discurso: inserta comas, puntos, dos puntos y signos de interrogación entre palabras de un pasaje continuo.
- Truecasing exacto: decide entre minúsculas, mayúscula inicial y todo en mayúsculas para cada palabra.
- Detección de acrónimos y siglas: restaura términos como MCB, HCA, FFS y RCD a mayúsculas completas con una precisión de 0,971.
- Capitalización de clíticos con guion en pasajes extensos.
- Procesamiento de discurso multi-oración dentro de una ventana de 1.024 subwords, identificando límites de cláusula y terminaciones de oración.
- Post-procesado no destructivo: no altera la ortografía de las palabras, solo añade puntuación y casing.
- Integración como etapa de post-procesado de ASR, subtítulos y transcripciones sin normalizar.
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso; es un modelo puramente de clasificación de tokens.

## Casos de uso

- Post-procesado de transcripciones ASR en cabileño: el modelo recibe la salida cruda del reconocedor (texto sin puntuar y en minúsculas) y devuelve el mismo texto con puntuación y mayúsculas restauradas, mejorando la legibilidad sin tocar la ortografía. Es adecuado porque su entrenamiento se orienta explícitamente a este escenario y su ventana de 1.024 subwords cubre pasajes completos.
- Normalización de subtítulos y streams de subtitulado: en flujos de subtitulado automático donde el texto llega sin puntuar, Belaid-75M inserta límites de oración y signos internos, lo que mejora la segmentación de líneas y la sincronización con el audio.
- Segmentación discursiva para corpus lingüísticos: al predecir puntos y comas internos, el modelo permite reconstruir límites de cláusula y oración en corpus cabileños sin anotar, útil para tareas posteriores de análisis sintáctico o construcción de datasets.
- Restauración de mayúsculas en documentos digitalizados: para textos cabileños obtenidos por OCR o conversión que pierden el casing, el modelo recupera mayúsculas iniciales y acrónimos con una precisión de 0,971 en siglas.
- Preparación de datos para entrenamiento de modelos de lenguaje en `kab`: la puntuación y el casing restaurados mejoran la calidad de corpus de preentrenamiento y ajuste, un paso crítico en idiomas de bajos recursos donde el texto crudo suele carecer de normalización.
- Evaluación y diagnóstico de sistemas ASR: comparar la salida puntuada del modelo con referencias humanas permite medir la calidad de la transcripción más allá de la tasa de error de palabras, detectando problemas de segmentación discursiva.
- Procesado de documentos largos por ventanas: con 1.024 subwords de contexto, el modelo puede aplicarse a tesis, literatura y noticias divididas en ventanas solapadas, manteniendo coherencia de puntuación entre fragmentos contiguos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split diagnóstico held-out de discurso continuo (128 ventanas, 18.621 palabras, 16 géneros):

| Métrica | Baseline por reglas | Belaid-75M |
|---|---|---|
| Exact word casing accuracy | 0,000 | 0,940 |
| Sentence-final mark accuracy | 0,925 | 0,961 |
| Period F1 (internal & terminal) | 0,000 | 0,630 |
| Comma F1 | 0,000 | 0,623 |
| Colon F1 | 0,000 | 0,600 |
| Question F1 | 0,000 | 0,526 |
| Acronym / all-caps F1 | 0,000 | 0,755 (precisión 0,971) |
| False insertions / 1.000 words | 0,0 | 29,9 |

Rendimiento por clase:

| Etiqueta | Soporte | Predichas | Precisión | Recall | F1 |
|---|---|---|---|---|---|
| `NONE` | 15.343 | 15.515 | 0,953 | 0,964 | 0,958 |
| `COMMA` | 1.617 | 1.632 | 0,620 | 0,626 | 0,623 |
| `PERIOD` | 1.033 | 1.035 | 0,629 | 0,630 | 0,630 |
| `COLON` | 178 | 172 | 0,610 | 0,590 | 0,600 |
| `QUESTION` | 91 | 80 | 0,563 | 0,495 | 0,526 |

El baseline por reglas solo aplica una mayúscula inicial y un punto final, por lo que obtiene 0,000 de F1 en todos los signos internos. Belaid-75M restaura la estructura interna con 0,630 de F1 en puntos, 0,623 en comas, 0,600 en dos puntos y 0,526 en interrogaciones, además de 0,755 de F1 en acrónimos con precisión de 0,971.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 75,1 M de parámetros, en fp32 ocupa aproximadamente 300 MB de pesos; en fp16 o bf16, unos 150 MB; en cuantización de 8 bits, unos 75 MB. La memoria total de inferencia depende del tamaño de lote y de la ventana de 1.024 tokens, pero se mantiene muy por debajo de 1 GB en configuraciones habituales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para lotes pequeños. GPU de datacenter (A100, H100) solo tendrían sentido para procesar grandes volúmenes en paralelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el modelo requiere `custom_code`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de clasificación de tokens en lugar de generación, las herramientas de inferencia generativa no aplican directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Backbone | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Belaid-75M | Masinissa-73M, 20 capas, hidden 512 | 1.024 subwords, discurso continuo | Period F1 0,630; casing accuracy 0,940; acronym F1 0,755 | agbalu-community-model-1.0 (comercial con acuerdo) | Hugging Face, 56 descargas |
| Belaid-31M | Masinissa-31M, 12 capas, hidden 384 | 128 subwords, un enunciado | Period F1 0,977 en 5.160 oraciones; 86,3% de oraciones completamente correctas; Question F1 0,898 en 861 preguntas | no disponible en la información | Hugging Face (`agbalu/Belaid-31M`) |
| Baseline por reglas | — | — | Casing accuracy 0,000; F1 0,000 en signos internos; sentence-final accuracy 0,925 | — | — |

La comparativa directa con Belaid-31M no es homogénea: cada modelo se evalúa sobre su distribución objetivo. Belaid-31M rinde mejor en enunciados aislados y cortos (128 subwords), mientras que Belaid-75M está diseñado para pasajes multi-oración y documentos continuos (1.024 subwords). No se dispone de otros modelos comparables de puntuación para cabileño en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada, aunque al entrenarse sobre 16 géneros cabileños podría reflejar la distribución de esos corpus y degradarse en variedades dialectales o registros no representados.
- Riesgo de alucinación: al ser un modelo de clasificación de tokens no genera texto nuevo, pero puede insertar puntuación falsa; se registran 29,9 falsas inserciones por cada 1.000 palabras, un caveat relevante para producción.
- Limitaciones de contexto: la ventana de 1.024 subwords implica que documentos más largos deben procesarse por ventanas, con posible pérdida de coherencia en los límites entre fragmentos.
- Limitaciones de idioma: el modelo solo cubre cabileño en escritura latina; no está entrenado para otros idiomas bereberes ni para escritura tifinagh.
- Restricciones de licencia: la licencia AƔBALU Community Model License 1.0 es gratuita solo para desarrollo personal no comercial, educación, investigación y uso comunitario. El uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial de pago separado; además aplican los términos upstream del modelo base.
- Requisito técnico: el modelo necesita `custom_code` en `transformers`, lo que obliga a cargar con `trust_remote_code=True` y revisar el código del repositorio antes de ejecutarlo en entornos de producción.
- Métricas no verificadas: los resultados de benchmarks del model-index figuran con `verified: false`, es decir, son declarados por el autor y no han sido verificados de forma independiente.
- Rendimiento desigual por clase: el F1 en preguntas (0,526) y dos puntos (0,600) es notablemente inferior al de `NONE` (0,958), por lo que la restauración de interrogaciones en discurso continuo es el punto más débil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Belaid-75M
- Modelo base: https://huggingface.co/agbalu/Masinissa-73M
- Modelo comparado Belaid-31M: https://huggingface.co/agbalu/Belaid-31M
- Licencia del modelo: https://huggingface.co/agbalu/Belaid-75M/blob/main/LICENSE-MODEL
- Contacto para acuerdo comercial: abderahmane.ainouche.ai@gmail.com
