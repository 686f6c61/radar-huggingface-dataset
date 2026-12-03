# kaushik-harsh-99/svera-0.8b

## Resumen

Svera 0.8B es un modelo juez especializado en la evaluación de sistemas de generación aumentada por recuperación (RAG). Lo desarrolla kaushik-harsh-99 como un fine-tuning de Qwen/Qwen3.5-0.8B, y su función es recibir una pregunta, una respuesta candidata y las evidencias recuperadas (pasajes de texto, páginas de documento o imágenes) y devolver hasta 28 puntuaciones de rúbrica en un único forward pass: corrección, fidelidad a la evidencia, precisión de citas y anclaje visual, entre otras.

El modelo resuelve un problema concreto de los pipelines RAG en producción: la necesidad de un evaluador barato, rápido y reproducible que puntúe respuestas con criterios múltiples sin depender de un LLM propietario. Con 873 millones de parámetros, ocupa un nicho que los jueces grandes no cubren bien por coste y latencia, y los modelos base pequeños no cubren por falta de calibración.

La relevancia actual viene de su estrategia de entrenamiento: una cabeza de decisión con atención coseno por rúbrica sobre los estados ocultos multimodales, más una calibración por rúbrica seleccionada mediante validación cruzada. Según la model card, iguala a un juez fine-tuneado de 2B con una diferencia de 0,52 puntos porcentuales sobre 62.018 puntuaciones compartidas en 3.000 ejemplos reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-0.8B) con cabeza de decisión de atención coseno por rúbrica y calibración |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrada en entrenamiento; 32.768 tokens de presupuesto en evaluación; el límite incluye tokens visuales |
| Tipos de cuantizacion | no disponible (la model card menciona que los benchmarks usaron el backbone original en 4 bits con LoRA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); incluye carpeta `adapter` con pesos LoRA, cabeza de decisión y mapeos de calibración |

## Arquitectura y entrenamiento

Svera parte del backbone Qwen3.5-0.8B, un transformer multimodal con codificador visual. Sobre los estados ocultos multimodales se añade una cabeza de decisión que aplica una query de atención coseno específica por rúbrica y un readout separado para cada puntuación, de modo que las 28 rúbricas se generan en una sola pasada. El codificador visual permanece congelado durante el entrenamiento.

El fine-tuning se realizó con LoRA de rango 32 y alpha 64 sobre 60.284 ejemplos elegibles del dataset kaushik-harsh-99/RAG-Eval-Decision-FineTuning, durante tres épocas y con 8.192 tokens de entrada. La calibración es un componente diferenciado: un selector escoge, para cada rúbrica, el mapeo de calibración óptimo mediante validación cruzada de cinco pliegues sobre 5.790 ejemplos etiquetados por Gemini, separados del conjunto de entrenamiento. Los pesos del repositorio raíz ya incorporan la actualización LoRA fusionada; la carpeta `adapter` conserva los pesos originales del adaptador, la cabeza de decisión y las calibraciones para cargarlos sobre el backbone Qwen original.

## Capacidades

- Evaluación RAG con hasta 28 puntuaciones de rúbrica en un único forward pass, incluyendo corrección de respuesta, fidelidad (*faithfulness*), precisión de citas y anclaje visual.
- Evaluación multimodal: acepta imágenes como evidencia junto a texto, con soporte de múltiples imágenes en el orden de las evidencias.
- Modo de evaluación selectiva: permite solicitar solo las rúbricas deseadas mediante `--criterion`, o recuperar las 28 por defecto.
- Salida pre-calibración disponible con `--raw` para inspección o recalibración propia.
- Rol de *LLM-as-a-judge* con calibración por rúbrica orientada a la concordancia con un juez de referencia (Gemini Decision 1).
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes; el modelo está diseñado como evaluador de un solo turno.

## Casos de uso

- Monitorización de pipelines RAG en producción: Svera puntúa cada respuesta generada contra la evidencia recuperada y permite detectar regresiones de fidelidad o de precisión de citas sin invocar un LLM propietario por cada muestra.
- Evaluación continua en CI/CD: al caber en una GPU de consumo y devolver las 28 rúbricas en una pasada, puede integrarse como test automático en cada despliegue de un sistema RAG para bloquear cambios que degraden la fidelidad.
- Control de alucinaciones en asistentes documentales: la rúbrica de *faithfulness* compara la respuesta con los pasajes recuperados y señala afirmaciones no respaldadas por la evidencia.
- Evaluación de RAG sobre documentos escaneados o gráficos: con soporte de imágenes como evidencia, permite puntuar respuestas que dependen de tablas, figuras o páginas renderizadas, usando la rúbrica de anclaje visual.
- Construcción de datasets de preferencia y anotación a escala: las puntuaciones calibradas sirven como señal débil para filtrar o priorizar ejemplos antes de una revisión humana, reduciendo el coste de anotación.
- Comparación de variantes de recuperación o de prompting: al ser determinista y barato, permite A/B tests sobre el retriever o el generador midiendo el impacto en cada rúbrica por separado.
- Auditoría de precisión de citas: la rúbrica de *citation accuracy* verifica si las referencias incluidas en la respuesta corresponden realmente a los pasajes recuperados.

