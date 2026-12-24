# findawebguy/3-2-1-compact

## Resumen

3-2-1-compact es una herramienta de compactación de contexto para agentes de programación que funciona sin invocar a un modelo generativo en tiempo de ejecución. La desarrolla el usuario findawebguy y se distribuye como paquete Python `compact321` junto con una cabeza clasificadora de aproximadamente 3 millones de parámetros y 11 MB en formato ONNX, construida como adaptador sobre el modelo de embeddings `google/embeddinggemma-2`. El repositorio, con licencia Apache 2.0 y etiquetado para `text-classification` en inglés, fue creado el 6 de diciembre de 2026 y actualizado el 18 de diciembre de 2026, con 0 descargas y 0 likes.

El problema que resuelve es el coste de resumir el historial de una sesión de agente cuando este crece demasiado: los harnesses habituales piden a un LLM que lea la historia y escriba un resumen, lo que consume tiempo, ocupa el modelo que necesita el propio agente y descarta los turnos originales. En lugar de eso, 3-2-1-compact etiqueta cada turno a medida que avanza la sesión mediante un clasificador pequeño sobre el embedding del turno, y ensambla la sesión compactada con código, manteniendo todos los turnos indexados para que el agente pueda recuperarlos por identificador o por tema mediante la herramienta `recall_turns`.

