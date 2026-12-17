# devabuilds/forge-4B-E2.1

## Resumen

Forge 4B E2.1 es un modelo especializado en toma de decisiones desarrollado por devabuilds. Se trata de un checkpoint derivado de Torchcast Decision 4B (torchcast-ai/torchcast-decision-4b) en el que el decodificador permanece congelado y se sustituye únicamente la cabeza de lectura (readout) mediante un post-entrenamiento supervisado. El modelo no genera texto libre: su función es puntuar un menú de opciones, una decisión binaria (sí/no) o una escala ordinal frente a un texto de estado proporcionado por el usuario.

Con 3.993.859.072 parámetros de decodificador y embeddings (más 17.580 valores de readout y tres multiplicadores de confianza ajustados, hasta un total de 3.993.876.655 parámetros almacenados), el modelo emplea una arquitectura híbrida de capas de atención completa bidireccional y capas de atención lineal direccional. Cada ventana de inferencia admite hasta 16.384 tokens de entrada y puede evaluar hasta 26 opciones por pasada; los menús más grandes se procesan mediante ventanas solapadas que retienen el inicio y el final del prompt.

Su relevancia radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para tareas de clasificación de decisiones estructuradas (enrutamiento de acciones, evaluación de políticas, puntuación de opciones), sin necesidad de un modelo generativo completo. No obstante, carece de puntuación independiente en leaderboards en el momento de su publicación y su exposición durante el preentrenamiento es incompletamente conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas de atención completa bidireccional y capas de atención lineal direccional; decodificador congelado con readout post-entrenado |
| Parametros totales | 3.993.876.655 almacenados (3.993.859.072 de decodificador y embeddings + 17.580 de readout + 3 multiplicadores de confianza) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens por ventana; ventanas solapadas para menús de más de 26 opciones |
| Tipos de cuantizacion | BF16 (por defecto); FP8 E4M3 con escalado dinámico opcional en bloques feed-forward intermedios |
| Idiomas soportados | Multilingüe (etiqueta del Hub); idiomas concretos no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,0 GB) |

## Arquitectura y entrenamiento

El modelo conserva los 32 bloques del decodificador de Torchcast Decision 4B y sustituye la cabeza de salida por un readout entrenado específicamente para tareas de decisión. La arquitectura combina capas de atención completa bidireccional con capas de atención lineal direccional, lo que permite procesar ventanas de hasta 16.384 tokens. El vocabulario mantiene los 248.320 IDs de token; las 137.728 filas más frecuentes son densas y las 110.592 restantes usan un diccionario de vectores de cuatro dimensiones. El inventario de parámetros incluye índices enteros.

El entrenamiento del readout se realizó con el decodificador congelado: tres ajustes con semilla vieron las mismas 32.768 decisiones procedentes de 22.118 grupos durante seis épocas. Las predicciones de opción múltiple usan diferencias entre pares de opciones aprendidas del último token en las profundidades 16, 20, 24, 26, 28, 30, 31 y 32; las predicciones binarias y ordinales usan puntuaciones de la capa final. Las tres estimaciones se promedian en espacio logit. Las variantes de readout y los multiplicadores de confianza se seleccionaron sobre 2.712 grupos de desarrollo separados. La cabeza recibe el tipo de decisión, el tamaño del menú, el recuento de tokens y la evidencia del decodificador, sin búsqueda por idioma ni por fuente.

La mezcla de entrenamiento incluye cambios de estado sintéticos, instrucciones editadas, decisiones escritas filtradas y particiones de entrenamiento de MASSIVE, Mintaka, Aya, UltraFeedback cleaned, When2Call y Amazon Shopping Queries. Las alternativas construidas y las etiquetas de preferencia pueden ser ambiguas.

## Capacidades

- Puntuación de menús de opciones (hasta 26 opciones por pasada; menús mayores mediante ventanas solapadas).
- Decisiones binarias (sí/no) con probabilidad reportada.
- Puntuación en escalas ordinales.
- Salida de probabilidades (`probs`) y de pronóstico nativo (`forecast`) en espacio logit sin proyectar.
- Política binaria por defecto: si una respuesta es más probable, su probabilidad reportada es al menos 0,801; un empate exacto se mantiene en 0,5.
- Modo de estimación de probabilidad mediante `load(commit=False)`, el campo `forecast` o `Forge().forecast(row)`.
- Procesamiento independiente por solicitud (sin estado entre peticiones).
- Soporte multilingüe (etiqueta del Hub; idiomas concretos no disponibles).
- Sin generación de texto libre, sin visión, sin herramientas, sin índice externo ni llamadas de red.

## Casos de uso

