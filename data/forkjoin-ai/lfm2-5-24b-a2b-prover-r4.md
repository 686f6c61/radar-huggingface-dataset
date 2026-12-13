# forkjoin-ai/lfm2.5-24b-a2b-prover-r4

## Resumen

LFM2.5-24B-A2B prover r4 es un adaptador LoRA de rango 8 sobre el modelo base LiquidAI/LFM2.5-24B-A2B, un transformer con mezcla de expertos (MoE) de 24.000 millones de parametros totales y 2.000 millones activos, segun la nomenclatura del identificador. Lo publica el usuario forkjoin-ai como parte de una temporada de entrenamiento pre-registrada de seis rondas orientada a la demostracion automatica de teoremas en Lean. No es un modelo autonomo: requiere el payload cuantizado a int4 del modelo base y un cargador especifico (`patch_moe_quant`) para funcionar.

El objetivo declarado es la prueba formal de teoremas evaluada exclusivamente por el kernel de Lean sobre un conjunto de metas congeladas (0-5). El resultado de la ronda 4 es explicito en la model card: 0 de 6 admisiones, con un intervalo de confianza de Wilson al 95% de [0,00, 0,39]. El autor acumula 36 intentos y 0 admisiones en las rondas registradas, y califica el adaptador como "registro de temporada, no un prover usable". La relevancia de esta ficha es, por tanto, documental: ilustra un caso de entrenamiento con protocolo pre-registrado y evaluacion por verificador formal, no una herramienta lista para produccion.

La licencia declarada es MPL-2.0, aunque la etiqueta de Hugging Face figura como "other". El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB (solo pesos del adaptador, no el modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, segun tags y model card; modelo base LFM2.5-24B-A2B |
| Parametros totales | 24.000 millones (modelo base, segun nomenclatura del identificador) |
| Parametros activos | 2.000 millones (modelo base, segun nomenclatura del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (payload del modelo base requerido por el adaptador); el adaptador en si es safetensors en precision de entrenamiento LoRA |
| Idiomas soportados | no disponible |
| Licencia | MPL-2.0 (etiqueta HF: other) |
| Formato de pesos | safetensors (LoRA, `final/adapter_model.safetensors`); requiere payload int4 del base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base MoE de 24.000 millones de parametros totales y 2.000 millones activos, segun la convencion de nombres LFM2.5-24B-A2B. El LoRA tiene rango 8 y se dirige a todas las capas lineales (`all-linear targets`), con 96 pasos acumulados en el momento de la publicacion. La ronda 4 entrena sobre las siguientes 24 filas de `prover-train.jsonl` respecto a la ronda 3, por lo que la perdida no es comparable entre rondas: solo tiene sentido la direccion dentro de la ronda (`loss_first20` a `loss_last20`).

La evaluacion se realiza exclusivamente con el kernel de Lean sobre metas congeladas 0-5, sin juicio humano ni heuristica de similitud. El protocolo es pre-registrado en `receipts/prover-24b/season-plan.json` y el veredicto de la temporada se registra en `receipts/prover-24b/season-none.json`. No se documentan en la model card el numero total de tokens de entrenamiento, la composicion del dataset mas alla de `prover-train.jsonl`, ni si hubo RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generacion de texto orientada a la formalizacion y prueba de teoremas en Lean, limitada al dominio del entrenamiento (metas de `prover-train.jsonl`).
- Razonamiento multi-paso sobre objetivos de prueba, segun el diseno del entrenamiento (rondas de 24 pasos).
- No hay evidencia de soporte de tool calling ni function calling en la informacion disponible.
- No hay evidencia de capacidades de vision, audio ni modo thinking documentadas.
- Capacidades multilingues: no disponibles.
- En la practica, la capacidad medida es nula en el holdout congelado (0 de 6 admisiones), por lo que no debe considerarse un prover funcional.

## Casos de uso

- Investigacion sobre protocolos de entrenamiento pre-registrado: el adaptador y sus receipts sirven como ejemplo reproducible de como estructurar una temporada de seis rondas con evaluacion por verificador formal y registro de veredictos.
- Estudio de senales de perdida frente a metricas de tarea: util para analizar por que la perdida baja mientras la tasa de admision en Lean permanece a cero, un fenomeno relevante en alineacion de modelos con verificadores.
- Reproduccion de experimentos de LoRA sobre modelos MoE cuantizados a int4: el par adaptador + cargador `patch_moe_quant` documenta un flujo de carga no estandar que puede reutilizarse en otros experimentos.
- Auditoria de evaluacion con kernel Lean: el intervalo de Wilson reportado permite comparar metodos de estimacion de incertidumbre en conjuntos de holdout muy pequenos (n=6).
- Docencia sobre limitaciones de los adaptadores LoRA: caso concreto de por que un adaptador de rango 8 con 96 pasos no basta para una tarea de razonamiento formal.
- Base para futuras rondas: `state.json` permite reanudar el entrenamiento desde el punto exacto (rows_seen / steps) en la siguiente ronda de la temporada.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Admision en Lean, holdout congelado 0-5 | 0/6 | Intervalo de Wilson 95%: [0,00, 0,39] |
| Admisiones acumuladas en la temporada | 0/36 | Cinco rondas de 24 pasos mas la sexta, sin admisiones |
| Perdida | Descendente dentro de la ronda | No comparable entre rondas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 24.000 millones de parametros; en int4 el payload ocupa aproximadamente 12-14 GB, mas overhead de activaciones y cache KV. El adaptador LoRA anade un coste minimo (rango 8, todas las lineales).
- GPU recomendadas: para el base en int4, una RTX 4090 (24 GB) o A100 40 GB; para precision completa, A100 80 GB o H100.
- Cabe en GPU de consumo: si, en RTX 4090 y en GPUs de 24 GB o mas con el payload int4, siempre que el cargador `patch_moe_quant` sea compatible con el runtime.
- Opciones de despliegue: el flujo documentado usa `peft` + `patch_moe_quant` sobre transformers. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en prover | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B prover r4 (este) | 24B totales / 2B activos (base) + LoRA r8 | no disponible | 0/6 en holdout Lean | MPL-2.0 | Adaptador en HF, requiere base int4 |
| Modelo base LFM2.5-24B-A2B | 24B totales / 2B activos | no disponible | No evaluado como prover en esta ficha | no disponible | HF (LiquidAI) |
| Otros provers especializados en Lean | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables de otros provers en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- No admite ninguna meta en el holdout congelado: 0 de 6 en la ronda 4 y 0 de 36 acumuladas en la temporada. No es un prover usable.
- La perdida no es comparable entre rondas; solo la direccion dentro de la ronda es informativa.
- No es un modelo autonomo: requiere el payload int4 del base y el cargador `patch_moe_quant`.
- El conjunto de evaluacion es muy pequeno (n=6), lo que produce intervalos de confianza amplios ([0,00, 0,39]) y limita cualquier conclusion.
- Riesgo de alucinacion en generacion de pruebas: sin admision por kernel, las salidas no son verificables formalmente.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MPL-2.0 con etiqueta HF "other": conviene revisar el fichero LICENSE del repositorio antes de uso comercial; el autor remite al monorepo de GitHub.
- Uso en produccion desaconsejado: el propio autor lo califica como registro de temporada, no como herramienta.

## Enlaces

- Hugging Face: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-prover-r4
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Payload int4: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack
- Licencia (monorepo): https://github.com/forkjoin-ai/monorepo/blob/main/LICENSE
- Receipts de la temporada: `receipts/prover-24b/season-plan.json` y `receipts/prover-24b/season-none.json` (referenciados en la model card; no se proporciona URL directa)
