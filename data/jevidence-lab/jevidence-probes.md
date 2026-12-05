# jevidence-lab/jevidence-probes

## Resumen

Jevidence-probes es un conjunto de pesos de sondas lineales (linear probes) que acompañan al framework Jevidence, una herramienta de interpretabilidad y atribución de evidencia desarrollada por Andrew Cheng, Jonathan Geuter, David Alvarez-Melis y Adityanarayanan Radhakrishnan. No es un modelo de lenguaje: cada archivo contiene unos cientos de números (entre 256 y 768 pesos) que transforman los mapas de atención de un modelo de decisión en una puntuación de evidencia por unidad de contexto (frase, línea o fila de tabla). El objetivo es responder a la pregunta de qué partes de un contexto largo sustentan realmente la decisión de un modelo, algo crítico en tareas de verificación de afirmaciones, RAG y auditoría de clasificadores.

El repositorio agrupa doce sondas, cada una vinculada a un modelo de decisión concreto y a una revisión fijada: desde modelos pequeños como Qwen3.5-4B o Jeff-1.1-Medium hasta modelos de 27B-31B como Qwen3.6-27B, Gemma-4-31B-it o Jeff-1.1-Large. Cada sonda lee un número distinto de capas y cabezas de atención (entre 8 y 16 capas, entre 128 y 384 cabezas) y promedia una ventana de posiciones previas (K entre 1 y 15). La relevancia actual radica en que ofrece atribución de evidencia ligera y determinista sin necesidad de reentrenar el modelo base ni de ejecutar costosas pasadas de ablación.

