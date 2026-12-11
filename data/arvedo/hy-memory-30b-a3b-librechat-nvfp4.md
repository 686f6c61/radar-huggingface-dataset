# arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4

## Resumen

Hy-Memory-30B-A3B-LibreChat-NVFP4 es un ajuste fino (fine-tune) especializado del modelo MoE tencent/Hy-Memory-30B-A3B, publicado por el usuario arvedo. No es un asistente conversacional de propósito general: es un modelo "profesor" diseñado para generar trazas sintéticas de entrenamiento centradas en operaciones de memoria de LibreChat (set_memory y delete_memory) y en la generación de títulos de conversación en 28 idiomas. Su función es servir de fuente de destilación para un modelo estudiante mucho más pequeño (LibreMemo 1.8B) que se desplegará en instalaciones autoalojadas de LibreChat.

El checkpoint emplea la arquitectura HYV3ForCausalLM del modelo base: 30B parámetros totales con aproximadamente 3B activos por token, 48 capas, 128 expertos enrutados con top-8 más un experto compartido y una ventana de contexto nativa de 262.144 tokens. La variante publicada está cuantizada en NVFP4 mediante ModelOpt QAT (quantization-aware training) sobre 4 GPU Blackwell en DDP, y se distribuye como pesos standalone de 17,67 GB en 49 shards.

La relevancia de este modelo es acotada pero concreta: demuestra un pipeline completo de entrenamiento con QAT en FP4, DPO on-policy y evaluación por "gates" específicos de tarea, orientado a reducir el coste de inferencia en producción sustituyendo un MoE de 30B por un estudiante de 1,8B para tareas de memoria y titulación. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HYV3ForCausalLM (transformer MoE) |
| Parametros totales | 17.133.424.512 (pesos safetensors); 30B nominales en el modelo base |
| Parametros activos | ~3B por token (128 expertos enrutados top-8 + 1 experto compartido) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (este repo); GGUF Q4_K_M y MLX 4-bit en variantes hermanas |
| Idiomas soportados | 28: en, de, zh, fr, es, it, pt, nl, pl, ja, ko, ar, ru, uk, tr, vi, hi, id, sv, cs, el, hu, ro, da, fi, no, bg, sk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4, 49 shards, 17,67 GB / 16,45 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas, 128 expertos enrutados con activación top-8 y un experto compartido, lo que da unos 3B parámetros activos sobre 30B totales. El fine-tune conserva esa arquitectura y añade un protocolo de control específico: reasoning_effort con seis niveles (none, xlow, low, medium, high, xhigh) inyectado vía chat_template_kwargs, y memorization_effort con cinco niveles (none, low, medium, high, xhigh) pasado dentro del system prompt.

El entrenamiento de la release v2-clean-b4 (b4-dpo) se realizó con QAT NVFP4 de ModelOpt sobre 4 GPU Blackwell en DDP, en tres fases: A2 a 16k, A2_32k a 32k y una Phase B combinada de 4k más 16k/32k, totalizando 205,45M tokens activos sobre 63.278 ítems SFT auditados con licencias Apache 2.0 y MIT. Después se aplicó DPO on-policy (v2-clean-b3) durante 282 pasos sobre 14.807 pares de preferencia, con el mejor checkpoint en el paso 240 (val_reward_acc de 69,33%, val_loss de 0,4095). El resultado se exportó como checkpoint NVFP4 standalone compatible con vLLM: CUTLASS en Blackwell y FP4 Marlin en Ampere, Ada y Hopper.

## Capacidades

- Generación de operaciones de memoria de LibreChat: llamadas a set_memory(key, value) y delete_memory(key) con disciplina de operación cero (no emitir llamadas cuando no procede).
- Soporte de esquemas de memoria de LibreChat: default_6, librechat_docs_4 (user_preferences, conversation_context, personal_information, learned_facts), alt_valid_keys, custom_valid_keys y open_snake_case.
- Generación de títulos de conversación multilingües en 28 idiomas, incluidos títulos a partir de entradas cortas.
- Control de esfuerzo de razonamiento en seis niveles mediante chat_template_kwargs, con modo none que produce etiquetas think vacías.
- Control de esfuerzo de memorización en cinco niveles embebido en el system prompt.
- Tool calling estructurado limitado a las dos funciones de memoria anteriores.
- Capacidades multilingües amplias, con evaluación específica en el gate 6f para idiomas distintos del inglés.
- No es un asistente general: no está pensado para chat abierto, código, matemáticas ni razonamiento de propósito general.

## Casos de uso

