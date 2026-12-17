# erlendboe/DeepSeek-V4-Flash-Vision-Exp-ablit-EXL3-Kalibrated-perstage

## Resumen

Este repositorio contiene un conjunto de drafter models DSpark para decodificación especulativa, diseñados para funcionar junto al modelo objetivo `GaelicThunder/DeepSeek-V4-Flash-Vision-Exp-ablit-EXL3-Kalibrated`. No se trata de un modelo independiente: son los borradores que vLLM carga en su decodificador especulativo DSpark junto al paquete objetivo. El modelo subyacente es un MoE de DeepSeek (familia V4 Flash Vision) cuantizado en EXL3 y calibrado por etapas.

La innovación principal es la selección de expertos por etapa (per-stage): cada etapa MTP (0, 1 y 2) recibe su propio conjunto top-K de expertos, clasificado a partir del enrutamiento del gate del MTP objetivo (153 filas de captura más 19 filas on-policy, 88.064 tokens). Se ofrecen tres anchos: K128, K96 y K64. Frente al drafter K64 original de conjunto compartido, el K128 mejora el ratio de aceptación alpha en +17,3 puntos y el throughput de decodificación en +12,0 tokens/s en una DGX Spark.

El repositorio ocupa 129,4 GB y se publica bajo licencia MIT, con soporte declarado para visión y despliegue en vLLM sobre DGX Spark. Es relevante ahora porque demuestra que la decodificación especulativa con drafters especializados por etapa puede acelerar de forma medible la inferencia de modelos MoE cuantizados de gran tamaño en hardware de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con decodificacion especulativa DSpark (drafters MTP por etapa) |
| Parametros totales | no disponible (repo de 129,4 GB; el paquete objetivo se descarga aparte) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (bit rates por experto en `bitrates.json`) |
| Idiomas soportados | no disponible (la model card cita pruebas en ingles y aleman) |
| Licencia | MIT |
| Formato de pesos | safetensors (`dspark-draft.safetensors` por drafter) |

## Arquitectura y entrenamiento

El modelo objetivo es un MoE de la familia DeepSeek V4 Flash Vision, cuantizado en EXL3 con calibración por etapas y con capacidad de visión. Sobre él se construyen los drafters DSpark, que son modelos MTP (multi-token prediction) cargados por el decodificador especulativo de vLLM. Cada drafter tiene `dspark_block_size 5`, `mtp_experts: source` y `dspark_target_layer_ids: [40,41,42]`, con `n_routed_experts` de 128, 96 o 64 según la variante.

La construcción se realizó con `build_dspark_draft_per_stage.py` a partir del MTP objetivo (`tp1`) usando `plans/draft_plan_perstage128.json`, y después se fusionó sobre la base no-experta `dspark-draft-k64-orig` con `merge_k64_experts.py`; la salida del builder por sí sola no carga y la fusión es obligatoria. La selección de expertos por etapa se clasificó a partir de 153 filas de captura y 19 filas on-policy (88.064 tokens). No se detallan en la información disponible el número de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y decodificación especulativa acelerada mediante drafters DSpark.
- Capacidad de visión declarada en los tags (`vision`) del modelo objetivo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card reporta pruebas en inglés y alemán; no se detalla la cobertura completa de idiomas.
- Modo thinking: no disponible en la información proporcionada.
- Integración con vLLM mediante el decodificador especulativo DSpark y el lanzador `ds4`.

## Casos de uso

- Aceleración de inferencia en DGX Spark: cargar un drafter per-stage (K128, K96 o K64) junto al paquete objetivo en vLLM para aumentar el throughput de decodificación de 34,38 a 46,39 tokens/s con K128 en la configuración medida.
- Servicio de generación de texto de baja latencia: usar el drafter K128 con `dspark_block_size 5` para reducir el número de pasos de verificación por token generado (tau de 3,813 frente a 2,948 del K64 original).
- Despliegue en entornos con memoria limitada: elegir K64 o K96 para reducir el tamaño del drafter manteniendo mejoras de aceptación sobre el K64 original (+14,1 y +15,7 puntos de alpha respectivamente).
- Evaluación comparativa de drafters: usar los tres anchos publicados para medir el compromiso entre tamaño del drafter, ratio de aceptación y throughput en tareas de código y alemán.
- Investigación en decodificación especulativa: reproducir la selección de expertos por etapa a partir del plan `draft_plan_perstage128.json` y las filas de captura del gate.
- Integración en pipelines de vLLM personalizados: aplicar las tres ediciones descritas en `scripts/serve.sh` para que `SPEC_MODEL_PATH` y `DSPARK_DRAFT_EXPERTS` apunten al drafter per-stage elegido.

