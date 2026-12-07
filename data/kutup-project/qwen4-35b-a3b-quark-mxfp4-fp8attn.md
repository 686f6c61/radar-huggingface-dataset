# kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn

## Resumen

Qwen4-35B-A3B-Quark-MXFP4-FP8Attn es una cuantizacion hibrida del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el proyecto kutup-project. Combina expertos MoE en MXFP4 (formato OCP de 4 bits con escala compartida por grupo de 32) con proyecciones de atencion en FP8 E4M3 por canal y escalas de cache KV FP8 calibradas para las capas de Qwen Sparse Attention. El objetivo es reducir el coste de memoria y acelerar la decodificacion en contextos largos sobre hardware AMD RDNA4 (gfx1201), en concreto dos Radeon AI PRO R9700.

El modelo base es un transformer hibrido con 40 capas que alterna 30 capas de GatedDeltaNet (atencion lineal) con 10 capas de Qwen Sparse Attention, mas un router MoE de 256 expertos enrutados y 1 compartido por capa. Los pesos safetensors declaran 40.654.219.923 parametros totales, aunque la nomenclatura comercial del modelo base es "35B-A3B" (aproximadamente 3 mil millones de parametros activos por token). Incluye torre de vision, lo que habilita la pipeline image-text-to-text, ademas de capas MTP (multi-token prediction) y embeddings N-gram por capa.

Su relevancia es doble: por un lado demuestra una receta de cuantizacion mixta (MXFP4 para MoE, FP8 para atencion y KV cache) que preserva en BF16 exacto los componentes sensibles (gates GDN, indexer QSA, router, torre de vision); por otro, ofrece mediciones reproducibles de throughput y latencia en un stack de inferencia propio sobre GPUs de consumo profesional AMD, un nicho con poca documentacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 30 capas GatedDeltaNet (atencion lineal) + 10 capas Qwen Sparse Attention; MoE con 256 expertos enrutados + 1 compartido por capa; torre de vision; capas MTP |
| Parametros totales | 40.654.219.923 (safetensors) |
| Parametros activos | Aproximadamente 3B (denominacion "A3B" del modelo base; cifra exacta no disponible) |
| Longitud de contexto | Hasta 262K tokens verificados en las pruebas del autor (208K medido con needle PASS); maximo nativo del modelo base no disponible |
| Tipos de cuantizacion | MXFP4 (fp4, per_group, group_size=32, escala e8m0) en expertos MoE; FP8 E4M3 per-channel en 130 proyecciones de atencion; FP8 calibrado en escalas KV de QSA; BF16 exacto en gates GDN, indexer, router, hyper-connections, PLE, vision tower, mtp y lm_head |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer hibrido con dos mecanismos de mezcla secuencial: 30 capas de GatedDeltaNet, un modelo de estado recurrente con compuertas de decaimiento y beta, y 10 capas de Qwen Sparse Attention, que selecciona bloques top-512 mediante un indexer dedicado. Cada capa alimenta una mezcla de expertos con 256 expertos enrutados y uno compartido, gestionada por un router en BF16. El modelo incorpora ademas HyperConnection mixers, embeddings N-gram por capa (PLE, repartidos en 128 shards con offload a RAM del host), capas de prediccion multi-token y una torre de vision para entrada image-text-to-text.

