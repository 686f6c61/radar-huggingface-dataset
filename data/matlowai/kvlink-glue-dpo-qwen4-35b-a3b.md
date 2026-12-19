# MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b

## Resumen

`MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b` es un adaptador LoRA de PEFT (36,91 MiB en GGUF, 62,24 MiB en safetensors) para el modelo base `Qwen/Qwen4-35B-A3B`, desarrollado por MATLOWAI. Su proposito es acortar las trazas de razonamiento (etiquetas think) del modelo base en un 21,3 % de media y un 37,6 % de mediana, manteniendo la misma precision en tareas de correccion de bugs sobre repositorios multiples, sin invalidar la memoria KV precompilada del proyecto KVDeck.

El adaptador se enmarca en el ecosistema KVDeck (antes llamado KVLink), un sistema de gestion de cache KV para codigo que permite escalar el contexto hasta 10,03 millones de tokens, gestionar mas de 200 actualizaciones de hechos en cascada y editar bloques `.kvcore/` en menos de un milisegundo. El adaptador se aplica unicamente durante la fase de razonamiento y respuesta, de modo que los bloques KV del repositorio compilados sobre los pesos base no se recalculan (divergencia KL base-KV = 0,000000).

Es relevante porque propone una via de optimizacion de inferencia (reduccion de tokens de pensamiento) desacoplada del modelo base mediante LoRA, compatible con `llama.cpp`/`llama-server` y con vLLM/SGLang/PyTorch. Se distribuye como vista previa de investigacion en fase alfa bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer con atencion dispersa y DeltaNet (modelo base Qwen4-35B-A3B, presumiblemente MoE segun el sufijo A3B) |
| Parametros totales | No disponible para el adaptador; el modelo base no declara recuento verificado en la informacion proporcionada |
| Parametros activos | No disponible (modelo base MoE segun nomenclatura A3B, sin cifra confirmada) |
| Longitud de contexto | 196.608 tokens en la configuracion de ejemplo de `llama-server`; el modelo base escala hasta 10,03 millones de tokens en KVDeck |
| Tipos de cuantizacion | Adaptador en GGUF LoRA y safetensors PEFT; el modelo base admite GGUF de 4 bits, FP8 y NVFP4 segun checkpoint |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT, 62,24 MiB) y GGUF LoRA (36,91 MiB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo entrenado con DPO (Direct Preference Optimization) sobre el modelo base `Qwen/Qwen4-35B-A3B`. Segun las etiquetas del repositorio, el modelo base emplea atencion dispersa y DeltaNet, y el adaptador se integra mediante PEFT. El archivo GGUF se denomina `kvlink_glue_dpo_v4_nomoe.gguf`, lo que sugiere que la adaptacion se aplica a las capas no-MoE del modelo base, aunque no se detalla la configuracion exacta de rangos, capas objetivo ni hiperparametros de entrenamiento.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el procedimiento de preferencias. La innovacion tecnica principal es el desacoplamiento entre la cache KV del repositorio (compilada sobre los pesos base sin modificar) y el adaptador de brevedad, que solo se activa en la fase de consulta/decodificacion. Esto permite reducir tokens de razonamiento sin re-prefill de la cache. El adaptador se carga con una escala de 0,35 en los ejemplos de uso.

## Capacidades

- Generacion de codigo y correccion de bugs en repositorios multiples (evaluado en tareas de tipo SWE-Bench segun las etiquetas).
- Razonamiento con modo de pensamiento explicito (etiquetas think) cuya longitud se reduce respecto al modelo base.
- Edicion de codigo y aplicacion de parches exactos tras el razonamiento.
- Gestion de contexto largo mediante la cache KV de KVDeck (hasta 10,03 millones de tokens en el sistema completo).
- Compatibilidad con tool calling y function calling heredada del modelo base (no detallada en la informacion proporcionada).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Correccion de bugs en repositorios grandes: el adaptador reduce la longitud del razonamiento en tareas de parcheo sobre codigo ya cacheado en KVDeck, manteniendo la precision en 13/28 tareas no vistas, lo que abarata el coste por tarea en flotas de agentes.
- Flotas de agentes de codigo: al no invalidar la cache KV base (KL = 0,000000), activar o desactivar el adaptador no fuerza re-prefill, lo que permite alternar entre modo conciso y modo completo en un mismo repositorio compartido por varios agentes.
- Edicion incremental de codebases: con bloques `.kvcore/` editables en menos de un milisegundo, el adaptador encaja en flujos donde se modifican archivos compartidos y se necesita respuesta rapida sin recalcular el contexto.
- Despliegue en `llama-server`: carga en aproximadamente 12 ms con `--lora-scaled ...:0.35`, adecuado para entornos locales con GPU consumer (RTX 4090, 3090) usando GGUF de 4 bits del modelo base.
- Servicio con vLLM/SGLang: la version PEFT en safetensors permite servir el adaptador junto al modelo base en infraestructura Hopper (H100/H200 con FP8) para cargas de trabajo de generacion de codigo.
- Investigacion sobre eficiencia de razonamiento: permite comparar trazas de pensamiento largas y cortas con controles negativos reproducibles, util para estudiar trade-offs entre tokens de razonamiento y precision.
- Integracion en pipelines de CI/CD: el adaptador puede aplicarse solo en la fase de revision de parches, reduciendo el coste de inferencia sin alterar el modelo base usado en otras etapas.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Reduccion de tokens de pensamiento (media) | -21,3 % | p = 0,0235 |
| Reduccion de tokens de pensamiento (mediana) | -37,6 % | Sobre tareas de correccion de bugs multi-repo no vistas |
| Precision | 13/28 | Paridad exacta con el modelo base |
| Divergencia KL base-KV | 0,000000 | La cache KV compilada sobre el base no se invalida |
| Escalado de contexto en KVDeck | 10,03 M tokens | Sistema completo, no solo el adaptador |
| Actualizaciones de hechos en cascada | 200 con cero bleed | Sobre 4 familias de modelos |
| Recompute en flota de 8 agentes | 26,0x menos | Edicion de 1 archivo en repo de 12 archivos y 317k tokens, 8/8 pass |
| Carga en SSD en frio | 0,14 s | Sistema KVDeck |
| Swap de mid-bus | 86,2 ms | Mini-Tetris (1.984 t) por Mini-Snake (2.048 t), 23,9k tokens intactos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del checkpoint del modelo base (GGUF 4 bits, FP8 o NVFP4) y del contexto configurado (196.608 tokens en el ejemplo).
- GPU verificadas por el autor: SM120 Blackwell, concretamente RTX PRO 6000 96 GiB y RTX 5090 32 GiB.
- GPU recomendadas segun la tabla del autor: Hopper H100 80 GiB / H200 141 GiB con checkpoint FP8; consumer Ada/Ampere (RTX 4090, 3090, L40S, T4) con GGUF de 4 bits via `llama.cpp` o BF16 multi-GPU.
- Advertencia del autor: no ejecutar FP8 en GPUs de 24 GB (4090) ni de 48 GB (L40S).
- Cabe en GPU consumer: si, con checkpoint GGUF de 4 bits en 4090/3090 (no verificado por el autor, marcado como community-testable).
- Opciones de despliegue: `llama.cpp` / `llama-server` (GGUF LoRA con escala 0,35), vLLM, SGLang, PyTorch, Flare y el daemon KVDeck Dual-Context.
- Latencia y throughput: carga del adaptador en aproximadamente 12 ms; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b | LoRA sobre Qwen4-35B-A3B | 196.608 t (ejemplo); 10,03 M en KVDeck | Adaptador de brevedad de razonamiento con DPO | Apache-2.0 | Hugging Face, 244 descargas |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | Modelo base MoE con atencion dispersa y DeltaNet | No disponible | Hugging Face |
| MATLOWAI/kvlink-think-loop-detector-v1 | 6,6 KB (detector) | No aplica | Deteccion de bucles de pensamiento sin fine-tuning | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de brevedad de razonamiento en la informacion proporcionada.

## Limitaciones y advertencias

- Version alfa / vista previa de investigacion: el autor indica que sigue en endurecimiento sobre configuraciones de la comunidad.
- Verificacion de hardware limitada: solo probado en SM120 Blackwell (RTX PRO 6000 96 GiB y RTX 5090 32 GiB); otras GPUs son community-testable y no verificadas por el autor.
- Riesgo de alucinacion: no se reportan tasas especificas; la reduccion de tokens de razonamiento podria afectar a tareas fuera de las evaluadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: no se declaran idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base tiene su propia licencia no detallada aqui; verificar antes de produccion.
- Dependencia de KVDeck: las ventajas de no invalidacion de cache requieren el sistema KVDeck; fuera de el, el adaptador funciona como LoRA estandar con escala 0,35.
- Nota de nomenclatura: el proyecto se renombro de KVLink a KVDeck para evitar colision con Yang et al. (NeurIPS 2025, arXiv:2502.16002); el slug del repositorio se mantiene por compatibilidad.
- El recuento de parametros del repositorio no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b
- Repositorio KVDeck: https://github.com/matlowai/KVDeck
- Detector de bucles de pensamiento: https://huggingface.co/MATLOWAI/kvlink-think-loop-detector-v1
- Playground ZeroGPU: https://huggingface.co/spaces/matlod/kvdeck-playground-zerogpu
- Notebook de ejemplo (mid-bus): https://colab.research.google.com/github/matlowai/KVDeck/blob/main/examples/kvlink_midbus_yoink_playground.ipynb
- Paper de referencia (colision de nombre): https://arxiv.org/abs/2502.16002
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Checkpoint NVFP4 del base: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- GGUF del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Checkpoint HyperFlare: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202
