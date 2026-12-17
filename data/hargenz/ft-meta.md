# HargenZ/ft-meta

## Resumen

`ft-meta` es un ajuste fino (fine-tuning) del modelo base `meta-models/Muse-Glimmer-30B`, desarrollado por el usuario HargenZ para la competición White Circle Halo (pista `ft-meta`). El modelo está especializado en una tarea muy concreta: dado el protocolo de un ensayo clínico registrado y una pregunta sobre uno de sus endpoints, asigna una probabilidad a cada posible resultado antes de que se publiquen los datos reales. La evaluación se realiza leyendo las probabilidades next-token de las letras de opción en órdenes cíclicos y reescalando la confianza con una temperatura ajustada sobre ensayos de validación de 2025 (`fits.json`).

El modelo parte de un backbone de aproximadamente 29.776 millones de parámetros (29,78B) con arquitectura de tipo transformer, ajustado mediante LoRA (rango 32, escalado 64) sobre 364 proyecciones de atención y feedforward, con fusión de actualizaciones entre etapas. El entrenamiento se ejecutó en ocho GPU NVIDIA H100 de 80 GB en unos 50 minutos para la ruta seleccionada de dos etapas (SFT + entrenamiento de preferencias offline). Su relevancia radica en que demuestra una aplicación de forecasting clínico retrospectivo con métricas verificadas en conjuntos de 2026, aunque sus propios autores advierten de que no tiene uso clínico validado.

