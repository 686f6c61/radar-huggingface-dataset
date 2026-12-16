# findawebguy/3-2-1-compact

## Resumen

3-2-1-compact es un sistema de compactación de contexto para agentes de programación que funciona sin un modelo de lenguaje en tiempo de ejecución. Lo desarrolla el usuario findawebguy y se publica en Hugging Face bajo licencia Apache 2.0. En lugar de pedir a un LLM que lea el historial y escriba un resumen, etiqueta cada turno de la sesión con un clasificador pequeño (una cabeza de unos 3 millones de parámetros) montado sobre el embedding del turno, y construye la sesión compactada mediante código. Cada turno queda indexado, de modo que el agente puede recuperar cualquiera de ellos por identificador o por tema.

El problema que resuelve es el coste y la latencia de la compactación de contexto en sesiones largas de agentes: en un modelo local, pedir un resumen a un LLM puede tardar un minuto o más, ocupa el modelo que el agente necesita y descarta los turnos originales. 3-2-1-compact reduce esa operación a milisegundos (el único coste por turno es un embedding en segundo plano), no genera texto —el resumen se ensambla a partir de la propia sesión, por lo que no puede inventar hechos— y no pierde información, ya que los turnos omitidos o acortados se pueden recuperar.

El repositorio contiene el paquete Python `compact321`, la cabeza por defecto para el modelo base `google/embeddinggemma-2` (un archivo ONNX de 11 MB) y un plugin para OpenClaw. El modelo base es un adaptador sobre embeddinggemma-2, con pipeline de clasificación de texto y soporte exclusivo de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador (cabeza) sobre embeddings de `google/embeddinggemma-2`; adaptador |
| Parametros totales | ~3 millones (cabeza); el embedder base no está incluido en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del embedder base) |
| Tipos de cuantizacion | ONNX (CPU, CPU int8 según la configuración del plugin) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`head.onnx`, 11 MB) |
| Libreria | onnx |
| Pipeline | text-classification |
| Tamano del repo | 0.0 GB (cabeza de 11 MB) |
| Modelo base | google/embeddinggemma-2 |
| Datasets de entrenamiento | nvidia/SWE-Hero-openhands-trajectories, GOAT-AI/gatcv6, cogito233/subagent-study-data |

## Arquitectura y entrenamiento

3-2-1-compact no es un modelo generativo: es una cabeza clasificadora de aproximadamente 3 millones de parámetros que se aplica sobre el embedding de cada turno de una sesión de agente. La cabeza etiqueta cada turno (por ejemplo, para decidir qué se conserva, qué se acorta y qué se omite) y el código de `compact321` ensambla la sesión compactada a partir de esas etiquetas. El embedder es `google/embeddinggemma-2`, que el sistema comparte con la memoria o la búsqueda del agente si ya lo usa, de modo que la única adición es la cabeza de 11 MB.

El entrenamiento se apoya en tres datasets: `nvidia/SWE-Hero-openhands-trajectories` (trayectorias de agentes de programación), `GOAT-AI/gatcv6` y `cogito233/subagent-study-data`. La model card menciona destilación y embeddings entre las etiquetas del repositorio, pero no detalla el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es que la compactación se hace con código y clasificación en lugar de con generación: el resumen se ensambla a partir de la propia sesión, cada turno queda indexado para recuperación posterior (`recall_turns`) y la compactación tarda milisegundos, con un único embedding por turno en segundo plano.

## Capacidades

- Compactación de contexto de sesiones de agentes de programación sin LLM en tiempo de ejecución.
- Etiquetado de turnos mediante clasificación sobre embeddings (pipeline `text-classification`).
- Ensamblado determinista de la sesión compactada a partir de la propia sesión, sin generación de texto.
- Indexación de todos los turnos y recuperación por identificador o por tema mediante la herramienta `recall_turns`.
- Ejecución local sin GPU y sin llamadas a API; el embedder puede correr en ONNX CPU (unos 1,1 GB descargados una vez) o en un servidor compatible con OpenAI.
- Integración como plugin de motor de contexto en OpenClaw (`compact-321`, en JavaScript, paridad verificada con el paquete Python).
- Uso desde Python (`from compact321 import Compactor`) y desde otros lenguajes mediante `compact321-server` (HTTP, JSON).
- Soporte de persistencia del estado de compactación en disco (`persistState`) para sobrevivir a reinicios del gateway.
- Soporte de compactación de ejecuciones internas (memory-flush y dreaming) mediante `compactInternalRuns`.
- Solo inglés.

