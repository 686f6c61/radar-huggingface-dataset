# itsalissonsilva/ForecastGemma-Interp

## Resumen

ForecastGemma-Interp es un adaptador LoRA sobre el modelo base google/gemma-3-1b-it, desarrollado por el usuario itsalissonsilva y publicado en Hugging Face. No es un modelo de lenguaje generalista, sino un artefacto de investigación diseñado para estudiar cómo el ajuste fino altera las estimaciones de probabilidad de un LLM en tareas de previsión binaria (forecasting). Dado un enunciado con fecha, criterio de resolución, información de contexto y una probabilidad de mercado congelada, el adaptador devuelve una probabilidad calibrada, una lectura binaria cruda y la masa de probabilidad asignada a los dos tokens de respuesta (sí/no).

El modelo resuelve un problema concreto de interpretabilidad: permitir comparaciones reproducibles entre el modelo base, el adaptador entrenado y controles de eliminación de capas sobre las mismas preguntas. Su relevancia es metodológica, no de producto: sirve para construir cuadernos de revisión de previsiones y experimentos de interpretabilidad controlados. Con 1B parámetros en el modelo base y un adaptador LoRA de rango 16, el artefacto es muy ligero (repo de 0,1 GB) y está pensado para ejecutarse en GPU de consumo.