## Benchmarks y rendimiento

T=0, 700 tokens generados, 8 tareas, cudagraph 12, 3 ejecuciones por tarea, sobre `GaelicThunder/DeepSeek-V4-Flash-Vision-One-DGX-Spark`:

| Ancho | Drafter | alpha medio | coding | aleman | tau | decode tok/s | steps/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| 128 | K128-PERSTAGE | 0,563 | 0,602 | 0,285 | 3,813 | 46,39 | 12,17 |
| 96 | K96-PERSTAGE | 0,547 | 0,583 | 0,295 | 3,736 | 45,12 | 12,09 |
| 64 | K64-PERSTAGE | 0,531 | 0,566 | 0,285 | 3,655 | 44,32 | 12,14 |
| 64 | K64 (original) | 0,390 | 0,414 | 0,218 | 2,948 | 34,38 | 11,68 |

Ganancias frente al drafter K64 original (`dspark-draft-k64`): K128 suma +17,3 de alpha, +18,8 en coding, +6,7 en alemán, +12,0 tokens/s de decodificación y +0,49 steps/s; K96 suma +15,7 / +16,9 / +7,7 / +10,7 tokens/s / +0,41 steps/s; K64 suma +14,1 / +15,2 / +6,7 / +9,9 tokens/s / +0,46 steps/s.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo de drafters ocupa 129,4 GB y el paquete objetivo (`tp1/`) se descarga aparte (el instalador ahorra aproximadamente 106 GB si ya existe la instalación previa).
- GPU recomendadas: DGX Spark (plataforma de referencia en los benchmarks); no se reportan resultados en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: vLLM con decodificador especulativo DSpark, lanzador `ds4` (`start.sh`), scripts `install.sh` y `serve.sh`, y el directorio `spark-vllm-docker` con `run-recipe.sh`.
- Latencia y throughput: 46,39 tokens/s de decodificación y 12,17 steps/s con K128 en la configuración medida; 34,38 tokens/s y 11,68 steps/s con el K64 original.

## Comparativa con modelos similares

| Drafter | Ancho | alpha medio | coding | aleman | tau | decode tok/s | steps/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| K128-PERSTAGE | 128 | 0,563 | 0,602 | 0,285 | 3,813 | 46,39 | 12,17 |
| K96-PERSTAGE | 96 | 0,547 | 0,583 | 0,295 | 3,736 | 45,12 | 12,09 |
| K64-PERSTAGE | 64 | 0,531 | 0,566 | 0,285 | 3,655 | 44,32 | 12,14 |
| K64 original | 64 | 0,390 | 0,414 | 0,218 | 2,948 | 34,38 | 11,68 |

Todos comparten la misma licencia MIT y el mismo paquete objetivo; el K64 original está disponible en el repositorio fuente de GaelicThunder. No se dispone de comparación con drafters de otros modelos.

## Limitaciones y advertencias

- No son modelos independientes: requieren el paquete objetivo `tp1/` descargado por separado desde `GaelicThunder/DeepSeek-V4-Flash-Vision-Exp-ablit-EXL3-Kalibrated`.
- La salida del builder por sí sola no carga; es obligatoria la fusión con `merge_k64_experts.py` sobre la base no-experta `dspark-draft-k64-orig`.
- Los scripts originales `start.sh` y `serve.sh` de GaelicThunder hardcodean el drafter K64 e ignoran `SPEC_MODEL_PATH` y `DSPARK_DRAFT_EXPERTS`; es necesario aplicar tres ediciones manuales en `scripts/serve.sh`.
- Los benchmarks son de un único entorno (DGX Spark, T=0, 700 tokens, 8 tareas) y no garantizan el mismo rendimiento en otras GPU o cargas.
- El rendimiento en alemán es notablemente inferior al de coding (alpha de 0,285 frente a 0,602 con K128).
- Riesgo de alucinación y sesgos del modelo base: no disponible en la información proporcionada.
- Licencia MIT, sin restricciones comerciales declaradas en la información disponible.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta; el mantenimiento y la comunidad son limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/erlendboe/DeepSeek-V4-Flash-Vision-Exp-ablit-EXL3-Kalibrated-perstage
- Modelo base: https://huggingface.co/GaelicThunder/DeepSeek-V4-Flash-Vision-Exp-ablit-EXL3-Kalibrated
- Repositorio fuente del paquete objetivo: https://huggingface.co/GaelicThunder/DeepSeek-V4-Flash-Vision-One-DGX-Spark
- Repositorio GitHub del lanzador: https://github.com/GaelicThunder/DeepSeek-V4-Flash-Vision-One-DGX-Spark
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Vision-Exp
