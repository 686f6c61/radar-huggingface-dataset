# ada-ai-org/swissai-apertus-v1p5-8b-turbo-o4

## Resumen

swissai-apertus-v1p5-8b-turbo-o4 es un checkpoint cuantizado en 4 bits del modelo base swiss-ai/Apertus-v1.5-8B, publicado por ada-ai-org dentro de la familia swissai-apertus-v1p5-8b-turbo. El modelo combina un pruning de anchura tipo Minitron sobre la capa FFN (de 21504 a 14336 neuronas, una reducción del 33,3 %), un proceso de recuperación por destilación de conocimiento con LoRA (r=96, alpha=192, 2000 pasos, 95K tokens) y una cuantizacion GPTQ W4A16 en formato Marlin (group_size=128, simetrica, 192 capas cuantizadas). Ademas, incluye dos drafters EAGLE-3 HASS ajustados que permiten decodificacion especulativa.

Su relevancia practica radica en el rendimiento en inferencia: sobre una unica RTX 3090 con batch 1 alcanza 502,2 tok/s de media sostenida y 614,2 tok/s de pico gracias a la combinacion de decodificacion especulativa y pesos cuantizados, con una perplejidad de 5,7981 en 7909 tokens de evaluacion frente a 4,5705 del modelo denso BF16 de referencia. Es un modelo de generacion de texto y conversacion, orientado a despliegues de baja latencia en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Apertus-v1.5-8B con pruning Minitron de anchura (FFN 21504 -> 14336) y cuantizacion GPTQ W4A16 Marlin |
| Parametros totales | 2.267.557.952 (según metadatos del Hub, pesos cuantizados); tamano del repo 6,2 GB |
| Parametros activos | No es un modelo MoE; no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 GPTQ simetrica, group_size=128, formato Marlin; 192 capas cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (W4A16 Marlin), mas tokenizer y drafter EAGLE-3 |

## Arquitectura y entrenamiento

El checkpoint parte de swiss-ai/Apertus-v1.5-8B. Sobre ese modelo se aplica un pruning estructural de anchura en las capas feed-forward al estilo de Minitron, reduciendo el FFN de 21504 a 14336 neuronas (-33,3 %). Tras el pruning, el modelo se recupera mediante destilacion de conocimiento (KD) durante 2000 pasos con LoRA de rango 96 y alpha 192, consumiento 95K tokens de datos de curación ("KD-healed"). Por ultimo se aplica cuantizacion GPTQ en streaming con la variante "noact" (sin calibracion de activaciones) en formato W4A16 Marlin, con simetria y group_size 128 sobre 192 capas.

