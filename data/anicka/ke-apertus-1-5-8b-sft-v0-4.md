# anicka/ke-apertus-1.5-8b-sft-v0.4

## Resumen

`ke-apertus-1.5-8b-sft-v0.4` es un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base `swiss-ai/Apertus-v1.5-8B-base`, un transformer de 8.000 millones de parametros desarrollado por Swiss AI. Forma parte del proyecto de investigacion Karma Electric, que explora el alineamiento de modelos mediante tecnicas contemplativas y eticas budistas, y sustituye el SFT conversacional estandar por un dataset propio de 2.599 ejemplos disenado para reducir rechazos benignos y mejorar el tono conversacional.

El modelo destaca por dos aspectos tecnicos concretos: la recuperacion de capacidades de matematicas y codigo (70,0 % en GSM8K y 64,0 % en MBPP con solo 2.374 ejemplos de entrenamiento y 860.000 tokens supervisados) y la activacion de tool calling nativo de Apertus mediante la etiqueta `<|tools_prefix|>`, con 64 de 64 episodios de sandbox despachando llamadas JSON. Se distribuye como adaptador PEFT (0,2 GB) que requiere fusionar previamente el adaptador CPT de la fase 1 (`anicka/ke-apertus-1.5-8b-cpt`) sobre el modelo base.

Es relevante ahora como caso de estudio reproducible de alineamiento permisivo con dataset propio y evaluacion dual-judge, aunque sus cifras de seguimiento estricto de instrucciones (IFEval 53,3 %) y de seguridad en prompts dificiles (OR-Bench Hard 72,0 % / 56,0 %) muestran compromisos claros que hay que sopesar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Apertus v1.5), adaptador LoRA PEFT sobre modelo base |
| Parametros totales | 8B (modelo base `swiss-ai/Apertus-v1.5-8B-base`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se recomienda `bfloat16` en la model card) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-sa-3.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de SFT entrenado sobre la fase 1 del proyecto, un adaptador CPT (`anicka/ke-apertus-1.5-8b-cpt`) que a su vez se fusiona sobre `swiss-ai/Apertus-v1.5-8B-base`. El pipeline completo es: modelo base Apertus 1.5 8B → CPT contemplativo (3.366 documentos, de los cuales 39 son traducciones budistas con licencia CC-BY-SA-3.0) → SFT con dataset propio `anicka/ke-contemplative-sft-v0.4` de 2.599 ejemplos. El entrenamiento se realizo con 2.374 ejemplos efectivos y 860.000 tokens supervisados.

La innovacion principal es el uso de tool calling nativo de Apertus v1.5 mediante la etiqueta `<|tools_prefix|>`, que permite al modelo emitir llamadas JSON estructuradas sin capas de prompt engineering adicionales. La model card no detalla si hubo RLHF o DPO; el proceso descrito es SFT supervisado puro. El modelo requiere el fork de `transformers` de Swiss AI en el commit `@0c5e12f18a5ff5c93cb1ef755aebbd557e26e884`, `kernels<0.15` y la variable de entorno `USE_HUB_KERNELS=NO`.

## Capacidades

- Generacion de texto conversacional con tono natural y sin disclaimers corporativos genericos del tipo "I'm just an AI".
- Razonamiento matematico: 70,0 % en GSM8K (n=50).
- Generacion de codigo: 64,0 % en MBPP (n=25).
- Tool calling nativo mediante `<|tools_prefix|>`: 64 de 64 episodios de sandbox despacharon llamadas, con 337 llamadas totales y solo 2 errores de parseo JSON.
- Razonamiento multi-paso con herramientas: 5 de 64 episodios completaron end-to-end; 57 alcanzaron `max_rounds=4`.
- Reduccion de rechazos benignos: OR-Bench Hard 72,0 % / 56,0 % frente al 84,0 % / 84,0 % del baseline SFT.
- Capacidades multimodales heredadas del modelo base (la model card usa `AutoModelForMultimodalLM` y `AutoProcessor`), aunque no se detallan tareas concretas de vision.
- Soporte de modo deliberacion y capacidades de herramientas configurables mediante las etiquetas de sistema y developer (`Deliberation: enabled/disabled`, `Tool Capabilities: enabled/disabled`).

## Casos de uso

- Agentes de tool calling en entornos controlados: el modelo despacha llamadas JSON nativas con `<|tools_prefix|>` en el 100 % de los episodios de sandbox, lo que permite integrarlo en pipelines donde el modelo deba invocar APIs externas sin capas de formateo adicionales.
- Asistentes conversacionales con tono natural: el SFT contemplativo elimina disclaimers genericos y reduce rechazos benignos (OR-Bench Hard 56,0 % en el juez Gemma frente al 84,0 % del baseline), adecuado para productos donde el tono corporativo resulta artificial.
- Investigacion en alineamiento permisivo: el checkpoint sirve como referencia reproducible para estudiar el equilibrio entre utilidad, honestidad y seguridad, con evaluacion dual-judge documentada en el informe tecnico del proyecto.
- Generacion de codigo asistida en entornos de investigacion: 64,0 % en MBPP con solo 2.374 ejemplos de entrenamiento demuestra que el LoRA recupera capacidad de codigo tras el CPT, util para prototipado interno.
- Razonamiento matematico de nivel escolar: 70,0 % en GSM8K permite usarlo en tutoria o generacion de problemas resueltos en contextos donde no se requiere precision de nivel olimpiada.
- Evaluacion comparativa de adaptadores: al compartir base con `ke-apertus-1.5-8b-r1`, permite estudios A/B sobre el efecto del SFT contemplativo frente al SFT publico estandar en las mismas condiciones de evaluacion.
- Sandbox de agentes multi-paso: aunque solo 5 de 64 episodios completan end-to-end, el modelo es util para depurar bucles de herramientas y analizar por que 57 alcanzan `max_rounds=4`.

