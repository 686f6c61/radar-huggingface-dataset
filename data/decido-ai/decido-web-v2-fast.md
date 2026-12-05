# decido-ai/decido-web-v2-fast

## Resumen

Decido-Web v2-Fast es un modelo de decisión para agentes de navegador desarrollado por decido-ai. Se trata de un ajuste fino completo de Qwen3-4B (4.411 millones de parámetros, arquitectura transformer densa) entrenado para imitar el comportamiento de Decido-Web v2, un modelo mayor de 26B con 4B activos (MoE). En cada paso de una tarea web, el agente debe decidir qué operación ejecutar (click, type, select, scroll, wait, done, blocked) y sobre qué elemento; este modelo responde a esas preguntas con una probabilidad calibrada por opción.

El modelo se integra en el formato de petición "System One" de Jev / TypeSafe (`POST /v1/systemone`), empleado por el agente de código abierto Jev Ultrafast, y está pensado para despliegues con requisitos de latencia estrictos: alrededor de 209 ms por decisión en una A100 en reposo, frente a los 525 ms de Decido-Web v2. La contrapartida es una precisión algo menor, que puede recuperarse parcialmente mediante el modo en cascada Fast+, en el que v2-Fast responde cada paso y lo cede a v2 cuando su confianza cae por debajo de un umbral.

