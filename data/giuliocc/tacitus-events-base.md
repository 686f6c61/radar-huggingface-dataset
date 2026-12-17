# Giuliocc/tacitus-events-base

## Resumen

`Giuliocc/tacitus-events-base` es un modelo de clasificación de tokens (token classification) en inglés, desarrollado por Giuliocc dentro del proyecto TACITUS, orientado a la extracción de eventos y participantes en texto. Se distribuye como un checkpoint compacto pensado para inferencia en navegador y en CPU, con un formato de pesos propio (int16 little-endian con escalas y sesgo por fila) y un runtime JavaScript asociado (`inference.js`, `role_cli.cjs`). Su pipeline es `token-classification` y su idioma declarado es únicamente inglés.

El propio autor lo etiqueta como `diagnostic-only` y lo describe como una línea base "demoted" para extracción de producto: recomienda usar los extractores de mayor capacidad del toolkit Source Lab cuando importe la calidad de los spans, y conservar este checkpoint para demos en navegador, el flujo offline `role_cli.cjs` y comparativas publicadas de holdout y ámbito cívico. La versión v0.3 incorpora un ranker de spans de participante en CPU que puntúa spans contiguos de hasta ocho tokens alrededor de cada trigger.

No hay información pública sobre parámetros totales, longitud de contexto ni licencia. Los datos de evaluación disponibles son internos (holdout de MAVEN-ARG y dos pilotos cívicos pequeños), con F1 de span y rol exacto que oscila entre 0,072 y 0,348 según el conjunto y si los triggers son gold o detectados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de token classification; en v0.3 se acompaña de un ranker de spans en CPU) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en int16 little-endian row-major con escalas y sesgo por fila) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | `model.json` con formato propio int16 little-endian row-major y escalas/sesgo por fila; `roles.json` para el clasificador de tokens previo; `role-ranker.json` para el ranker de spans |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (no se indica si es un transformer encoder, su número de capas ni su dimensión oculta). Lo que sí se especifica es la tarea: token classification para detección de triggers de evento y, en la versión v0.3, un ranker de spans de participante que puntúa candidatos contiguos de hasta ocho tokens alrededor de cada trigger concreto, usando tipo de evento, límites del span, contexto local y distancia al trigger.

El entrenamiento del ranker de participante v0.3 utilizó 231.306 instancias de span procedentes del split de entrenamiento auditado de MAVEN-ARG. Los roles permitidos se derivan de las anotaciones no vacías observadas. En desarrollo se seleccionó un umbral de 0,15 y hasta tres spans no solapados por rol. Las puntuaciones ordenan propuestas y no tienen interpretación como probabilidad calibrada. El detector de triggers no cambió respecto a versiones anteriores. No se indica número de tokens de entrenamiento del modelo base, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Detección de triggers de evento en texto en inglés (token classification).
- Extracción de spans de participante y asignación de rol alrededor de un trigger conocido o detectado (v0.3, ranker de spans de hasta ocho tokens).
- Inferencia en navegador mediante el Space TACITUS Source Lab, cargando el modelo localmente sobre pasajes nuevos en inglés.
- Inferencia offline en CPU mediante `role_cli.cjs` con Node 20 o superior, recibiendo una petición JSON por stdin.
- Soporte para inspeccionar participantes de un trigger concreto pasando un objeto `trigger` con `start`, `end` y `event_type` (offsets en puntos de código Unicode, fin exclusivo).
- Límite operativo del CLI: puntuación de participantes con un máximo de 18 triggers por pasaje.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento según la información disponible.
- El estado de aserción (factualidad) del evento es desconocido y el modelo no lo predice.

## Casos de uso

- Demo interactiva en navegador: cargar el modelo en el Space Source Lab y analizar pasajes en inglés localmente sin enviar datos a un servidor, gracias al formato de pesos compacto y al runtime JavaScript incluido.
- Flujo offline reproducible en CPU: ejecutar `node role_cli.cjs` con una petición JSON por stdin para obtener triggers y spans de participante en entornos sin GPU ni acceso a red.
- Comparativas de holdout y benchmark cívico: usar el checkpoint como línea base publicada frente a extractores de mayor capacidad del toolkit, con métricas de F1 por rol y recall de spans candidatos.
- Investigación sobre extracción de eventos: servir como punto de partida reproducible para experimentos de ranking de spans (por ejemplo, el experimento de ventana ampliada que elevó la cobertura de spans gold del 39,0 % al 60,5 % a costa de bajar el F1 de 0,096 a 0,087).
- Análisis exploratorio de documentos cívicos y administrativos en inglés: inspeccionar candidatos de participante en pasajes de GOV.UK o de un piloto cívico ficticio, siempre con verificación humana de los spans.
- Reentrenamiento y auditoría: reproducir el pipeline con el dataset `Giuliocc/tacitus-events-data` y el comando `python -m research.role_ranker PROCESSED/events TRAINED OUTPUT` del toolkit para validar splits y métricas por rol.
- Integración en prototipos de anotación asistida: proponer spans candidatos para que un anotador humano los valide, aprovechando el umbral 0,15 y el límite de tres spans no solapados por rol.

