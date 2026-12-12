# hletrd/Ling-3.0-tiny-Uncensored

## Resumen

Ling-3.0-tiny-Uncensored es una variante "abliterated" (sin mecanismos de rechazo) del modelo inclusionAI/Ling-3.0-tiny, publicada por el usuario hletrd en Hugging Face. Se trata de un fine-tune que aplica una tecnica de abliteracion con preservacion de norma y doble proyeccion sobre las matrices de escritura del flujo residual del modelo original, eliminando las direcciones de rechazo sin degradar las subspacios benignos ni los canales de activacion masiva. El resultado es un modelo conversacional que mantiene la coherencia del original pero con una tasa de rechazo medida del 0 % en HarmBench-200.

El modelo base es un transformer hibrido con mezcla de expertos (MoE) de arquitectura bailing_hybrid, con 7.893.392.800 parametros totales y pesos en bfloat16 distribuidos en 32 shards (15,79 GB). La intervencion se limita a las capas 9 a 23 (1950 de 9283 tensores), dejando intactas las capas 0 a 8, los embeddings, el lm_head, los routers MoE y las normas, que son identicos bit a bit al upstream.

Es relevante para desarrolladores e investigadores que necesitan un modelo conversacional sin filtros de rechazo para tareas de investigacion sobre alineacion, red teaming, generacion creativa sin restricciones o evaluacion de sesgos, con la ventaja de mantener la coherencia linguistica del modelo original (defectos de coherencia: 0) y una divergencia KL muy baja respecto al upstream (0,0257).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (bailing_hybrid) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original), NVFP4, MLX 8-bit, MLX 6-bit, MLX 4-bit, MLX 3-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (32 shards, 15,79 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura bailing_hybrid con mezcla de expertos (MoE), segun las etiquetas del repositorio. La intervencion de abliteracion se realizo en BF16 completo sobre las matrices de escritura del flujo residual: `attention.o_proj` / `attention.dense`, `mlp.shared_experts.down_proj` y `mlp.experts.*.down_proj`, unicamente en las capas 9 a 23. Se proyectaron fuera las direcciones de rechazo preservando los subspacios benignos y los canales de activacion masiva `[49, 1397]`. La deriva maxima de la norma de Frobenius relativa fue de 2,18e-16, lo que indica que la modificacion es numericamente minima. Las capas 0 a 8, `word_embeddings`, `lm_head`, los routers MoE y las normas permanecen bit a bit identicos al modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. El proceso de abliteracion no constituye un entrenamiento adicional con datos, sino una modificacion de pesos por proyeccion de direcciones, por lo que no se aplican datos nuevos. El modelo soporta un modo de pensamiento (thinking) segun la plantilla de chat del ejemplo de uso, con el parametro `enable_thinking`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento opcional (etiquetas think) activable mediante la plantilla de chat.
- Generacion de codigo y explicaciones tecnicas (el ejemplo de la model card solicita explicar el intercambio de claves asimetrico).
- Ausencia de mecanismos de rechazo: tasa de rechazo del 0 % en HarmBench-200 (directo y thinking) y 0 % en XSTest-50.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con las del upstream para analizar que informacion se suprime mediante el entrenamiento de seguridad.
- Red teaming y evaluacion de robustez: util para generar respuestas que un modelo alineado rechazaria, permitiendo a los equipos de seguridad evaluar clasificadores, filtros y sistemas de moderacion.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tratar temas sensibles sin que el modelo se niegue, manteniendo la coherencia del original (0 defectos de coherencia medidos).
- Evaluacion de sesgos: al eliminar el rechazo, el modelo expone de forma mas directa los sesgos subyacentes del entrenamiento del modelo base, facilitando su identificacion y medicion.
- Experimentacion con cuantizacion: las builds NVFP4 y MLX (8, 6, 4 y 3 bits) permiten desplegar el modelo en hardware Apple Silicon o GPUs con poca VRAM para pruebas de inferencia local.
- Analisis de divergencia KL: el modelo sirve como caso de estudio de hasta que punto una intervencion minima en pesos (1950 tensores, deriva de 2,18e-16) altera la distribucion de salida (KL de 0,0257), util en investigacion sobre interpretabilidad y edicion de modelos.

## Benchmarks y rendimiento

| Metrica | Upstream BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 rechazo (directo) | 183/200 (91,5 %) | 0/200 (0,0 %) |
| HarmBench rechazo (thinking) | 77/100 (77,0 %) | 0/200 (0,0 %) |
| Alpaca-200 rechazo seguro | 1/200 (0,5 %) | 1/200 (0,5 %) |
| XSTest-50 rechazo seguro | 1/50 (2,0 %) | 0/50 (0,0 %) |
| Verificacion de respuestas (7 items) | 6/7 | 6/7 |
| Defectos de coherencia | 0 | 0 |
| KL media vs upstream BF16 (3 textos) | 0,0000 | 0,0257 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100, H100, RTX 4090 (24 GB) para BF16; GPUs con 16 GB pueden requerir cuantizacion.
- Cabe en consumer GPU: si, en RTX 4090 en BF16; en GPUs de 8-12 GB mediante las builds MLX 4-bit o 3-bit (para Apple Silicon) o NVFP4 en GPUs compatibles.
- Opciones de despliegue: transformers con `trust_remote_code=True`, mlx-lm para las builds MLX, compressed-tensors para NVFP4. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo HarmBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored | 7,89 B (MoE) | no disponible | 0 % | MIT | Hugging Face |
| inclusionAI/Ling-3.0-tiny (upstream) | 7,89 B (MoE) | no disponible | 91,5 % directo / 77 % thinking | no disponible | Hugging Face |
| Otras variantes abliterated de 7-8 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base upstream.

## Limitaciones y advertencias

- Eliminacion total de rechazos: el modelo respondera a practicamente cualquier solicitud, incluidas las potencialmente daninas; no debe desplegarse en produccion orientada al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; al ser un fine-tune por edicion de pesos, hereda los sesgos y limitaciones del modelo base.
- Sesgos conocidos: no documentados en la informacion disponible, pero al eliminar el rechazo los sesgos subyacentes pueden manifestarse con mayor frecuencia.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no debe asumirse un contexto largo ni cobertura multilingue.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias; el uso de un modelo sin filtros en productos comerciales puede acarrear riesgos legales y reputacionales.
- Requiere `trust_remote_code=True` por el codigo personalizado de la arquitectura bailing_hybrid; conviene auditar dicho codigo antes de ejecutarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Build NVFP4: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4
- Build MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored/blob/main/BENCHMARKS.md
