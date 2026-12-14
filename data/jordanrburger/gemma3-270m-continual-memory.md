# jordanrburger/gemma3-270m-continual-memory

## Resumen

`gemma3-270m-continual-memory` es un checkpoint experimental publicado por el usuario jordanrburger que adapta el modelo base `google/gemma-3-270m` mediante una arquitectura de memoria lateral externa denominada `OnlineSlotDAM`. El modelo mantiene congelados los pesos de Gemma 3 270M y añade una tabla dinámica clave-valor entrenada para almacenar y recuperar asociaciones sujeto-relación-valor (por ejemplo, "persona X vive en ciudad Y") sin modificar el prompt. Se inscribe en la línea de investigación de memorias externas tipo GRACE, Larimar, MEMOIR y SERAC, orientada al aprendizaje continuo y la edición de modelos sin reentrenamiento.

El interés del checkpoint es doble: por un lado, explora mecanismos de memoria asociativa inspirados en redes neuronales de picos (`Ternary-Spike`) y en atención factorizada cúbica; por otro, su model card documenta de forma explícita un resultado negativo: frente a un recuperador por embeddings con deduplicación por valor más reciente, la memoria pierde en correcciones (74,4 % vs 67,9 % a 1k hechos y 68,7 % vs 62,8 % a 5k, ganando el baseline en 9 de 10 semillas). El checkpoint solo mantiene ventaja en modelos prompt-limitados como el propio Gemma 3 270M, cuya ventana deslizante local de 512 tokens en 15 de 18 capas apenas permite leer hechos en contexto.

Se trata por tanto de un artefacto de investigación con alcance acotado: evaluación sobre mundos sintéticos de 240 personas y 3 relaciones, métricas de primer token, y sin benchmarks abiertos. No está pensado como modelo de producción generalista, sino como evidencia reproducible de una hipótesis sobre memorias laterales en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 3 270M congelado + memoria lateral externa `OnlineSlotDAM` (tabla clave-valor dinámica con `KeyNet` de atención causal, clave de relación por residuo `H[17]` y lectura por atención factorizada cúbica) |
| Parametros totales | 270M en el modelo base; parámetros adicionales de la memoria no disponibles en la información proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante local de 512 tokens en 15 de 18 capas del modelo base; la memoria lateral no consume tokens de prompt |
| Tipos de cuantizacion | No disponible (el repositorio publica safetensors en precisión original) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`calib_v1.safetensors` con `bg_bank` de 2.048 entradas; `calib_v2.safetensors` con 4.096 entradas) |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 270M, un transformer decoder-only de Google con atención local deslizante de 512 tokens en 15 de sus 18 capas. Sobre él se añade `OnlineSlotDAM`, una memoria lateral que mantiene los pesos del base congelados y opera en tres componentes. La clave de sujeto (`S`) la produce un `KeyNet` de atención causal con pooling (640 → 320 dimensiones) que consume residuos de la capa 12 en el último token del prompt, previamente blanqueados; se entrena con InfoNCE multi-positivo de último token sobre 9 relaciones disjuntas y 600 nombres sintéticos extraídos de ~1,36 × 10^13 pares de dos sílabas, más un margen de prosa genérica (`l_gen`), sin etiquetas de span de sujeto. La clave de relación (`R`) es el residuo de la última capa `H[17]` (640 dimensiones) centrado por una media corriente bayesiana online (`mu_r`), que aporta +4,3 puntos sobre centrado estático y +20,3 sobre `RawH17` sin centrar, mientras que un `RelNet` aprendido sobreajustaba al 56,4 %.

El valor almacenado (`V`) es el vector de unembedding unitario del primer token de la respuesta (`U[tok_ids[0]]`), y la lectura usa atención factorizada cúbica `relu(S·Ks)^3 * relu(R·Kr)` con `beta=200`, condicionada por una compuerta de familiaridad del sujeto (`fam >= thr_s0`) y sumada a `H[17]` con `alpha ≈ 6 %–10 %` de la norma típica del residuo. La escritura aplica una regla delta refractaria (más de 8 tokens) sobre ranuras `(tau_s_m, tau_r_m)` coincidentes, con asignación de nueva ranura salvo que el `bg_bank` marque la clave como prosa genérica. El entrenamiento se realizó sobre mundos sintéticos de 240 personas y 3 relaciones (`city`, `job`, `pet`), con evaluación limitada al primer token de respuesta.

## Capacidades

