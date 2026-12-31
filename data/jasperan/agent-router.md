# jasperan/agent-router

## Resumen

`jasperan/agent-router` es un modelo de clasificación de texto basado en BERT, derivado de `cross-encoder/ms-marco-MiniLM-L6-v2` y con 22,7 millones de parámetros, que enruta peticiones de programación hacia el modelo candidato más adecuado. No genera texto: lee la petición del usuario y produce una estimación de dificultad (`difficulty`), una pendiente (`slope`) y una distribución sobre 13 tipos de trabajo (`kinds`). Combinando esa salida con perfiles de capacidad de 425 configuraciones de modelos y con precios por millón de tokens, el paquete calcula la probabilidad de éxito de cada candidato y elige uno bajo restricciones de presupuesto y caché.

El modelo resuelve un problema concreto de los agentes de programación: decidir, turno a turno, qué modelo usar en lugar de fijar uno solo. Está pensado para envoltorios tipo Claude Code, Codex o pipelines propios de CI. Su relevancia ahora es operativa: con una inferencia ONNX int8 de 23 MB y una latencia p95 de 16–32 ms en 4 hilos de CPU, permite enrutar dinámicamente en producción casi sin coste adicional.

El autor lo presenta explícitamente como una herramienta para usar primero en modo sombra: frente a alternar modelos fijos bien elegidos, la mejora medida en 13 pools retenidos es prácticamente nula en la mayoría y positiva en solo dos. El contexto de entrada está limitado a 256 tokens y el entrenamiento es casi exclusivamente en inglés.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (cross-encoder MiniLM-L6, destilado de un cross-encoder ms-marco), clasificación por cabezas de regresión y distribución |
| Parámetros totales | 22.718.991 (22,7 M) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 256 tokens como máximo de entrada (vista construida por `agent_router.views.turn_view`) |
| Tipos de cuantización | ONNX int8 (23 MB, el artefacto recomendado para servido) y safetensors en precisión completa |
| Idiomas soportados | Inglés (entrenamiento casi exclusivamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (precisión completa) y ONNX (`onnx/model_int8.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es un codificador BERT de tipo MiniLM-L6 usado como cross-encoder. La entrada no es el texto crudo: es una vista de turno generada por `agent_router.views.turn_view`, con la petición más reciente primero (recortada por inicio y fin si es larga) y hasta tres peticiones anteriores introducidas tras el marcador `| before:`. La salida son tres cabezas: `difficulty`, `slope` y una distribución de 13 clases de trabajo. La probabilidad de éxito para un candidato se calcula aplicando una sigmoide sobre `a·(slope·Σ_k kinds_k·s_k − difficulty) + b`, donde `s` son los logits de capacidad del perfil del candidato y `a`, `b` están calibrados en `router.json`. El modelo nunca ve los nombres de los candidatos.

El entrenamiento usó 4,35 millones de pares (tarea, modelo) procedentes de 139.697 tareas, con el código sobrerrepresentado. Cada candidato se describió con habilidades estimadas a partir de *otros* problemas, en la mitad de los casos con solo 8, 32 o 128 resultados, imitando el escenario de un modelo nuevo sin evaluación propia. Un tercio de los turnos se recortó a su primera frase y se incorporaron 36.032 asuntos de commits de CommitPackFT (MIT) y preguntas de Dolly. El repositorio incluye además `profiles.json` (habilidades de 425 configuraciones de modelo, globales y por tipo de trabajo, en escala 0–99), `router.json` (calibración y precios por nivel de esfuerzo) y `anchors.json` (tareas de dificultad conocida para situar modelos sin perfil).

## Capacidades

- Clasificación de peticiones de programación en 13 tipos de trabajo (`kinds`) mediante una única pasada, sin generar texto.
- Estimación de dificultad y de pendiente de mejora por habilidad del modelo (`difficulty`, `slope`), base del cálculo de probabilidad de éxito.
- Selección de modelo candidato con perfiles de capacidad (425 configuraciones) y precios por millón de tokens definidos por el usuario.
- Gestión de presupuesto por turno: descarta candidatos que exceden `budget` y puede contabilizar el input a `cached_price` cuando se indica el modelo anterior (`current`).
- Decisiones deterministas y de coste despreciable: una sola inferencia independientemente del número de candidatos.
- Soporte de esfuerzo alineado con el nivel de esfuerzo del agente (`effort`).
- No soporta generación de texto, visión, audio, tool calling ni razonamiento multietapa propios: es un componente de enrutamiento, no un agente.

## Casos de uso

- Agentes de programación tipo Claude Code o Codex: puede envolver la llamada al LLM en cada turno y elegir modelo en función de la petición, usando los perfiles incluidos y los precios configurados por el operador.
- Control de coste con caché de prompt: en turnos sobre un repositorio con contexto ya caliente, indicar `current` permite contabilizar el input a `cached_price` y evitar que un candidato caro sea rechazado por presupuesto cuando realmente cabe (el autor muestra un caso de $0,045 rechazado frente a $0,0225 aceptado).
- Pipelines de CI con límite de gasto: `Turn(..., input_tokens, budget)` descarta sistemáticamente modelos cuyo coste estimado supera el presupuesto por tarea, lo que evita que un cambio grande en un repositorio dispare el coste.
- Despliegue en modo sombra antes de activar el enrutamiento: ejecutar el router en paralelo a la asignación fija habitual y registrar `decide().rejected` y la elección para medir el efecto real antes de confiar en él.
- Enrutamiento en entornos sin GPU: la variante int8 de 23 MB da p95 de 16–32 ms en 4 hilos de CPU, por lo que cabe en el mismo contenedor que el agente sin reservar acelerador.
- Selección de modelo en herramientas de comparación de benchmark: combinar perfiles de 425 configuraciones con precios para derivar asignaciones por tipo de tarea en un cuadro de mando de pruebas.
- Triaje de peticiones para repositorios existentes: el modelo reconoce el tipo de trabajo en 70 de 90 peticiones referidas a un código ya existente, suficiente para separar consultas de base de código de peticiones de cuenta o funciones aisladas.
- Ajuste de nivel de esfuerzo: usar el parámetro `effort` del turno para intercambiar calidad y coste en la misma petición sin cambiar de modelo candidato.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre repositorios y problemas retenidos. La métrica es el "lift" en puntos de éxito frente a alternar modelos fijos elegidos de antemano; se muestra el intervalo de confianza al 95 %.

| Pool | Tareas | Lift [95 %] |
|---|---:|---:|
| Mixed workload | 185 | 0,0 [−2,6; +4,0] |
| CodeRouterBench, partes justas | 563 | +1,4 [+0,1; +2,4] |
| LiveCodeBench | 90 | +0,7 [−0,1; +1,7] |
| Agent requests (Weflayr) | 110 | +0,8 [−0,6; +2,1] |
| SWE-smith | 790 | 0,0 [−0,9; +0,5] |
| SWE-bench Verified, ejecuciones SWE-Router | 268 | −1,0 [−3,3; +0,6] |
| SWE-bench Verified, ejecuciones oficiales ¹ | 269 | +2,0 [+1,1; +2,6] |
| SWE-bench Multilingual | 181 | −1,5 [−3,5; +0,4] |
| SWE-bench Pro ² | 99 | −0,3 [−1,0; +0,5] |
| RouteMatrix repair, externo | 89 | 0,0 [−2,3; +2,2] |
| RouteMatrix terminal, externo | 40 | +0,8 [−2,4; +14,1] |
| HarnessTax, Claude Code, externo | 19 | 0,0 [−6,7; +2,5] |
| HarnessTax, Codex, externo | 19 | −1,3 [−6,6; +1,3] |

¹ −4,0 frente a modelos elegidos a posteriori (con hindsight). ² Solo dos repositorios.

Datos adicionales publicados: en el pool mixto sus elecciones superan en 6 a 10 puntos a una asignación aleatoria de la misma mezcla de modelos; en texto largo de benchmark queda solo ligeramente por encima de un modelo *bag-of-words*. En 200 peticiones escritas de forma coloquial y sin ver los datos de entrenamiento, el reconocimiento del tipo de trabajo acierta en 117 casos y en 70 de 90 peticiones sobre código existente; falla en funciones aisladas pequeñas (2 de 20) y en peticiones de cuenta (5 de 20). La cuantización int8 eligió el mismo candidato que precisión completa en el 99,3–100 % de 600 turnos dentro del rango de precios distribuido. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM en GPU: no aplica de forma estricta; con 22,7 M de parámetros, la variante int8 (23 MB) y la precisión completa caben en cualquier GPU consumer, incluida una iGPU integrada.
- Inferencia en CPU: es el caso de uso previsto. p95 de 16–32 ms con 4 hilos de CPU ocupados, una única pasada por turno.
- GPU recomendadas: innecesaria. Cualquier GPU sirve si el entorno ya la tiene, pero el artefacto optimizado está pensado para CPU.
- ¿Cabe en GPU consumer? Sí, en todas; también en CPU y en contenedores sin acelerador.
- Formatos y despliegue: `onnx/model_int8.onnx` con `onnxruntime` y `tokenizers<1` (biblioteca `numpy` como única dependencia adicional), o `model.safetensors` para precisión completa. Compatible con text-embeddings-inference y `endpoints_compatible` según los metadatos del Hub; compatible con vLLM, llama.cpp, Ollama o TGI no, porque es un clasificador y no un modelo generativo.
- Latencia y throughput: latencia publicada p95 de 16–32 ms; throughput no publicado, pero escala linealmente con el número de hilos al ser una inferencia de 22,7 M de parámetros.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| `jasperan/agent-router` | 22,7 M | 256 tokens | Clasificación para enrutamiento de modelos | Apache 2.0 | ONNX int8 + safetensors, 45 descargas |
| `cross-encoder/ms-marco-MiniLM-L6-v2` (modelo base) | ~22,7 M | 512 tokens | Re-ranking de pasajes (cross-encoder) | Apache 2.0 | Safetensors, ampliamente usado |
| Enrutadores de la familia RouteLLM | No disponible en la información | No disponible | Predicción de elección fuerte/débil | No disponible | No disponible en esta búsqueda |

El autor compara el modelo con una referencia propia: alternar modelos fijos bien elegidos, con resultados de lift casi neutros en la mayoría de pools. Frente a `Bag-of-words` en texto largo de benchmark, la mejora es pequeña, según la propia model card. No se dispone de datos de otros enrutadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor recomienda usarlo primero en modo sombra: reconoce tipos de trabajo de forma imperfecta y frente a alternar modelos fijos queda casi igual en la mayoría de pools y solo mejora en dos de trece (uno de ellos por mal diseño del intercambio fijo).
- No distingue entre dos reparaciones de repositorio del mismo tipo; la granularidad de las 13 clases es gruesa y mezcla peticiones muy distintas.
- Las clases `terminal`, `data_science`, `code_reasoning` y `test_writing` no tenían datos de entrenamiento utilizables: los perfiles recurren a la capacidad global del modelo, con lo que la señal de enrutamiento para esas tareas es nula.
- Los perfiles describen modelos tal como los midieron terceros; los modelos alojados cambian de comportamiento sin aviso, por lo que los perfiles quedan desactualizados.
- El formato de entrada es obligatorio: hay que construir el texto con `agent_router.views.turn_view`; otro formato produce puntuaciones distintas. El límite es de 256 tokens, y las peticiones que lo superan se recortan.
- Idioma: entrenamiento casi exclusivamente en inglés (etiqueta `en`); el rendimiento fuera del inglés no está medido ni esperado.
- El nivel de esfuerzo medio perdió 5,4 puntos en el pool mixto frente a los 2 previstos por el diseño.
- Estimación de coste con caché: el router asume que todo el input es caché cuando se indica `current`; los aciertos reales pueden ser parciales y el coste debe tratarse como estimación.
- Licencia Apache 2.0 permite uso comercial, pero algunas fuentes de entrenamiento no especifican licencia y su texto no se redistribuye en el modelo ni en el dataset; conviene revisar el dataset asociado antes de uso comercial de los datos.
- En SWE-bench Verified, frente a modelos elegidos a posteriori, el lift cae a −4,0 puntos: la ventaja aparece solo frente a elecciones hechas de antemano y sin información del resultado.
- Fallos sistemáticos documentados: reconoce mal funciones aisladas pequeñas (2 de 20) y peticiones de cuenta (5 de 20), y en texto largo apenas supera a un modelo bag-of-words.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/agent-router
- Dataset de decisiones: https://huggingface.co/datasets/jasperan/agent-router-decisions
- Colección del autor: https://huggingface.co/collections/jasperan/tools-for-coding-agents-6b35d7b760932d4afcf7a113
- Perfil del autor: https://huggingface.co/jasperan
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- CommitPackFT (dataset de asuntos de commits): https://huggingface.co/datasets/bigcode/commitpackft
- Dolly (dataset de preguntas): https://huggingface.co/datasets/databricks/databricks-dolly-15k