La licencia es MIT y los pesos se distribuyen en formato JSON, no en safetensors ni GGUF, porque no son pesos de red neuronal sino vectores de regresión logística. El código de referencia está publicado en GitHub e incluye cargadores para ocho de los doce modelos; los cuatro restantes ("weights only") requieren que el usuario capture la atención por su cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales sobre mapas de atención (regresión sin sesgo, un peso por característica de atención) |
| Parametros totales | Entre 256 y 768 pesos por sonda (según el modelo de decisión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo de decisión subyacente) |
| Tipos de cuantizacion | No aplica (pesos JSON de precisión completa; los modelos base admiten sus propias cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | JSON (un archivo por sonda) |

## Arquitectura y entrenamiento

Cada sonda es un vector theta de 2H dimensiones que puntúa una unidad de contexto j mediante una suma ponderada de características de atención: b_j = [A_T[j,:] | media sobre k=1..K de A_(T-k)[j,:]], y s_j = theta · b_j. A_t[j,h] es la atención desde la posición t del prompt hacia los tokens de la unidad j en la cabeza h; T es la última posición del prompt, H el número de cabezas leídas y K el número de posiciones anteriores promediadas. Las puntuaciones no están normalizadas: solo su orden dentro de una misma pregunta tiene significado.

El entrenamiento de las sondas se describe en el paper arXiv:2611.36493. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO (no aplica a una sonda lineal). La innovación técnica principal es que la atribución se obtiene en una única pasada forward, sin ablaciones ni perturbaciones, y que el resultado es determinista y barato de calcular una vez capturadas las atenciones. Cada sonda está ligada a una revisión concreta del modelo de decisión y al formato de prompt del paper; no es transferible entre modelos.

## Capacidades

- Atribución de evidencia a nivel de unidad (frase, línea o fila de tabla) sobre contextos largos.
- Puntuación de soporte para tareas de verificación de afirmaciones y clasificación con opciones.
- Identificación de las unidades de contexto que más contribuyen a una decisión, ordenadas por puntuación.
- Funciona con doce modelos de decisión distintos, incluidos Qwen3.5-4B, Qwen3.6-27B, Gemma-4-12B-it, Gemma-4-31B-it, Jeff-1.1-Medium, Jeff-1.1-Large, Jeff-1.1-Qwen-4B, Jeff-1.1-Qwen-27B, pplx-decider-flash-v1.3, vllm-sr/d3, basal-omni-1.0-ultra y StartLux-Decision-v1.1-27B-Instant.
- Integración con el paquete Python `jevidence` mediante `Jevidence.load()` y la llamada `jev(question, options, context)`.
- Salida estructurada con decisión, probabilidades, puntuaciones por unidad y método `top(k)` para recuperar las k unidades más relevantes.
- No soporta tool calling, agentes, visión, audio ni generación de texto: no es un modelo generativo.

## Casos de uso

- Verificación de afirmaciones en documentos científicos: dado un resumen o un artículo y una afirmación, la sonda señala las frases concretas (por ejemplo, la línea de resultados con la caída de presión arterial) que sustentan la decisión del clasificador, lo que permite auditar la respuesta.
- Auditoría de pipelines RAG: tras recuperar fragmentos y generar una respuesta, la sonda puntúa qué fragmentos del contexto han influido realmente en la decisión del modelo, ayudando a detectar recuperaciones irrelevantes o distractores.
- Clasificación de documentos con justificación: en tareas de moderación o cumplimiento normativo, la sonda produce una explicación a nivel de línea sobre por qué un documento se clasificó de una manera, sin coste adicional de inferencia.
- Investigación en interpretabilidad: comparación de patrones de atención entre modelos de distintos tamaños (4B frente a 27B) sobre el mismo corpus, usando las sondas preentrenadas para cada uno.
- Evaluación de robustez frente a distractores: inserción de frases señuelo en el contexto y medición de cómo cambia la puntuación de evidencia de las unidades relevantes, útil para estudiar sesgos de atención.
- Análisis de tablas y datos estructurados: puntuación por fila en contextos tabulares, aplicable a verificación de informes financieros o extracción de evidencia en documentos con tablas.
- Docencia y demostraciones: el visor público de ejemplos permite mostrar en vivo cómo un modelo de decisión reparte su atención sobre un contexto, sin infraestructura pesada más allá del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al leaderboard y al dataset de resultados (jevidence-results) para métricas comparativas, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM para las sondas: despreciable (archivos JSON de unos pocos kilobytes).
- VRAM para el modelo de decisión: depende del modelo base. Qwen3.5-4B requiere aproximadamente 9 GB en el ejemplo de la model card; los modelos de 27B-31B requieren del orden de 54-62 GB en FP16 o 16-20 GB en cuantización de 4 bits (estimación, no confirmada en la información disponible).
- GPU recomendadas: RTX 4090 o A100 para modelos de 4B-12B; A100 80 GB o H100 para los de 27B-31B en precisión completa.
- Cabe en GPU de consumo: sí para los modelos de 4B (Qwen3.5-4B, Jeff-1.1-Qwen-4B) y probablemente para los de 12B en cuantización; los de 27B-31B requieren cuantización agresiva o múltiples GPU.
- Opciones de despliegue: el paquete `jevidence` carga el modelo base y captura las atenciones; para servir el modelo de decisión pueden usarse vLLM, TGI o llama.cpp, aunque la captura de atención debe hacerse con el código del modelo o con hooks personalizados.
- Latencia y throughput: no disponibles; la sonda añade un coste marginal (una suma ponderada por unidad) sobre la pasada forward del modelo de decisión.

## Comparativa con modelos similares

| Herramienta | Enfoque | Coste por consulta | Modelos soportados | Licencia |
|---|---|---|---|---|
| Jevidence-probes | Sondas lineales sobre atención | Una pasada forward | 12 modelos (8 con cargador) | MIT |
| Ablación por perturbación (p. ej., leave-one-out) | Eliminar unidades y medir cambio en la salida | N pasadas forward (N = unidades) | Cualquiera | Depende de la implementación |
| Attention rollout / attention flow | Propagación de atención entre capas | Una pasada forward | Cualquiera con atención accesible | Generalmente MIT o Apache-2.0 |
| SHAP sobre embeddings | Valores de Shapley aproximados | Múltiples pasadas | Cualquiera | MIT |

La ventaja diferencial de Jevidence es que la atribución es determinista, de coste constante y validada contra un benchmark propio, mientras que las alternativas por perturbación son más caras y las de rollout no están calibradas contra decisiones concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas por sí mismo y no debe usarse como tal.
- Las puntuaciones no están normalizadas; solo el orden relativo dentro de una misma pregunta es interpretable, no la magnitud absoluta ni comparaciones entre preguntas.
- Cada sonda está ligada a una revisión concreta del modelo de decisión y al formato de prompt del paper; no se transfiere a otros modelos ni a otras revisiones.
- Cuatro sondas (pplx-decider-flash-v1.3, vllm-sr/d3, basal-omni-1.0-ultra, StartLux-Decision-v1.1-27B-Instant) se distribuyen solo como pesos: el código liberado no incluye cargador y el usuario debe capturar la atención por su cuenta.
- Solo soporta inglés; el rendimiento en otros idiomas no está documentado.
- La atribución se basa en la atención, que no es necesariamente causal: una unidad con puntuación alta puede reflejar correlación con la decisión y no una dependencia causal real.
- Riesgo de alucinación de atribución: si el modelo de decisión acierta por razones espurias, la sonda puede señalar evidencia irrelevante con puntuaciones altas.
- Licencia MIT permite uso comercial, pero los modelos de decisión subyacentes tienen sus propias licencias (por ejemplo, Gemma y Qwen tienen términos específicos) que deben revisarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema joven, sin validación independiente publicada más allá del paper.

## Enlaces

- Hugging Face: https://huggingface.co/jevidence-lab/jevidence-probes
- Paper: https://arxiv.org/abs/2611.36493
- Código: https://github.com/andrewncheng/jevidence
- Leaderboard: https://huggingface.co/spaces/jeff-lab/jevidence-leaderboard
- Ejemplos: https://huggingface.co/spaces/jeff-lab/jevidence-viewer
- Datos: https://huggingface.co/datasets/jeff-lab/jevidence-data
- Resultados: https://huggingface.co/datasets/jeff-lab/jevidence-results
- Modelo Jeff-1.1-Large: https://huggingface.co/jgeuter/Jeff-1.1-Large
- Modelo Jeff-1.1-Medium: https://huggingface.co/jgeuter/Jeff-1.1-Medium
- Modelo Jeff-1.1-Qwen-27B: https://huggingface.co/jgeuter/Jeff-1.1-Qwen-27B
- Modelo Jeff-1.1-Qwen-4B: https://huggingface.co/jgeuter/Jeff-1.1-Qwen-4B
- Modelo Gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
- Modelo Gemma-4-12B-it: https://huggingface.co/google/gemma-4-12B-it
- Modelo Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo pplx-decider-flash-v1.3: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Modelo vllm-sr/d3: https://huggingface.co/vllm-sr/d3
- Modelo basal-omni-1.0-ultra: https://huggingface.co/Remek/basal-omni-1.0-ultra
- Modelo StartLux-Decision-v1.1-27B-Instant: https://huggingface.co/startlux-models/StartLux-Decision-v1.1-27B-Instant
