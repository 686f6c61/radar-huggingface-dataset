# keio-csg/tsumiki-27b-fp8

## Resumen

TSUMIKI-27B (v2, Standalone Block-FP8) es un modelo de lenguaje especializado en generacion de layouts de circuitos integrados analogicos, desarrollado por el grupo Keio-CSG de la Universidad de Keio. Se construye mediante la fusion del adaptador LoRA `keio-csg/tsumiki-27b-lora` sobre el modelo base `Qwen/Qwen3.8-27B` en fp32 y su posterior cuantizacion al formato nativo Block-FP8 (`float8_e4m3fn`) del modelo base. El resultado es un checkpoint autónomo que se sirve directamente con `vllm serve` sin necesidad de cargar adaptadores LoRA.

El modelo resuelve un problema muy concreto: la generacion de layouts fisicos para el nodo abierto SKY130 dentro del perimetro de una fundicion, donde el uso de APIs en la nube puede estar restringido por confidencialidad. Con 27.781.427.952 parametros y 27.64 GiB de pesos cargados en FP8, cabe en una unica GPU de 32-48 GB, lo que lo hace desplegable en infraestructura local.

La relevancia actual radica en su rendimiento en el benchmark abierto SKY130 de 195 tareas, donde alcanza resultados cercanos a los mejores modelos propietarios en tareas faciles y medias, manteniendose como una alternativa local y de pesos abiertos bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), tag `qwen3_5` |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `max-model-len 16384`) |
| Tipos de cuantizacion | Block-FP8 128x128 (`float8_e4m3fn`, activaciones dinamicas; 407 capas lineales cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 block-quantized) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B`, un transformer denso de aproximadamente 27.800 millones de parametros. Sobre esa base se entrena un adaptador LoRA (publicado como `keio-csg/tsumiki-27b-lora`) orientado a tareas de diseno de layout de circuitos analogicos: generacion de codigo, estructuras GDS y cumplimiento de reglas de diseno del nodo SKY130. La version aqui descrita fusiona el LoRA en fp32 y cuantiza el resultado al formato Block-FP8 nativo del modelo base, con bloques de 128x128 y escala dinamica de activaciones, afectando a 407 capas lineales.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona un modo de razonamiento configurable (`--thinking-mode repair_only`) para las rondas de reparacion en el harness de evaluacion, lo que sugiere un entrenamiento orientado a iteraciones de correccion sobre el layout generado. La innovacion tecnica destacable es la cuantizacion Block-FP8 que preserva la paridad con la version BF16 (sin degradacion medida en el canary de 48 tareas) y permite servir el modelo en una sola GPU.

## Capacidades

- Generacion de codigo especializado en diseno de circuitos integrados analogicos y layouts para SKY130.
- Generacion de estructuras GDS y cumplimiento de reglas de diseno (DRC, LVS).
- Razonamiento multi-paso con modo de reparacion (`repair_only`) para corregir layouts fallidos en rondas sucesivas.
- Interaccion mediante una API unificada documentada (TSUMIKI API v1.0) con prompts, documentacion de API y JSON de tarea.
- Capacidades generales de generacion de texto y conversacion heredadas del modelo base Qwen3.8-27B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Diseno de layouts analogicos en SKY130: el modelo genera estructuras GDS que se validan con un verificador independiente (Magic DRC + Netgen LVS + signoff estructural), adecuado para prototipado rapido de celdas analogicas.
- Reparacion iterativa de layouts: con `--thinking-mode repair_only`, el modelo corrige layouts que fallan DRC/LVS en hasta cinco rondas, lo que encaja en flujos de correccion automatizada.
- Despliegue tras el cortafuegos de la fundicion: al ejecutarse en una unica GPU local con 27.64 GiB de pesos, permite trabajar con disenos confidenciales sin enviar datos a APIs en la nube.
- Evaluacion y benchmarking de EDA con LLM: el modelo sirve como referencia local para comparar contra modelos propietarios sobre el benchmark SKY130 de 195 tareas.
- Generacion de codigo de automatizacion EDA: puede producir scripts y descripciones de layout que se integran en pipelines de diseno existentes.
- Investigacion en LLM para EDA: al ser Apache-2.0 y de pesos abiertos, permite experimentacion y ajuste fino sobre el adaptador LoRA publicado.
- Docencia y prototipado en diseno analogico: con un unico comando `vllm serve` y una GPU de 32-48 GB, es accesible para laboratorios con recursos limitados.

## Benchmarks y rendimiento

Resultados del benchmark abierto SKY130 (195 tareas, verificador independiente GDS-only, presupuesto 4 ejecuciones x hasta 5 rondas):

| Modelo | Despliegue | Easy (108) best-of-4 | Medium (36) best-of-4 | RC-PEX (20) best-of-4 | Pooled (164) single-run | Pooled (164) best-of-4 | Hard (16) best-of-4 |
|---|---|---|---|---|---|---|---|
| Greedy-Row (mismo router) | Local (no LLM) | 38/108 (35.2%) | 10/36 (27.8%) | 6/20 (30.0%) | 216/656 (32.9%) | 54/164 (32.9%) | 0/16 (0.0%) |
| claude-haiku | API nube | 75/108 (69.4%) | 25/36 (69.4%) | 14/20 (70.0%) | 347/656 (52.9%) | 114/164 (69.5%) | 3/16 (18.8%) |
| gpt-6.1-terra (med) | API nube | 101/108 (93.5%) | 34/36 (94.4%) | 19/20 (95.0%) | 519/656 (79.1%) | 154/164 (93.9%) | 10/16 (62.5%) |
| gpt-6.1-sol (med) | API nube | 103/108 (95.4%) | 35/36 (97.2%) | 19/20 (95.0%) | 583/656 (88.9%) | 157/164 (95.7%) | 15/16 (93.8%) |
| TSUMIKI-9B (v2) | Local (1 GPU) | 75/108 (69.4%) | 28/36 (77.8%) | 15/20 (75.0%) | 341/656 (52.0%) | 118/164 (72.0%) | 11/16 (68.8%) |
| TSUMIKI-27B (v2) | Local (1 GPU FP8 / 2 GPU BF16) | 103/108 (95.4%) | 34/36 (94.4%) | 18/20 (90.0%) | 473/656 (72.1%) | 155/164 (94.5%) | 13/16 (81.2%) |

Verificacion FP8 y throughput medido (1x NVIDIA RTX PRO 6000 Blackwell):

- Paridad canary-48 FP8 (1x5, `repair_only`, 0 infra): 33/48 (68.8%) (28/40 leaf + 5/8 RC-PEX, 84.6% de tasa de exito post-ejecucion), sin degradacion por cuantizacion frente a BF16.
- VRAM de pesos cargados: 27.64 GiB (5.3 s de carga).
- Velocidad de generacion (1 GPU, `max-model-len 16384`): 34.8 tok/s en un unico stream; 102.8 tok/s agregados con 4 peticiones concurrentes (25.7 tok/s por stream).

## Requisitos de hardware

- VRAM de pesos: 27.64 GiB en FP8, dejando mas de 50 GiB para cache KV en una GPU de 96 GB o cabiendo en una GPU de 32-48 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (medido), cualquier GPU de 32-48 GB para FP8; para BF16 se requieren 2 GPU segun la model card.
- Cabe en GPU de consumo: si, en GPUs con 32 GB o mas de VRAM (por ejemplo, variantes de 32 GB); en GPUs de 24 GB no cabe en FP8 sin offloading.
- Opciones de despliegue: vLLM (`vllm serve` con `--language-model-only`), con soporte nativo de FP8 block-quantized. No se mencionan otras opciones como llama.cpp u Ollama.
- Latencia y throughput: 34.8 tok/s en single-stream y 102.8 tok/s agregados con 4 streams concurrentes en RTX PRO 6000 Blackwell; carga del modelo en 5.3 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Pooled best-of-4 (SKY130) |
|---|---|---|---|---|---|
| TSUMIKI-27B (v2) FP8 | 27.8B | no disponible | Apache-2.0 | Local (1 GPU FP8) | 155/164 (94.5%) |
| TSUMIKI-9B (v2) | no disponible | no disponible | no disponible | Local (1 GPU) | 118/164 (72.0%) |
| gpt-6.1-sol (med) | no disponible | no disponible | propietaria | API nube | 157/164 (95.7%) |
| gpt-6.1-terra (med) | no disponible | no disponible | propietaria | API nube | 154/164 (93.9%) |
| claude-haiku | no disponible | no disponible | propietaria | API nube | 114/164 (69.5%) |

TSUMIKI-27B (v2) se situa a la par de los modelos propietarios de primera linea en tareas faciles, medias y RC-PEX, y por debajo en tareas duras (13/16 frente a 15/16 de gpt-6.1-sol), manteniendo la ventaja de ejecucion local y licencia Apache-2.0.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para layouts analogicos en SKY130; su rendimiento fuera de ese dominio no esta documentado.
- Rendimiento inferior en tareas duras (13/16, 81.2%) frente a los mejores modelos propietarios (15/16, 93.8%).
- Requiere un verificador externo (Magic DRC, Netgen LVS, ngspice) para validar los layouts generados; no garantiza correccion por si mismo.
- Riesgo de alucinacion en estructuras GDS y codigo EDA no validado; se recomienda verificacion obligatoria antes de fabricacion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar el soporte multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3.8-27B y de cualquier componente de terceros.
- La cuantizacion FP8, aunque verificada sin degradacion en el canary-48, puede presentar diferencias en tareas no cubiertas por esa evaluacion.
- El contexto maximo no esta documentado; el ejemplo de despliegue limita a 16384 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/keio-csg/tsumiki-27b-fp8
- Paper (arXiv): https://arxiv.org/abs/2612.03056
- Project page: https://keio-csg.github.io/tsumiki/
- Demo (Space): https://huggingface.co/spaces/keio-csg/tsumiki-demo
- Codigo, API v1.0, verificador y benchmark SKY130: https://github.com/Keio-CSG/tsumiki
- Adaptador LoRA BF16: https://huggingface.co/keio-csg/tsumiki-27b-lora
- Variante LoRA 9B: https://huggingface.co/keio-csg/tsumiki-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