- Recuperación de asociaciones sujeto-relación-valor en contextos sintéticos controlados (ciudad, trabajo, mascota) sin consumir tokens de prompt.
- Almacenamiento y sobrescritura de hechos actualizados mediante regla delta refractaria, con ventana de 8 tokens entre escrituras.
- Corrección de hechos previamente almacenados cuando el sujeto es conocido y la relación está dentro del conjunto entrenado.
- Recall de primer token del 86,1 %–86,7 % en variante `Float-Delta` y 82,2 % en variante `Ternary-Spike`, frente al 7,6 %–7,9 % del modelo base leyendo los mismos hechos en contexto.
- Generación de texto multi-token limitada: la decodificación de nombres inventados de varias piezas baja al 16 %–18 % de acierto exacto sin decodificación de cadena de seguimiento.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés).
- Modo thinking, visión o audio: no disponibles.
- Edición de conocimiento sin reentrenamiento del modelo base, gracias a la separación entre pesos congelados y tabla de memoria.

## Casos de uso

- Investigación reproducible sobre memorias laterales en modelos pequeños: el checkpoint sirve como artefacto de referencia para replicar los experimentos de `OnlineSlotDAM` sobre Gemma 3 270M con los ficheros `calib_v1.safetensors` y `calib_v2.safetensors`, comparando variantes `Float-Delta` y `Ternary-Spike`.
- Evaluación de baselines de recuperación frente a memorias asociativas: útil para contrastar un recuperador por embeddings con deduplicación por valor más reciente contra la memoria en tareas de corrección de hechos, replicando el resultado negativo documentado (74,4 % vs 67,9 % a 1k).
- Estudio de compuertas de familiaridad y control de alucinación: permite analizar cómo la compuerta `fam >= thr_s0` bloquea consultas de baja superposición (31,1 % bloqueadas frente a 43,5 % de la memoria) y medir el compromiso entre cobertura y precisión.
- Experimentación con decodificación de cadena (`F8 chain_bias`): escenario para probar cómo el bloqueo de la cadena de tokens almacenada eleva el acierto exacto en nombres de varias piezas del 12,6 % al 67,4 %, a costa de aumentar las fugas hacia relaciones no almacenadas.
- Análisis de neutralidad y localidad en edición de modelos: reproducción de las pruebas `T4` de divergencia KL antes y después del flujo de 16k tokens, para estudiar la degradación de la neutralidad (KL 0,14–0,57 tras `T3`).
- Prototipado de asistentes con memoria de usuario en dominios muy acotados: en un escenario de una sola relación de un solo token (por ejemplo, ciudad de residencia) y con sujetos dentro del vocabulario entrenado, la memoria ofrece recall alto sin coste de prompt, aunque con las limitaciones de fuga documentadas.
- Docencia y divulgación sobre resultados negativos en IA: el checkpoint y su informe técnico constituyen un caso ejemplar de pre-registro, comparación honesta contra baselines y publicación de hallazgos adversos.

## Benchmarks y rendimiento

Los datos disponibles proceden de la model card y se refieren a exact match del primer token de respuesta sobre mundos sintéticos, salvo donde se indica generación multi-token.

| Benchmark | Resultado | Referencia / baseline | Notas |
|---|---|---|---|
| Recall primer token, `Float-Delta` (Gemma 3 270M) | 86,1 %–86,7 % | Modelo base leyendo en contexto: 7,6 %–7,9 % | 0 tokens añadidos al prompt |
| Recall primer token, `Ternary-Spike` (Gemma 3 270M) | 82,2 % | Modelo base en contexto: 7,6 %–7,9 % | Variante con pesos ternarios y spikes |
| Correcciones a 1k hechos (Qwen2.5-1.5B-Instruct) | 67,9 % | Embedding retrieval con dedup: 74,4 % | Memoria −6,5 pts; baseline gana 9/10 semillas |
| Correcciones a 5k hechos (Qwen2.5-1.5B-Instruct) | 62,8 % | Embedding retrieval con dedup: 68,7 % | Memoria −5,9 pts |
| Paráfrasis difíciles a 1k, con compuerta | 43,5 % | Embedding retrieval con compuerta: 57,2 % | Memoria −13,6 pts frente a retrieval sin compuerta |
| Paráfrasis difíciles a 1k, compuerta de daño | 31,1 % bloqueadas | Memoria: 43,5 % bloqueadas | La ventaja de +12,4 pts viene del bloqueo |
| Generación multi-token de nombres inventados | 16 %–18 % EM | Primer token: 76 %–85 % | Sin `F8 chain_bias` |
| Generación con `F8 chain_bias` | 67,4 % EM | 12,6 % sin cadena | Aumenta fugas: 81 % nombre, 57 % cerrada |
| Fugas en relaciones no almacenadas (post-`T3`) | 93 % | — | Compuerta solo-sujeto abre en 97 %–99 % de sondas |
| Divergencia KL en prosa no relacionada (pre-`T3`) | 0,00020–0,00110 | — | Sobre 20.000 tokens TinyStories |
| Divergencia KL en prosa no relacionada (post-`T3`) | 0,14–0,57 | — | Pérdida de neutralidad |
| `F9 cb_rk` (clave de relación entrenada) | Fugas cerradas 6,8 % | 57,3 % sin `cb_rk` | Fugas de nombre permanecen en 68,3 % |
| `F10` sondas de nombre no vistas | 82,3 % colapsan a `pet` | — | Confirmación de colapso |

