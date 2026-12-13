# forkjoin-ai/lfm2.5-24b-a2b-prover-r6

## Resumen

LFM2.5-24B-A2B prover r6 es un adaptador LoRA (rango 8, objetivos all-linear) construido sobre el modelo base LiquidAI/LFM2.5-24B-A2B, un transformer de tipo mixture-of-experts con 24.000 millones de parametros totales y 2.000 millones activos. Lo publica el usuario forkjoin-ai como registro de la sexta y ultima ronda de una temporada de entrenamiento pre-registrada de seis rondas, orientada a la demostracion automatica de teoremas en Lean. El adaptador se entreno sobre el fichero prover-train.jsonl y se evaluo exclusivamente con el kernel de Lean sobre un conjunto congelado de objetivos (holdout 0-5).

El resultado declarado por el autor es contundente: 0 de 6 admisiones en la ronda 6, con un intervalo de confianza de Wilson al 95% de [0,00, 0,39]. Acumulando las seis rondas, 36 intentos y 0 admisiones. El propio autor califica el artefacto como "registro de temporada, no un prover utilizable", y la verificacion registrada en receipts/prover-24b/season-none.json confirma el veredicto negativo.

Por tanto, este repositorio no debe evaluarse como un modelo listo para produccion ni como una mejora del modelo base: es documentacion reproducible de un experimento fallido. Su interes es metodologico (diseno pre-registrado, evaluacion por kernel, intervalos de confianza) y no funcional. El repositorio pesa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8, all-linear) sobre transformer MoE LFM2.5-24B-A2B |
| Parametros totales | 24.000 millones (modelo base); adaptador LoRA de rango 8, numero exacto no disponible |
| Parametros activos | 2.000 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (payload forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack, bits=4) |
| Idiomas soportados | no disponible |
| Licencia | MPL-2.0 (segun model card; el campo de licencia de Hugging Face figura como "other") |
| Formato de pesos | safetensors (final/adapter_model.safetensors) + adapter_config.json + state.json |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre el modelo base LFM2.5-24B-A2B, que es un transformer con capas mixture-of-experts: 24.000 millones de parametros totales y 2.000 millones activos por token. El adaptador en si es un LoRA de rango 8 con objetivos all-linear. La carga requiere el payload cuantizado a int4 (lfm2.5-24b-a2b-moe-int4pack) y un cargador especifico (patch_moe_quant.load_payload_model), por lo que no es un modelo autonomo.

El entrenamiento sigue un plan pre-registrado de seis rondas (receipts/prover-24b/season-plan.json). Cada ronda consume las siguientes 24 filas de prover-train.jsonl y ejecuta 24 pasos; la ronda 6 acumula 144 pasos totales. La evaluacion se realiza unicamente con el kernel de Lean sobre objetivos congelados 0-5 del holdout, sin metrica de loss comparable entre rondas (el autor advierte que solo la direccion dentro de ronda, loss_first20 a loss_last20, tiene significado). No se documentan datos de RLHF, DPO ni composicion del dataset mas alla del fichero de entrenamiento citado.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base LFM2.5-24B-A2B (capacidades heredadas, no verificadas en este adaptador).
- Generacion de codigo y demostraciones en Lean: objetivo declarado del adaptador, aunque con 0 admisiones en el holdout congelado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- El adaptador en si no aporta capacidades funcionales verificadas: su unico resultado registrado es negativo (0/6).

## Casos de uso

- Reproducibilidad de experimentos fallidos: sirve como registro auditable de un plan pre-registrado de seis rondas, con ficheros de estado (state.json) y veredictos (season-none.json) que permiten reconstruir el proceso y citarlo en articulos sobre sesgo de publicacion.
- Investigacion en demostracion automatica de teoremas: permite estudiar por que un LoRA de rango 8 sobre un MoE de 24B no mueve la tasa de admision en Lean, y comparar con variantes de mayor rango o con ajuste completo.
- Diseno de protocolos de evaluacion: el uso exclusivo del kernel de Lean y de intervalos de Wilson es un ejemplo concreto de evaluacion estricta que puede adoptarse en otros proyectos de razonamiento formal.
- Docencia y formacion: util como caso practico de entrenamiento LoRA sobre modelos MoE cuantizados a int4 y de las limitaciones del ajuste de bajo rango.
- Auditoria de temporadas de entrenamiento: el par state.json y los receipts permiten reanudar o contrastar rondas en un pipeline de experimentacion.
- No recomendado para atencion al cliente, generacion de codigo en produccion, agentes autonomos ni ninguna aplicacion que requiera un prover funcional: el autor lo desaconseja explicitamente.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Admisiones en holdout congelado (objetivos 0-5), ronda 6 | 0/6 |
| Intervalo de confianza Wilson 95% (ronda 6) | [0,00, 0,39] |
| Admisiones acumuladas en la temporada (6 rondas) | 0/36 |
| Pasos acumulados | 144 (24 por ronda) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el modelo base tiene 24.000 millones de parametros y el adaptador requiere el payload int4, lo que reduce el peso pero no se documenta el consumo exacto.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del base, cabria esperar GPUs de clase A100/H100 para el modelo completo, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; el payload int4 podria permitir su carga en GPUs de 24 GB, pero no hay datos verificados.
- Opciones de despliegue: carga via PEFT (PeftModel.from_pretrained) junto con patch_moe_quant.load_payload_model; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Lean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forkjoin-ai/lfm2.5-24b-a2b-prover-r6 | 24B totales / 2B activos (base) | no disponible | 0/6 en holdout congelado | MPL-2.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM2.5-24B-A2B (base) | 24B totales / 2B activos | no disponible | no disponible | no disponible | Hugging Face |
| forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack | 24B totales / 2B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros provers comparables (por ejemplo, adaptadores sobre modelos de la familia DeepSeek-Prover o Kimina-Prover) en la informacion proporcionada, por lo que la comparativa se limita a los artefactos citados en la propia model card.

## Limitaciones y advertencias

- El adaptador no admite ningun objetivo en el holdout congelado: 0/6 en la ronda 6 y 0/36 en la temporada completa.
- No es un prover utilizable; el autor lo describe como registro de temporada, no como modelo funcional.
- La loss no es comparable entre rondas, ya que cada ronda entrena sobre las siguientes 24 filas; solo la direccion dentro de ronda tiene significado.
- Requiere el payload int4 y un cargador especifico (patch_moe_quant); no es un modelo autonomo.
- Licencia MPL-2.0 segun la model card, aunque el campo de licencia de Hugging Face figura como "other": conviene verificar el fichero LICENSE del monorepo antes de cualquier uso comercial.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; al heredar el modelo base, estos serian los del LFM2.5-24B-A2B, no evaluados aqui.
- El repositorio tiene 0,0 GB y 0 descargas: no hay evidencia de uso ni validacion por terceros.
- El resultado negativo con 36 intentos no permite descartar mejoras con otros rangos, datos o duraciones, pero el diseno pre-registrado se declara cerrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-prover-r6
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Payload int4: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack
- Licencia (monorepo): https://github.com/forkjoin-ai/monorepo/blob/main/LICENSE
- Receipts y plan de temporada: receipts/prover-24b/season-plan.json y receipts/prover-24b/season-none.json (rutas citadas en la model card)
- Documentacion interna de referencia: open-source/gnosis/gnosis-ken/CORTEX.md, secciones 5ep a 5ex (ruta citada en la model card)