## Casos de uso

- Sesiones largas de agentes de programación: el harness notifica cada turno terminado, pide la compactación cuando el contexto crece y envía al modelo el resumen almacenado más los turnos recientes en verbatim; el agente recupera turnos antiguos con `recall_turns`. Es adecuado porque la compactación cuesta milisegundos y no ocupa el modelo que el agente está usando.
- Agentes locales sin GPU: dos modelos pequeños (embedder y cabeza de ~3M parámetros) permiten compactar sesiones en una máquina de escritorio con CPU, sin llamadas a API ni requisitos de VRAM.
- Integración en OpenClaw: el plugin `compact-321` se carga dentro de OpenClaw (2026.12.1 o posterior, con Node.js) y sustituye la compactación propia del harness para los agentes configurados, sin necesidad de levantar un servidor.
- Agentes escritos en Python: `from compact321 import Compactor` permite llamar a `Compactor.compress_text` directamente en el bucle del agente, manteniendo los turnos recientes (`keepRecentTokens`, 8000 por defecto) en verbatim.
- Agentes en otros lenguajes: `compact321-server` expone la compactación por HTTP con JSON, de modo que un harness en Go, Rust o TypeScript puede integrarla sin reimplementar el clasificador.
- Compartición del embedder existente: si el agente ya usa `embeddinggemma-2` para memoria o búsqueda, 3-2-1-compact reutiliza ese mismo modelo y solo añade la cabeza de 11 MB, evitando duplicar el coste de inferencia del embedder.
- Evaluación y auditoría de sesiones: como cada turno queda indexado y los hechos críticos se conservan literalmente, el texto compactado sirve para reconstruir qué archivos se cambiaron, qué comando de test o build se ejecutó por última vez o cuál fue la última petición del usuario.

## Benchmarks y rendimiento

La model card publica resultados sobre KeepSake, un conjunto de 80 sesiones públicas de agentes de programación no usadas en entrenamiento, compactadas al 20 % y al 10 % de su tamaño, con un lector de pesos abiertos fijo que responde 6 preguntas por sesión a partir del texto compactado. Resultados de 3-2-1-compact 0.3.0 con configuración por defecto (`Compactor.compress_text`):

| Metodo | Respuestas @20% | Respuestas @10% | Hechos conservados @20% | Hechos conservados @10% | Tokens LLM / sesion |
|---|---|---|---|---|---|
| Truncamiento (primera peticion + mensajes mas recientes) | 52.3 | 46.1 | 70.6 | 58.8 | 0 |
| Observation masking | 59.0 | 48.9 | 78.0 | 60.4 | 0 |
| Resumen LLM: Claude Opus 5.5 | 71.4 | 68.2 | 60.1 | 60.6 | ~90k |
| Resumen LLM: Claude Haiku 5.5 | 79.4 | 77.4 | 70.4 | 66.2 | ~90k |
| 3-2-1-compact 0.3.0 | 78.2 | 69.5 | 97.1 | 93.2 | 0 |

