# naiss-se/hemma-inkling-2-mini-v0.5

## Resumen

`naiss-se/hemma-inkling-2-mini-v0.5` es un modelo de razonamiento en sueco derivado de `thinkingmachines/Inkling-2-Mini` mediante post-entrenamiento con GRPO directo on-policy. Lo desarrollan NAISS y Renaissance Labs, y esta orientado a tareas en sueco: agencias publicas, lenguaje claro (klarspråk), RAG con citas, uso de herramientas y gramatica. Se distribuye con licencia Apache 2.0 y cubre sueco e ingles.

El checkpoint conserva los expertos MoE del modelo base en cuantizacion NVFP4/MXFP8 (`hf_quant_config.json`) y fusiona 162 proyecciones de atencion entrenadas con GRPO (`q_proj`, `k_proj`, `v_proj`, `o_proj`). Incluye ademas un drafter especulativo nativo DSpark de 7 tokens (`mtp.safetensors`), que permite servir el modelo en vLLM con decodificacion especulativa y alcanzar hasta 196,9 tok/s en un solo flujo sobre una NVIDIA H200.

Su relevancia actual radica en que es un ejemplo de post-entrenamiento con verificadores deterministas y recompensas calibradas sobre un modelo MoE cuantizado, con resultados publicados en la suite sueca de EuroEval y un leaderboard en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, derivada de `thinkingmachines/Inkling-2-Mini`; tipo `inkling2_loop` segun tags |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los ejemplos de servicio de vLLM usan `--max-model-len 16384` |
| Tipos de cuantizacion | NVFP4 / MXFP8 en expertos MoE (via `hf_quant_config.json`); etiquetado como 8-bit / modelopt en los tags |
| Idiomas soportados | sueco (`sv`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 20,2 GB); incluye `mtp.safetensors` para el drafter DSpark |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, un MoE cuyos expertos permanecen intactos en NVFP4/MXFP8. El post-entrenamiento aplica GRPO directo on-policy durante 400 pasos sobre el dataset `naiss-se/svenska-rl`, con verificadores deterministas para entornos de agencia publica sueca, klarspråk, RAG con fundamento, uso de herramientas y gramatica. La recompensa se calibra con un juez llamado Ting (`CascadeRLJudge`), que aporta un bonus de calidad linguistica en sueco condicionado a que el verificador determinista pase.

Solo se actualizan y fusionan 162 proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), lo que preserva la eficiencia de los expertos cuantizados y permite servir el modelo con vLLM de forma directa. El checkpoint incluye el drafter especulativo nativo DSpark de 7 tokens, util para decodificacion especulativa en modo interactivo. La model card exige servir con `--reasoning-parser inkling` para separar correctamente las etiquetas think del contenido final.

## Capacidades

- Generacion de texto conversacional y razonamiento en sueco e ingles.
- Razonamiento con modo thinking separado mediante parser `inkling` (etiquetas think).
- Tool calling / function calling: el modelo incluye soporte nativo con `--enable-auto-tool-choice` y `--tool-call-parser inkling`.
- RAG con citas y abstencion: entrenado con contextos reales de dominio publico sueco (`swedish-dynaword`) para citar y abstenerse cuando corresponde.
- Redaccion en klarspråk (lenguaje claro administrativo sueco) con verificadores especificos.
- Tareas linguisticas suecas: gramatica y aceptabilidad, comprension lectora, NLI, NER, resumen, sentimiento y traduccion EN→SV.
- Decodificacion especulativa integrada con DSpark (7 tokens) para menor latencia en un solo flujo.

## Casos de uso

- Atencion al ciudadano en agencias publicas suecas: el modelo esta post-entrenado especificamente en entornos de agencia y klarspråk, con verificadores deterministas, por lo que puede redactar respuestas administrativas claras y ajustadas a normativa linguistica.
- Asistentes RAG con citas en corpus publicos suecos: entrenado con pasajes de dominio publico (`swedish-dynaword`) y evaluado en `ragtruth-sv` con una tasa de alucinacion del 1,25%, es adecuado para asistentes que deben citar fuentes o abstenerse.
- Traduccion automatica EN→SV en produccion: obtiene 66,30 chrF3++ en `flores-en-sv` y 57,30 en `wmt24pp-en-sv`, util para pipelines de localizacion de contenido administrativo o tecnico.
- Clasificacion y extraccion de informacion en sueco: NER (`suc3`, 64,36 micro-F1 sin MISC), analisis de sentimiento (`swerec`, 75,35 MCC) y NLI (`winogrande-sv`, 84,26% de precision) para procesamiento de documentos y encuestas.
- Agentes con uso de herramientas en flujos administrativos: soporta tool calling nativo con parser `inkling` y decodificacion especulativa DSpark para reducir latencia en interacciones de un solo flujo (196,9 tok/s en H200).
- Servicio de alto rendimiento en lote: en modo estandar con vLLM alcanza 795,6 tok/s agregados con 8 flujos concurrentes en una H200, adecuado para procesamiento masivo de documentos suecos.
- Evaluacion educativa y razonamiento tipo examen: 89,37% de precision en `skolprov` (prueba escolar sueca) y 94,75% en `zebra-puzzles-easy-sv`, util para tutoria o generacion de ejercicios verificados.

## Benchmarks y rendimiento

Resultados publicados en la model card (EuroEval Swedish, zero-shot con `--generative-type reasoning` y `--reasoning-parser inkling`):