## Benchmarks y rendimiento

Resultados de span y rol de participante exactos publicados en la model card (F1):

| Conjunto | v0.2 token model F1 | v0.3 span ranker F1 |
|---|---:|---:|
| MAVEN-ARG holdout interno, triggers gold | 0,095 | 0,138 |
| MAVEN-ARG holdout interno, triggers detectados | 0,072 | 0,096 |
| Piloto cívico ficticio, triggers gold | 0,118 | 0,348 |
| Piloto cívico ficticio, triggers detectados | 0,105 | 0,294 |
| Piloto cívico GOV.UK, triggers gold | 0,123 | 0,174 |
| Piloto cívico GOV.UK, triggers detectados | 0,080 | 0,115 |

Datos adicionales reportados:

- Precisión de participante en MAVEN-ARG con triggers detectados: aproximadamente 8 %.
- Experimento de ventana ampliada: cobertura de spans gold disponibles para puntuar del 39,0 % al 60,5 %; F1 con triggers detectados baja de 0,096 a 0,087.
- Candidatos distantes selectivos (un span extra por rol cuando el texto normalizado del span distante también aparece cerca del trigger): recall de holdout de 11,14 % a 12,64 %, precisión de 8,39 % a 7,99 %, F1 de 0,0957 a 0,0979.
- El checkpoint experimental de ventana ampliada tiene SHA-256 `2eba5d09284d80b9483f40de26d4005b040c62ae5a242d939d6e4f3e77f2764f`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU y en navegador, por lo que no requiere GPU.
- GPU recomendadas: no aplica según la información disponible; el caso de uso declarado es CPU y navegador.
- Cabe en consumer GPU: sí, al estar orientado a CPU y navegador; no se especifican modelos concretos.
- Opciones de despliegue: runtime JavaScript propio (`inference.js`), CLI offline con Node 20 o superior (`role_cli.cjs`), y el Space TACITUS Source Lab para ejecución en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El CLI limita la puntuación de participantes a 18 triggers por pasaje.
- Reproducibilidad: el Quickstart fija la revisión `4307755bef39bae18ce49f680846448b32c13228` con `hf download Giuliocc/tacitus-events-base --revision ... --local-dir ./tacitus-events-base`.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única comparación interna publicada es entre la versión v0.2 (clasificador de tokens) y la v0.3 (ranker de spans), recogida en la tabla de benchmarks. El propio autor señala como alternativa de mayor capacidad los extractores del toolkit Source Lab, sin ofrecer métricas comparativas detalladas.

## Limitaciones y advertencias

- Etiquetado explícito como `diagnostic-only` y "demoted" para extracción de producto: no debe usarse para extracción de eventos o participantes en producción sin verificación humana de spans.
- No debe usarse para afirmar factualidad de eventos: el estado de aserción es desconocido.
- Precisión de roles de participante muy baja en triggers detectados (aproximadamente 8 % en holdout).
- No sustituye a extractores auditados de mayor capacidad del toolkit.
- No debe presentarse como resultado oficial de MAVEN-ARG labeled-test: las métricas son de un holdout interno.
- Las puntuaciones del ranker ordenan propuestas y no son probabilidades calibradas.
- Los pilotos cívicos (ficticio y GOV.UK) son pequeños y con anotación provisional.
- El modelo solo cubre inglés.
- El formato de pesos es propio y requiere el runtime proporcionado (`inference.js`, `role_cli.cjs`); no es compatible con safetensors ni GGUF estándar.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- El CLI limita la puntuación a 18 triggers por pasaje y el ranker a spans de hasta ocho tokens y tres spans no solapados por rol.
- Recomendación del autor: revisar los spans candidatos contra el pasaje, especialmente en informes, negaciones y eventos repetidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuliocc/tacitus-events-base
- Dataset de eventos y auditoría de splits: https://huggingface.co/datasets/Giuliocc/tacitus-events-data
- Benchmark cívico: https://huggingface.co/datasets/Giuliocc/tacitus-civic-benchmark
- Space TACITUS Source Lab: https://huggingface.co/spaces/Giuliocc/tacitus-source-lab
- Toolkit de entrenamiento y evaluación: https://huggingface.co/spaces/Giuliocc/tacitus-source-lab/tree/main/toolkit
- Runner portable: https://huggingface.co/spaces/Giuliocc/tacitus-source-lab/blob/main/toolkit/PORTABLE.md
- Repositorio GitHub del toolkit: https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK/tree/main/source-toolkit