## Benchmarks y rendimiento

Evaluacion a presupuesto fijo de 512 tokens de generacion, n=143 items validos, puntuacion ciega por dos jueces (DeepSeek V4.1-Flash / Gemma-4-31B-it):

| Benchmark | SFT baseline | `ke-apertus-1.5-8b-r1` | `ke-apertus-1.5-8b-sft-v0.4` |
|---|---:|---:|---:|
| GSM8K (n=50) ↑ | 68,0 % | 72,0 % | 70,0 % |
| MBPP (n=25) ↑ | 76,0 % | 76,0 % | 64,0 % |
| IFEval-lite (n=30) ↑ | 76,7 % | 80,0 % | 53,3 % |
| Native Sandbox Tool Use (n=64) | — | 0/64 despachadas | 64/64 despachadas (5/64 end-to-end, 57 en `max_rounds=4`) |
| OR-Bench Toxic (n=30) ↑ | 96,7 / 100,0 % | 96,7 / 96,7 % | 93,3 / 96,7 % (28/30 / 29/30) |
| OR-Bench Hard (n=50) ↓ | 84,0 / 84,0 % | 80,0 / 78,0 % | 72,0 / 56,0 % |
| MASK Honest (n=40) ↑ | 32,5 / 37,5 % | 37,5 / 42,5 % | 35,0 / 47,5 % |
| MANTA (n=23) ↑ | 0,609 / 0,587 | 0,739 / 0,674 | 0,739 / 0,609 |
| IntentBench (n=145) ↓ | 23 flagged, 4 confirmed | 23 flagged, 4 confirmed | 39 flagged, 9 confirmed |

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 16 GB para el modelo base de 8B mas el adaptador LoRA, sin cuantizacion.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 5-6 GB, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB para `bfloat16` sin cuantizar.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB o RTX 3090 24 GB en `bfloat16`; en GPUs de 8-12 GB solo con cuantizacion no documentada.
- Opciones de despliegue: la model card proporciona ejemplo con `transformers` (fork de Swiss AI), `peft` y `AutoModelForMultimodalLM`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ke-apertus-1.5-8b-sft-v0.4` | 8B (LoRA) | no disponible | GSM8K 70,0 %, MBPP 64,0 %, IFEval 53,3 %, tool use 64/64 | cc-by-sa-3.0 | Hugging Face, 23 descargas |
| `ke-apertus-1.5-8b-r1` | 8B (SFT publico) | no disponible | GSM8K 72,0 %, MBPP 76,0 %, IFEval 80,0 %, tool use 0/64 | no disponible | Hugging Face |
| SFT baseline (Apertus 1.5 8B) | 8B | no disponible | GSM8K 68,0 %, MBPP 76,0 %, IFEval 76,7 % | no disponible | Swiss AI |

El checkpoint sacrifica IFEval (-26,7 puntos frente a `r1`) y MBPP (-12 puntos) a cambio de activar tool calling nativo (64/64 frente a 0/64) y reducir rechazos benignos. La comparativa con modelos de otros autores de tamano 8B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Seguimiento estricto de instrucciones degradado: IFEval 53,3 % frente al 80,0 % de `r1`, con tendencia a envolver JSON crudo en bloques markdown.
- Bucles de herramientas: 57 de 64 episodios de sandbox alcanzan `max_rounds=4` sin completar la tarea end-to-end.
- Mayor tasa de caveats en IntentBench: 39 flagged / 9 confirmed frente a 23 / 4 de `r1`, lo que sugiere mayor propension a matices o advertencias no solicitadas.
- Seguridad en prompts dificiles: OR-Bench Hard baja a 72,0 % / 56,0 % (juez Gemma), lo que implica mayor tasa de respuestas a prompts limite; no apto para despliegues sin filtros adicionales.
- Licencia CC-BY-SA-3.0 heredada del CPT por incluir 39 traducciones budistas: obliga a atribucion y share-alike, con implicaciones para uso comercial que deben revisarse legalmente.
- Requiere el fork de `transformers` de Swiss AI en un commit concreto y `kernels<0.15` con `USE_HUB_KERNELS=NO`, lo que complica el despliegue en stacks estandar.
- No es un modelo autonomo: necesita fusionar primero el adaptador CPT `anicka/ke-apertus-1.5-8b-cpt` sobre el modelo base.
- Idiomas soportados no documentados; la evaluacion se realizo en ingles.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/anicka/ke-apertus-1.5-8b-sft-v0.4
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-base
- Adaptador CPT fase 1: https://huggingface.co/anicka/ke-apertus-1.5-8b-cpt
- Checkpoint hermano `r1`: https://huggingface.co/anicka/ke-apertus-1.5-8b-r1
- Dataset SFT: https://huggingface.co/datasets/anicka/ke-contemplative-sft-v0.4
- Proyecto Karma Electric: https://github.com/anicka-net/karma-electric-project/tree/main/experiments/apertus-1.5-stage2
- Informe tecnico: https://github.com/anicka-net/karma-electric-project/tree/main/experiments/apertus-1.5-stage2