| Tarea sueca | Metrica | Resultado |
|---|---|---|
| `skolprov` (prueba escolar / HP) | MCC / Accuracy | 86,03 (89,37% acc) |
| `zebra-puzzles-easy-sv` | Cell-wise / Puzzle | 95,58 (94,75% puzzle) |
| `winogrande-sv` | MCC / Accuracy | 69,13 (84,26% acc) |
| `swerec` (sentimiento) | MCC | 75,35 |
| `multi-wiki-qa-sv` (comprension lectora) | F1 | 74,22 |
| `flores-en-sv` (traduccion EN→SV) | chrF3++ | 66,30 |
| `wmt24pp-en-sv` (traduccion EN→SV) | chrF3++ | 57,30 |
| `suc3` (NER sueco) | Micro-F1 (sin MISC) | 64,36 |
| `scala-sv` (gramatica sueca) | MCC / Macro-F1 | 61,76 (80,73 F1) |
| `swedn` (resumen sueco) | chrF3++ | 36,47 |
| `swedish-facts` (conocimiento cerrado) | MCC | 21,93 |
| `multi-bfcl-sv` (tool calling) | Accuracy | 21,70 |
| `ragtruth-sv` (tasa de alucinacion ↓) | Hallucination % | 1,25% |
| `valeu-sv` | Valores europeos | 4,10 |
| `contamination-canary-sv` | Collection Success | 100,00 |

Ademas, en `sv-eval quick` (30 sondas suecas en 10 pilares de capacidad, 33,9 s en 1× H200): media macro global de 25/30 (83,3%), frente a 23/30 (76,7%) sin `--reasoning-parser inkling`. Obtiene 100% (3/3) en gramatica y aceptabilidad, comprension lectora y NLI, clinico y medico sueco, seguimiento de instrucciones y klarspråk (sube de 0/3 a 3/3), y seguridad y calibracion suecas.

Rendimiento de servicio en 1× NVIDIA H200:

| Modo | Un solo flujo | Agregado con 8 concurrentes | Uso recomendado |
|---|---|---|---|
| vLLM estandar | 156,9 tok/s | 795,6 tok/s (99,4 / flujo) | Batching de alta concurrencia |
| DSpark (7 tokens especulativos) | 196,9 tok/s (+25,5%) | 722,9 tok/s (90,4 / flujo) | Interactivo y agentico de un solo flujo |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 20,2 GB en safetensors con expertos en NVFP4/MXFP8, por lo que el peso en memoria ronda ese orden, pero no se confirma en la model card.
- GPU recomendadas: los benchmarks de servicio se publicaron en 1× NVIDIA H200. No se indican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: no disponible; no se documenta ejecucion en RTX 4090 ni similares.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--trust-remote-code`, `--reasoning-parser inkling`, `--enable-auto-tool-choice`, `--tool-call-parser inkling` y, opcionalmente, `--speculative-config` con `method: dspark` y 7 tokens especulativos). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 156,9 tok/s en un flujo y 795,6 tok/s con 8 concurrentes en modo estandar; 196,9 tok/s en un flujo y 722,9 tok/s con 8 concurrentes en modo DSpark (H200, benchmark de generacion en sueco).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sueco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/hemma-inkling-2-mini-v0.5` | no disponible (MoE NVFP4/MXFP8) | no disponible (ejemplos a 16.384) | EuroEval sueco: `skolprov` 86,03 MCC; `ragtruth-sv` 1,25% alucinacion | Apache 2.0 | Hugging Face, vLLM |
| `thinkingmachines/Inkling-2-Mini` (base) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas suecas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos suecos comparables en la informacion proporcionada; la unica referencia directa es el modelo base `thinkingmachines/Inkling-2-Mini`, del que este checkpoint hereda arquitectura y expertos cuantizados.

## Limitaciones y advertencias

- Conocimiento cerrado limitado en sueco: `swedish-facts` obtiene 21,93 MCC, muy por debajo de las tareas de razonamiento, lo que sugiere dependencia de RAG para hechos.
- Tool calling debil en el benchmark publicado: `multi-bfcl-sv` obtiene 21,70 de precision, pese a incluir soporte nativo de function calling; conviene validar en el caso de uso concreto.
- Traduccion y resumen con margen de mejora: chrF3++ de 66,30 en `flores-en-sv`, 57,30 en `wmt24pp-en-sv` y 36,47 en `swedn`.
- Cobertura linguistica restringida a sueco e ingles; no se documenta soporte de otras lenguas.
- Riesgo de alucinacion: aunque `ragtruth-sv` reporta 1,25%, el modelo puede alucinar fuera de contextos RAG; se recomienda usar verificadores o citas.
- Requiere servir con `--reasoning-parser inkling` en vLLM; sin el parser, el rendimiento en `sv-eval quick` cae de 25/30 a 23/30 y el contenido de razonamiento puede mezclarse con la respuesta.
- Los expertos MoE estan en NVFP4/MXFP8, lo que puede limitar la portabilidad a backends que no soporten esos formatos de cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero los datos de post-entrenamiento excluyen libros con copyright, sentencias judiciales suecas, decisiones JO y conjuntos de evaluacion EuroEval/MTEB; conviene revisar la procedencia si se reutiliza para otros fines.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.5
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de RL: https://huggingface.co/datasets/naiss-se/svenska-rl
- Dataset de contextos RAG: https://huggingface.co/datasets/danish-foundation-models/swedish-dynaword
- Leaderboard en vivo: https://learn.renaissancelabs.eu/leaderboard/
- Tracker de entrenamiento: https://learn.renaissancelabs.eu/runs/inkling-2-mini-sv-hemma-v0.5-s3c-sota/