## Benchmarks y rendimiento

Resultados publicados en la model card. Las medidas de MAE usan como referencia las puntuaciones de Gemini Decision 1; la fila de MAE sobre puntuaciones compartidas emplea los mismos objetivos en todas las variantes.

| Medida | Qwen3.5-0.8B base | Svera raw | Svera calibrado | Juez 2B previo, calibrado |
|---|---:|---:|---:|---:|
| MAE sobre 27.829 puntuaciones compartidas (menor es mejor) | 34,05 | 20,01 | 14,12 | 13,09 |
| Todas las puntuaciones objetivo dentro de ±15 puntos (mayor es mejor) | 16,5% | 50,8% | 64,8% | 66,7% |
| Ejemplos con salida completa válida | 1.381 / 3.000 | 3.000 / 3.000 | 3.000 / 3.000 | 2.996 / 3.000 |

Datos adicionales de la model card: Svera promedia 13,39 puntos de MAE frente a Gemini Decision 1 en 3.000 ejemplos reservados, frente a 12,87 del juez 2B, una diferencia de 0,52 puntos porcentuales sobre 62.018 puntuaciones devueltas por ambos modelos calibrados. La reducción de MAE respecto al base 0.8B en las puntuaciones compartidas es del 58,5%. El gráfico por rúbrica cubre 27 rúbricas; OCR accuracy no tuvo puntuaciones compartidas por las cuatro variantes. Los benchmarks se ejecutaron con el backbone original en 4 bits con LoRA, por lo que las puntuaciones de los pesos fusionados pueden diferir numéricamente; los dos entrenamientos usaron recetas y hardware distintos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 873 millones de parámetros, en FP16 los pesos ocupan aproximadamente 1,75 GB y en 4 bits alrededor de 0,45 GB, a lo que hay que sumar el codificador visual y el coste de activaciones para contextos de hasta 32.768 tokens.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, el modelo es apto para GPUs de consumo; el autor no publica una lista de GPUs validadas.
- GPU de consumo: por el número de parámetros, cabe en tarjetas con 8 GB o más de VRAM en cuantización de 4 bits; no hay confirmación oficial del autor.
- Despliegue: la model card documenta un script `inference.py` con `requirements.txt` para ejecución local con transformers, incluyendo carga de la cabeza de decisión y las calibraciones. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MAE vs Gemini Decision 1) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Svera 0.8B | 873 M | 8.192 en entrenamiento; 32.768 en evaluación | 13,39 (calibrado) | Apache 2.0 | Hugging Face |
| Juez Qwen3.5-2B-RAG-Decision (previo del mismo autor) | no disponible (2B por nombre) | no disponible | 12,87 (calibrado) | no disponible | Hugging Face |
| Qwen3.5-0.8B base | 873 M (aproximado) | no disponible | 34,05 en puntuaciones compartidas | no disponible | Hugging Face |

No se dispone de datos de otros jueces RAG comparables en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones se calibran contra Gemini Decision 1: la calidad del modelo está acotada por la del juez de referencia, y sus sesgos pueden heredarse.
- Los benchmarks usaron el backbone en 4 bits con LoRA; los pesos fusionados del repositorio pueden producir puntuaciones numéricamente distintas, según advierte el propio autor.
- El contexto de entrada está limitado a 8.192 tokens en entrenamiento (incluyendo tokens visuales); evidencias más largas requieren truncado y pueden degradar la evaluación.
- El modelo está pensado para evaluación de un solo turno; no se documentan capacidades de razonamiento multi-paso, tool calling ni uso como asistente general.
- No se especifican los idiomas soportados; la cobertura multilingüe no está garantizada.
- No hay datos publicados sobre sesgos demográficos o culturales del modelo.
- El modelo no incluye mecanismos propios de detección de incertidumbre más allá de la calibración por rúbrica; las puntuaciones son estimaciones, no verdades de referencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones adicionales que conviene verificar antes de desplegarlo en producción.
- El repositorio tiene un volumen de descargas muy bajo (25 en el momento de la consulta), por lo que la validación por parte de la comunidad es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaushik-harsh-99/svera-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Juez 2B previo del mismo autor: https://huggingface.co/kaushik-harsh-99/Qwen3.5-2B-RAG-Decision
- Dataset de fine-tuning: https://huggingface.co/datasets/kaushik-harsh-99/RAG-Eval-Decision-FineTuning
