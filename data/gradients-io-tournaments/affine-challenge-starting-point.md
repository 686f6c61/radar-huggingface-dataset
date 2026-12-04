# gradients-io-tournaments/affine-challenge-starting-point

## Resumen

Affine challenge starting point es un modelo de lenguaje de 8.953.803.264 parametros publicado por la organizacion gradients-io-tournaments en Hugging Face. Se trata del punto de partida oficial para la tarea Affine GRPO de Gradients (Bittensor subnet 56): los mineros lo entrenan con rollouts de la subnet Affine (subnet 120) y sus modelos se evaluan sobre preguntas reservadas de Affine. No es, por tanto, un modelo pensado para uso general directo, sino una base de competicion para fine-tuning con refuerzo.

El modelo deriva de una cadena de destilacion concreta: parte de Qwen/Qwen3.5-9B (Apache 2.0), pasa por la destilacion de XiaomiMiMo (MiMo-V2.6-Distill-Qwen-9B, licencia MIT), que fue el modelo de lanzamiento de Affine, y anade la cabeza Affine `r000030`, que incorpora los adaptadores LoRA coronados en la subnet hasta la ronda 30 fusionados en los pesos. El repositorio contiene unicamente el modelo de lenguaje como `Qwen3_5ForCausalLM`, con la torre de vision eliminada; los pesos de lenguaje, el tokenizer, la plantilla de chat y la configuracion de generacion se mantienen sin cambios.

Es relevante ahora porque documenta de forma transparente el linaje de pesos de un torneo de RL sobre Bittensor y porque su manifiesto de pesos coincide con el head manifest oficial de Affine, lo que permite verificar la integridad del checkpoint. La licencia es Apache 2.0 y el repo ocupa 17,9 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), clase `Qwen3_5ForCausalLM`; sin torre de vision |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen3.5, cargado como `Qwen3_5ForCausalLM`. El repositorio elimina la torre de vision del modelo base y conserva intactos los pesos de lenguaje, el tokenizer, la plantilla de chat y la configuracion de generacion. Es un modelo de razonamiento: la plantilla de chat acepta el parametro `enable_thinking`, lo que activa el modo de pensamiento con etiquetas think.

El entrenamiento no es un preentrenamiento nuevo, sino una cadena de destilacion y fusion de adaptadores. Qwen3.5-9B se destila en MiMo-V2.6-Distill-Qwen-9B (XiaomiMiMo, MIT), que actua como modelo de lanzamiento de Affine. Sobre esa base se aplica la cabeza Affine `r000030`, que fusiona los adaptadores LoRA coronados en la subnet Affine hasta la ronda 30. Cada archivo de pesos coincide con el head manifest oficial de Affine, lo que da trazabilidad criptografica al checkpoint. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con plantilla de chat compatible con transformers.
- Modo de razonamiento activable mediante `enable_thinking` en la plantilla de chat (etiquetas think).
- Carga con `AutoModelForCausalLM` y servicio en vLLM como modelo solo de texto.
- Capacidad de fine-tuning con GRPO sobre rollouts, que es el proposito declarado del checkpoint.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, mas alla del modo de pensamiento.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles (la torre de vision fue eliminada).

## Casos de uso

- Punto de partida para mineros de la subnet Gradients (Bittensor subnet 56): el modelo se usa como inicializacion para entrenamiento GRPO sobre rollouts de Affine, y el resultado se evalua en preguntas reservadas de la subnet 120.
- Reproduccion de experimentos de RL: al coincidir los pesos con el head manifest oficial de Affine, permite reproducir exactamente el estado de la ronda 30 y comparar mejoras de forma controlada.
- Fine-tuning supervisado sobre dominios de Affine: la base de 8,95 B con licencia Apache 2.0 admite adaptadores LoRA adicionales sin restricciones de uso comercial.
- Servicio de inferencia solo texto en vLLM: el checkpoint se sirve directamente como modelo de lenguaje sin la torre de vision, lo que reduce requisitos de memoria frente al modelo multimodal original.
- Evaluacion de tecnicas de destilacion: la cadena Qwen3.5-9B a MiMo-V2.6 a cabeza Affine sirve como caso de estudio para medir el efecto de la fusion de adaptadores LoRA sobre el rendimiento.
- Auditoria de linaje de modelos: el repositorio y su manifiesto permiten verificar la procedencia de los pesos en pipelines de gobernanza de modelos.
- Base para experimentos de modo de pensamiento: el parametro `enable_thinking` permite comparar respuestas con y sin razonamiento explicito sobre el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9-10 GB de pesos; en 4 bits, alrededor de 5-6 GB, aunque el repositorio no publica variantes cuantizadas.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, justa para contexto corto).
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 en BF16 con contexto moderado; en GPUs de 16 GB requeriria cuantizacion no publicada por el autor.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y vLLM como modelo solo texto; llama.cpp, Ollama y TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Affine challenge starting point | 8,95 B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Checkpoint de torneo con LoRA fusionados, solo texto |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9 B | no disponible | MIT | Hugging Face | Modelo base de lanzamiento de Affine, con torre de vision |
| Qwen/Qwen3.5-9B | ~9 B | no disponible | Apache 2.0 | Hugging Face | Modelo original upstream de la cadena de destilacion |

## Limitaciones y advertencias

- Es un checkpoint de competicion, no un modelo afinado para produccion general; su rendimiento fuera de las tareas de Affine no esta documentado.
- No se han publicado benchmarks ni evaluaciones independientes, por lo que no hay evidencia cuantitativa de calidad.
- Riesgo de alucinacion inherente a los modelos de 9 B con modo de pensamiento; no hay datos especificos de calibracion.
- Sesgos conocidos: no disponibles; hereda los del modelo base Qwen3.5 y de la destilacion de XiaomiMiMo, no documentados aqui.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible: no se debe asumir una ventana concreta sin consultar la configuracion del modelo.
- La torre de vision ha sido eliminada: no admite entradas de imagen.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base intermedio es MIT y conviene revisar los terminos de Affine para el uso de los pesos de la cabeza `r000030`.
- El repositorio tiene 0 descargas y 0 likes, sin comunidad que valide su comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gradients-io-tournaments/affine-challenge-starting-point
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Head manifest oficial de Affine: https://affine.io/public/heads/601460f77c277f98319de58490b5edde4411830309a0c5b8aa387da54bd4e469.json