- Generación de trazas sintéticas para destilación: el modelo produce pares de entrada/salida de alta calidad sobre set_memory y delete_memory que alimentan el dataset arvedo/librememo-v2-synth-factory, usado para preentrenar el estudiante LibreMemo 1.8B. Es el caso de uso principal declarado por el autor.
- Sustitución de un MoE de 30B en producción: en lugar de mantener el modelo grande en inferencia para comprobaciones de memoria en segundo plano, se destila su comportamiento al estudiante de 1,8B, que mantiene unos 343,9M pesos activos en VRAM y descarga unos 1,47B de embeddings a RAM o NVMe.
- Titulación automática de conversaciones en despliegues multiusuario: el modelo genera títulos en 28 idiomas a partir de prompts cortos o largos, con gates específicos que miden el rendimiento en entradas breves (100% en Gate 6m) y en prompts largos (69,05% en Gate 6e).
- Etiquetado y auditoría de memorias de usuario: con los esquemas librechat_docs_4 y open_snake_case, el modelo puede clasificar información de usuario en categorías (preferencias, contexto, datos personales, hechos aprendidos) para pipelines de gestión de memoria.
- Evaluación de calidad de modelos estudiantes: los gates 6a-6m sirven como suite de referencia para comparar el estudiante contra el profesor en disciplina de operación cero, tool calls, esfuerzo de razonamiento y multilingüismo.
- Investigación sobre QAT en FP4: el checkpoint es un ejemplo reproducible de entrenamiento con ModelOpt NVFP4 QAT, DPO on-policy y exportación a vLLM, útil para estudiar la degradación de calidad al cuantizar un MoE a 4 bits.
- Despliegue en hardware Blackwell: con 17,67 GB de pesos y un requisito de al menos 22 GB de VRAM en vLLM, encaja en RTX 5090, RTX PRO Blackwell, DGX Spark GB10, B200, H100/A100 y Jetson Orin de 64 GB.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto LibreMemo V2 Gate 6 Unseen Shootout (split test), no verificados de forma independiente:

| Gate | Metrica | Resultado |
|---|---|---|
| Gate 6a Zero-Op Discipline | accuracy | 87,50% |
| Gate 6b Tool Calls | accuracy | 65,62% |
| Gate 6c Reasoning Effort | accuracy | 100,00% |
| Gate 6d 28-Lang Titles | accuracy | 97,96% |
| Gate 6e Long Prompt Q4 | accuracy | 69,05% |
| Gate 6f Multilingual Non-EN | accuracy | 84,52% |
| Gate 6m Short-Input Titles | accuracy | 100,00% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al menos 22 GB en vLLM para el checkpoint NVFP4 de 17,67 GB (16,45 GiB).
- GPU recomendadas: RTX 5090 (32 GB), RTX PRO Blackwell (32-96 GB), DGX Spark GB10 (128 GB), B200, H100, A100, Jetson Orin (64 GB) y RTX 4090 (24 GB).
- GPU de consumo: cabe en RTX 4090 de 24 GB y en RTX 5090. En tarjetas de 12-16 GB (RTX 4080 SUPER, 5060 Ti 16 GB) no cabe este checkpoint; el autor recomienda la variante GGUF con llama.cpp y offload de expertos MoE a CPU mediante -ot ".ffn_.*_exps.=CPU".
- Opciones de despliegue: vLLM (CUTLASS en Blackwell, FP4 Marlin en Ampere, Ada y Hopper); llama.cpp con llama-server --jinja -fa on para la variante GGUF; mlx-lm con mlx_lm.server para la variante MLX 4-bit en Apple Silicon.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-Memory-30B-A3B-LibreChat-NVFP4 (este) | 30B totales / ~3B activos | 262.144 | NVFP4 | Apache 2.0 | Hugging Face, vLLM |
| Hy-Memory-30B-A3B-LibreChat-GGUF | 30B totales / ~3B activos | 262.144 | Q4_K_M | Apache 2.0 | Hugging Face, llama.cpp |
| Hy-Memory-30B-A3B-LibreChat-MLX-4bit | 30B totales / ~3B activos | 262.144 | 4,502 bpw | Apache 2.0 | Hugging Face, mlx-lm |
| tencent/Hy-Memory-30B-A3B (base) | 30B totales / ~3B activos | 262.144 | no disponible | no disponible | Hugging Face |

Las tres variantes del fine-tune comparten arquitectura y licencia; difieren en el motor de inferencia y el hardware objetivo. El modelo base no incluye el protocolo de memoria ni los esquemas de LibreChat.

## Limitaciones y advertencias

- No es un asistente de propósito general: el autor lo declara explícitamente como modelo profesor para tareas de memoria y titulación. Su uso en chat abierto producirá resultados pobres.
- Los benchmarks son autodeclarados y no verificados (verified: false en el model-index). No hay validación independiente.
- El rendimiento en tool calls es el punto más débil de la suite: 65,62% en Gate 6b, lo que implica una tasa de error de aproximadamente un tercio en la emisión correcta de set_memory y delete_memory.
- El Gate 6e (prompts largos, Q4) queda en 69,05%, lo que sugiere degradación con entradas extensas pese a la ventana nativa de 262.144 tokens.
- Riesgo de alucinación en la generación de claves y valores de memoria: el modelo podría inventar claves no presentes en el esquema seleccionado.
- Sesgos: no se han publicado análisis de sesgo en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tencent/Hy-Memory-30B-A3B debe verificarse por separado; su licencia no se indica en la información proporcionada.
- El checkpoint NVFP4 requiere hardware Blackwell o soporte FP4 Marlin en vLLM; no es portable a todos los stacks de inferencia.
- El modelo está pensado como generador de datos sintéticos, no como servicio final; desplegarlo en producción para memoria de usuario sin destilar al estudiante mantiene el coste de un MoE de 30B.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4
- Variante GGUF: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-GGUF
- Variante MLX 4-bit: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-Memory-30B-A3B
- Dataset de entrenamiento limpio: https://huggingface.co/datasets/arvedo/librememo-v2-training-data
- Dataset de entrenamiento del profesor auditado: https://huggingface.co/datasets/arvedo/librememo-v2-teacher-training-data
- Dataset de trazas sintéticas: https://huggingface.co/datasets/arvedo/librememo-v2-synth-factory
- Tokenizer del estudiante: https://huggingface.co/arvedo/librememo-v2-tokenizer
- Repositorio GitHub (código, Docker, guías): https://github.com/Arvedo/librememo