La ficha se basa únicamente en los metadatos del Hub y en la model card proporcionada; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `meta-models/Muse-Glimmer-30B`); detalles internos de atención no disponibles |
| Parametros totales | 29.776.626.688 (≈29,78B), según metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 59,6 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `meta-models/Muse-Glimmer-30B` (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`), con arquitectura de tipo transformer. El ajuste se hizo con adaptación de bajo rango (LoRA, rango 32, escalado 64) sobre 364 proyecciones de atención y feedforward, fusionando las actualizaciones entre etapas. El checkpoint seleccionado es `offline/merged`, marcado con `release_eligible: true` y `final_review: true`.

El recetario de entrenamiento consta de dos etapas offline más ejecuciones online separadas de White Circle RL:

1. **SFT**: 8.010 ejemplos ponderados previos al corte (pre-cutoff).
2. **Entrenamiento de preferencias offline (`offline/merged`)**: 800 pares de respuestas a lo largo de 100 actualizaciones, seleccionado mediante validación sobre ensayos de Development 2025.
3. **Ejecuciones online de White Circle RL**: 2.400 pronósticos clínicos muestreados sobre `ft-meta`, repartidos en ronda 1 (1.200 revisiones, 27 actualizaciones) y ronda 2 (1.200 revisiones, 38 actualizaciones; export SHA-256 `c3253d44b947`). La ronda 2 cambió 91 de 300 conjuntos argmax (65 disjuntos). Se excluyeron 1.112 llamadas erróneas en lugar de sustituirlas por un evaluador local. Estas ejecuciones online son distintas de `offline/merged`.

El entrenamiento se ejecutó en ocho NVIDIA H100 80GB (49,98 minutos para la ruta seleccionada de dos etapas). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con foco en pronóstico de resultados de ensayos clínicos a partir de protocolos registrados.
- Asignación de probabilidades a opciones de respuesta mediante lectura de probabilidades next-token de las letras de opción en órdenes cíclicos, con reescalado de temperatura ajustada (`fits.json`).
- Razonamiento orientado a preguntas de endpoints clínicos (predicción binaria y multiclase).
- Capacidades generales heredadas del modelo base, evaluadas en el conjunto de habilidades generales: GSM8K, BFCL (function calling), IFEval y MMLU-Pro (ver benchmarks).
- Soporte de conversación multi-turno (`conversational` en los tags del Hub).
- No se documentan capacidades de visión, audio, tool calling específico ni modo de razonamiento explícito más allá de lo heredado del modelo base.

## Casos de uso

- **Investigación retrospectiva en ensayos clínicos**: dado un protocolo registrado y una pregunta sobre un endpoint, el modelo devuelve probabilidades por opción que pueden compararse con los resultados reales publicados, permitiendo estudiar la calibración de predicciones antes del desenlace.
- **Análisis de probabilidad de éxito de endpoints binarios**: en endpoints dicotómicos (por ejemplo, alcanzar significación estadística), el modelo produce una distribución de probabilidad útil para priorizar qué ensayos revisar manualmente en un pipeline de investigación.
- **Evaluación comparativa de modelos de forecasting clínico**: sirve como referencia de ajuste fino sobre un backbone de ~30B para medir la ganancia de SFT + preferencias offline frente al modelo base (documentada en +7,55 puntos de accuracy en el conjunto de 773 preguntas).
- **Generación de conjuntos de datos etiquetados para validación**: las probabilidades por opción y los argmax generados pueden usarse para construir datasets de auditoría de pronósticos clínicos, siempre con fines de investigación retrospectiva.
- **Estudio de calibración y temperatura**: el archivo `fits.json` y el procedimiento de reescalado permiten reproducir y analizar la calibración del modelo sobre nuevos lotes de ensayos.
- **Benchmarking de habilidades generales tras fine-tuning**: el modelo puede emplearse para medir el impacto del ajuste especializado en tareas generales (GSM8K, BFCL, IFEval, MMLU-Pro) en un backbone de ~30B.
- **Auditoría de solapamiento train-test**: el modelo y su receta sirven como caso de estudio de metodología de evaluación (auditoría de hashing completo sobre 33.233 filas de entrenamiento y 1.630 de evaluación, con 0% de solapamiento exacto).

## Benchmarks y rendimiento

Resultados verificados en 2026 sobre el checkpoint `offline/merged`:

| Conjunto | Métrica | Base | Fine-tuned | Diferencia | Referencia externa |
|---|---|---|---|---|---|
| Pooled 773 preguntas held-out 2026 (274 ensayos, 3 semillas) | Accuracy | 70,63% | 78,18% | +7,55 pp (IC 95%: +1,79 a +13,37) | GPT-6.3-Astra: 80,34% (`xhigh`), 82,41% (`max`) |
| Summer 2026 binario (268 preguntas, 103 ensayos) | Macro-F1 | 58,63% | 77,98% | +19,35 pp (IC 95%: +9,70 a +28,61); Brier 0,2393 → 0,1610 | GPT-6.3-Astra `xhigh`: 77,49% (+0,50 pp, IC −6,44 a +6,56) |
| Fall 2026 binario (436 preguntas, 141 ensayos) | Macro-F1 | 58,67% | 73,72% | +15,05 pp | No disponible |
| Habilidades generales (400 preguntas, prompts idénticos) | GSM8K | 94,33% | 89,00% | −5,33 pp | No disponible |
| Habilidades generales | BFCL | 89,58% | 85,83% | −3,75 pp | No disponible |
| Habilidades generales | IFEval | 86,25% | 81,67% | −4,58 pp | No disponible |
| Habilidades generales | MMLU-Pro | 26,19% | 50,71% | +24,52 pp | No disponible |
| Agregado 400 preguntas | Media | 67,92% | 73,50% | +5,58 pp | No disponible |

Auditoría de solapamiento train-test: hashing completo sobre 33.233 filas de entrenamiento y 1.630 de evaluación (0% truncadas) con 0 solapamientos exactos de prompt, protocolo, NCT ID y grupo de alias. Repeticiones de ejecución cambiaron las puntuaciones de una semilla hasta 0,26 pp.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. Como referencia orientativa para un modelo de ~29,78B parámetros en precisión completa (16 bits), se requerirían aproximadamente 60 GB de VRAM solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, en torno a 30 GB; en 4 bits, en torno a 15-18 GB. Estos valores son estimaciones generales, no publicadas por el autor.
- **GPU recomendadas**: el autor documenta entrenamiento en NVIDIA H100 80GB (ocho GPU para entrenamiento). Para inferencia a 16 bits se necesitaría al menos una H100 80GB o A100 80GB; con cuantización podría caber en GPU de 24 GB (RTX 4090) o 48 GB.
- **Cabe en consumer GPU**: no confirmado por el autor; con cuantización 4-bit podría ser viable en RTX 4090 (24 GB), pero no hay datos publicados de latencia ni throughput.
- **Opciones de despliegue**: no disponibles en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El repo contiene pesos en safetensors, compatibles con frameworks estándar de Hugging Face.
- **Latencia y throughput**: no disponibles. El autor solo indica tiempos de evaluación: cada semilla fine-tuned terminó en 105-119 s tras 138-143 s de setup en dos H100, con un límite de 7.100 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (773 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `HargenZ/ft-meta` | ~29,78B | No disponible | 78,18% accuracy (held-out 2026) | Apache 2.0 | Hugging Face (51 descargas, 0 likes) |
| `meta-models/Muse-Glimmer-30B` (base) | ~29,78B (según base del fine-tune) | No disponible | 70,63% accuracy (mismo conjunto) | Apache 2.0 | Hugging Face (modelo base) |
| GPT-6.3-Astra (`xhigh`/`max`) | No disponible | No disponible | 80,34% (`xhigh`) / 82,41% (`max`) | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (forecasting clínico) en la documentación proporcionada.

## Limitaciones y advertencias

- **Uso clínico no validado**: el autor indica explícitamente que los pronósticos son solo para investigación retrospectiva y no tienen uso clínico validado.
- **Idioma**: el modelo solo está documentado para inglés (`en`); no hay evidencia de rendimiento multilingüe.
- **Degradación en habilidades generales**: tres de cuatro tareas generales empeoraron tras el fine-tuning (GSM8K −5,33 pp, BFCL −3,75 pp, IFEval −4,58 pp), lo que sugiere pérdida de capacidades generales por el ajuste especializado.
- **Riesgo de alucinación**: no se documenta una evaluación específica de alucinación; como modelo de lenguaje generativo, existe riesgo en la interpretación de protocolos clínicos.
- **Contexto**: la longitud de contexto no está documentada, lo que limita saber si protocolos extensos caben en una sola pasada.
- **Licencia**: Apache 2.0 permite uso comercial, pero la advertencia de "solo investigación retrospectiva" debe respetarse en cualquier despliegue.
- **Variabilidad de evaluación**: repeticiones de ejecución cambiaron puntuaciones de una semilla hasta 0,26 pp; las métricas tienen intervalos de confianza amplios en algunos conjuntos (por ejemplo, IC de −6,44 a +6,56 en la comparación con GPT-6.3-Astra en Summer 2026).
- **Métricas de descarga muy bajas**: 51 descargas y 0 likes en el Hub, lo que sugiere poca validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/HargenZ/ft-meta
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Writeup de la competición: https://huggingface.co/spaces/HargenZ/whitecircle-halo-1-3-submission
- Explorer: https://hargen-halo-showcase.lovable.app/
- Fork de código: https://github.com/hgnzheng/halo
- Hilo de lanzamiento: https://x.com/yzheng0vg/status/2132359814957461661
- Framework de entrenamiento Halo: https://github.com/whitecircle/halo
