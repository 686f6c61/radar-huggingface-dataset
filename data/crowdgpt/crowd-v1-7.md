# CrowdGPT/Crowd-v1.7

## Resumen

Crowd-v1.7 es una arquitectura de modelo de lenguaje de aproximadamente 1.010 millones de parametros (1,01B) desarrollada por CrowdGPT, disenada como un "architecture preview" de trabajo en progreso para el proyecto de entrenamiento descentralizado CrowdGPT. El modelo combina un nucleo transformer con pesos compartidos y dos bucles (looped weight-shared core), una hibridacion 3:1 entre Gated DeltaNet y atencion GQA completa, y una memoria lexica tipo Engram de n-gramas 2/3 activa que anade unos 350M de parametros. El objetivo declarado es maximizar la profundidad efectiva y la capacidad de contexto por byte de ancho de banda de subida en un esquema de entrenamiento descentralizado (DiLoCo).

La relevancia actual radica en su enfoque de eficiencia para hardware heterogeneo de consumidor (AMD ROCm y NVIDIA CUDA): el nucleo ocupa aproximadamente 661M de parametros en `model_bf16.safetensors` y la tabla Engram de 350M puede descargarse a CPU, permitiendo a contribuidores con poca VRAM participar en el entrenamiento. El contexto nativo de entrenamiento es de 4.096 tokens con una longitud maxima RoPE de 16.384, y el tokenizador es un BPE de 65.536 tokens con codificacion nativa en `uint16`.