No se han publicado resultados en benchmarks abiertos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 270M ocupa aproximadamente 0,54 GB en fp16 y ~0,27 GB en int8; el tamaño del repositorio figura como 0,0 GB, lo que sugiere pesos de memoria de pequeño tamaño, pero la cifra exacta no está disponible.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM puede alojar el modelo base; para experimentación con la memoria lateral y los flujos de 16k tokens se recomienda RTX 3090, RTX 4090, A100 o H100 por margen de memoria y velocidad.
- Cabe en GPU consumer: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: el repositorio usa PyTorch y safetensors con código propio en `code/online_slotdam.py`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la memoria lateral requeriría integración personalizada en cualquiera de ellos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria externa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jordanrburger/gemma3-270m-continual-memory` | 270M base + memoria lateral | 512 tokens locales (15/18 capas) | `OnlineSlotDAM` (tabla KV dinámica) | MIT | Hugging Face, 89 descargas |
| `google/gemma-3-270m` | 270M | 512 tokens locales | No | Gemma Terms | Hugging Face |
| GRACE (paper) | Depende del base | Depende del base | Codebook de adaptadores | Según implementación | Paper arXiv 2211.11031 |
| Larimar (paper) | Depende del base | Depende del base | Memoria episódica de valores | Según implementación | Paper arXiv 2403.11901 |
| SERAC (paper) | Depende del base | Depende del base | Scope de editores | Según implementación | Paper arXiv 2206.06520 |

La comparación directa con modelos de propósito general no resulta significativa: este checkpoint no compite en benchmarks abiertos, sino en tareas sintéticas de corrección de hechos frente a baselines de recuperación. Frente a Gemma 3 270M sin memoria, la ventaja en recall de primer token es de ~78 puntos porcentuales en el escenario sintético; frente a un recuperador por embeddings con deduplicación, la memoria pierde en correcciones y en paráfrasis difíciles.

## Limitaciones y advertencias

- Resultado negativo central: en correcciones de hechos generadas como texto, la memoria pierde frente a un recuperador por embeddings con deduplicación por valor más reciente (−6,5 pts a 1k, −5,9 pts a 5k, 9 de 10 semillas).
- Alcance de evaluación restringido al primer token: las tablas de recall puntúan solo `U[tok_ids[0]]`; en generación multi-token de nombres inventados el acierto exacto cae al 16 %–18 % sin decodificación de cadena.
- Mundos sintéticos: 240 personas y 3 relaciones (`city`, `job`, `pet`); no hay validación en dominios reales ni benchmarks abiertos.
- Pérdida de neutralidad y localidad tras el flujo de 16k tokens: la KL en prosa no relacionada pasa de 0,00020–0,00110 a 0,14–0,57, y la compuerta solo-sujeto abre en el 97 %–99 % de sondas de relaciones no almacenadas para personas almacenadas, con fuga del 93 % del valor almacenado.
- Colapso de sondas de nombre no vistas: el 82,3 % de las sondas de nombre no visto colapsan sobre `pet` (`F10`).
- Fugas persistentes: `F9 cb_rk` reduce las fugas cerradas del 57,3 % al 6,8 %, pero las fugas de nombre permanecen en el 68,3 % y la KL post-`T3` sube a 0,184.
- Riesgo de alucinación en consultas fuera de distribución: la compuerta de familiaridad solo mitiga parcialmente; la memoria puede devolver valores almacenados para relaciones no consultadas.
- Idioma: solo inglés; no hay evaluación multilingüe.
- Licencia MIT declarada por el autor, pero el modelo base Gemma 3 270M está sujeto a los Gemma Terms de Google; verificar compatibilidad antes de uso comercial.
- No apto para producción generalista: es un artefacto de investigación con dependencias de código propio (`code/online_slotdam.py`) y sin integración documentada en servidores de inferencia estándar.
- Sesgos conocidos: no documentados en la información proporcionada, más allá de los derivados del corpus sintético de nombres de dos sílabas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordanrburger/gemma3-270m-continual-memory
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Repositorio GitHub: https://github.com/jordanrburger/onlineslotdam
- Informe técnico: https://github.com/jordanrburger/onlineslotdam/blob/main/docs/technical-report.md
- Space interactivo: https://huggingface.co/spaces/jordanrburger/onlineslotdam-report
- GRACE (paper): https://arxiv.org/abs/2211.11031
- Larimar (paper): https://arxiv.org/abs/2403.11901
- MEMOIR (paper): https://arxiv.org/abs/2506.07899
- SERAC (paper): https://arxiv.org/abs/2206.06520
- Referencias adicionales citadas en la model card: arXiv 2008.02217, arXiv 2202.05262, arXiv 1911.00172, arXiv 2102.11174, arXiv 2301.09785, arXiv 2405.14768, arXiv 2501.00663, arXiv 2503.19786
