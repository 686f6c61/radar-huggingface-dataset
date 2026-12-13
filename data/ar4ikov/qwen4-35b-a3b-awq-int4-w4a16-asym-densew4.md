# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW4

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Esta ficha describe la versión cuantizada publicada por el usuario Ar4ikov bajo el identificador `Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW4`, una build de 4 bits diseñada para caber completa en una única GPU de consumo de 24 GB (RTX 3090 o RTX 4090) sin descargar expertos a la RAM del sistema.

La cuantización combina AWQ W4A16 asimétrico (grupo 128) para los 40 expertos enrutados por capa (256 expertos por capa) con INT4 asimétrico para las capas densas (atención completa, Gated DeltaNet, expertos compartidos y la capa MTP). Las capas de embeddings, lm_head, routers, normas y la torre de visión se mantienen en BF16. La tabla de n-gramas PLE (20.500 millones de parámetros) se almacena en FP8 e4m3 y reside en RAM del host, no en VRAM.

El modelo base es multimodal (pipeline image-text-to-text) y emplea una arquitectura híbrida con atención completa más Gated DeltaNet, además de una capa de predicción multi-token (MTP). Esta build prioriza el tamaño de caché KV y el número de peticiones concurrentes frente a la calidad máxima, con un incremento de perplejidad de aproximadamente el 7 % respecto a la variante DenseW8. Está pensada para servir con vLLM en la imagen `vllm/vllm-openai:qwen4`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención completa y Gated DeltaNet, capa MTP y tabla de n-gramas PLE |
| Parámetros totales | 56.823.261.843 (según safetensors); la tabla PLE aporta 20.500 millones adicionales en host RAM |
| Parámetros activos | 35B-A3B según el nombre del modelo base (aproximadamente 3.000 millones activos por token; dato exacto no disponible en la información proporcionada) |
| Longitud de contexto | Hasta 32.768 tokens en la configuración recomendada de vLLM (`--max-model-len 32768`) |
| Tipos de cuantización | AWQ W4A16 asimétrico grupo 128 (expertos enrutados); INT4 asimétrico grupo 128 con RTN + búsqueda MSE de clipping (capas densas); FP8 e4m3 para la tabla PLE; BF16 para embeddings, lm_head, routers, normas, proyecciones PLE y torre de visión |
| Idiomas soportados | Inglés (en) y ruso (ru) según los metadatos de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors, servido mediante vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, combinando mecanismos de atención completa con capas Gated DeltaNet (un tipo de atención lineal con estado recurrente). Incluye además una capa de predicción multi-token (MTP) y una tabla de n-gramas PLE (Probabilistic Lookup Embedding) de 20.500 millones de parámetros que actúa como memoria asociativa de n-gramas. La torre de visión indica que el modelo base es multimodal.

Esta versión cuantizada no aporta información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO): no disponible en la información proporcionada. La innovación técnica de esta build reside en la estrategia de cuantización: los expertos enrutados se cuantizan con AWQ W4A16 asimétrico grupo 128, mientras que las capas densas (atención, Gated DeltaNet, expertos compartidos) usan INT4 asimétrico con búsqueda de clipping por grupo basada en MSE. La tabla PLE se almacena en FP8 con una escala global y se mantiene en RAM del host. El script `build_dense.py` incluido en el repositorio reproduce la cuantización desde el checkpoint AWQ-ASYM.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 32.768 tokens en la configuración recomendada.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión en BF16.
- Razonamiento multi-paso mediante la capa MTP y el parser de razonamiento de vLLM (`--reasoning-parser qwen4`).
- Soporte de tool calling y function calling a través del servidor OpenAI-compatible de vLLM (no se detallan formatos específicos en la información proporcionada).
- Capacidades multilingües limitadas a inglés y ruso según los metadatos declarados.
- Modo de razonamiento explícito con etiquetas think gestionado por el parser de vLLM.
- Memoria asociativa de n-gramas mediante la tabla PLE en FP8 residente en RAM del host.

## Casos de uso

- Despliegue de inferencia en una sola RTX 3090 o RTX 4090: el modelo completo (19,07 GiB de pesos en GPU) cabe en 24 GB, lo que permite servir un MoE de más de 56.000 millones de parámetros en hardware de consumo sin offload de expertos.
- Servicio de chat multi-turno con contexto largo: la ventana de 32.768 tokens y la caché KV en FP8 permiten gestionar conversaciones extensas con historial acumulado en un único servidor vLLM.
- Procesamiento de documentos con imagen y texto: la torre de visión integrada permite tareas de image-text-to-text como extracción de información de capturas o documentos escaneados.
- Atención al cliente automatizada en inglés o ruso: el modelo puede gestionar conversaciones concurrentes (hasta 64 secuencias configuradas) con prefix caching activado para reducir la latencia en prompts repetidos.
- Razonamiento asistido con trazas explícitas: el parser `qwen4` de vLLM separa el razonamiento interno (etiquetas think) de la respuesta final, útil en pipelines que auditan el proceso de decisión.
- Experimentación e investigación en cuantización: el repositorio incluye el script exacto de construcción (`build_dense.py`), lo que permite reproducir y comparar variantes DenseW4 frente a DenseW8 con métricas de perplejidad publicadas.
- Backend de agentes con tool calling: el servidor OpenAI-compatible de vLLM expone endpoints estándar para integrar el modelo en orquestadores de agentes que requieran function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona métricas de perplejidad en wikitext-2 y datos de rendimiento de servicio:

