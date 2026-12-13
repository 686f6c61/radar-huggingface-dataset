# forkjoin-ai/lfm2.5-24b-a2b-prover-r5

## Resumen

LFM2.5-24B-A2B · prover LoRA r5 es un adaptador LoRA de rango 8 sobre el modelo base LiquidAI/LFM2.5-24B-A2B, una arquitectura MoE (mixture of experts) de 24.000 millones de parametros totales y 2.000 millones de parametros activos. Lo publica el usuario forkjoin-ai en Hugging Face como parte de una temporada de experimentos pre-registrada de seis rondas orientada al razonamiento formal y la demostracion automatica de teoremas en Lean. El adaptador se entrena sobre el fichero prover-train.jsonl y se evalua exclusivamente con el kernel de Lean sobre un conjunto congelado de objetivos 0 a 5.

El resultado declarado por el propio autor es contundente: 0 de 6 objetivos admitidos, con un intervalo de confianza Wilson del 95% de [0,00, 0,39]. A lo largo de 36 intentos repartidos en seis rondas de 24 pasos cada una, el modelo no logro ninguna admision y la perdida aumento dentro de la ronda. El autor lo describe explicitamente como un registro de temporada y no como un prover utilizable.

La relevancia de esta ficha es fundamentalmente metodologica: documenta un caso de publicacion transparente de un resultado negativo en el ambito del razonamiento formal, con trazabilidad de recibos y evaluacion por kernel. No debe confundirse con un modelo listo para produccion. El adaptador requiere el payload int4 del modelo base y un cargador especifico (patch_moe_quant), por lo que no es un modelo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre base LFM2.5; adaptador LoRA de rango 8 con objetivos all-linear |
| Parametros totales | 24.000 millones (modelo base); adaptador LoRA de rango 8 |
| Parametros activos | 2.000 millones (modelo base, segun nomenclatura A2B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (payload requerido: forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack) |
| Idiomas soportados | no disponible |
| Licencia | MPL-2.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (adapter_model.safetensors en subcarpeta final/) |

## Arquitectura y entrenamiento

El adaptador se monta sobre LiquidAI/LFM2.5-24B-A2B, un transformer con mezcla de expertos de 24.000 millones de parametros totales y 2.000 millones activos. El adaptador en si es un LoRA de rango 8 con objetivos all-linear, guardado en final/adapter_model.safetensors tras 120 pasos acumulados. El entrenamiento sigue un plan pre-registrado de seis rondas (season-plan.json); cada ronda entrena sobre las siguientes 24 filas de prover-train.jsonl, de modo que la perdida no es comparable entre rondas y solo tiene sentido la direccion dentro de cada ronda (loss_first20 frente a loss_last20). En la ronda 5 la perdida aumento dentro de la ronda.

La evaluacion se realiza exclusivamente mediante el kernel de Lean sobre objetivos congelados 0 a 5, sin juicio humano ni metricas de similitud de texto. El veredicto registrado es receipts/prover-24b/season-none.json. No se documentan en la informacion disponible detalles sobre el volumen total de tokens de entrenamiento, la composicion del dataset mas alla del fichero prover-train.jsonl, ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base LFM2.5-24B-A2B.
- Generacion de demostraciones formales en Lean (objetivo declarado del adaptador), aunque sin admisiones verificadas en el holdout congelado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Reanudacion de entrenamiento mediante state.json (rows_seen / steps).

## Casos de uso

- Investigacion sobre rendimiento de LoRA en razonamiento formal: el adaptador sirve como punto de partida documentado para reproducir o refutar el resultado negativo en tareas de demostracion en Lean, con recibos y plan pre-registrado.
- Auditoria de metodologia de evaluacion: util para estudiar como se disena una temporada de seis rondas con evaluacion por kernel y criterios de admision estrictos, y como se reporta un resultado 0/6 con intervalo de confianza.
- Estudio de degradacion de perdida en entrenamiento: el aumento de perdida dentro de la ronda 5 permite analizar inestabilidad en ajuste fino de bajo rango sobre modelos MoE cuantizados.
- Base para experimentos de destilacion de razonamiento formal: el adaptador puede servir como inicializacion en nuevas rondas o variantes con otro dataset de prover-train.
- Referencia de trazabilidad en publicaciones de IA abierta: el uso de ficheros de estado, recibos y veredictos JSON constituye un ejemplo de reproducibilidad para equipos que publican resultados negativos.
- Pruebas de integracion del cargador patch_moe_quant: util para validar pipelines de carga de payloads int4 con adaptadores PEFT en entornos de investigacion.

## Benchmarks y rendimiento

El unico resultado publicado en la informacion disponible es la evaluacion por kernel de Lean sobre el holdout congelado de objetivos 0 a 5:

| Metrica | Resultado |
|---|---|
| Objetivos admitidos (holdout 0-5) | 0 de 6 |
| Intervalo de confianza Wilson 95% | [0,00, 0,39] |
| Intentos totales en la temporada | 36 |
| Admisiones totales | 0 |
| Tendencia de perdida en ronda 5 | Aumento dentro de la ronda |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 24.000 millones de parametros y requiere el payload int4, lo que situa el peso en el orden de 12-14 GB solo para pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del base, se requeririan GPU de clase A100/H100 o multiples consumer de gama alta.
- Cabe en consumer GPU: no confirmado; el payload int4 podria aproximarse al limite de una RTX 4090 de 24 GB, pero no hay datos oficiales.
- Opciones de despliegue: carga via PEFT (PeftModel.from_pretrained) junto con patch_moe_quant.load_payload_model; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador mas alla del resultado 0/6 en Lean, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Rendimiento en Lean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forkjoin-ai/lfm2.5-24b-a2b-prover-r5 | 24B totales / 2B activos (base) + LoRA r8 | no disponible | 0/6 en holdout congelado | MPL-2.0 | Hugging Face (adaptador, requiere payload int4) |
| LiquidAI/LFM2.5-24B-A2B (base) | 24B totales / 2B activos | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de prover formal | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador no admite ningun objetivo en el holdout congelado: 0 de 6, con 36 intentos acumulados sin exito.
- No es un prover utilizable en produccion; el propio autor lo califica como registro de temporada.
- La perdida no es comparable entre rondas, ya que cada ronda entrena sobre las siguientes 24 filas; solo es interpretable la direccion dentro de la ronda.
- Requiere el payload int4 (forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack) y el cargador patch_moe_quant; no es un modelo autonomo.
- Licencia MPL-2.0: permite uso comercial con obligaciones de copyleft a nivel de fichero; conviene revisar el texto completo antes de integrarlo.
- Riesgo de alucinacion en generacion de demostraciones formales: el fallo del kernel de Lean es el mecanismo de deteccion, pero no hay garantia de correccion fuera del holdout evaluado.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- El intervalo de confianza Wilson [0,00, 0,39] refleja una muestra pequena (6 objetivos); no debe extrapolarse a una tasa de exito poblacional sin mas evidencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-prover-r5
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Payload int4: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack
- Licencia MPL-2.0: https://github.com/forkjoin-ai/monorepo/blob/main/LICENSE
