# HYDRACODEX/Ajax-9B

## Resumen

Ajax-9B es un ajuste fino de Qwen/Qwen3.5-9B desarrollado por HYDRACODEX, entrenado especificamente para tareas de agente y uso de herramientas, con enfasis en busqueda web. El modelo esta disenado para funcionar de forma optima dentro de Odysseus, un entorno de agente open source, y el autor desaconseja explicitamente su uso en otras aplicaciones al estar entrenado para las herramientas concretas de ese entorno.

El modelo parte de Qwen3.5-9B, al que se le eliminaron los rechazos mediante edicion de pesos (ablacion), y se le aplico un proceso de ajuste con tres rondas de LoRA, seguido de optimizacion GRPO sobre 336 tareas con 8 intentos cada una. Ademas, incorpora un router de herramientas de 0,8B (Ajax-Router) que ofrece al modelo de 9B las 8 mejores herramientas en cada paso.

Su relevancia radica en que demuestra como un modelo de tamano medio (9B) puede superar a su base en benchmarks de agentes web como GAIA, BrowseComp y WideSearch cuando se entrena especificamente para el bucle de uso de herramientas. La licencia Apache 2.0 y la disponibilidad en multiples formatos (GPTQ, GGUF, MLX) facilitan su despliegue en distintos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); no se detalla si es densa o hibrida |
| Parametros totales | 9B (segun nombre del modelo y modelo base); recuento sin verificar |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun el comando de despliegue con `--max-model-len 262144`) |
| Tipos de cuantizacion | Full (bfloat16), GPTQ Int4 (con 74 capas sensibles en 16-bit), GGUF (5,8 GB o 9,8 GB), MLX 4-bit, MLX 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GPTQ; GGUF; MLX |

## Arquitectura y entrenamiento

Ajax-9B es un ajuste fino de Qwen/Qwen3.5-9B. La model card no detalla la arquitectura interna del modelo base, aunque los parametros del comando de despliegue (`--gdn-prefill-backend triton`, `--attention-backend TRITON_ATTN`, `--speculative-config` con metodo `mtp`) indican que Qwen3.5 incorpora mecanismos de atencion avanzados y decodificacion especulativa multi-token. El modelo completo pesa 19,8 GB en el repositorio y requiere un adaptador adicional de 0,35 GB (incluido).

El proceso de entrenamiento consta de varias fases: (1) partida desde Qwen3.5-9B; (2) ablacion de rechazos mediante edicion directa de pesos, con una divergencia KL de 0,042 en prompts inofensivos; (3) integracion de Ajax-Router, un modelo de 0,8B que selecciona las 8 mejores herramientas en cada paso; (4) generacion de datos sinteticos a partir de fuentes reales con respuestas derivadas en codigo; (5) filtrado de las 5.360 filas de entrenamiento usando DeepSeek V4 Flash como profesor (resolvio el 98%, solo se conservaron las ejecuciones correctas); (6) tres rondas de ajuste LoRA; (7) optimizacion GRPO sobre 336 tareas con 8 intentos por tarea, recompensando respuestas correctas; y (8) cuantizacion GPTQ 4-bit conservando 74 capas sensibles en 16-bit. El entrenamiento se realizo con LLaMA-Factory y la compresion con llm-compressor.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento orientado a agentes y descomposicion de tareas en multiples pasos.
- Uso de herramientas y function calling (soporte explicito, parser `qwen3_coder` en vLLM, `--enable-auto-tool-choice`).
- Busqueda web como capacidad principal: entrenado especificamente para mejorar en tareas de busqueda y navegacion.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado del modelo base.
- Enrutamiento automatico de herramientas mediante Ajax-Router (0,8B), que ofrece al modelo las 8 mejores herramientas en cada paso.
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).
- Modo de razonamiento con etiquetas think: no se menciona en la model card.

## Casos de uso

- Agente de busqueda web dentro de Odysseus: el modelo esta entrenado y optimizado para el bucle de herramientas de Odysseus, donde puede planificar busquedas, extraer informacion y sintetizar respuestas. Es su caso de uso principal y el unico recomendado por el autor.
- Automatizacion de investigacion con multiples fuentes: gracias a su entrenamiento en WideSearch (F1 de 51,3) y a la ventana de 262.144 tokens, puede recopilar y consolidar informacion de varias paginas web en una sola sesion.
- Tareas de navegacion complejas (benchmark GAIA): con 54,7 en GAIA, es adecuado para flujos que requieren varios pasos de razonamiento, llamadas a herramientas y verificacion de resultados.
- Asistentes con function calling en produccion: el soporte de tool calling con el parser `qwen3_coder` de vLLM permite integrarlo en pipelines que invocan APIs externas de forma estructurada.
- Despliegue en equipos con GPU de consumo mediante las variantes cuantizadas: la version GPTQ Int4 (11,9 GB) o GGUF (5,8/9,8 GB) permite ejecutar el modelo en tarjetas NVIDIA de gama alta o en Macs con MLX.
- Evaluacion de tecnicas de ablacion y ajuste con RL: el modelo documenta un pipeline completo (ablacion de rechazos, LoRA, GRPO, cuantizacion sensible) que puede servir como referencia para investigadores que quieran replicar el proceso en otros modelos base.
- Procesamiento multimodal de imagen y texto: al heredar el pipeline `image-text-to-text` de Qwen3.5-9B, puede recibir imagenes junto con texto, aunque el autor no detalla casos de uso especificos para esta modalidad.

