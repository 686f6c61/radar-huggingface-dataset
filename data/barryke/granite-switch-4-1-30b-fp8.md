# barryke/granite-switch-4.1-30b-FP8

## Resumen

granite-switch-4.1-30b-FP8 es una cuantizacion post-entrenamiento en FP8 (W8A8) del modelo ibm-granite/granite-switch-4.1-30b de IBM, publicada por el usuario barryke. El checkpoint reduce el peso en disco de aproximadamente 56 GiB en bf16 a 29,3 GiB, un 47,7 % menos, manteniendo los adaptadores aLoRA, la capa switch de enrutado por token de control y las embeddings en bf16 sin tocar. La cuantizacion se ha realizado con NVIDIA Model Optimizer (ModelOpt) 0.48 mediante `mtq.FP8_DEFAULT_CFG` y exportacion con `export_hf_checkpoint`.

El modelo base es un transformer de 29.989.814.272 parametros (unos 30B) con una arquitectura poco convencional: incorpora un router de tokens de control que activa adaptadores LoRA especializados (por ejemplo, guardian-core para seguridad) y una pila de reconocimiento de voz que se compone en tiempo de servicio mediante el paquete granite-switch. Esta version cuantizada conserva esa estructura: solo las lineales base del decodificador pasan a FP8 E4M3 con calibracion estatica por tensor, mientras que los deltas de los adaptadores se suman en precision completa en tiempo de ejecucion.

La relevancia practica es doble. Por un lado, permite servir un modelo de 30B con adaptadores en GPUs de 80 GB con margen amplio o en configuraciones multi-GPU mas modestas. Por otro, la divergencia KL condicional respecto al original es de 0,0180 nats, muy por debajo del umbral de 0,1 nats que se considera saludable para FP8 W8A8, lo que indica que la perdida de calidad es marginal. El checkpoint incluye un parche de configuracion (`asr_model_id` y `asr_model_revision`) necesario para servir con granite-switch 0.1.2 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con router de tokens de control (switch layer) y adaptadores aLoRA; pila ASR compuesta en tiempo de servicio |
| Parametros totales | 29.989.814.272 (aproximadamente 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 W8A8 (E4M3, calibracion estatica por tensor, max calibration); adaptadores, switch layer, lm_head y embeddings en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint HF unificado, libreria modelopt) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 30B parametros con una innovacion estructural: una capa switch que actua como router de tokens de control y activa adaptadores aLoRA especializados segun la tarea. En esta cuantizacion, las lineales base del decodificador (`base_layer` de los wrappers `SwitchedLoRALinear`) se convierten a FP8 E4M3 con calibracion estatica por tensor usando max calibration. Los deltas de los adaptadores aLoRA (decision, guardian-core) permanecen en bf16 y se suman en precision completa en tiempo de ejecucion, de modo que la cuantizacion no degrada la senal de los adaptadores. La capa switch y `lm_head`/embeddings (con pesos atados) se excluyen explicitamente: cuantizar el router de tokens de control podria romper la activacion de adaptadores.

La calibracion se realizo sobre 128 muestras de wikitext-103 mas 8 muestras de chat con adaptador activado, construidas con `apply_chat_template(..., chat_template_kwargs={"adapter_name": ...})` y longitud maxima de 512 tokens. El proceso es determinista al usar max calibration. La pila de reconocimiento de voz (ASR) no forma parte de este checkpoint: se compone en tiempo de servicio mediante el paquete granite-switch y no se ve afectada por la cuantizacion. El checkpoint incorpora en `config.json` los valores `asr_model_id: ibm-granite/granite-speech-5.0-470m-turboctc` y `asr_model_revision: 947f59af40db9791170a0628cf0f3f4812d720f1`, necesarios porque el modelo base se compuso antes de granite-switch 0.1.2 y ya no existe fallback a un modelo ASR integrado.

## Capacidades

