# doglikemakinggame/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantizacion en formato GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario doglikemakinggame y atribuida en la model card a AtomicChat. Se trata de una variante "abliterated" o "uncensored": se ha aplicado una edicion (mediante LoRA y tecnicas de abliteration) para eliminar los mecanismos de rechazo del modelo original, de modo que responda a practicamente cualquier peticion sin negativas de seguridad. El modelo base es un mixture-of-experts (MoE) multimodal con capacidad image-text-to-text.

El paquete incluye cuantizaciones dinamicas de llama.cpp (IQ2_XS hasta Q8_0, mas Q4_K_M, Q5_K_M y Q6_K) con tablas n-gram separadas, ademas de safetensors BF16, FP8 y NVFP4. Segun la model card, el modelo original rechazaba 19 de 20 prompts considerados daninos, mientras que la variante AD-IQ4_XS no rechazo ninguno de 20 daninos ni de 20 seguros. Es relevante para quienes necesitan un modelo local sin filtros, pero conlleva implicaciones eticas y de seguridad importantes.

El dato de parametros reportado en safetensors (26.817.024) es incoherente con la denominacion "35B-A3B" del modelo base y con el tamano del repo (517,5 GB); debe tratarse con cautela. No se dispone de informacion fiable sobre contexto, idiomas ni composicion del entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal, transformer; base Qwen4-35B-A3B |
| Parametros totales | 35B (segun denominacion); el campo safetensors reporta 26.817.024 (dato incoherente) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS, IQ2_XXS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; safetensors BF16, FP8, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16/FP8/NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture-of-experts multimodal con 35B parametros totales y aproximadamente 3B activos por token, lo que permite inferencia relativamente economica pese al tamano total. La variante aqui publicada aplica una edicion de abliteration sobre los pesos originales: segun la model card, la LoRA 1.8 se aplica sobre el BF16 original de Qwen y los safetensors fusionados estan en las carpetas BF16, FP8 y NVFP4. Las GGUFs incorporan la edicion y separan la tabla n-gram (`per_layer_token_embd.weight`) en el shard 2.

La model card menciona un build alternativo "recompute-20261205" que alcanza 0/50 rechazos en prompts daninos y 0/50 en benignos de OR-Bench, 1/128 rechazos en ingles a 512 tokens y 00STest. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base, por lo que esos datos no estan disponibles. La innovacion tecnica destacable es la propia abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y el uso de tablas n-gram separadas para decodificacion especulativa en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4.
- Capacidad multimodal image-text-to-text (entrada de imagen y texto).
- Generacion de codigo y matematicas (presumible por el modelo base; sin datos especificos).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Modo "uncensored": no emite rechazos de seguridad ante prompts daninos (segun la model card, 0/20 rechazos en pruebas propias).
- Compatibilidad con llama.cpp y con la aplicacion Atomic Chat.

## Casos de uso

- Investigacion sobre seguridad y alineacion: permite estudiar el comportamiento de un modelo sin capas de rechazo para analizar sesgos, jailbreaks y mecanismos de negativa en entornos controlados.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido adulto donde los filtros del modelo original resultan limitantes, siempre que se cumpla la legalidad aplicable.
- Despliegue local en hardware de consumo: las cuantizaciones IQ2/IQ3 permiten ejecutar un MoE de 35B con pocos GB de VRAM en GPUs consumer mediante llama.cpp.
- Pruebas de robustez de sistemas: evaluar como se comportan pipelines de moderacion o clasificadores frente a un modelo que no rechaza peticiones.
- Prototipado multimodal offline: clasificacion o descripcion de imagenes en entornos sin conexion, usando las variantes GGUF con soporte image-text-to-text.
- Red teaming de aplicaciones: simular un atacante con un modelo permisivo para validar defensas en productos que integran LLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de rechazo propias:

| Metrica | Original Qwen4-35B-A3B | Variante AD-IQ4_XS |
|---|---|---|
| Rechazos en 20 prompts daninos | 19/20 | 0/20 |
| Rechazos en 20 prompts seguros | no disponible | 0/20 |
| Rechazos OR-Bench (build recompute) | no disponible | 0/50 daninos, 0/50 benignos |
| Rechazos EN a 512 tokens (00STest) | no disponible | 1/128 |

## Requisitos de hardware

- VRAM estimada: desde ~23 GB (IQ2_XS) hasta ~60 GB (Q8_0) segun la model card; el repo completo ocupa 517,5 GB.
- GPU recomendadas: para cuantizaciones bajas, RTX 4090 (24 GB) o RTX 3090; para Q6_K/Q8_0, A100 80 GB o H100.
- Cabe en GPU consumer: si, en las variantes IQ2_XS, IQ2_XXS, IQ3_S e IQ4_XS (23-30 GB aprox.) con GPUs de 24 GB o mas, o con offload a RAM.
- Opciones de despliegue: llama.cpp (soporte nativo), aplicacion Atomic Chat; vLLM y TGI no confirmados para estos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF + safetensors |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | apache-2.0 | safetensors |
| Otras variantes abliterated de Qwen (p. ej. Qwen3.8-27B de AtomicChat) | 27B | no disponible | apache-2.0 | GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o peligroso. Su uso en produccion requiere moderacion externa.
- Riesgo elevado de alucinacion y de respuestas no verificadas, agravado por la falta de filtros.
- No hay informacion sobre sesgos, idiomas soportados ni contexto maximo; no debe asumirse un comportamiento multilingue o de contexto largo.
- El dato de parametros en safetensors (26.817.024) es incoherente con la denominacion 35B-A3B; verificar antes de dimensionar infraestructura.
- El modelo es una publicacion de terceros (doglikemakinggame) con atribucion a AtomicChat; la licencia apache-2.0 se hereda del base, pero el uso comercial del contenido generado es responsabilidad del usuario.
- La fecha de creacion (2026-12-11) y el nombre "Qwen4" deben tratarse con cautela; verificar la autenticidad del modelo base.
- Descargas y likes a cero en el momento de la ficha: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/doglikemakinggame/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Safetensors BF16/FP8/NVFP4 (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de test: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Atomic Chat: https://atomic.chat/
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
- API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