## Benchmarks y rendimiento

| Benchmark | Base en OpenClaw | Base en Odysseus | Ajax | Ajax 4-bit |
|---|---|---|---|---|
| GAIA | 26,2 | 39,7 | 54,7 | 52,2 |
| BrowseComp | 8,0 | 13,0 | 31,0 | 35,3 |
| WideSearch (item F1) | 32,3 | 44,3 | 51,3 | 49,3 |

Notas: "Base" corresponde a Qwen 3.5 9B con rechazos eliminados y sin entrenamiento adicional. En BrowseComp, la version 4-bit (35,3) supera a la version completa (31,0). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Version completa (19,3 GB): requiere una GPU de 48 GB de VRAM, segun indica el autor. El comando de despliegue con vLLM usa `--gpu-memory-utilization 0.80`, `--max-num-seqs 8` y KV cache en fp8.
- Ajax-9B-GPTQ-Int4 (11,9 GB): pensada para tarjetas NVIDIA. El autor la recomienda como version por defecto.
- Ajax-9B-GGUF (5,8 GB o 9,8 GB): para Macs y tarjetas mas pequenas.
- Ajax-9B-MLX-4bit (7,5 GB) y MLX-8bit (10,4 GB): para Macs con MLX.
- Adaptador adicional de 0,35 GB necesario en todas las versiones (incluido en el repositorio).
- Despliegue con vLLM 0.36.0 (el autor advierte que versiones anteriores pueden perder el prompt con el comando indicado), con flags especificos: `VLLM_USE_FLASHINFER_SAMPLER=0`, `--enable-lora --max-lora-rank 32 --max-loras 1`, `--dtype bfloat16`, `--max-model-len 262144`, `--gdn-prefill-backend triton`, `--attention-backend TRITON_ATTN`, `--enable-prefix-caching`, `--kv-cache-dtype fp8`, decodificacion especulativa `mtp` con 2 tokens, `--enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Alternativas de despliegue: llama.cpp (para GGUF), MLX (para Macs) y Odysseus (gestiona el despliegue y el router automaticamente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GAIA | BrowseComp | WideSearch (F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Ajax-9B | 9B (sin verificar) | 262.144 | 54,7 | 31,0 | 51,3 | Apache 2.0 | HF (multiples formatos) |
| Ajax-9B 4-bit | 9B (sin verificar) | 262.144 | 52,2 | 35,3 | 49,3 | Apache 2.0 | HF (GPTQ) |
| Qwen3.5-9B (base con rechazos eliminados, en Odysseus) | 9B | 262.144 | 39,7 | 13,0 | 44,3 | Apache 2.0 | HF (modelo base) |
| Qwen3.5-9B (base con rechazos eliminados, en OpenClaw) | 9B | 262.144 | 26,2 | 8,0 | 32,3 | Apache 2.0 | HF (modelo base) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado especificamente para Odysseus: el autor no recomienda usarlo en otras aplicaciones, ya que esta ajustado a las herramientas de ese entorno. Su rendimiento fuera de Odysseus puede degradarse.
- Riesgo de alucinacion: no se documenta, pero al ser un modelo de 9B orientado a busqueda web, la verificacion de fuentes y respuestas sigue siendo necesaria en produccion.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza calidad multilingue.
- Eliminacion de rechazos: el modelo ha sido ablacionado para eliminar rechazos (KL 0,042 en prompts inofensivos), lo que implica que puede responder a peticiones que un modelo base rechazaria; requiere politicas de seguridad externas en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente el uso fuera de Odysseus.
- Dependencia de version: el despliegue con vLLM requiere la version 0.36.0; versiones anteriores pueden perder el prompt con el comando documentado.
- Requiere adaptador LoRA adicional (0,35 GB) incluso en las versiones cuantizadas.
- El recuento de parametros de 9B no esta verificado por Hugging Face y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se mencionan capacidades de modo de razonamiento con etiquetas think ni resultados en benchmarks generales (MMLU, HumanEval, GSM8K).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HYDRACODEX/Ajax-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Ajax-9B-GPTQ-Int4 (recomendada): https://huggingface.co/pewdsiepie/Ajax-9B-GPTQ-Int4
- Ajax-9B-GGUF: https://huggingface.co/pewdsiepie/Ajax-9B-GGUF
- Ajax-9B-MLX-4bit: https://huggingface.co/pewdsiepie/Ajax-9B-MLX-4bit
- Ajax-9B-MLX-8bit: https://huggingface.co/pewdsiepie/Ajax-9B-MLX-8bit
- Ajax-Router (router de herramientas 0,8B): https://huggingface.co/pewdsiepie/Ajax-Router
- Odysseus (entorno de agente): https://github.com/odysseus-dev/odysseus
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- llm-compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
- llama.cpp: https://github.com/ggml-org/llama.cpp
- MLX: https://github.com/ml-explore/mlx
- Qwen 3.5 0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Jeff (base para Ajax Router): https://github.com/firelex/jeff
