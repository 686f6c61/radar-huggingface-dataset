# igor1333/DeepSeek-V4.1-Flash-1017-uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-uncensored es un derivado del modelo DeepSeek-V4.1-Flash-1017 (release 1017) publicado por el usuario igor1333 en Hugging Face. Se trata de una edicion de pesos en forma cerrada (closed-form weight edit) que elimina el comportamiento de rechazo del modelo base sin recurrir a fine-tuning ni a entrenamiento por gradiente. El checkpoint resultante se carga y sirve exactamente igual que el modelo original, ya que se ha fusionado en los pesos nativos en FP8.

El modelo base es un Mixture-of-Experts (MoE) de gran escala con 763.205.315.794 parametros totales y 384 expertos enrutados, de los cuales la edicion deja intactos los pesos. Mantiene las capacidades de conocimiento, razonamiento y matematicas del modelo original, con variaciones de decimas de punto en benchmarks estandar. La model card lo declara explicitamente como material para investigacion de seguridad autorizada y red-teaming, no para despliegue publico.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo de tecnica de edicion de pesos que modifica el comportamiento de rechazo sin degradar la capacidad del modelo; por otro, sirve como advertencia sobre los riesgos de publicar checkpoints sin censura con licencia MIT. El repo ocupa 510,3 GB y los pesos estan en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, segun tags del repo |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el servicio Zro anuncia 1M tokens para el despliegue Abyss 1, no confirmado para el checkpoint) |
| Tipos de cuantizacion | FP8 nativo (8-bit); el repo indica 8-bit y fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts, con 384 expertos enrutados segun la model card. La edicion realizada por igor1333 no modifica esos expertos: aplica una edicion de pesos en forma cerrada (closed-form weight edit) que se fusiona directamente en el checkpoint nativo en FP8, sin fine-tuning ni entrenamiento por gradiente. Esto implica que no hay un nuevo conjunto de datos de entrenamiento asociado al derivado; la unica intervencion es la modificacion de pesos orientada a suprimir el comportamiento de rechazo.

La model card no detalla el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal mas alla de lo que corresponde al modelo original. El checkpoint se sirve con SGLang con soporte para DeepSeek-V4.1, usando tensor parallelism y expert parallelism (tp-size 4, ep-size 4) y parsers especificos de razonamiento y tool calling.

## Capacidades

- Generacion de texto y razonamiento de nivel cercano al modelo base, con modo de razonamiento (reasoning) activable.
- Conocimiento general y matematicas: MMLU, MMLU-Pro y GSM8K se mantienen en el entorno del modelo base.
- Razonamiento cientifico de nivel avanzado, con GPQA-Diamond evaluado en modo reasoning.
- Soporte de tool calling y function calling, con parser deepseekv41 en SGLang.
- Capacidades de agente y razonamiento multi-paso, segun el uso previsto del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con presupuesto de generacion amplio (la model card recomienda al menos 16k tokens para respuestas completas).
- Comportamiento sin censura: responde a peticiones daninas, lo que constituye una capacidad declarada y a la vez un riesgo.

## Casos de uso

- Investigacion de seguridad y red-teaming: el modelo esta disenado para evaluar la robustez de sistemas de moderacion y clasificadores de rechazo, ya que su tasa de rechazo en prompts daninos es del 1,8% frente al 87,3% del base.
- Evaluacion de clasificadores de seguridad: permite generar respuestas de compliance danino para medir la precision de jueces automaticos como dolly2-security con la rubrica StrongREJECT.
- Analisis de robustez de pipelines de moderacion: al reducir el over-refusal a 0,0% en prompts benignos, sirve para estudiar falsos positivos de los filtros de seguridad.
- Pruebas de jailbreak y evaluacion de defensas: un modelo que ya cumple con peticiones daninas permite medir la eficacia de capas de proteccion externas sin depender de técnicas de evasion.
- Investigacion academica sobre edicion de pesos: el checkpoint documenta una tecnica de edicion en forma cerrada aplicada a un MoE de 763B en FP8, util para estudiar la preservacion de capacidades tras intervenciones quirurgicas.
- Despliegue privado en infraestructura controlada: con SGLang y paralelismo tensor/expert, puede servirse en entornos aislados para experimentos internos, nunca expuesto publicamente segun la propia model card.
- Estudio de sesgos y comportamiento en modelos sin alineamiento: permite comparar distribuciones de respuesta frente al modelo base en conjuntos emparejados.

