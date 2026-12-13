# forkjoin-ai/lfm2.5-24b-a2b-prover-r1

## Resumen

LFM2.5-24B-A2B · prover LoRA r1 es un adaptador LoRA de rango 8 publicado por forkjoin-ai sobre el modelo base LiquidAI/LFM2.5-24B-A2B, un transformer de tipo mezcla de expertos (MoE) con 24.000 millones de parametros totales y 2.000 millones activos por token. El adaptador no es un modelo autonomo: requiere el payload cuantizado a int4 del autor (forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack) y un cargador especifico (patch_moe_quant) para poder instanciarse con PEFT.

El objetivo declarado es la demostracion automatica de teoremas en Lean. Se entreno sobre el fichero prover-train.jsonl y se evaluo exclusivamente con el kernel de Lean sobre seis objetivos congelados de validacion (holdout 0-5), sin intervencion humana en la valoracion. El resultado de la primera ronda de la temporada pre-registrada es de 0/6 admisiones, con un intervalo de confianza de Wilson al 95% de [0,00, 0,39]: el adaptador no admite ningun objetivo.

La relevancia de esta ficha es fundamentalmente metodologica. El autor documenta explicitamente que el adaptador degrada el seguimiento de instrucciones y emite un bloque de llamada a herramienta tras la palabra clave sorry, y lo describe como un registro de temporada y no como un prover utilizable. Es, por tanto, un ejemplo de publicacion negativa con trazabilidad de recibos (receipts/prover-24b/season-none.json) mas que una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; adaptador LoRA de rango 8 con objetivos all-linear |
| Parametros totales | 24.000 millones (modelo base LFM2.5-24B-A2B) |
| Parametros activos | 2.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (payload requerido: lfm2.5-24b-a2b-moe-int4pack) |
| Idiomas soportados | no disponible |
| Licencia | MPL-2.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (final/adapter_model.safetensors) + adapter_config.json + state.json |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia LFM2 de LiquidAI, con 24.000 millones de parametros totales y 2.000 millones activos, distribuido por el autor en un payload cuantizado a int4 que debe cargarse mediante la utilidad patch_moe_quant. Sobre esa base se aplica un adaptador LoRA de rango 8 con objetivos all-linear, es decir, modulos lineales de atencion y de expertos. El adaptador se entrena en PEFT y se serializa en un unico fichero safetensors dentro del subdirectorio final.

El entrenamiento corresponde a la ronda 1 de un plan de temporada pre-registrado de seis rondas (receipts/prover-24b/season-plan.json). Cada ronda consume las siguientes 24 filas de prover-train.jsonl, de modo que la perdida no es comparable entre rondas: solo tiene sentido la direccion dentro de la ronda (loss_first20 hacia loss_last20). El adaptador final acumula 24 pasos. La evaluacion se realiza unicamente con el kernel de Lean sobre los objetivos congelados 0-5, sin juez humano ni modelo evaluador. No se documentan en la informacion disponible el volumen total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base, condicionada por el adaptador LoRA.
- Generacion de codigo Lean orientada a demostracion de teoremas, aunque el autor confirma que no admite ningun objetivo del holdout.
- Soporte de tool calling: el adaptador emite bloques de llamada a herramienta, si bien el autor lo registra como un defecto (emision tras la palabra clave sorry) y no como una capacidad deseada.
- Razonamiento multi-paso: no verificado; el adaptador degrada el seguimiento de instrucciones segun la model card.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Auditoria de metodologia de evaluacion: el adaptador y sus recibos sirven como caso de estudio reproducible de un ciclo pre-registrado con resultado negativo, util para disenar protocolos de evaluacion de provers.
- Reproduccion de experimentos de LoRA sobre MoE cuantizado: permite validar el pipeline patch_moe_quant + PEFT con un payload int4 y un adaptador de rango 8 sobre objetivos Lean congelados.
- Linea base negativa en comparativas de provers: al estar documentado como 0/6 admisiones, puede usarse como referencia inferior frente a adaptadores o modelos que si demuestren teoremas.
- Investigacion sobre degradacion de instrucciones: el fallo documentado (bloque de tool call tras sorry) es un caso concreto para estudiar como el ajuste fino estrecho sobre datos de prueba afecta al seguimiento de instrucciones del modelo base.
- Formacion y docencia: ejemplo real de publicacion de resultados negativos con trazabilidad de recibos y limites estadisticos explicitos (Wilson 95% [0,00, 0,39]).
- Pruebas de infraestructura de carga: validar el cargador de payload int4 y la integracion con transformers y PEFT antes de desplegar adaptadores utiles sobre la misma base.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Objetivos admitidos en holdout congelado 0-5 | 0/6 |
| Intervalo de confianza de Wilson al 95% | [0,00, 0,39] |
| Intentos totales acumulados | 36 |
| Admisiones acumuladas | 0 |
| Pasos de entrenamiento de la ronda | 24 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la admision por el kernel de Lean sobre el holdout congelado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el payload int4 de un modelo de 24.000 millones de parametros requiere aproximadamente 12-14 GB solo para pesos, mas overhead de activaciones y del cargador, por lo que en la practica se recomienda al menos 24 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del payload int4, tarjetas de 24 GB o superiores (RTX 4090, A100, H100) son las candidatas razonables.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) con el payload int4, aunque no esta confirmado por el autor.
- Opciones de despliegue: transformers + PEFT + patch_moe_quant (unica ruta documentada). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Lean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forkjoin-ai/lfm2.5-24b-a2b-prover-r1 | 24B totales / 2B activos (LoRA r8) | no disponible | 0/6 en holdout congelado | MPL-2.0 | Hugging Face (adaptador, requiere payload int4) |
| LiquidAI/LFM2.5-24B-A2B (base) | 24B totales / 2B activos | no disponible | no disponible | no disponible | Hugging Face |
| Adaptadores prover comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos prover comparables en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- No admite ningun objetivo del holdout congelado: 0/6 en la ronda 1 y 0 admisiones en 36 intentos acumulados.
- No es un modelo autonomo: requiere el payload int4 (lfm2.5-24b-a2b-moe-int4pack) y el cargador patch_moe_quant.
- Degrada el seguimiento de instrucciones del modelo base y emite un bloque de llamada a herramienta tras la palabra clave sorry.
- La perdida no es comparable entre rondas del plan de temporada; solo la direccion dentro de cada ronda es interpretable.
- El autor lo describe explicitamente como registro de temporada, no como prover utilizable (veredicto en receipts/prover-24b/season-none.json).
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; el fallo observado es de tipo procedimental (tool call espuria) mas que de contenido.
- Restricciones de licencia: MPL-2.0, que permite uso comercial con obligaciones de copyleft sobre los ficheros modificados; conviene revisar el LICENSE del monorepo del autor.
- Caveat para produccion: no desplegar como prover; cualquier uso debe limitarse a investigacion, auditoria o reproduccion de experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-prover-r1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Payload int4 requerido: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack
- Licencia (MPL-2.0): https://github.com/forkjoin-ai/monorepo/blob/main/LICENSE
- Repositorio del autor: https://github.com/forkjoin-ai/monorepo