Es importante senalar que, segun la propia model card, **no existen pesos entrenados todavia**; el repositorio sirve para inspeccionar y evaluar la arquitectura desde `config.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con nucleo looped weight-shared (2x), Gated DeltaNet + GQA 3:1, memoria Engram 2/3-gram |
| Parametros totales | 1.011.048.849 (~1,01B): 661,05M nucleo fisico + 350,00M tabla Engram |
| Parametros activos | No es MoE; ~1,01B activos por token (la tabla Engram se consulta por hash, no es un experto disperso) |
| Longitud de contexto | 4.096 tokens nativos de entrenamiento; 16.384 `max_position_embeddings` |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en), aleman (de) y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors BF16 (`model_bf16.safetensors` + `engram_bf16.safetensors`), 285 tensores en el nucleo |

## Arquitectura y entrenamiento

El modelo se estructura en tres secciones: 6 bloques de entrada GQA, un nucleo de 8 bloques fisicos ejecutados en 2 bucles (16 capas efectivas) con pesos compartidos, y 6 bloques de salida GQA con RMSNorm y cabecera LM atada. En total, 20 bloques fisicos que rinden 28 capas efectivas. Cada bucle del nucleo aplica AdaRMSNorm FiLM (`loop_film_attn`, `loop_film_mlp`), embeddings de bucle aprendidos (`loop_emb`) y mezcla residual (`loop_alpha`). El bloque de entrada 0 genera `v0` para residuales de valor al estilo ResFormer. La arquitectura es 100% estrictamente causal, con profundidad de recursion fija.

Dentro del nucleo de 8 bloques, 6 usan Chunkwise-Parallel Gated DeltaNet (estado recurrente lineal O(1) por cabeza, recurrencia interna en `float32` para estabilidad en FP16/BF16) y cada cuarto bloque usa GQA completa (16 cabezas de consulta, 4 de clave/valor, `head_dim=96`, QK-Norm, RoPE con `base=50.000`). El modelo despacha automaticamente a kernels Triton fusionados de `fla-core` en GPUs CUDA/ROCm compatibles y recurre a un solver triangular WY chunkwise en PyTorch puro en CPU, MPS, Windows o configuraciones Triton incompatibles.

La memoria Engram consiste en una tabla hash determinista de 2-gramas y 3-gramas de 683.593 x 512 entradas (350M parametros), inyectada estrictamente despues de la capa 2 mediante `RMSNorm -> Linear(512, 1536) -> tanh(gate)`. Se inicializa con pesos N(0, 0.01^2) y `gate = 0.0` (identidad exacta en el paso 0), admite descarga a CPU (`set_engram_cpu_offload(True)`) y fuerza `weight_decay = 0.0` en la tabla. El tokenizador es un BPE byte-level de 65.536 tokens (`bos=65472`, `eos=65473`, `pad=65474`) con 64 slots especiales reservados para chat, herramientas y razonamiento.

En cuanto a entrenamiento, la model card no documenta volumen de tokens, composicion del dataset ni si se aplico RLHF o DPO. Se menciona que el entrenamiento es descentralizado mediante DiLoCo y que existe una cabecera de Multi-Token Prediction (`mtp_weight=0.2`) y `z_loss_weight=1e-4`, ambas desactivadas automaticamente en `eval()`.

## Capacidades

- Generacion de texto autoregresiva estricta (causal), con contexto nativo de 4.096 tokens y extension RoPE hasta 16.384.
- Razonamiento y conversacion multi-turno: el tokenizador incluye tokens reservados de chat y razonamiento, y hay plantilla `chat_template.jinja`.
- Generacion de codigo: el tokenizador BPE de 65k se disena para mejor fertilidad en codigo que tokenizadores de 50k.
- Soporte multilingue limitado a ingles y aleman, ademas de codigo.
- Memoria lexica Engram de n-gramas 2/3 para mejorar la recuperacion de patrones frecuentes, con descarga a CPU para ahorrar VRAM.
- Compatibilidad con tool calling y agentes: los tags y la model card mencionan tokens reservados de herramientas, pero no se documenta una implementacion de function calling verificada.
- Capacidades especiales de modo pensamiento: no disponible (solo hay tokens reservados, sin comportamiento entrenado).
- Vision y audio: no soportados.

## Casos de uso

- **Investigacion de arquitecturas eficientes**: el modelo permite reproducir y ablar la hibridacion Gated DeltaNet + GQA 3:1 y el nucleo looped sin necesidad de pesos entrenados; util para estudiar el impacto de la comparticion de pesos en capas efectivas.
- **Benchmarking de hardware heterogeneo**: al soportar ROCm y CUDA con fallback a PyTorch puro, sirve para medir throughput y latencia de kernels Triton frente a implementaciones de referencia en GPUs de consumidor.
- **Prototipado de entrenamiento descentralizado**: el layout de checkpoints separado (`model_bf16` + `engram_bf16`) con descarga a CPU permite validar pipelines DiLoCo en nodos con poca VRAM antes de lanzar entrenamientos reales.
- **Evaluacion de tokenizadores 65k**: util para comparar la fertilidad de un BPE de 65.536 tokens en ingles, aleman y codigo frente a tokenizadores de 50k en tareas downstream.
- **Desarrollo de infraestructura de inferencia**: los scripts de inferencia y la verificacion de `param_breakdown()` sirven para construir y depurar integraciones con transformers, vLLM o llama.cpp antes de disponer de pesos entrenados.
- **Generacion de codigo y conversacion (cuando existan pesos)**: con contexto de 4.096 tokens y tokens reservados de chat, el modelo esta pensado para asistencia de codigo y dialogo en ingles y aleman.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existen pesos entrenados todavia ("Because no trained weights exist yet"), por lo que no hay metricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- **VRAM estimada (inferencia)**: el nucleo BF16 de ~661M parametros ocupa aproximadamente 1,3 GB; la tabla Engram de 350M anade ~0,7 GB en BF16 si se mantiene en GPU, o puede descargarse a CPU con `set_engram_cpu_offload(True)`. En total, del orden de 2 GB en BF16 sin cuantizar.
- **GPU recomendadas**: cualquier GPU CUDA o ROCm con al menos 4 GB de VRAM para el nucleo en BF16; con cuantizacion a 8 bits o 4 bits (no documentada) cabria en GPUs de 2-3 GB.
- **GPU de consumidor**: si, cabe en GPUs de consumidor como RTX 3060, RTX 4060, RX 7600 o superiores; el diseno busca compatibilidad con hardware AMD ROCm y NVIDIA CUDA de consumidor.
- **Opciones de despliegue**: transformers (libreria declarada), con despacho a kernels Triton `fla-core` en CUDA/ROCm y fallback a PyTorch puro en CPU, MPS y Windows. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| Crowd-v1.7 | ~1,01B (661M nucleo + 350M Engram) | 4.096 nativo / 16.384 max | Apache 2.0 | Sin pesos entrenados (solo arquitectura) |
| Llama 3.2 1B | 1,24B | 128.000 | Llama 3.2 Community | Pesos publicados |
| Qwen2.5 1.5B | 1,54B | 32.768 | Apache 2.0 | Pesos publicados |
| Gemma 2 2B | 2,6B | 8.192 | Gemma Terms | Pesos publicados |

La comparativa es estructural: Crowd-v1.7 no es directamente comparable en rendimiento porque no tiene pesos entrenados. Frente a Llama 3.2 1B y Qwen2.5 1.5B, su contexto nativo es menor (4.096 frente a 128.000 y 32.768), pero su arquitectura hibrida DeltaNet + GQA y la memoria Engram buscan eficiencia en entrenamiento descentralizado, un eje que los modelos citados no abordan.

## Limitaciones y advertencias

- **Sin pesos entrenados**: el repositorio es un "architecture preview"; no puede usarse para inferencia real ni para evaluar calidad linguistica.
- **Contexto nativo corto**: 4.096 tokens de entrenamiento frente a los 32k-128k de modelos comparables; la extension RoPE a 16.384 no esta validada con pesos.
- **Idiomas limitados**: solo ingles, aleman y codigo; no hay soporte documentado de espanol ni de otros idiomas.
- **Riesgo de alucinacion**: no evaluable al no existir pesos; en cualquier caso, un modelo de ~1B tiene mayor riesgo de alucinacion que modelos mayores.
- **Tool calling y agentes**: solo hay tokens reservados; no hay implementacion verificada de function calling ni de razonamiento multi-paso.
- **Licencia Apache 2.0**: permite uso comercial, pero al no haber pesos entrenados no aplica aun a un modelo desplegable.
- **Dependencia de kernels Triton**: el rendimiento optimo requiere `fla-core` en CUDA/ROCm; el fallback a PyTorch puro es mas lento y no se han publicado mediciones.
- **Trabajo en progreso**: la propia model card lo etiqueta como `work-in-progress` y `architecture-preview`; la configuracion de 1B es "tentative".

## Enlaces

- Hugging Face: https://huggingface.co/CrowdGPT/Crowd-v1.7
- Repositorio del constructor del dataset y tokenizador: https://github.com/drluc1/CrowdGPT-Dataset-Builder
- Referencia del tokenizador 65k: https://github.com/drluc1/CrowdGPT-Dataset-Builder/tree/main/reference/65k