La innovacion clave es el paquete de decodificacion especulativa: se incluyen dos drafters EAGLE-3 HASS entrenados sobre el modelo cuantizado (`drafter/` en step 1000 y `drafter_final/` en step final), con tasa de aceptacion tau de hasta 3,835 en el conjunto Ceiling. La libreria rill-flow permite aplicar reordenamiento global de candidatos (`RILL_FLOW_EAGLE3_GLOBAL_RERANK`) y reutilizar la cabeza LM en Marlin (`RILL_FLOW_MARLIN_LM_HEAD`), lo que junto al cuffing GPTQ da la aceleracion observada. No se documentan datos de entrenamiento adicionales del modelo base (numero de tokens, composicion del dataset ni uso de RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva y conversacion multi-turno (pipeline_tag: text-generation, tag: conversational).
- Decodificacion especulativa con drafters EAGLE-3 incluidos, con reordenamiento global opcional para tareas estructuradas, codigo y matematicas.
- Salidas estructuradas ayuda funcional: en el conjunto `json_schema` alcanza 614,2 tok/s sostenidos, lo que sugiere buen comportamiento en formatos JSON restringidos.
- Razonamiento por pasos en matematicas (`math_steps`: 603,6 tok/s).
- Refactorizacion y generacion de codigo repetitivo (`code_refactor`: 445,9 tok/s; `code_boilerplate`: 412,9 tok/s).
- Resumen sobre contexto recuperado (`rag_summary`: 488,6 tok/s).
- Capacidades multilingues y soporte de tool calling: no disponibles en la informacion proporcionada.
- Modo de vision, audio o razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Generacion de JSON estructurado a alta velocidad: el modelo alcanza 614,2 tok/s sostenidos en `json_schema`; con `RILL_FLOW_EAGLE3_GLOBAL_RERANK=1` se puede usar en pipelines de validacion de salidas para APIs, donde la latencia por peticion es critica.
- Generacion de codigo boilerplate en herramientas de desarrollo: con 412,9 tok/s en `code_boilerplate`, es adecuado para autocompletado en editor sobre hardware consumer (RTX 3090) sin necesidad de GPU de datacenter.
- Refactorizacion asistida en CI: 445,9 tok/s en `code_refactor` permiten procesar diffs de codigo dentro de jobs de integracion continua con presupuesto de tiempo acotado.
- Razonamiento matematico paso a paso: 603,6 tok/s en `math_steps` con tau=4,57 lo hacen util para resolucion de problemas academicos o generacion de explicaciones en tutoria automatizada.
- Resumen sobre contextos RAG: 488,6 tok/s en `rag_summary` permite resumir documentos recuperados en pipelines de busqueda aumentada con latencia baja.
- Asistente conversacional local: la categoria conversational y la licencia Apache 2.0 permiten desplegar un chatbot en servidor propio sobre una RTX 3090 con 502 tok/s sostenidos en el conjunto Ceiling.
- Evaluacion de estrategias de compresion: la familia turbo-o1..o4 permite comparar perdida de perplejidad frente a ganancia de velocidad (4,6 -> 5,7981 de PPL, 284,5 -> 335,8 tok/s en Gen 10p) para decidir el punto de operacion optimo.

## Benchmarks y rendimiento

Calidad sobre 7909 tokens de evaluacion:

| Etapa | Perplejidad | top1_agree vs Denso BF16 |
|---|---:|---:|
| Denso BF16 baseline | 4,5705 | 1,0000 |
| Pruned BF16 (step 0) | 9,7821 | 0,6542 |
| Healed BF16 (step 2000) | 5,7565 | 0,7732 |
| W4A16 GPTQ Marlin | 5,7981 | 0,7466 |

GPTQ frente a RTN: MSE medio de 0,0953 frente a 0,6752 (7,1 veces menor).

Rendimiento en 1x RTX 3090, batch 1, `Rill-wt-spec-cg @ 439314eae`, `head64`:

| Suite | Tree config | Drafter | E2E tok/s | Steady tok/s | Peak tok/s | tau | decode_wall |
|---|---|---|---:|---:|---:|---:|---:|
| General 10p | 16:6:3:4 gr=0 | drafter/ | 302,3 | 335,8 | 516,6 | 2,467 | 7,287 ms |
| General 10p | 16:6:3:4 gr=0 | drafter_final/ | 298,4 | 331,6 | 541,4 | 2,493 | 7,455 ms |
| Ceiling 5p | 16:5:3:4 gr=1 | drafter/ | 435,2 | 502,2 | 601,0 | 3,802 | 7,528 ms |
| Ceiling 5p | 16:5:3:4 gr=1 | drafter_final/ | 434,5 | 501,8 | 614,2 | 3,835 | 7,599 ms |

Rendimiento por carga de trabajo (steady, drafter_final / drafter):

| Carga | tok/s | E2E tok/s | tau |
|---|---:|---:|---:|
| json_schema | 614,2 | 513,4 | 4,68 |
| math_steps | 603,6 | 530,3 | 4,57 |
| rag_summary | 488,6 | 415,8 | 3,72 |
| code_refactor | 445,9 | 397,1 | 3,43 |
| code_boilerplate | 412,9 | 355,9 | 3,05 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia verificada sobre una unica RTX 3090 (24 GB de VRAM), con batch 1 y los drafters EAGLE-3 incluidos.
- El tamano del repo es de 6,2 GB (pesos W4A16 mas drafters), por lo que el checkpoint cabe holgadamente en GPUs consumer de 8 GB o mas, aunque la configuracion medida usa 24 GB.
- GPU recomendadas: RTX 3090 (configuracion de referencia); no se han publicado mediciones para A100, H100, RTX 4090 ni otras.
- Opciones de despliegue: libreria rill-flow (RillFlowEngine / ApertusV15PagedModel con soporte Marlin); compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible en la informacion.
- Variables de entorno relevantes: `RILL_FLOW_MARLIN_LM_HEAD=1`, `RILL_FLOW_SUFFIX_GRAFT=1`, `RILL_FLOW_EAGLE3_W4=head64`, `RILL_FLOW_EAGLE3_GLOBAL_RERANK=1` (1 para estructurado/codigo/matematicas, 0 para prosa general).
- Latencia medida: decode_wall de 7,3-7,6 ms; throughput sostenido de 335,8 tok/s (General 10p) a 502,2 tok/s (Ceiling 5p) y pico de 614,2 tok/s.

## Comparativa con modelos similares

Variantes de la misma familia publicadas por el mismo autor:

| Repo | Anchura FFN | PPL W4 | Gen 10p Steady | Ceil 5p Steady (Peak) |
|---|---:|---:|---:|---|
| turbo-o1 | 21504 (sin perdida) | ~4,6 | 284,5 tok/s | 409,7 tok/s (550,2) |
| turbo-o2 | 18432 (-14,3 %) | 4,8013 | 306,9 tok/s | 454,7 tok/s (577,3) |
| turbo-o3 | 16384 (-23,8 %) | 5,3347 | 330,7 tok/s | 454,7 tok/s (614,8) |
| **turbo-o4 (este)** | 14336 (-33,3 %) | 5,7981 | 335,8 tok/s | 502,2 tok/s (614,2) |

Comparacion con el modelo base `swiss-ai/Apertus-v1.5-8B`: el base tiene FFN de 21504 y PPL BF16 de 4,5705, mientras que este checkpoint obtiene 5,7981 con pesos W4A16, a cambio de una aceleracion sustancial medida solo en el stack rill-flow. No se dispone de datos comparativos con otros modelos de 8B de terceros (Llama, Qwen, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad cuantificable: la perplejidad aumenta de 4,5705 (BF16 denso) a 5,7981 tras pruning, curacion y cuantizacion, y la coincidencia top-1 con el modelo denso cae al 74,66 %. No es intercambiable con el modelo original en tareas sensibles a precision.
- El pruning de anchura del 33,3 % en la FFN elimina capacidad; la recuperacion via LoRA KD solo restaura parcialmente (PPL 5,7565 frente a 4,5705).
- Precision W4A16 pensada para Marlin: el checkpoint puede no funcionar en backends que no soporten Marlin (vLLM, llama.cpp, Ollama) o que requieran BF16/FP16.
- Dependencia del stack rill-flow y de las variables de entorno especificadas para obtener los tok/s publicados; los numeros de rendimiento no son extrapolables a otros motores de inferencia.
- Los drafters EAGLE-3 estan acoplados al modelo cuantizado y a la configuracion `head64`; no se documenta su efectividad con otras cabezas o en otros modelos.
- La reordenacion global (`RILL_FLOW_EAGLE3_GLOBAL_RERANK`) debe activarse solo en tareas estructuradas; el autor indica desactivarla para prosa general.
- Alucinacion: no se han publicado evaluaciones especificas; al ser un modelo derivado cuantizado con PPL superior al base, cabe esperar mayor riesgo de errores factuales, aunque no hay datos que lo cuantifiquen.
- Sesgos e idiomas: no disponible informacion sobre sesgos evaluados ni sobre idiomas soportados; la model card no los documenta.
- Licencia Apache 2.0 sin restricciones conocidas de uso comercial, pero el repo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no cuenta con validacion de la comunidad. Uso en produccion bajo responsabilidad propia.

## Enlaces

- Hugging Face: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o4
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Variante turbo-o1: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o1
- Variante turbo-o2: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o2
- Variante turbo-o3: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o3
- Drafters EAGLE-3 independientes: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-drafters
