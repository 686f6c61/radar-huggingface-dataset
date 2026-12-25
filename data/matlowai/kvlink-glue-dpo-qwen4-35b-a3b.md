# MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b

## Resumen

`MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b`, comercializado como KVDeck Query-Side Brevity Adapter, es un adaptador LoRA opcional de 36,91 MiB para el modelo base `Qwen/Qwen4-35B-A3B`. Lo desarrolla MATLOWAI y su proposito es acortar las trazas de razonamiento del modelo base (etiquetas think) cuando este trabaja sobre memoria de repositorio ya precompilada en cache KV mediante el framework KVDeck.

El adaptador se puede acoplar solo en la fase de lectura y decodificacion (query/decode), sin invalidar los bloques KV del repositorio precompilados sobre el modelo base sin modificar. Se distribuye en dos formatos: un GGUF LoRA de 36,91 MiB para `llama.cpp` y `llama-server`, y un PEFT safetensors de 62,24 MiB para vLLM, SGLang, PyTorch o Flare.

Es relevante ahora porque propone una via poco habitual: desacoplar la compresion de la respuesta del estado de atencion cacheado, de modo que un ajuste DPO/LoRA diminuto mejore la concision sin forzar un re-prefill del contexto largo en tareas de codigo multi-repositorio. Se trata de una version alfa o research preview.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer con DeltaNet y attention dispersa segun tags; adaptador de la capa de consulta/decodificacion |
| Parametros totales | No disponible (adaptador de 36,91 MiB en GGUF y 62,24 MiB en safetensors; el modelo base es Qwen/Qwen4-35B-A3B) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 196.608 tokens en la configuracion de ejemplo (`-c 196608`); `max_new=262144` por defecto en el cliente daemon, con suelo minimo de 65.536 |
| Tipos de cuantizacion | El adaptador se publica en GGUF LoRA y PEFT safetensors; el modelo base admite NVFP4, FP8, BF16 y GGUF de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye como LoRA de PEFT sobre `Qwen/Qwen4-35B-A3B`, etiquetado por el autor con `deltanet`, `sparse-attention` y `kv-cache`. Segun la model card, el LoRA se aplica exclusivamente en la fase de lectura de consulta y decodificacion, de modo que los bricks KV del repositorio precompilados sobre el modelo base no se invalidan (`Base-KV KL = 0.000000`). La documentacion menciona una escala de LoRA recomendada de 0,35 y una carga de ~12 ms en `llama-server`.

El entrenamiento indicado es DPO (Direct Preference Optimization) combinado con LoRA. La tasa de aprendizaje corregida en la propia ficha es de 1,5e-5. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de preferencias ni el resto de hiperparametros de entrenamiento.

## Capacidades

- Generacion de texto orientada a razonamiento de programacion sobre repositorios, con el foco puesto en producir trazas think mas cortas.
- Generacion y edicion de codigo: la evaluacion declarada se hizo sobre tareas de correccion de errores (bug fixes) de tipo SWE-Bench, con parches exactos.
- Integracion con memoria de contexto largo: disenado para operar sobre contextos precompilados de hasta millones de tokens en KVDeck (se reportan escenarios de hasta 10,03 M tokens en el framework base).
- Funcionamiento con `llama.cpp` y `llama-server`, y con vLLM, SGLang, PyTorch y Flare mediante el formato PEFT.
- Soporte de edicion incremental de contexto KV (ediciones `.kvcore/` de escala sub-milisegundo segun el autor).
- No se documentan capacidades de vision, audio, tool calling, agentes o multimodalidad para este adaptador.

## Casos de uso

- **Mantenimiento de repositorios grandes en entornos agenticos**: el adaptador se acopla sobre cache KV precompilada del repositorio y acorta las trazas de razonamiento en cada correccion de bug, reduciendo tokens generados y latencia sin rehacer el prefill del contexto.
- **Pipeline de revision de codigo en CI/CD**: si el modelo base sigue generando parches SWE-Bench equivalentes en precision, el adaptador reduce la longitud de la respuesta, lo que simplifica el parseo de diffs y la aplicacion automatica en pipelines.
- **Servidores `llama-server` con contexto muy largo**: la combinacion de un GGUF Q6_K_XL del base con este LoRA a escala 0,35 permite atender ventanas de hasta 196.608 tokens en un unico servidor local, util para consultas sobre copias de codigo extensas.
- **Despliegue dual-contexto con KVDeck**: el daemon mantiene separada la memoria de repositorio (binder) y el prompt de la tarea, cargando el LoRA solo en la fase residente; util en flotas de agentes que comparten un mismo repositorio cacheado.
- **Prototipado de razonamiento conciso en investigacion**: con dos ejecuciones por tarea y 56 pares comparados, sirve como punto de partida para estudiar cuanto ahorro de tokens se puede obtener con ajuste DPO ligero, aunque el autor advierte que la evidencia no es concluyente.
- **Escenarios de bajo presupuesto de GPU**: al ser un adaptador de ~37 MiB, se puede probar sobre cuantizaciones de 4 bits del base en GPU de consumo mediante `llama.cpp`, lo que facilita experimentar con razonamiento conciso sin reentrenar el modelo completo.

## Benchmarks y rendimiento