La relevancia actual radica en que, si el agente ya usa embeddinggemma-2 para memoria o búsqueda, la única incorporación es esa cabeza de 11 MB; la compactación tarda milisegundos, no genera texto y, por tanto, no puede inventar hechos, y funciona en local sin GPU (dos modelos pequeños: un embedder y la cabeza de ~3M de parámetros). En las evaluaciones publicadas sobre el conjunto KeepSake, a un 20% de presupuesto de tamaño iguala en respuestas a un resumen con Claude Haiku 5.5 y supera al de Claude Opus 5.5, con el mayor porcentaje de hechos críticos conservados de todos los métodos comparados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador (cabeza) sobre los embeddings de turno de embeddinggemma-2; adaptador de google/embeddinggemma-2 |
| Parametros totales | Aproximadamente 3 millones en la cabeza; el embedder base es google/embeddinggemma-2 (parametros del embedder no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX en CPU (opcion `onnx:cpu` y `onnx:cpu:int8` en el plugin de OpenClaw); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (head.onnx, ~11 MB) |

## Arquitectura y entrenamiento

3-2-1-compact no es un modelo generativo, sino un pipeline de compactación compuesto por dos piezas: un modelo de embeddings (`google/embeddinggemma-2`, sobre el que se define un adaptador) y una cabeza clasificadora pequeña de aproximadamente 3 millones de parámetros que etiqueta cada turno de la sesión a partir de su embedding. El ensamblado de la sesión compactada lo realiza código, no un LLM, de modo que el resumen se construye a partir de la propia sesión.

Según la model card, el entrenamiento incluye destilación (`distillation`) y utiliza tres conjuntos de datos: `nvidia/SWE-Hero-openhands-trajectories`, `GOAT-AI/gatcv6` y `cogito233/subagent-study-data`. No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. La evaluación publicada utiliza KeepSake, un conjunto de 80 sesiones públicas de agentes de programación no empleadas en el entrenamiento.

## Capacidades

- Clasificación de turnos de una sesión de agente para decidir qué se conserva, qué se acorta y qué se omite.
- Compactación de contexto sin generación de texto: el resumen se ensambla con código a partir de la sesión, lo que elimina el riesgo de que se inventen hechos durante la compactación.
- Indexación de todos los turnos, con recuperación por identificador o por tema mediante la herramienta `recall_turns`.
- Ejecución local sin GPU y sin llamadas a API: dos modelos pequeños (embedder y cabeza de ~3M de parámetros).
- Reutilización del embedder existente: si el agente ya ejecuta embeddinggemma-2 para memoria o búsqueda, solo se añade la cabeza de 11 MB.
- Integración en Python mediante `from compact321 import Compactor` y en cualquier otro lenguaje mediante `compact321-server` (HTTP con JSON).
- Plugin de motor de contexto `compact-321` para OpenClaw (puerto en JavaScript verificado contra el paquete Python para salida idéntica), que requiere OpenClaw 2026.12.1 o posterior.
- Capacidad de persistir el estado de la última compactación en disco (`persistState`, activado por defecto) para que un reinicio del gateway no reenvíe todo el historial.
- El parámetro `keepRecentTokens` (8000 por defecto) mantiene literalmente los turnos más recientes tras cada compactación.

## Casos de uso

- Sesiones largas de agentes de programación en local: el harness informa a 3-2-1-compact de cada turno terminado y le pide compactar cuando el contexto es demasiado largo; el coste por turno es un solo embedding en segundo plano y la compactación tarda milisegundos, frente al minuto o más que exige un resumen con un LLM local.
- Agentes sin presupuesto de API: al no realizar llamadas a API ni generar texto, el método funciona íntegramente en local con dos modelos pequeños y sin GPU, lo que lo hace apto para entornos aislados o de bajo coste.
- Integración en OpenClaw: el plugin `compact-321` se ejecuta dentro de OpenClaw sin servidor adicional, con el embedder en `auto`, `onnx:cpu` u `onnx:cpu:int8`, o apuntando a un servidor compatible con la API de OpenAI.
- Recuperación de información de turnos anteriores: cuando el agente necesita un dato de un turno omitido o acortado, la herramienta `recall_turns` lo recupera por identificador o por tema, de modo que la compactación no es destructiva.
- Compartición de infraestructura con memoria y búsqueda: si el agente ya ejecuta embeddinggemma-2 para memoria o búsqueda, 3-2-1-compact reutiliza ese mismo embedder y solo añade la cabeza de 11 MB, con la opción `embedServers` para conectarse a servidores ya en marcha.
- Evaluación y comparación de políticas de compactación: el conjunto KeepSake (80 sesiones compactadas al 20% y al 10% de su tamaño, con 6 preguntas por sesión y todos los resultados y calificaciones publicados) permite reproducir y comparar el método frente a truncamiento, enmascaramiento de observaciones y resúmenes con LLM.
- Integración en pipelines de agentes propios: cualquier agente Python puede importar `Compactor`, y cualquier otro lenguaje puede usar el servidor HTTP JSON siguiendo el mismo patrón (avisar de cada turno, pedir compactación y mantener `recall_turns`).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre KeepSake (80 sesiones públicas de agentes de programación no usadas en entrenamiento, compactadas al 20% y al 10% de su tamaño, 6 preguntas por sesión respondidas por un lector de pesos abiertos fijo a partir del texto compactado):

| Metodo | Respuestas @20% | Respuestas @10% | Hechos conservados @20% | Hechos conservados @10% | Tokens de LLM / sesion |
|---|---|---|---|---|---|
| Truncamiento (primera peticion + mensajes mas recientes) | 52.3 | 46.1 | 70.6 | 58.8 | 0 |
| Enmascaramiento de observaciones | 59.0 | 48.9 | 78.0 | 60.4 | 0 |
| Resumen con LLM: Claude Opus 5.5 | 71.4 | 68.2 | 60.1 | 60.6 | ~90k |
| Resumen con LLM: Claude Haiku 5.5 | 79.4 | 77.4 | 70.4 | 66.2 | ~90k |
| 3-2-1-compact 0.3.0 | 78.2 | 69.5 | 97.1 | 93.2 | 0 |

- Al 20%, 3-2-1-compact responde tantas preguntas como el resumen con Claude Haiku 5.5 (diferencia emparejada de -1.1 puntos; intervalo del 95% de -5.4 a +2.8) y más que el resumen con Claude Opus 5.5 (+6.9; intervalo 2.5 a 11.1).
- Al 10%, el resumen con Haiku 5.5 aventaja en 7.9 puntos (intervalo del 95% de 3.2 a 12.9); 3-2-1-compact empata con el resumen con Opus 5.5.
- La métrica de hechos conservados cuenta cuántos elementos críticos de la sesión completa (archivos modificados, el último comando de test o build, el último error sin corregir, traspasos de subagente y la última petición del usuario) aparecen literalmente en el texto compactado; es la más alta de todos los métodos en ambos presupuestos, pero favorece a los métodos que conservan texto original y debe leerse junto a la métrica de respuestas.
- Tiempo: 4.9 s por sesión de extremo a extremo, casi todo empleado en calcular el embedding de cada turno (embeddinggemma-2 en llama.cpp sobre AMD Ryzen AI Max+ 395 / Radeon 8060S); la cabeza y el ensamblado tardan unos pocos milisegundos.

## Requisitos de hardware

- VRAM en GPU: no requiere GPU; el método está pensado para ejecutarse en CPU.
- Cabeza clasificadora: ~11 MB (head.onnx), unos pocos milisegundos de inferencia.
- Embedder: `embeddinggemma-2` en ONNX sobre CPU, con descarga única de aproximadamente 1.1 GB si no hay un servidor de embeddings ya en marcha (opciones `auto`, `onnx:cpu`, `onnx:cpu:int8` o URL compatible con la API de OpenAI).
- GPU recomendadas: no disponibles ni necesarias; el benchmark se ejecutó en un AMD Ryzen AI Max+ 395 / Radeon 8060S usando embeddinggemma-2 en llama.cpp.
- Latencia y throughput: 4.9 s por sesión de extremo a extremo, prácticamente todo por el cálculo de embeddings de cada turno; la compactación en sí tarda milisegundos.
- Despliegue: paquete Python `compact321`, servidor HTTP JSON `compact321-server`, plugin de OpenClaw (`compact-321` vía ClawHub o desde la carpeta `openclaw-plugin/` del repositorio) y uso con llama.cpp para el embedder. No se mencionan vLLM, TGI ni Ollama en la información disponible.

## Comparativa con modelos similares

La comparación pertinente no es con modelos generativos de igual tamaño, sino con métodos alternativos de compactación de contexto evaluados en el mismo conjunto KeepSake:

| Metodo | Enfoque | Respuestas @20% | Respuestas @10% | Hechos conservados @20% | Tokens de LLM / sesion | Licencia / disponibilidad |
|---|---|---|---|---|---|---|
| Truncamiento | Conservar primera peticion y mensajes recientes | 52.3 | 46.1 | 70.6 | 0 | Metodo generico de harness |
| Enmascaramiento de observaciones | Ocultar salidas de herramientas | 59.0 | 48.9 | 78.0 | 0 | Metodo generico de harness |
| Resumen con LLM: Claude Opus 5.5 | LLM generativo que resume el historial | 71.4 | 68.2 | 60.1 | ~90k | Propietario, llamadas a API |
| Resumen con LLM: Claude Haiku 5.5 | LLM generativo que resume el historial | 79.4 | 77.4 | 70.4 | ~90k | Propietario, llamadas a API |
| 3-2-1-compact 0.3.0 | Clasificador sobre embeddings + ensamblado por codigo | 78.2 | 69.5 | 97.1 | 0 | Apache 2.0, local |

Modelos comparables de la misma categoria (clasificadores sobre embeddinggemma-2 para compactación) no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el resumen se ensambla con código a partir de la sesión, por lo que, según el autor, no puede inventar hechos; el riesgo residual depende del cabeceado de turnos y del ensamblado.
- La evaluación de respuestas se apoya en un lector de pesos abiertos fijo, no en un LLM generativo de referencia; además, el conjunto KeepSake lo crean los propios autores, que indican cómo se evita sesgar las puntuaciones y publican todas las salidas y calificaciones.
- La métrica de hechos conservados favorece a los métodos que mantienen texto original, como 3-2-1-compact, por lo que debe leerse conjuntamente con la métrica de respuestas; al 10% de presupuesto, el resumen con Haiku 5.5 supera en 7.9 puntos a 3-2-1-compact en respuestas.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto y contexto máximo del embedder: no disponibles.
- La integración con Hermes Agent, OpenCode y Codex CLI figura como "coming soon"; solo OpenClaw y los usos Python y HTTP constan como operativos.
- El plugin de OpenClaw requiere la versión 2026.12.1 o posterior y la adición de `recall_turns` a la lista de herramientas permitidas de cada agente servido.
- Si no se configura un servidor de embeddings existente, el embedder se descarga (~1.1 GB) una sola vez.
- Licencia Apache 2.0 en el repositorio; no constan restricciones adicionales para uso comercial en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/findawebguy/3-2-1-compact
- Repositorio GitHub: https://github.com/findawebguy/3-2-1-compact
- Plugin en ClawHub: https://clawhub.ai/findawebguy/plugins/compact-321
- Conjunto de evaluacion KeepSake: https://huggingface.co/datasets/findawebguy/KeepSake
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Datasets de entrenamiento: https://huggingface.co/datasets/nvidia/SWE-Hero-openhands-trajectories, https://huggingface.co/datasets/GOAT-AI/gatcv6, https://huggingface.co/datasets/cogito233/subagent-study-data