Su relevancia actual radica en que ofrece un punto de equilibrio práctico entre coste computacional y calidad para agentes web autohospedados: cabe en una GPU de 24 GB, se distribuye con licencia Apache 2.0 y permite construir un agente de navegador sin depender de APIs propietarias, a costa de asumir una tasa de éxito inferior en tareas largas (8,7 % en WebArena frente al 11,0 % de v2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino completo |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no hay build GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.400 millones de parámetros, y se somete a un ajuste fino completo para imitar las salidas de Decido-Web v2 (26B-A4B), usando objetivos generados por un checkpoint v2 del mismo entrenamiento. No se documenta en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque se citan como fuentes de datos stanfordnlp/nnetnav-live y osunlp/Multimodal-Mind2Web.

La innovación principal no reside en la arquitectura, sino en el paradigma de "modelo de decisión": en lugar de generar texto libre, el modelo produce una distribución de probabilidad calibrada sobre las operaciones posibles y el elemento objetivo de cada paso. El autor documenta también una estrategia de cascada (Fast+) con un umbral de 0,6 sobre el producto de la probabilidad máxima de operación por la probabilidad máxima del objetivo elegido; si el producto queda por debajo, la petición se reenvía a Decido-Web v2. Ese umbral se seleccionó sobre el conjunto de desarrollo de Mind2Web.

## Capacidades

- Predicción de la siguiente operación en una tarea web: click, type, select, scroll, wait, done o blocked.
- Selección del elemento objetivo de la operación sobre la página actual.
- Salida de probabilidades calibradas por opción, apta para umbrales de confianza y enrutamiento en cascada.
- Integración con el formato de petición System One (`POST /v1/systemone`) del agente Jev Ultrafast.
- Manejo de páginas largas: ventana de 32.768 tokens con truncado por el final en lugar de fallo.
- Compatibilidad con motores vLLM (vía rápida) y transformers (motor por defecto, más lento).
- Soporte de un modo en cascada (Fast+) con un router externo (`fast_plus.py`) que combina este modelo con Decido-Web v2.
- Idioma: únicamente inglés.

## Casos de uso

- Agentes de navegador autohospedados de bajo coste: el modelo decide cada paso a 209 ms en una A100, lo que permite bucles de interacción ágiles sin depender de APIs externas.
- Automatización de tareas de navegación cortas: búsquedas, navegación entre páginas y formularios sencillos, donde alcanza un 67,5 % de finalización en el conjunto de sitios públicos del autor.
- Extracción de datos de sitios web: el modelo identifica los elementos sobre los que actuar (enlaces, campos, botones) para guiar un pipeline de scraping interactivo.
- Enrutamiento en cascada Fast+: como primera etapa de un sistema de dos niveles, responde todos los pasos y solo cede a Decido-Web v2 los que quedan por debajo del umbral de confianza, con un 78,0 % de finalización y 458 ms por decisión.
- Pruebas de regresión de agentes web: sirve como referencia rápida y reproducible para evaluar cambios en el arnés del agente sin el coste de un modelo mayor.
- Despliegue en entornos con una sola GPU: al ocupar 8,8 GB en bf16, puede convivir con otros servicios en una GPU de 24 GB o superior.
- Investigación sobre calibración y destilación: el modelo está entrenado para imitar a un modelo mayor y expone probabilidades por opción, lo que facilita estudios de confianza y umbrales.

## Benchmarks y rendimiento

| Test | v2-Fast | Fast+ | Decido-Web v2 | Claude Opus 5.5 | Jev 1.14 |
|---|---:|---:|---:|---:|---:|
| Sitios publicos, 100 tareas cortas x 2 ejecuciones | 67,5 % | 78,0 % | 79,5 % | 89,0 % | 70,0 % |
| WebArena autohospedado, 300 tareas x 2 | 8,7 % | no ejecutado | 11,0 % | 37,0 % | no ejecutado |
| Mind2Web, 1.500 pasos humanos | 75,2 % | 79,4 % | 78,2 % | no disponible | 59,9 % |
| Tiempo por decision, p50 | 209 ms | 458 ms | 525 ms | ~2.000 ms | ~80 ms (API) |

Notas del autor: v2-Fast frente a Jev 1.14 en sitios públicos, -2,5 puntos (no significativo); en Mind2Web, +15,3. v2-Fast frente a v2 en Mind2Web, -3,0 (IC 95 % de -5,1 a -0,9). En WebArena, v2-Fast frente a v2, -2,3 (IC de -5,2 a +0,5, no significativo). Las latencias se midieron en una A100 en reposo, una petición a la vez, sobre páginas de WebArena.

## Requisitos de hardware

- Pesos en bf16 de 8,8 GB; se recomienda una GPU con 24 GB o más para aprovechar la ventana completa de 32.768 tokens.
- GPU recomendadas: A100 (referencia de las latencias publicadas), H100 y tarjetas de 24 GB como la RTX 4090 para ventanas menores.
- No existe build para CPU ni GGUF; el modelo requiere GPU NVIDIA según el autor.
- Despliegue con vLLM como vía rápida: alrededor de 0,3 s por paso en un conjunto mixto de 150 peticiones con páginas largas (1x A100).
- Despliegue con el motor transformers por defecto: alrededor de 0,85 s por paso en el mismo conjunto (1x A100), con respuestas idénticas a las del modelo evaluado en al menos el 98,8 % de las preguntas.
- Latencia de referencia del modo vLLM: 209 ms por decisión (p50) en WebArena.
- Instalación: `pip install "decido-ai[vllm,server]>=1.3.2"` (Linux, NVIDIA, Python ≥ 3.10); sin vLLM, `decido-ai[gpu,server]`.
- El modo Fast+ requiere dos GPUs (una por modelo) y el router `fast_plus.py`, que solo necesita `httpx`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Sitios publicos | Mind2Web | Licencia | Notas |
|---|---|---:|---:|---:|---|---|
| Decido-Web v2-Fast | 4,4B denso | 32.768 | 67,5 % | 75,2 % | Apache 2.0 | 209 ms por decision, 8,8 GB bf16 |
| Decido-Web v2 | 26B totales, 4B activos (MoE) | 32.768 | 79,5 % | 78,2 % | no disponible en la informacion | 525 ms por decision |
| Jev 1.14 | no disponible | no disponible | 70,0 % | 59,9 % | no disponible en la informacion | ~80 ms por decision via API |
| Claude Opus 5.5 | no disponible | no disponible | 89,0 % | no disponible | propietaria | ~2.000 ms por decision |

## Limitaciones y advertencias

- Precisión inferior a Decido-Web v2: -3,0 puntos en Mind2Web (significativo) y -2,3 en WebArena (no significativo), con una tasa de éxito baja en tareas largas (8,7 % en WebArena).
- Solo inglés; no se documenta soporte multilingüe.
- No hay build GGUF ni soporte de CPU, lo que impide su uso en portátiles o entornos sin GPU NVIDIA.
- Las páginas que exceden los 32.768 tokens se truncan por el final, lo que puede eliminar información relevante para la decisión.
- El modo Fast+ depende de un umbral (0,6) elegido sobre el conjunto de desarrollo de Mind2Web y de un router externo; añade complejidad operativa y requiere dos GPUs.
- Las variantes experimentales `--ens` y `--anti-loop` no aportaron mejoras según el autor.
- No se documentan en la información disponible sesgos concretos ni tasas de alucinación; al tratarse de un modelo de decisión con salida estructurada, el riesgo principal es la elección errónea de operación o de elemento, no la generación de texto libre.
- Licencia Apache 2.0, que permite uso comercial; conviene verificar las condiciones de los datasets de entrenamiento citados (nnetnav-live y Multimodal-Mind2Web) para usos derivados.
- El modelo se publica con `inference: false` en la model card, por lo que se espera su uso a través del paquete `decido-ai` y no como pipeline estándar de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-web-v2-fast
- Modelo mayor de referencia (Decido-Web v2): https://huggingface.co/decido-ai/decido-web-v2
- Repositorio del agente Jev Ultrafast: https://github.com/browser-use/jev-ultrafast
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset stanfordnlp/nnetnav-live: https://huggingface.co/datasets/stanfordnlp/nnetnav-live
- Dataset osunlp/Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