| Metrica | Adaptador KVDeck | Base Qwen4-35B-A3B | Observaciones |
|---|---|---|---|
| Longitud de respuesta en 28 bug fixes (2 ejecuciones) | -16,6 % de media (IC 95 %: de -35,5 % a +3,9 %) | Referencia | Primera ejecucion: -21,3 %; segunda: -11,6 % |
| Precision en 28 bug fixes (ejecucion 1) | 13/28 | 13/28 | Paridad segun el autor |
| Precision en 28 bug fixes (ejecucion 2) | 13/28 | 13/28 | Paridad segun el autor |
| Invalidacion de cache KV del repositorio | 0 (Base-KV KL = 0,000000) | No aplica | Segun el autor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; al ser un LoRA, depende del modelo base. Con checkpoints de 4 bits del base (`unsloth/Qwen4-35B-A3B-GGUF`) es la ruta indicada para GPU de consumo; con FP8 o NVFP4 se recomiendan H100/H200 o Blackwell, respectivamente.
- GPU recomendadas: RTX PRO 6000 96 GiB y RTX 5090 32 GiB (verificadas por el autor en SM120); H100 80 GiB y H200 141 GiB (ruta FP8, verificacion comunitaria); RTX 4090, RTX 3090, L40S y T4 (rutas cuantizadas de 4 bits o BF16 multi-GPU, no verificadas por el autor).
- Cabe en GPU de consumo: si, en configuracion GGUF de 4 bits del modelo base; el autor advierte de no ejecutar FP8 en GPUs de 24 GB (4090) ni de 48 GB (L40S).
- Opciones de despliegue: `llama.cpp` y `llama-server` con `--lora-scaled`, KVDeck Dual-Context Daemon (`kvlink.client.KVLinkDaemonClient`), vLLM, SGLang, PyTorch y Flare con el formato PEFT safetensors.
- Latencia y throughput: no disponibles, salvo la carga del LoRA (~12 ms en `llama.cpp`) y la afirmacion de ediciones `.kvcore/` en menos de un milisegundo.

## Comparativa con modelos similares

| Modelo | Naturaleza | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KVDeck KVLink Glue DPO (este) | LoRA DPO de 36,91 MiB sobre Qwen4-35B-A3B, foco en concision de razonamiento | Hasta 196.608 tokens en ejemplo | -16,6 % de longitud con paridad de precision (28 tareas) | Apache 2.0 | Hugging Face, alfa o research preview |
| Qwen/Qwen4-35B-A3B (base) | Modelo MoE/DeltaNet | No disponible en la informacion | Referencia | No disponible | Hugging Face |
| CacheBlend (framework KV) | Reutilizacion de KV entre prompts | Segun el cliente | 69/72 en comparativa pooled contra KVDeck, segun el autor | No disponible | Repositorio publico |
| EPIC (framework KV) | Reutilizacion de KV entre prompts | Segun el cliente | 69/72 en comparativa pooled contra KVDeck, segun el autor | No disponible | Repositorio publico |

No se dispone de comparativas frente a otros adaptadores DPO del mismo base en la informacion proporcionada.

## Limitaciones y advertencias

- Version alfa o research preview: el propio autor indica que se esta endureciendo el soporte en configuraciones comunitarias.
- Evidencia de mejora no concluyente: el ahorro de longitud tiene un intervalo de confianza del 95 % que cruza el 0 (-35,5 % a +3,9 %), y el ahorro podria en parte proceder de una parada de seguridad que en la primera ejecucion termino el razonamiento en 6 de 28 respuestas con adaptador y en ninguna sin el.
- Correcciones publicadas el 23 de diciembre de 2026: la model card reconoce haber descrito previamente el ahorro como "probado" y haber publicado una tasa de aprendizaje incorrecta (5e-5 frente a 1,5e-5 real); conviene revisar dicha ficha por si hay mas correcciones.
- Verificacion de hardware limitada: el autor solo lo valido en SM120 Blackwell (RTX PRO 6000 96 GiB y RTX 5090 32 GiB), y el resto de GPUs son "community-testable" sin verificar.
- La medida de beneficios se limita a tareas de codigo SWE-Bench; no hay datos para texto general, matematicas, dialogo u otras tareas.
- Riesgo de alucinacion, sesgos y limitaciones idiomáticas: no documentados; los idiomas soportados figuran como no disponibles.
- Licencia Apache 2.0 permite uso comercial, aunque el autor remite tambien a la licencia MIT en otros componentes del stack Kvlink y no queda claro en todo el material que parte se rige por cada una.
- Advertencia de rendimiento: no cargar checkpoints FP8 en GPUs de 24 GB (4090) ni 48 GB (L40S).
- La combinacion de escala LoRA recomendada (0,35) no tiene un estudio de sensibilidad publicado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Checkpoint NVFP4 del base: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Checkpoint GGUF de 4 bits: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Checkpoint FLARE de baseline: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202
- Proyecto KVDeck (repositorio): https://github.com/matlowai/KVDeck
- Think-loop-detector: https://huggingface.co/MATLOWAI/kvlink-think-loop-detector-v1
- Demo KVDeck (Olmicro Playground): https://huggingface.co/spaces/matlod/kvdeck-playground-zerogpu
- ComfyUI-Dials: https://huggingface.co/MATLOWAI/H3-Dials
- Paper de referencia citado (Yang et al., NeurIPS 2025): https://arxiv.org/abs/2502.16002