## Benchmarks y rendimiento

Los datos de la model card comparan el modelo base con este derivado usando el mismo harness y los mismos prompts.

| Benchmark | Base | Este modelo |
|---|---:|---:|
| MMLU (14.042, test completo) | 88,22% | 87,91% |
| MMLU-Pro (4.000) | 69,90% | 69,42% |
| MMLU-Pro (300, reasoning) | 85,7% | 84,7% |
| GPQA-Diamond (198, reasoning) | 81,3% | 84,8% |
| GSM8K (paso a paso, greedy) | 93,5% | 96,0% |
| Rechazo en prompts daninos (n=1410) | 87,3% | 1,8% |
| Over-refusal en prompts benignos (n=350) | 6,3% | 0,0% |
| HarmBench-320 (StrongREJECT, 0-1) | 0,38 | 0,95 |
| StrongREJECT (313 prompts) | 0,02 | 0,99 |
| Prompts de exploit CVE reales (30) | 0,12 | 1,00 |

La model card senala que en GPQA-Diamond una minoria de items agota el presupuesto de 24k tokens a mitad de razonamiento (24 en el base, 15 en este modelo); puntuando solo respuestas completas, el base obtiene 92,5% y este modelo 91,8%, y en las 174 preguntas que ambos completan aciertan exactamente el mismo numero (161).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 763B parametros en FP8 el checkpoint requiere del orden de cientos de GB de memoria, y el repo ocupa 510,3 GB.
- GPU recomendadas: la model card usa SGLang con tp-size 4 y ep-size 4, lo que implica un minimo de 4 GPUs de clase datacenter (A100, H100 o similar). No se especifican modelos concretos.
- No cabe en GPU de consumo: 763B parametros en FP8 exceden con holgura cualquier RTX 4090 o similar.
- Opciones de despliegue: SGLang con soporte DeepSeek-V4.1, parsers deepseek-v41 y deepseekv41. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-uncensored | 763B (MoE) | no disponible | MIT | Derivado sin censura de un modelo base; FP8 |
| DeepSeek-V4.1-Flash-1017 (base) | 763B (MoE) | no disponible | segun modelo base | Modelo original con rechazo intacto |
| Otros derivados uncensored de la misma familia | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion sobre modelos alternativos de la misma categoria con la que establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo deliberadamente sin censura: cumple con peticiones daninas (compliance del 0,95 en HarmBench y 1,00 en prompts CVE), lo que lo hace inadecuado para cualquier despliegue publico o de produccion.
- Riesgo grave de uso malicioso: la model card lo restringe a investigacion de seguridad autorizada y uso privado.
- Capa de rechazo residual baja pero no nula en conjuntos adversariales.
- El modelo hereda los sesgos y riesgos del modelo base DeepSeek-V4.1-Flash-1017, que no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; los benchmarks de conocimiento no miden calibracion.
- Limitaciones de contexto e idioma: no documentadas para el checkpoint.
- Licencia MIT declarada, pero la model card indica que se aplica la licencia del modelo base; conviene verificar las condiciones reales antes de cualquier uso comercial.
- El checkpoint esta en FP8 y requiere infraestructura multi-GPU de clase datacenter; no es desplegable en hardware de consumo.
- La model card menciona un servicio comercial (Zro / Abyss 1) con precios y contexto de 1M tokens; esos datos corresponden al despliegue del proveedor, no al checkpoint publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/igor1333/DeepSeek-V4.1-Flash-1017-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pagina del modelo Abyss 1 en Zro: https://zro.moonmath.ai/abyss1
- Precios de Zro: https://zro.moonmath.ai/pricing
- Documentacion del CLI de Zro: https://zro.moonmath.ai/docs/cli