- Al 20 %, responde tantas preguntas como el resumen de Claude Haiku 5.5 (diferencia emparejada de -1,1 puntos, intervalo del 95 % de -5,4 a +2,8) y más que el resumen de Claude Opus 5.5 (+6,9; intervalo de +2,5 a +11,1).
- Al 10 %, el resumen de Haiku lidera por 7,9 puntos (intervalo del 95 % de 3,2 a 12,9); 3-2-1-compact empata con el resumen de Opus.
- "Hechos conservados" es la métrica más alta de todos los métodos en ambos presupuestos: cuenta cuántos elementos críticos de la sesión completa (archivos cambiados, último comando de test o build, último error sin corregir, traspasos de subagentes, última petición del usuario) aparecen literalmente en el texto compactado.
- Tiempo: 4,9 s por sesión de extremo a extremo, casi todo dedicado a embeber cada turno (embeddinggemma-2 en llama.cpp, AMD Ryzen AI Max+ 395 / Radeon 8060S); la cabeza y el ensamblado tardan unos pocos milisegundos.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU. El embedder en ONNX CPU ocupa aproximadamente 1,1 GB (descargado una vez); la cabeza ONNX pesa 11 MB.
- GPU recomendadas: no aplica; el sistema está diseñado para ejecutarse en CPU local. La medición publicada se hizo en un AMD Ryzen AI Max+ 395 / Radeon 8060S con embeddinggemma-2 en llama.cpp.
- Cabe en GPU de consumo: no es necesario; funciona sin GPU.
- Opciones de despliegue: paquete Python `compact321`, servidor HTTP `compact321-server`, plugin `compact-321` para OpenClaw (Node.js), y embedder en ONNX CPU (`onnx:cpu`, `onnx:cpu:int8`) o en un servidor compatible con OpenAI (con `embedModel`).
- Latencia y throughput: 4,9 s por sesión de extremo a extremo en el hardware citado, casi todo por el embebido de los turnos; la cabeza y el ensamblado tardan milisegundos. La compactación en sí se describe como de milisegundos, con un único embedding por turno en segundo plano.

## Comparativa con modelos similares

| Metodo | Tipo | Respuestas @20% | Respuestas @10% | Hechos conservados @20% | Tokens LLM / sesion | Requisitos |
|---|---|---|---|---|---|---|
| 3-2-1-compact 0.3.0 | Clasificador sobre embeddings | 78.2 | 69.5 | 97.1 | 0 | CPU local, embedder + cabeza de 11 MB |
| Resumen LLM: Claude Haiku 5.5 | Generativo (API) | 79.4 | 77.4 | 70.4 | ~90k | Llamada a API de pago |
| Resumen LLM: Claude Opus 5.5 | Generativo (API) | 71.4 | 68.2 | 60.1 | ~90k | Llamada a API de pago |
| Observation masking | Heurística sin modelo | 59.0 | 48.9 | 78.0 | 0 | Ninguno |
| Truncamiento | Heurística sin modelo | 52.3 | 46.1 | 70.6 | 0 | Ninguno |

La comparativa con modelos de la misma categoría (clasificadores de compactación de contexto) no está disponible: no se han identificado alternativas equivalentes en la información proporcionada. La tabla anterior compara con los métodos de referencia usados en la evaluación publicada.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no hay datos sobre rendimiento en otros idiomas.
- La evaluación se hizo sobre KeepSake, un conjunto creado por los propios autores de 3-2-1-compact; la model card indica que su ficha explica cómo se evita sesgar las puntuaciones, pero conviene tener en cuenta que no es un benchmark independiente.
- Al 10 % de compactación, el resumen de Claude Haiku 5.5 supera a 3-2-1-compact por 7,9 puntos en respuestas; el sistema solo empata con el resumen de Opus en ese presupuesto.
- La métrica de "hechos conservados" favorece a los métodos que mantienen texto original, por lo que debe leerse junto a la de respuestas.
- El modelo base (`google/embeddinggemma-2`) no está incluido en el repositorio; hay que descargarlo aparte (unos 1,1 GB en ONNX CPU) o apuntar a un servidor compatible con OpenAI.
- La integración con Hermes Agent, OpenCode y Codex CLI figura como "Coming soon"; solo OpenClaw y el uso desde Python o vía HTTP están marcados como funcionales.
- El plugin de OpenClaw requiere OpenClaw 2026.12.1 o posterior y Node.js.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente (creado el 2026-12-06) sin adopción pública demostrada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias del embedder base y de los datasets de entrenamiento (nvidia/SWE-Hero-openhands-trajectories, GOAT-AI/gatcv6, cogito233/subagent-study-data) antes de desplegar en producción.
- No se dispone de información sobre sesgos conocidos ni sobre tasas de alucinación; al no generar texto, el riesgo de invención de hechos en el resumen es estructuralmente bajo, pero la clasificación de turnos puede omitir información relevante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/findawebguy/3-2-1-compact
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Dataset de evaluación KeepSake: https://huggingface.co/datasets/findawebguy/KeepSake
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/SWE-Hero-openhands-trajectories
- Dataset de entrenamiento: https://huggingface.co/datasets/GOAT-AI/gatcv6
- Dataset de entrenamiento: https://huggingface.co/datasets/cogito233/subagent-study-data