Esta publicacion no entrena el modelo: es una cuantizacion post-entrenamiento construida sobre kutup-project/Qwen4-35B-A3B-Quark-MXFP4. Los expertos MoE conservan la receta MXFP4 original. Las 130 proyecciones de atencion (in_proj_qkv, in_proj_z y out_proj de las capas GDN; q_proj, k_proj, v_proj y o_proj de las QSA) pasan a FP8 E4M3 estatico por canal con activaciones FP8 dinamicas por token, con un error relL2 medio de 0,0261 y maximo de 0,0264. Las escalas de cache KV de las 10 capas QSA se calibran sobre unos 21.000 tokens diversos de codigo, razonamiento y uso agentico, en K/V BF16 post-QK-norm y post-RoPE sin recortar, lo que segun el autor recupera hasta 64 veces el rango dinamico de FP8 en las capas tempranas. Los componentes criticos para la precision (gates GDN, indexer QSA, router, gates de expertos compartidos, PLE, vision tower, mtp y lm_head) se mantienen en BF16. No se documentan datos de preentrenamiento, volumen de tokens ni etapas de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventanas de hasta 262K tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision conservada en BF16.
- Razonamiento matematico y generacion de codigo: el autor reporta velocidades de decodificacion especificas para prompts de matematicas (387,6 tok/s en T0) y codigo (264,6 tok/s en T0).
- Decodificacion especulativa compatible con el draft model Qwen4-35B-A3B-Dflash2-FP8 (K=7, cache KV del draft en BF16), con longitudes de aceptacion de 3,06 a 3,50 tokens.
- Recuperacion en contexto largo tipo needle-in-a-haystack: PASS verificado a 50K, 118K y 208K tokens.
- Capacidades agenticas y de codigo asumidas por la calibracion del KV cache sobre trazas agenticas, aunque la model card no detalla soporte explicito de tool calling ni function calling.
- Soporte multilingue: no disponible.

## Casos de uso

- Servicio de chat multimodal en produccion: el modelo acepta imagen y texto y mantiene conversaciones multi-turno; con 262K tokens de contexto y un pool de cache KV de 1,44M tokens (5,51 veces la ventana a 262K) puede atender muchas sesiones concurrentes con reutilizacion de prefijo (0,11-0,20 s de arranque en cache a 50K-118K).
- Analisis de documentos largos con imagenes: informes, contratos o articulos escaneados combinados con preguntas extensas; el needle test PASS a 208K tokens respalda la recuperacion de detalles en contextos muy largos.
- Asistente de codigo sobre repositorios completos: la ventana de 262K permite incluir arboles de proyecto y varios ficheros; la decodificacion a 252-265 tok/s en prompts de codigo lo hace viable para autocompletado interactivo.
- Razonamiento matematico por lotes: con 326-388 tok/s en prompts de matematicas (T0/T1), es adecuado para generar cadenas de razonamiento y soluciones verificables en pipelines offline.
- Despliegue en hardware AMD de gama profesional: dos Radeon AI PRO R9700 con TP=2 sirven el modelo con 13,96 GiB de cache KV por GPU al 90% de utilizacion de memoria, una alternativa realista a clusters NVIDIA para equipos con presupuesto ajustado.
- Evaluacion de cuantizacion para investigacion: sirve como referencia reproducible de una receta MXFP4+FP8 con tests funcionales (functest ALL PASS, cachecorrect 3/3) para comparar perdida de calidad frente a BF16.
- Inferencia con decodificacion especulativa: integrable con el draft model Dflash2-FP8 en kutup-inference para acelerar la generacion en un 6,5-8,4% respecto a la variante con atencion BF16.

## Benchmarks y rendimiento

Mediciones del autor sobre 2× AMD Radeon AI PRO R9700 (gfx1201, TP=2) con kutup-inference y el draft Dflash2-FP8 (K=7):