- Generacion de texto conversacional multi-turno mediante `llm.chat`.
- Activacion selectiva de adaptadores especializados a traves de tokens de control (por ejemplo, guardian-core para evaluacion de seguridad), pasando `adapter_name` en `chat_template_kwargs`.
- Capacidades de voz en tiempo de servicio cuando se compone con la pila ASR del paquete granite-switch (el checkpoint en si no incluye el encoder de voz).
- Razonamiento y generacion condicionada por adaptadores, con la logica de enrutado intacta en bf16.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Moderacion y evaluacion de seguridad: el adaptador guardian-core se activa por token de control y permite clasificar afirmaciones como seguras o no seguras dentro del mismo modelo, sin desplegar un segundo modelo dedicado. La cuantizacion FP8 no toca los deltas del adaptador, por lo que la senal de seguridad se preserva.
- Asistente conversacional con contexto de chat: el modelo acepta plantillas de chat estandar y puede gestionar dialogos multi-turno; el checkpoint FP8 reduce el coste de VRAM por instancia, lo que permite mayor densidad de usuarios por GPU.
- Servicio de voz a texto integrado: combinado con el paquete granite-switch y el modelo ASR referenciado en la configuracion, se puede construir un pipeline de transcripcion y respuesta conversacional en una sola pila de servicio.
- Despliegue en infraestructura con GPUs de 80 GB: los 29,3 GiB de pesos FP8 dejan espacio para cache KV y procesamiento por lotes en una H200 o A100 80GB, habilitando produccion con un solo acelerador.
- Investigacion sobre cuantizacion y adaptadores: sirve como caso de estudio reproducible de cuantizacion W8A8 con exclusion de componentes sensibles (router, adaptadores, embeddings) y metrica de divergencia KL publicada.
- Evaluacion comparativa de fidelidad de cuantizacion: la metrica de 0,0180 nats permite contrastar el impacto de FP8 frente a otras tecnicas (GPTQ, AWQ) sobre el mismo modelo base en tareas de chat.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL condicional top-k (original vs. cuantizado) | 0,0180 nats |
| Protocolo | `kld_eval` de NVIDIA: 32 prompts de HuggingFaceH4/no_robots, continuaciones greedy de 256 tokens, 128 posiciones puntuadas equidistantes, top-2048 tokens renormalizados |
| Umbral de salud FP8 W8A8 | aproximadamente 0,1 nats |
| Reduccion de peso en disco | 47,7 % (56 GiB a 29,3 GiB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 29,3 GiB solo para pesos; anadir cache KV y overhead del runtime. En la practica, una GPU de 40 GB puede quedar justa con lotes grandes; 80 GB es la configuracion comoda.
- GPU recomendadas: H200 (validado en la experimentacion de serving), A100 80GB, H100 80GB.
- Cabe en GPU de consumo: no de forma holgada; una RTX 4090 de 24 GB no admite los pesos FP8 completos sin offloading o cuantizacion adicional a 4 bits (no publicada en este repo).
- Opciones de despliegue: vLLM con el paquete granite-switch (registra la arquitectura mediante el entry point `vllm.general_plugins`). La ruta recomendada por el autor es `granite-switch[vllm]` 0.1.x con `vllm>=0.26,<0.31`. Con vLLM 0.32 y granite-switch main aparece un error de auditoria por 266 parametros de escala de atencion (`attn.q_scale/k_scale/v_scale/prob_scale`) que afecta igualmente al checkpoint original.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| barryke/granite-switch-4.1-30b-FP8 | 29,99B | no disponible | FP8 W8A8 | Apache-2.0 | Checkpoint de este analisis; adaptadores y router en bf16 |
| ibm-granite/granite-switch-4.1-30b | 29,99B | no disponible | bf16 | Apache-2.0 | Modelo base original; aproximadamente 56 GiB en disco |
| Alternativas de 30B en FP8 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion FP8 introduce una divergencia medible (0,0180 nats) aunque pequena; en tareas de alta sensibilidad conviene validar contra el modelo bf16 original.
- El error de auditoria de escalas de atencion con granite-switch main y vLLM 0.32 impide el servicio en esa combinacion; afecta tambien al checkpoint original y no es un defecto de la cuantizacion. Es necesario usar la pila recomendada o esperar una nota de migracion.
- La pila ASR no esta incluida en el checkpoint; el soporte de voz depende de componerla en tiempo de servicio con el paquete granite-switch y el modelo `granite-speech-5.0-470m-turboctc`.
- El checkpoint incluye un parche de configuracion (`asr_model_id`, `asr_model_revision`) respecto al base; sin el, el servicio falla en granite-switch 0.1.2 o superior.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos generativos de esta escala.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no especificados; no se debe asumir cobertura multilingue sin verificacion.
- Licencia Apache-2.0 heredada del modelo base, permisiva para uso comercial; el autor no anade restricciones adicionales, pero conviene revisar los terminos del modelo original de IBM.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/barryke/granite-switch-4.1-30b-FP8
- Modelo base: https://huggingface.co/ibm-granite/granite-switch-4.1-30b
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Paquete granite-switch: https://github.com/generative-computing/granite-switch
- Releases de granite-switch: https://github.com/generative-computing/granite-switch/releases
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/no_robots
