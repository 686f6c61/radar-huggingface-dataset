# jasperan/agent-router

## Resumen

agent-router es un modelo de clasificación de texto basado en BERT, desarrollado por jasperan, que actúa como enrutador de peticiones de programación hacia distintos modelos de lenguaje. A partir de una petición de código, predice su dificultad, su pendiente de mejora con la capacidad del modelo y una distribución sobre 13 tipos de trabajo, lo que permite estimar la probabilidad de éxito de cada modelo candidato y, combinado con precios, elegir el más adecuado.

Se trata de un modelo pequeño (22,7 millones de parámetros) derivado de `cross-encoder/ms-marco-MiniLM-L6-v2`, que no realiza ninguna llamada generativa y puede evaluar cualquier número de candidatos en una sola pasada. Su relevancia actual radica en que ofrece una alternativa barata y de baja latencia (16–32 ms p95 en CPU) a los enrutadores basados en LLM para sistemas de agentes de código que necesitan decidir entre modelos de distinto coste y capacidad.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en ONNX (int8, 23 MB) y safetensors, y está entrenado casi exclusivamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (cross-encoder derivado de `cross-encoder/ms-marco-MiniLM-L6-v2`) |
| Parametros totales | 22.718.991 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | int8 (ONNX), precision completa (safetensors) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_int8.onnx`), safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder BERT de 22,7 millones de parámetros que recibe una única entrada de texto construida mediante la función `agent_router.views.turn_view`: la petición más reciente primero (las largas se recortan al inicio y al final), seguida de `| before:` y hasta tres peticiones anteriores. La salida son tres componentes: `difficulty`, `slope` y `kinds` (distribución sobre 13 tipos de trabajo). Con un perfil de habilidades del candidato (logits por tipo de trabajo), la probabilidad de éxito se calcula mediante una función sigmoide calibrada con los parámetros `a` y `b` de `router.json`. El modelo nunca ve los nombres de los candidatos.

El entrenamiento se realizó con 4,35 millones de pares (tarea, modelo) procedentes de 139.697 tareas, con mayor peso para código. Cada candidato se describió con habilidades estimadas a partir de otros problemas, en la mitad de los casos con solo 8, 32 o 128 resultados, simulando un modelo nuevo. Un tercio de los turnos se leyó solo como frase inicial, y 36.032 asuntos de commit (CommitPackFT, MIT) y preguntas (Dolly, CC-BY-SA-3.0) enseñaron el tipo de trabajo sin resultado asociado. Los modelos Kimi, MiniMax y Grok se excluyeron de los pares, de la selección de modelo y de la calibración. El dataset está disponible en `jasperan/agent-router-decisions`.

## Capacidades

- Clasificación de peticiones de programación en 13 tipos de trabajo.
- Predicción de dificultad y de la pendiente de mejora según la capacidad del modelo.
- Estimación de probabilidad de éxito por candidato combinando la salida con un perfil de habilidades.
- Selección de modelo considerando precios de entrada y salida.
- Evaluación de cualquier número de candidatos en una sola pasada, sin llamada generativa.
- Incluye `profiles.json` con habilidades de 425 configuraciones de modelo (0–99) y `anchors.json` con tareas de dificultad conocida para situar modelos sin perfil.
- Soporte de `text-embeddings-inference` y endpoints compatibles.
- Capacidad multilingüe limitada: entrenado casi exclusivamente en inglés.

## Casos de uso

- Enrutamiento de peticiones en pipelines de agentes de código: el modelo recibe la petición del usuario y la salida de `router.decide` elige entre modelos como gpt-5 y gpt-5-nano según dificultad y precio, reduciendo coste en tareas sencillas.
- Control de costes en producción: al combinar la probabilidad de éxito con precios de entrada y salida, permite fijar umbrales de calidad y derivar peticiones simples a modelos baratos.
- Moderación de carga entre modelos: con 16–32 ms p95 en CPU, puede ejecutarse en la ruta crítica de cada petición sin añadir latencia apreciable.
- Evaluación de nuevos modelos: `anchors.json` permite situar un modelo sin perfil previo usando tareas de dificultad conocida.
- Enrutamiento en sistemas multi-agente: como hermano de `jasperan/tool-output-reranker` (que decide qué leer), agent-router decide qué modelo debe leer, integrándose en un flujo de dos etapas.
- Análisis offline de cargas de trabajo: clasificar un histórico de peticiones para entender la distribución de tipos de trabajo y dimensionar la flota de modelos.
- Despliegue en sombra para validar políticas de enrutamiento antes de activarlas en producción.

## Benchmarks y rendimiento

Resultados en repositorios y problemas reservados. El lift se mide en puntos de éxito sobre modelos fijos alternados elegidos de antemano.

| Pool | Tareas | Lift [95%] |
|---|---:|---:|
| Mixed workload | 185 | 0.0 [−2.6, +4.0] |
| CodeRouterBench, fair parts | 563 | +1.4 [+0.1, +2.4] |
| LiveCodeBench | 90 | +0.7 [−0.1, +1.7] |
| Agent requests (Weflayr) | 110 | +0.8 [−0.6, +2.1] |
| SWE-smith | 790 | 0.0 [−0.9, +0.5] |
| SWE-bench Verified, SWE-Router runs | 268 | −1.0 [−3.3, +0.6] |
| SWE-bench Verified, official runs | 269 | +2.0 [+1.1, +2.6] |
| SWE-bench Multilingual | 181 | −1.5 [−3.5, +0.4] |
| SWE-bench Pro | 99 | −0.3 [−1.0, +0.5] |
| RouteMatrix repair, external | 89 | 0.0 [−2.3, +2.2] |
| RouteMatrix terminal, external | 40 | +0.8 [−2.4, +14.1] |
| HarnessTax, Claude Code, external | 19 | 0.0 [−6.7, +2.5] |
| HarnessTax, Codex, external | 19 | −1.3 [−6.6, +1.3] |

Notas del autor: en SWE-bench Verified (official runs) el lift es −4,0 frente a modelos elegidos con hindsight; SWE-bench Pro cubre solo dos repositorios. En la carga mixta, sus elecciones superan en 6 a 10 puntos a la misma mezcla de modelos repartida al azar. Sobre texto largo de benchmark es solo ligeramente mejor que un modelo bag-of-words. De 200 peticiones escritas como las escribe la gente, reconoce el tipo de trabajo en 117, y en 70 de las 90 sobre un código existente; las funciones pequeñas aisladas (2 de 20) y las peticiones de cuenta (5 de 20) se leen mal en su mayoría. El modelo de 8 bits eligió el mismo candidato que precisión completa en el 99,3–100 % de 600 turnos dentro del rango de precios distribuido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo int8 ocupa 23 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU con 4 hilos ocupados (p95 de 16–32 ms).
- Cabe en cualquier GPU consumer (RTX 4090, etc.) y en CPU de servidor sin acelerador.
- Opciones de despliegue: ONNX Runtime (dependencia declarada), `text-embeddings-inference` y endpoints compatibles; el paquete se instala con `pip install numpy onnxruntime 'tokenizers<1'`.
- Latencia y throughput: p95 de 16–32 ms en 4 hilos de CPU ocupados; no se han publicado cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jasperan/agent-router | 22,7 M | 256 tokens | Enrutamiento de modelos para código | Apache 2.0 | Hugging Face (ONNX + safetensors) |
| jasperan/tool-output-reranker | no disponible | no disponible | Selección de salida de herramienta | no disponible | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L6-v2 | no disponible | no disponible | Reranking de recuperación | no disponible | Hugging Face (modelo base) |
| Enrutadores basados en LLM | miles de millones | variable | Enrutamiento de modelos | variable | variable |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los tipos `terminal`, `data_science`, `code_reasoning` y `test_writing` no tenían datos de entrenamiento utilizables; los perfiles recurren a la habilidad global en esos casos.
- Los perfiles describen los modelos tal como estaban cuando otros los evaluaron; los modelos alojados cambian con el tiempo.
- El esfuerzo medio perdió 5,4 puntos en la carga mixta, no los 2 que pretende.
- El rendimiento frente a modelos fijos alternados es aproximadamente parejo en la mayoría de pools reservados y solo superior en dos de trece; no distingue dos reparaciones de repositorio entre sí.
- Entrenado casi exclusivamente en inglés; el soporte multilingüe es limitado.
- Reconocimiento pobre de funciones pequeñas aisladas y de peticiones de cuenta.
- Algunas fuentes de entrenamiento no declaran licencia; su texto no se redistribuye en el repositorio ni en el dataset.
- El autor recomienda usarlo primero en modo sombra antes de activarlo en producción.
- El formato de entrada debe construirse con `agent_router.views.turn_view`; otro formato produce puntuaciones distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/agent-router
- Modelo hermano (reranker): https://huggingface.co/jasperan/tool-output-reranker
- Dataset de decisiones: https://huggingface.co/datasets/jasperan/agent-router-decisions
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- CommitPackFT: https://huggingface.co/datasets/bigcode/commitpackft
- Dolly: https://huggingface.co/datasets/databricks/databricks-dolly-15k
