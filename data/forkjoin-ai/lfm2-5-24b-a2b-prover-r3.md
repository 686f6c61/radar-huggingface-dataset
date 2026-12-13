# forkjoin-ai/lfm2.5-24b-a2b-prover-r3

## Resumen

LFM2.5-24B-A2B · prover r3 es un adaptador LoRA de rango 8 sobre el modelo base LiquidAI/LFM2.5-24B-A2B, un transformer de mezcla de expertos (MoE) de 24.000 millones de parametros totales y 2.000 millones de parametros activos. Lo publica el usuario forkjoin-ai como parte de una "temporada" de seis rondas de un plan pre-registrado orientado a la demostracion automatica de teoremas en Lean. El adaptador se entrena sobre el fichero `prover-train.jsonl` y se evalua exclusivamente con el kernel de Lean sobre un conjunto congelado de objetivos de retencion (holdout) numerados del 0 al 5.

El resultado declarado de esta tercera ronda es de 0 aciertos sobre 6 objetivos, con un intervalo de confianza de Wilson al 95 % de [0,00, 0,39]. Es la primera ronda en la que la perdida de entrenamiento disminuye y en la que aparece una cadena de reescritura real (`rw [mod_add, mod_2, ...]`), pero el autor es explicito: se trata de un registro de temporada, no de un demostrador utilizable. El veredicto archivado es `receipts/prover-24b/season-none.json`.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de investigacion reproducible con pre-registro y evaluacion estricta por kernel, poco habitual en el ecosistema de adaptadores. Por otro, sirve de advertencia: el repositorio no contiene pesos completos ni un modelo autonomo, sino un delta LoRA que requiere el payload int4 del modelo base y un cargador especifico (`patch_moe_quant`). El tamano del repositorio es de 0,0 GB, coherente con un adaptador de rango 8 y 72 pasos acumulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer; adaptador LoRA sobre el modelo base |
| Parametros totales | 24 000 millones (modelo base LFM2.5-24B-A2B) |
| Parametros activos | 2000 millones (modelo base, segun nomenclatura A2B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (payload `forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack`, bits=4) |
| Idiomas soportados | no disponible |
| Licencia | MPL-2.0 (etiqueta `other` en Hugging Face; el autor remite a la licencia del monorepo) |
| Formato de pesos | safetensors (`final/adapter_model.safetensors`) + `adapter_config.json` + `state.json` |
| Rango LoRA | 8, objetivos all-linear |
| Pasos acumulados | 72 (3 rondas x 24 pasos) |
| Dependencias | `peft`, `patch_moe_quant`, payload int4 del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de tipo MoE con 24.000 millones de parametros totales y 2000 millones activos por token. El delta LoRA tiene rango 8 y se inyecta en todas las capas lineales (`all-linear`), lo que permite ajustar el comportamiento del modelo sin modificar los pesos originales. La carga requiere el payload cuantizado a int4 del modelo base y el cargador `patch_moe_quant`, que reconstruye el modelo con la cuantizacion aplicada antes de montar el adaptador mediante `PeftModel.from_pretrained`.

El entrenamiento sigue un plan pre-registrado de seis rondas. Cada ronda consume 24 filas nuevas de `prover-train.jsonl` y ejecuta 24 pasos, de modo que la ronda 3 acumula 72 pasos. La evaluacion se realiza unicamente con el kernel de Lean sobre los objetivos congelados 0 a 5, sin metricas auxiliares de validez sintactica. El autor advierte que la perdida no es comparable entre rondas, porque cada ronda entrena sobre filas distintas; solo tiene sentido la direccion dentro de la ronda (`loss_first20` frente a `loss_last20`). No se documentan datos sobre volumen total de tokens, composicion del dataset, RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento formal orientado a demostracion de teoremas en Lean 4.
- Produccion de tácticas y cadenas de reescritura (por ejemplo, `rw [mod_add, mod_2, ...]`), verificables por el kernel.
- Aprendizaje por adaptador: el modelo base conserva sus capacidades generales, pero el delta esta especializado en el dominio de prueba.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de la construccion de pruebas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking, vision, audio).
- El adaptador no es autonomo: requiere el modelo base cuantizado y el cargador especifico.