- Enrutamiento de acciones en pipelines de atención al cliente: el modelo puntúa un menú de acciones (por ejemplo, "pedir campo faltante" frente a "enviar ahora") dado un estado textual como "la dirección no tiene código postal", devolviendo probabilidades por opción para decidir el siguiente paso.
- Validación de políticas y reglas de negocio: dado un estado y un conjunto de criterios, el modelo asigna probabilidades a cada criterio, útil para sistemas de aprobación o rechazo con umbral de confianza configurable.
- Clasificación binaria de tickets o solicitudes: con la política binaria por defecto (probabilidad mínima de 0,801 para la opción más probable), se puede usar como filtro de alta cobertura a umbral 0,8 en triaje automático.
- Puntuación de escalas ordinales en encuestas o evaluaciones: el modelo asigna puntuaciones a opciones ordenadas, adecuado para tareas de rating estructurado sin generación de texto.
- Evaluación de preferencias y alternativas: entrenado con datos de preferencia (UltraFeedback cleaned), puede puntuar opciones construidas frente a un estado, útil en sistemas de ranking o selección de respuestas.
- Integración por lotes en pipelines JSON Lines: el script `standalone.py` acepta un registro por línea con `id`, `state` y `question`, devolviendo `id` y `probs`, lo que permite procesar grandes volúmenes de decisiones de forma desacoplada.
- Selección de herramientas o funciones en agentes: aunque no soporta tool calling nativo, puede puntuar un menú de herramientas candidatas dado un estado y elegir la más probable mediante el readout de opción múltiple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo no tiene puntuación independiente en leaderboards en el momento de su publicación y que las comprobaciones internas son exploratorias.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 8,0 GB en BF16; se requiere al menos esa cantidad de VRAM para cargar los pesos completos en BF16. El modo FP8 opcional reduce el uso en los bloques feed-forward intermedios en hardware compatible.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona `device="cuda:0"` y aceleración mediante CUDA graphs, que requiere compilaciones compatibles de Triton, Flash Linear Attention y causal-conv1d.
- Cabe en GPU de consumo: no disponible (no se indica hardware concreto; 8 GB de pesos en BF16 sugiere que puede caber en GPUs de consumo con 8-12 GB de VRAM, pero no está confirmado en la información).
- Opciones de despliegue: el modelo incluye su propio loader (`serve.py`, `decision_api.py`, `standalone.py`); no es compatible con loaders genéricos de generación de texto causal. Modos disponibles: `auto` (selecciona BF16 con kernels opcionales si están disponibles), `reference` (sin kernels opcionales) y `fp8` (E4M3 con escalado dinámico en bloques feed-forward intermedios en hardware compatible).
- Latencia y throughput: no disponibles; la model card recomienda calentar el modelo antes de medir la latencia y usar un único llamador y un único flujo por motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forge 4B E2.1 | 3.993.876.655 | 16.384 tokens por ventana | Puntuación de decisiones (menú, binaria, ordinal) | Apache 2.0 | Hugging Face (devabuilds/forge-4B-E2.1) |
| Torchcast Decision 4B (modelo base) | No disponible | No disponible | Decisión (modelo base del que deriva) | No disponible | Hugging Face (torchcast-ai/torchcast-decision-4b) |
| Forge 3.31B (clase de tamaño citada) | No disponible | No disponible | Decisión | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a los datos disponibles.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre y no debe usarse con loaders genéricos de generación causal; requiere el loader propio incluido en el repositorio.
- Sin visión, sin herramientas, sin índice externo ni llamadas de red; cada solicitud es independiente.
- La exposición durante el preentrenamiento es incompletamente conocida.
- Las comprobaciones internas son exploratorias y el rendimiento varía según idioma y tarea; se recomienda validar bajo las condiciones operativas previstas y revisar las decisiones de alto impacto.
- La política binaria por defecto (probabilidad mínima de 0,801 para la opción más probable) mejora la cobertura a umbral 0,8 pero puede empeorar la calibración y aumentar el número de decisiones incorrectas; para estimación de probabilidad debe usarse `load(commit=False)`, el campo `forecast` o `Forge().forecast(row)`.
- Las alternativas construidas y las etiquetas de preferencia del entrenamiento pueden ser ambiguas.
- El modo FP8 puede cambiar las predicciones; debe registrarse el backend, la precisión y el hardware con cada puntuación.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse `forge.json`, `checks.json`, `LICENSE` y los avisos del modelo base.
- No se incluyen ejemplos de entrenamiento ni claves de evaluación en el repositorio.
- El readout no utilizó las etiquetas del conjunto de regresión público de 231 elementos ni elementos de evaluación sellados.

## Enlaces

- Hugging Face: https://huggingface.co/devabuilds/forge-4B-E2.1
- Modelo base: https://huggingface.co/torchcast-ai/torchcast-decision-4b/tree/492bfb19662f3c6e601cc9c4bd2911ac95609ed4
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Dataset Mintaka: https://github.com/amazon-science/mintaka
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset UltraFeedback cleaned: https://huggingface.co/datasets/allenai/ultrafeedback_binarized_cleaned
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset Amazon Shopping Queries: https://github.com/amazon-science/esci-data