| Métrica | Valor |
|---|---|
| Perplejidad wikitext-2 (48 chunks de 4.000 caracteres), estado GDN fp32 | 8,836 |
| Perplejidad wikitext-2, estado GDN bf16 | 8,846 |
| Perplejidad contexto largo (10 chunks de 60.000 caracteres), GDN bf16 | 6,535 |
| Perplejidad build DenseW8 de referencia (capas densas BF16, GDN fp32) | 8,220 |
| Variación entre ejecuciones idénticas | aproximadamente 0,2 % |
| Throughput con estado GDN bf16 bajo carga | +50–60 % respecto a fp32 |
| Throughput con caché KV de 2,25 GiB | 1.398 tok/s a 32 peticiones |

## Requisitos de hardware

- VRAM para pesos: 19,07 GiB en GPU (todos los expertos incluidos, sin offload).
- RAM del host: aproximadamente 32 GB para la tabla PLE en FP8 (el asignador de memoria fijada de PyTorch redondea los 128 shards a potencias de dos).
- GPU recomendadas: RTX 3090 o RTX 4090 con 24 GB (23,5 GiB usables verificados). No se documenta soporte en A100 u H100, aunque por capacidad de VRAM deberían ser suficientes.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090.
- Despliegue: imagen Docker `vllm/vllm-openai:qwen4` con flags `--trust-remote-code --language-model-only --max-model-len 32768 --max-num-seqs 64 --max-num-batched-tokens 2048 --kv-cache-dtype fp8 --enable-prefix-caching --mamba-ssm-cache-dtype bfloat16 --gpu-memory-utilization 1.0` y lista de CUDA graphs reducida.
- Caché KV: 1,90 GiB por defecto; puede ampliarse a 2,03 GiB con `--kv-cache-memory-bytes 2039480320` y `--gpu-memory-utilization 0.97`. Un tamaño de 2,25 GiB también pasó las pruebas, pero con `--no-enable-prefix-caching` y 48 secuencias provocó OOM de CUDA en un prefill de 4k.
- El estado Gated DeltaNet en bf16 (`--mamba-ssm-cache-dtype bfloat16`) es imprescindible: el estado fp32 por defecto duplica el tamaño de bloque y limita las peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | VRAM en GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW4 (esta build) | 56,8B totales (MoE) | 32.768 tokens | AWQ W4A16 + INT4 asimétrico | 19,07 GiB | Apache 2.0 | Hugging Face |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8 | 56,8B totales (MoE) | no disponible | AWQ W4A16 + INT8 en capas densas | mayor que DenseW4 (no disponible) | Apache 2.0 | Hugging Face |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM | 56,8B totales (MoE) | no disponible | AWQ W4A16, capas densas BF16 | mayor que DenseW4 (no disponible) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 56,8B totales (MoE) | no disponible | BF16 sin cuantizar | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 en capas densas eleva la perplejidad aproximadamente un 7 % respecto a la variante DenseW8 (8,836 frente a 8,220 en wikitext-2); para aplicaciones sensibles a la calidad se recomienda la build DenseW8.
- Los idiomas declarados son únicamente inglés y ruso; el rendimiento en castellano u otros idiomas no está documentado y puede degradarse.
- El modelo base es un MoE de gran tamaño: aunque los parámetros activos sean reducidos, el riesgo de alucinación y sesgos heredados del entrenamiento original no se documenta en la información disponible.
- La tabla PLE requiere aproximadamente 32 GB de RAM del host; en máquinas con menos memoria libre el servidor no arrancará. Las variantes en BF16 (64 GB de RAM) no fueron servidas en el equipo de pruebas.
- La configuración de vLLM es sensible: cambiar `--max-num-seqs`, la lista de CUDA graphs, `--max-num-batched-tokens` o `--max-model-len` puede provocar OOM. Hay que recalibrar `--kv-cache-memory-bytes` leyendo el log de memoria tras el warmup.
- El uso de `--gpu-memory-utilization 1.0` junto con `--kv-cache-memory-bytes` provoca que el servidor rechace el arranque; es necesario bajar la utilización por debajo de 1.0.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y posibles restricciones del modelo base Qwen4-35B-A3B, que no se detallan en la información proporcionada.
- El modelo requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene auditar el contenido antes de desplegarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW4
- Variante DenseW8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8
- Variante AWQ-ASYM (capas densas BF16): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