La arquitectura subyacente es la de Gemma 3 1B instruct (transformer decoder-only), sobre la que se aplica un adaptador PEFT. El entrenamiento se realizó sobre preguntas binarias del dataset ForecastBench, con datos congelados antes de cada fecha límite de previsión. El autor advierte explícitamente que el prior de mercado supera al modelo en la métrica principal, por lo que la aplicación soportada es el estudio del comportamiento de previsión, no la sustitución de un mercado de predicción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B) con adaptador LoRA sobre proyecciones Q/V |
| Parametros totales | 1B en el modelo base; adaptador LoRA de rango 16 (alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el helper soporta CPU float32 y GPU bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma (términos de licencia de Google Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-1b-it (revisión base `dcc83ea841ab6100d6b47a070329e1ba4cf78752`). El LoRA apunta a las proyecciones Q y V, con rango 16 y alpha 32, learning rate 1e-4, batch size 4, tres épocas y una sola semilla. La época 2 fue seleccionada por log score de validación. Los pesos raíz del repositorio corresponden a este adaptador entrenado con preguntas reales.

Los datos provienen del dataset ForecastBench, con texto de preguntas, criterios, contexto y priors de mercado congelados a partir de commits anteriores a cada fecha límite. Las fuentes son Manifold, Metaculus y Polymarket, y solo se seleccionaron preguntas binarias con resultado resuelto antes del corte declarado. Los plazos de entrenamiento abarcan de marzo a diciembre de 2025, la validación de enero a marzo de 2026 y el test el 7 de junio, 2 de agosto y 13 de septiembre de 2026. La calibración y la selección de época usan subconjuntos de validación disjuntos (55 y 56 preguntas). El adaptador aplica temperatura 2.0 con sesgo cero.

La innovación técnica principal es la interfaz de lectura de dos tokens: en lugar de usar `generate()`, el helper `forecast.py` extrae la masa de probabilidad asignada a los tokens de respuesta sí/no, lo que permite comparaciones directas entre condiciones. El autor incluye además controles de adaptadores entrenados con el mismo esquema (LoRA con resultados barajados y LoRA solo de formato), lo que permite aislar el efecto del aprendizaje real frente al mero ajuste de formato.

## Capacidades

- Previsión binaria calibrada: devuelve una probabilidad calibrada para preguntas sí/no con fecha y criterio de resolución.
- Lectura interpretable: expone la probabilidad cruda y la masa asignada a los dos tokens de respuesta.
- Comparación controlada: permite contrastar modelo base, adaptador entrenado y controles de eliminación de capas sobre las mismas preguntas.
- Análisis de intervención: incluye datos de cinco intensidades de adaptador, 26 eliminaciones individuales de capas y 27 comparaciones de estados ocultos sobre 64 prompts fijos.
- Ejecución ligera: inferencia en GPU con bfloat16 y SDPA, y soporte de CPU float32 mediante el helper.
- No soporta tool calling, agentes, visión, audio ni modo thinking de forma declarada.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Cuaderno de revisión de previsiones: un analista introduce una pregunta con fecha límite, criterio de resolución, contexto verificado y un prior de mercado; el modelo devuelve su probabilidad calibrada junto al prior para comparación documentada.
- Investigación de interpretabilidad: comparar la misma pregunta bajo el modelo base, el adaptador entrenado y las eliminaciones de capas para estudiar qué componentes del adaptador influyen en la estimación.
- Auditoría de calibración: usar el conjunto de 256 preguntas de test y las métricas Brier y log score para evaluar si un cambio de ajuste mejora la calibración frente a controles.
- Docencia y reproducibilidad: construir un cuaderno reproducible que fije revisiones y fechas de congelación para que los resultados sean verificables por terceros.
- Estudio de sesgos de formato: emplear el control "format-only LoRA" para medir cuánto de la mejora aparente se debe solo al formato de salida y no al contenido.
- Evaluación comparativa de modelos: usar el baseline congelado de Qwen3.5-9B incluido en `qwen_evaluation/` para contrastar el comportamiento de un modelo mayor con el adaptador sobre Gemma 1B.

## Benchmarks y rendimiento

Los resultados declarados por el autor usan las mismas 256 preguntas de test. Menor Brier y log score es mejor.

| Condición | Brier | Log score |
|---|---:|---:|
| Prior de mercado congelado | 0.10156 | 0.32981 |
| Baseline Qwen3.5-9B congelado, crudo | 0.15076 | 0.48045 |
| Baseline Qwen3.5-9B congelado, calibrado | 0.15770 | 0.50338 |
| Gemma adaptado, calibrado | 0.15833 | 0.49507 |
| Gemma adaptado, crudo | 0.18742 | 0.77451 |
| LoRA con resultados barajados, calibrado | 0.25231 | 0.70700 |
| LoRA solo de formato, calibrado | 0.26655 | 0.81282 |
| Gemma base, calibrado | 0.29587 | 0.96210 |
| Gemma base, crudo | 0.37522 | 2.98300 |

El autor señala que la comparación con Qwen3.5-9B no establece una diferencia significativa entre ambos modelos y que ambos quedan por detrás del prior de mercado. El model-index de la model card no declara resultados adicionales.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1B parámetros en bfloat16 requiere aproximadamente 2 GB de VRAM; el adaptador LoRA añade una fracción mínima. El repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor reportó evaluación en GPU con bfloat16 y SDPA.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: PEFT con Transformers y Accelerate (entorno de reproducción: PyTorch 2.6.0, Transformers 4.57.1, PEFT 0.17.1, Accelerate 1.10.1, SentencePiece 0.2.1). No se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El helper soporta CPU float32, pero el resultado de paridad reportado se obtuvo en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Brier (test 256) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ForecastGemma-Interp (adaptador sobre Gemma 3 1B) | 1B + LoRA | No disponible | 0.15833 (calibrado) | Gemma | Hugging Face, PEFT |
| Qwen3.5-9B (baseline congelado en el repo) | 9B | No disponible | 0.15076 (crudo) | No disponible en la ficha | Incluido como baseline de evaluación |
| Gemma 3 1B base | 1B | No disponible | 0.29587 (calibrado) | Gemma | Hugging Face |

La comparación con Qwen3.5-9B es la única disponible y el propio autor advierte que no establece una diferencia significativa. No se dispone de comparativas con otros adaptadores de forecasting en la información proporcionada.

## Limitaciones y advertencias

- El prior de mercado supera al modelo en Brier (0.10156 frente a 0.15833) y en log score (0.32981 frente a 0.49507); el modelo no sustituye a un mercado de predicción.
- El helper no realiza recuperación, verificación de hechos ni control de fechas; el usuario debe aportar información genuinamente contemporánea.
- La salida de `generate()` no es la interfaz de probabilidad evaluada; usar la lectura de dos tokens del helper.
- El análisis de interpretabilidad consiste en intervenciones reales sobre las contribuciones del adaptador, no en circuitos descubiertos ni etiquetas semánticas de características.
- El análisis de seguimiento usó un conjunto de test ya abierto y no seleccionó ni reentrenó el checkpoint publicado; eliminar algunas capas mejora la puntuación de test de este checkpoint, pero los pesos publicados conservan el adaptador completo seleccionado por validación.
- Las preguntas relacionadas pueden estar correlacionadas; los IDs son disjuntos pero los eventos no necesariamente.
- El modelo solo declara inglés; no hay soporte multilingüe verificado.
- La licencia Gemma impone términos de uso de Google; deben revisarse para uso comercial.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el modelo está pensado para investigación, no para producción.
- No se declaran capacidades de tool calling, agentes, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsalissonsilva/ForecastGemma-Interp
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset ForecastBench: https://github.com/forecastingresearch/forecastbench-datasets
- Helper de inferencia: `forecast.py` (incluido en el repositorio del modelo)
- Datos y código de preparación: `forecastbench_2026_data/` (incluido en el repositorio)
- Análisis de interpretabilidad: `forecastbench_analysis/analysis.json` (incluido en el repositorio)
- Baseline de evaluación: `qwen_evaluation/` (incluido en el repositorio)
