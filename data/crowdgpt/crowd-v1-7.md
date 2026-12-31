# CrowdGPT/Crowd-v1.7

## Resumen

Crowd-v1.7 es un modelo de lenguaje preentrenado de aproximadamente 1.011 millones de parametros (1,01B) desarrollado por la comunidad CrowdGPT, orientado a entrenamiento descentralizado (DiLoCo) sobre hardware heterogeneo de consumo (AMD ROCm y NVIDIA CUDA). La arquitectura es un transformer hibrido con un nucleo de pesos compartidos que se ejecuta dos veces (looped transformer), combinando bloques Gated DeltaNet de estado recurrente con atencion GQA completa en una proporcion 3:1, y una memoria lexica Engram de n-gramas activa tras la capa 2.

El modelo se distribuye en dos ficheros separados: un nucleo `model_bf16.safetensors` de 661,05M de parametros y una tabla Engram `engram_bf16.safetensors` de 350,0M de parametros que admite descarga a CPU. Su contexto de entrenamiento nativo es de 4.096 tokens, con una longitud maxima RoPE de 16.384. El tokenizador es un BPE byte-level de 65.536 entradas compatible con `uint16`.

Es relevante ahora porque plantea un diseno de 20 capas fisicas que rinden como 28 capas efectivas, con el objetivo de maximizar profundidad efectiva y capacidad de contexto por byte subido en un entorno descentralizado. La model card lo etiqueta explicitamente como `architecture-preview` y `work-in-progress`, y a fecha de 31 de diciembre de 2026 se ha entrenado con 13B tokens sobre el dataset CrowdGPT/CrowdGPT-v2-600B; no hay pesos entrenados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 2x Looped Weight-Shared Core (6 entry + 8 core + 6 exit capas fisicas = 20; 28 capas efectivas) con Gated DeltaNet e atencion GQA en proporcion 3:1, mas memoria Engram de 2/3-gramas |
| Parametros totales | 1.011.048.849 (~1,01B) |
| Parametros activos | No es MoE. Nucleo fisico: 661.049.233 (~661,05M); tabla Engram activa: 349.999.616 (~350,0M) |
| Longitud de contexto | 4.096 tokens nativos; `max_position_embeddings` de 16.384 |
| Tipos de cuantizacion | No disponible (solo pesos BF16 en la model card) |
| Idiomas soportados | Ingles (en), aleman (de) y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` BF16 en dos ficheros: `model_bf16.safetensors` (285 tensores) y `engram_bf16.safetensors`; tokenizador BPE con `tokenizer.json` y `chat_template.jinja` |

Hiperparametros destacados: `hidden_size` 1536, `intermediate_size` 4352 (SwiGLU), 16 cabezas de consulta y 4 de clave/valor con `head_dim` 96, `rope_theta` 50.000, `deltanet_full_every` 4, `deltanet_chunk_size` 64, `engram_buckets` 683.593, `engram_dim` 512 y `engram_layer` 2. Vocabulario de 65.536 tokens con `bos=65472`, `eos=65473` y `pad=65474`.

## Arquitectura y entrenamiento

El diseno se deriva de los resultados de la ablacion controlada E8 de CrowdGPT y se organiza en tres tramos. El tramo de entrada son 6 bloques transformer GQA completos; el bloque 0 produce `v0` para Value Residuals al estilo ResFormer y la memoria Engram se inyecta estrictamente tras la capa 2. El nucleo son 8 bloques fisicos ejecutados dos veces (16 capas efectivas) con pesos compartidos, y en cada ciclo se aplican FiLM AdaRMSNorm por ciclo (`loop_film_attn`, `loop_film_mlp`), embeddings de ciclo aprendidos y mezcla residual de ciclo (`loop_alpha`). El tramo de salida son 6 bloques GQA con RMSNorm y una cabeza LM atada; en entrenamiento hay ademas una cabeza de Multi-Token Prediction `t+2` con peso 0,2 y `z_loss_weight` de 1e-4, ambas desactivadas automaticamente en `eval()`. Todo el flujo es estrictamente causal, con profundidad de recursion fija.

En el nucleo, 6 de los 8 bloques usan Chunkwise-Parallel Gated DeltaNet con estado recurrente lineal por cabeza en `float32` interno para estabilidad en FP16/BF16, y cada cuarto bloque usa atencion GQA completa con QK-Norm y RoPE. La implementacion despacha a kernels Triton fusionados de `fla-core` en CUDA o ROCm compatibles y cae a un solucionador WY chunkwise exacto en PyTorch puro en CPU, MPS, Windows o configuraciones Triton incompatibles. La memoria Engram es una tabla hash determinista de 2-gramas y 3-gramas de 683.593 x 512, inyectada mediante `RMSNorm -> Linear(512, 1536) -> tanh(gate)`, inicializada con norma 0,01 y `gate = 0.0` para identidad exacta en el paso 0, con `weight_decay` 0,0 y soporte de descarga a CPU (`set_engram_cpu_offload(True)`). El entrenamiento es descentralizado con DiLoCo sobre el dataset CrowdGPT/CrowdGPT-v2-600B, con 13B tokens consumidos hasta la fecha; no se detalla composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multilingue en ingles, aleman y codigo, con plantilla de chat incluida (`chat_template.jinja`) y 64 ranuras de tokens especiales reservados para chat, herramientas y razonamiento.
- Modelado de lenguaje autoregresivo con Multi-Token Prediction en entrenamiento (`t+2`), lo que introduce senal supervisada a horizonte de dos tokens.
- Contexto medio de 4.096 tokens para tareas de continuacion y conversacion de varios turnos, ampliable a 16.384 en el mecanismo posicional RoPE.
- Procesamiento eficiente de texto y codigo gracias al tokenizador BPE de 65.536 entradas, nativo en `uint16`.
- Rendimiento optimizado en hardware de consumo, con ruta de kernel Triton para CUDA/ROCm y ruta exacta en PyTorch para CPU/MPS.
- No consta soporte demostrado de tool calling, function calling, agentes o razonamiento multi-paso; la model card no lo documenta como capacidad verificada. Tampoco consta vision, audio ni modo de razonamiento explicito.
- La model card indica explicitamente que "no hay pesos entrenados todavia" (`no trained weights exist yet`); la distribucion actual es de arquitectura y configuracion, no de un modelo inferible utilitariamente.

## Casos de uso

- Prototipado y benchmarking de arquitecturas hibridas: instanciando el modelo desde `config.json` con `CrowdV17ForCausalLM` se pueden medir tiempos por token, uso de memoria y comparativas de DeltaNet frente a GQA antes de disponer de pesos entrenados.
- Validacion de implentaciones de Gated DeltaNet: la ruta dual Triton/PyTorch permite contrastar la salida de los kernels fusionados frente al solucionador WY de referencia en CPU, util para desarrollo de librerias de atencion lineal.
- Investigacion en entrenamiento descentralizado: el formato de checkpoints separado en nucleo y Engram con descarga a CPU facilita experimentos de agregacion estilo DiLoCo con nodos de VRAM limitada.
- Evaluacion de tokenizadores para codigo y aleman: el BPE de 65.536 entradas puede medirse frente a tokenizadores de 50k en fertilidad y coste de almacenamiento `uint16`.
- Estudio de memorias lexicas tipo Engram: la tabla de 2/3-gramas con puerta inicializada a cero permite aislar el efecto de memoria n-grama frente a parametros densos del nucleo.
- Exploracion de transformers con pesos compartidos: la configuracion 6+8x2+6 con FiLM por ciclo y mezcla residual permite estudiar el compromiso profundidad efectiva frente a capacidad por byte en ancho de banda de subida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card es un adelanto de arquitectura sin pesos entrenados, por lo que no existen evaluaciones de MMLU, HumanEval, GSM8K ni similares. Los unicos datos publicados son el desglose exacto de parametros, los hiperparametros de `config.json` y el estado de entrenamiento con 13B tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el nucleo de 661,05M parametros ocupa aproximadamente 1,32 GB y la tabla Engram de 350,0M aproximadamente 0,70 GB; activaciones y cache de contexto de 4.096 tokens anaden una fraccion no cuantificada en la model card. El total ronda 2 GB en BF16 sin cuantizar.
- Con descarga de Engram a CPU (`set_engram_cpu_offload(True)`), la huella en GPU se reduce al nucleo, alrededor de 1,3 GB en BF16, mas activaciones.
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o mas de VRAM en BF16, y con 8 GB se dispone de margen amplio. La model card menciona explicitamente hardware de consumo AMD ROCm y NVIDIA CUDA.
- GPU recomendadas: no hay recomendacion formal del autor. Por tamano, las RTX 4090, 4080 o 3090 con 24 GB y las RX 7900 XTX encajan con holgura; GPU de datacenter como A100 o H100 no son necesarias.
- Opciones de despliegue: la libreria indicada es `transformers` con `custom_code` y `trust_remote_code`; los kernels Triton requieren `fla-core` en CUDA o ROCm. En CPU, MPS y Windows funciona la ruta PyTorch exacta sin Truitton. No se documenta soporte de vLLM, llama.cpp, Ollama, TGI ni conversiones GGUF.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crowd-v1.7 | ~1,01B (661,05M nucleo + 350,0M Engram) | 4.096 nativo, 16.384 maximos RoPE | No disponible (sin pesos entrenados) | Apache 2.0 | Hugging Face, arquitectura y configuracion |
| Llama 3.2 1B | 1,24B | 131.072 | Benchmark amplios publicados | Llama 3.2 Community License | Pesos entrenados publicados |
| Qwen2.5-1.5B | ~1,54B | 32.768 | Benchmark publicados | Apache 2.0 | Pesos entrenados publicados |
| Mamba2 / DeltaNet de referencia | no disponible concreta | no disponible | no disponible | no disponible | No disponible |

La comparativa con Llama 3.2 1B y Qwen2.5-1.5B se ofrece solo por categoria de tamano: Crowd-v1.7 se diferencia en licencia Apache 2.0 plena, contexto nativo mucho menor y ausencia de pesos y benchmarks publicados. No es una comparativa de rendimiento, porque no hay datos.

## Limitaciones y advertencias

- Estado de trabajo en curso y adelanto de arquitectura: no hay pesos entrenados publicados (`no trained weights exist yet`), por lo que no se puede usar para inferencia productiva.
- Solo 13B tokens de entrenamiento hasta la fecha, muy por debajo de los volumenes habituales para modelos de ~1B con utilidad real.
- Cobertura linguistica declarada limitada a ingles, aleman y codigo; no se documenta castellano pese a las 65k entradas del tokenizador.
- Contexto nativo de 4.096 tokens; la longitud maxima RoPE de 16.384 no implica calidad probada mas alla del contexto de entrenamiento.
- Sin benchmarks ni evaluaciones de seguridad publicados, no se puede estimar el riesgo de alucinacion ni los sesgos.
- Las cabezas de Multi-Token Prediction y la perdida auxiliar solo existen en entrenamiento y se desactivan en `eval()`; cualquier carga personalizada debe respetar ese comportamiento.
- Requiere `trust_remote_code` para cargar el codigo personalizado `CrowdV17ForCausalLM`.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos entrenados y de evaluaciones hace inviable cualquier uso en produccion actualmente.
- El repositorio ocupa 1136,4 GB, lo cual exige verificar el contenido real antes de descargarlo en un entorno local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CrowdGPT/Crowd-v1.7
- Dataset de entrenamiento: https://huggingface.co/datasets/CrowdGPT/CrowdGPT-v2-600B
- Constructor del dataset y tokenizador: https://github.com/drluc1/CrowdGPT-Dataset-Builder
- Referencia del tokenizador 65k: https://github.com/drluc1/CrowdGPT-Dataset-Builder/tree/main/reference/65k