## Casos de uso

- Investigacion reproducible en demostracion automatica: el repositorio sirve como registro auditable de una ronda de entrenamiento con pre-registro, permitiendo replicar el experimento y comparar la evolucion de la perdida dentro de la ronda.
- Estudio de senales tempranas de aprendizaje en LoRA: la aparicion de una cadena `rw` valida en la ronda 3 es un indicador cualitativo util para analizar como emerge el comportamiento de reescritura en modelos MoE.
- Analisis de evaluacion estricta por kernel: util para quienes disenan pipelines de evaluacion que solo aceptan pruebas verificadas, sin puntuaciones heuristicas.
- Base para experimentos de destilacion de tacticas Lean: el delta puede servir como punto de partida para ajustes posteriores con mas datos o mayor rango.
- Docencia sobre limites de los adaptadores de bajo rango: el caso 0/6 documenta de forma honesta que un LoRA de rango 8 con 72 pasos no basta para adquirir capacidad de prueba.
- Auditoria de licencias y trazabilidad: el repositorio incluye `state.json` y referencias a recibos (`receipts/prover-24b/season-plan.json`, `season-none.json`) utiles para reproducir el historial de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Objetivos admitidos en holdout congelado (0-5) | 0 de 6 |
| Intervalo de confianza Wilson 95 % | [0,00, 0,39] |
| Intentos acumulados en la temporada | 36 |
| Admisiones acumuladas | 0 |
| Pasos acumulados | 72 (3 rondas x 24) |
| Tendencia de perdida | descendente dentro de la ronda 3 (`loss_first20` → `loss_last20`) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 24.000 millones de parametros totales y se sirve en int4, por lo que se requiere el payload cuantizado completo en memoria; el adaptador LoRA anade una huella marginal (rango 8, all-linear).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo base en int4, se situa en el rango de GPUs de centro de datos (A100, H100) o configuraciones multi-GPU consumer de gama alta; el autor no lo especifica.
- Cabe en GPU consumer: no confirmado. El requisito de cargar el payload int4 completo del modelo base hace improbable su ejecucion en una unica GPU consumer de 24 GB sin tecnicas adicionales de offload.
- Opciones de despliegue: el autor solo documenta la carga via `peft` + `patch_moe_quant` sobre el payload int4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B · prover r3 | 24B totales / 2B activos | no disponible | LoRA rango 8 sobre MoE, dominio Lean | MPL-2.0 | Adaptador, requiere payload int4 |
| LiquidAI/LFM2.5-24B-A2B (base) | 24B totales / 2B activos | no disponible | MoE generalista | no disponible | Modelo base |
| Adaptadores prover comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El adaptador no admite ningun objetivo del holdout congelado: 0 de 6 en la ronda 3 y 0 de 36 en el acumulado de la temporada.
- No es un demostrador utilizable en produccion; el autor lo describe como registro de temporada (`season-none.json`).
- La perdida no es comparable entre rondas, porque cada ronda entrena sobre filas distintas; solo es interpretable la direccion dentro de la ronda.
- No es un modelo autonomo: depende del payload int4 del modelo base y del cargador `patch_moe_quant`.
- Riesgo de alucinacion en la generacion de tacticas no verificadas; la unica validacion fiable es el kernel de Lean.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; el entrenamiento se centra en un dominio formal, no linguistico.
- Licencia: etiqueta `other` en Hugging Face con remision a MPL-2.0 en el monorepo; conviene verificar los terminos exactos antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-prover-r3
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Payload int4: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack
- Licencia (monorepo): https://github.com/forkjoin-ai/monorepo/blob/main/LICENSE
- Recibos de la temporada: `receipts/prover-24b/season-plan.json`, `receipts/prover-24b/season-none.json`
- Documento de referencia: `open-source/gnosis/gnosis-ken/CORTEX.md` §5ep–§5ex