| Benchmark | Quark-MXFP4 + BF16 DFlash2 | Este checkpoint (FP8Attn + Dflash2-FP8) | Mejora |
|---|---:|---:|---:|
| T0 decodificacion media | 207,9 tok/s (AL 3,50) | 221,5 tok/s (AL 3,34; math 387,6; code 264,6) | +6,5% |
| T1 decodificacion media (temp=1.0, top_p=0.95, top_k=20) | 177,2 tok/s (AL 3,16) | 192,1 tok/s (AL 3,06; math 326,9; code 252,5) | +8,4% |
| Contexto 50K (cold / cached / decode / needle) | 3,87 s (12,9K) / 0,12 s / 15,32 ms/step / PASS | 3,80 s (13,1K) / 0,11 s / 13,79 ms/step / PASS | +11,1% decode |
| Contexto 118K (cold / cached / decode / needle) | 9,32 s (12,7K) / 0,19 s / 15,57 ms/step / PASS | 9,35 s (12,9K) / 0,20 s / 14,19 ms/step / PASS | +9,7% decode |
| Contexto 208K (cached / decode / needle) | 0,16 s / 16,00 ms/step / PASS | 0,14 s (1,44M tok/s) / 14,42 ms/step / PASS | +11,0% decode |
| Pool de cache KV (gpu-memory-utilization 0.90) | 13,2 GiB | 13,96 GiB (1,44M tokens = 5,51× a 262K) | +0,76 GiB/GPU |
| Tests funcionales y de cache | functest ALL PASS, cachecorrect 3/3 | functest ALL PASS, cachecorrect 3/3 | PASS |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 64,9 GB en safetensors; con TP=2 el autor reserva 13,96 GiB de cache KV por GPU al 90% de utilizacion de memoria. La VRAM total necesaria para pesos mas cache no se detalla; como referencia, dos Radeon AI PRO R9700 (32 GB cada una) ejecutan el modelo con TP=2.
- GPUs verificadas: 2× AMD Radeon AI PRO R9700 (RDNA4, gfx1201). No hay datos de ejecucion en A100, H100 ni RTX 4090.
- GPU de consumo: no confirmado. El tamano de pesos (64,9 GB) y la necesidad de offload de los shards PLE a RAM del host hacen improbable su ajuste en una unica GPU consumer de 24 GB sin cuantizacion adicional.
- Despliegue: stack propietario kutup-inference (repositorio qwen4, script serve.sh) con kernels radiance_qsa.so y radiance_fp8_gemm.so para ROCm/gfx1201. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: 221,5 tok/s de decodificacion media (T0) y 192,1 tok/s (T1) con TP=2; 13,79-14,42 ms/step en contextos de 50K-208K; prefill cold de 3,80 s a 50K y 9,35 s a 118K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware verificado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Quark-MXFP4-FP8Attn (este) | 40,65B totales, ~3B activos | hasta 262K | MXFP4 MoE + FP8 atencion/KV | Apache 2.0 | 2× Radeon AI PRO R9700 |
| Qwen4-35B-A3B-Quark-MXFP4 | 40,65B totales, ~3B activos | no disponible | MXFP4 MoE, atencion BF16 | Apache 2.0 | 2× Radeon AI PRO R9700 (207,9 tok/s T0) |
| Qwen4-35B-A3B (base) | 40,65B totales, ~3B activos | no disponible | BF16 | Apache 2.0 | no disponible |
| Qwen4-35B-A3B-Dflash2-FP8 | no disponible | no disponible | FP8 | no disponible | usado como draft especulativo |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion disponible; no se dispone de datos de modelos de otros fabricantes con los que contrastar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar el modelo base Qwen4, es previsible que arrastre los sesgos de sus datos de entrenamiento, no disponibles.
- Riesgo de alucinacion: no cuantificado; la cuantizacion FP8 en atencion introduce un error relL2 de hasta 0,0264 por capa, cuyo impacto agregado en calidad no se ha medido con benchmarks academicos.
- Contexto e idioma: el maximo verificado es 262K, pero el maximo nativo del modelo base no se especifica; los idiomas soportados no estan documentados.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y las condiciones de los kernels de kutup-inference.
- Dependencia de hardware: las escalas KV FP8 no unitarias y la decodificacion FP8 rapida requieren los kernels radiance_qsa.so y radiance_fp8_gemm.so en ROCm/gfx1201; fuera de ese stack el rendimiento puede degradarse o no funcionar.
- Despliegue: el modelo esta atado a kutup-inference; no hay evidencia de soporte en vLLM, llama.cpp u otros servidores, lo que limita su portabilidad.
- Madurez: 0 descargas y 0 likes en el momento de la ficha, creado y actualizado el 7 de diciembre de 2026; es un artefacto reciente sin validacion externa.
- Offload: los embeddings PLE se reparten en 128 shards con offload a RAM del host, lo que exige memoria de sistema suficiente y puede afectar la latencia de arranque.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint intermedio MXFP4: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4
- Draft model especulativo: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Dflash2-FP8
- Stack de inferencia: https://github.com/kutup-project/kutup-inference
