# MidhatN/Qwen3.8-27B-V100-FP6-Diamond

## Resumen

Qwen3.8-27B-V100-FP6-Diamond es una cuantizacion multimodal del modelo base Qwen/Qwen3.8-27B, publicada por el usuario MidhatN. Su proposito no es ofrecer un modelo nuevo, sino un checkpoint comprimido (~22,3 GiB frente a los ~51,7 GiB en BF16, una reduccion de 2,32x) disenado especificamente para GPUs NVIDIA con Tensor Cores anteriores a FP8: Volta (SM70), Turing (SM75), Ampere (SM80) y Ada consumer (SM86). Esto incluye tarjetas como V100, A100, A30, RTX 3090, A40, A6000, A10 y A5000, que no disponen de soporte nativo para FP8 y quedan fuera de muchas cuantizaciones modernas pensadas para Hopper o Blackwell.

El checkpoint combina dos esquemas de cuantizacion: 288 tensores en formato propietario "V100-FP6 (E2M3, g=64)" para las proyecciones lineales principales y 66 tensores en INT8 con grupo de 64 para las proyecciones mas sensibles (out_proj de atencion lineal y self-attention, embeddings y lm_head permutado con FR-Spec). El encoder de vision se conserva integramente en FP16/FP32, sin perdida de cuantizacion. El repositorio incluye ademas dos drafters de decodificacion especulativa (DFlash2 en FP6 y en FP8-E4M3), un codec de referencia en Python y los informes de evaluacion.

La relevancia actual del modelo radica en su enfoque de despliegue: esta pensado para ejecutarse con voltasm, un runtime propio escrito en ensamblador NASM que no depende de libc, libcuda, cuBLAS ni NCCL. Segun la model card, el checkpoint cabe en una unica A100-40GB o en dos V100-16GB con paralelismo tensorial, y ofrece soporte de contexto de 256K con KV cache cuantizada. Es, en la practica, una propuesta de ingenieria de sistemas orientada a reutilizar hardware Volta y Turing en cargas multimodales de gran contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), familia Qwen3.5 segun tags; incluye atencion lineal y self-attention, capas MTP |
| Parametros totales | 10.071.885.552 (10,07 mil millones, dato real de safetensors; el nombre comercial "27B" no coincide con el recuento) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K), verificado con prueba needle-in-a-haystack |
| Tipos de cuantizacion | V100-FP6 (E2M3, g=64, escala FP16) en 288 tensores; INT8 simetrico (g=64) en 66 tensores; FP16/FP32 intacto en vision encoder, in_proj_a/b, conv1d, A_log, dt_bias, RMSNorm, mtp y tokenizer |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato propietario "diamond-vfp6-v1"); drafters en FP6 y FP8-E4M3 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen3.8-27B, no un modelo entrenado desde cero. La arquitectura subyacente combina capas de atencion lineal (con proyecciones in_proj_qkvz, in_proj_a/b, conv1d y parametros A_log/dt_bias propios de un mecanismo de tipo SSM/linear attention) con capas de self-attention clasica, mas un bloque MTP (multi-token prediction) y un encoder de vision. Los tags indican la familia qwen3_5 y capacidades multimodales (vision).

La innovacion tecnica del checkpoint es el esquema de cuantizacion "V100-FP6 Diamond": un formato E2M3 con grupo de 64 y escala FP16, organizado en bitplanes "Distance-8 {s, m0}" sin huecos, aplicado a las proyecciones de mayor tamano. Las proyecciones mas sensibles a la cuantizacion (salidas de atencion, embeddings y lm_head) se mantienen en INT8 con grupo de 64 y escala FP16 simetrica; el lm_head se permuta con FR-Spec para mejorar la decodificacion especulativa. El encoder de vision se conserva en FP16/FP32 (333 de 333 tensores), con una similitud coseno de 0,9999997839 frente al mmproj-F16.gguf independiente. No se documentan datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO, ya que se trata de una conversion del modelo base.

## Capacidades

- Generacion de texto y razonamiento en un modelo de ~10 mil millones de parametros con contexto de hasta 262.144 tokens.
- Procesamiento multimodal de imagenes: el encoder de vision se incluye intacto en FP16/FP32 y admite entrada via flag --image (formato PPM binario P6).
- Decodificacion especulativa sin perdida mediante drafters DFlash2 (FP6 primario de 1,431 GiB y FP8-E4M3 de 1,798 GiB), con verificacion bit-exacta reportada de 128/128.
- Soporte de contexto largo real: prueba needle-in-a-haystack superada a 256K con KV cache en Q8 y RoPE en FP64.
- Ejecucion con el runtime voltasm, que segun la model card no depende de libc, libcuda, cuBLAS ni NCCL.
- Capacidades de tool calling, function calling, agentes o thinking mode: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia en GPUs Volta o Turing existentes: el checkpoint de 22,3 GiB permite ejecutar un modelo multimodal de gran contexto en una V100-32GB o en dos V100-16GB con TP=2 (11,5 GiB por GPU), reutilizando hardware que quedaria excluido de cuantizaciones FP8 o de modelos mas grandes.
- Analisis de documentos largos con imagenes: la ventana de 262.144 tokens combinada con vision permite procesar contratos, informes o manuales con figuras y tablas, resumiendo o extrayendo informacion en una sola pasada.
- Extraccion de texto y codigo desde capturas o diagramas: el flag --image con ViT en FP16 permite hacer OCR verbatim de lineas de codigo o texto en imagenes, util en pipelines de digitalizacion.
- Generacion de codigo asistida de baja latencia: con DFlash2 y FR-Spec 64k la model card reporta hasta 489,31 tok/s en prefill de codigo, adecuado para autocompletado interactivo en entornos con GPUs Ampere consumer.
- Despliegue en estaciones de trabajo con RTX 3090, A5000 o A10: el tamano de 22,3 GiB encaja en 24 GB de VRAM, permitiendo servir un modelo multimodal local sin depender de la nube.
- Investigacion en cuantizacion y decodificacion especulativa: el repositorio incluye vfp6_codec.py (decoder bit-exacto sin dependencias) e informes JSON de evaluacion, utiles para reproducir y auditar los resultados de compresion.
- Sustitucion de llama.cpp en entornos Volta: segun la model card, el modelo ofrece 1,84x en generacion pura y hasta 11,6x con decodificacion especulativa frente a llama.cpp en la misma configuracion Dual V100.

## Benchmarks y rendimiento

Los datos proceden de la model card y corresponden a Dual Tesla V100-SXM2-16GB (SM70, TP=2) con el runtime voltasm.

| Carga de trabajo | Rendimiento | VRAM pico/GPU | Comparacion |
|---|---:|---:|---|
| pp512 prefill (HMMA.884 fusionado) | 3.566,18 tok/s | 11.812 MiB | 92,4% del techo cuBLAS 12.9.2 FP16 en Dual V100; -2,87 GiB/GPU frente a UD-Q5_K_M |
| tg128 puro (B=1, p0 / plen=4.061) | 77,45 tok/s (73,53 @ 4.061) | 11.812 MiB | 1,84x llama.cpp (42,22 tok/s) |
| DFlash2 sin perdida (p0, --frspec off) | 296,94 tok/s | 12.668 MiB | 7,03x llama.cpp; 128/128 bit-exact |
| DFlash2 sin perdida (p4 codigo, --frspec 64k) | 461,24-489,31 tok/s | 12.668 MiB | hasta 11,6x llama.cpp; 128/128 bit-exact |
| Needle recall a 256K (plen=4.231) | PASS (63194) | 15.767 MiB | 617 MiB/GPU de margen con --kv-q8 --rope-fp64 --embed-host |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11.812 MiB por GPU en configuracion TP=2 para generacion de texto; 12.668 MiB con DFlash2; 15.767 MiB por GPU para contexto de 256K en Dual V100-16GB.
- GPU compatibles segun la model card: V100-32GB (SM70), 2x V100-16GB (SM70, TP=2), A100-40GB (SM80), A30 (SM80), RTX 3090 24GB (SM86), A40 48GB, A6000 48GB, A10 24GB, A5000 24GB y GPUs Turing SM75 con Tensor Cores FP16 en clase 24-48 GB o multi-GPU.
- Cabe en GPU consumer: si, en RTX 3090 24GB y en A5000/A10 24GB; no esta verificado para GPUs de 16 GB en configuracion de una sola tarjeta.
- Opciones de despliegue: runtime voltasm (requiere solo nasm y ld); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. La comparacion con llama.cpp se ofrece como referencia de rendimiento, no como via de ejecucion del checkpoint.
- Latencia y throughput: 77,45 tok/s en generacion pura y hasta 489,31 tok/s con decodificacion especulativa en Dual V100-16GB; 3.566,18 tok/s en prefill pp512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3.8-27B-V100-FP6-Diamond | 10,07 mil millones (segun safetensors) | 262.144 | safetensors, V100-FP6 + INT8 | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | BF16 (~51,7 GiB) | Apache-2.0 | Hugging Face |
| UD-Q5_K_M (referencia de la model card) | no disponible | no disponible | GGUF Q5_K_M | no disponible | no disponible |
| llama.cpp (referencia de runtime) | no disponible | no disponible | GGUF | MIT (runtime) | GitHub |

La comparativa con alternativas de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada, salvo las referencias internas a UD-Q5_K_M y llama.cpp que aparecen en la propia model card.

## Limitaciones y advertencias

- El nombre comercial "27B" no coincide con el recuento real de safetensors (10,07 mil millones de parametros); conviene verificar el modelo base antes de asumir capacidades.
- El checkpoint depende del runtime voltasm para su ejecucion optima; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI u otros motores estandar, lo que limita su portabilidad.
- El formato de pesos es propietario ("diamond-vfp6-v1") y requiere el codec incluido (vfp6_codec.py) o el runtime voltasm para decodificarlo; no es un GGUF ni un safetensors convencional.
- El rendimiento reportado se ha medido exclusivamente en Dual V100-SXM2-16GB; no hay datos verificados en A100, RTX 3090 u otras GPUs mencionadas como compatibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente por parte de la comunidad.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base ni de la cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero al ser una cuantizacion de un modelo de terceros conviene revisar tambien las condiciones del modelo base Qwen/Qwen3.8-27B.
- El soporte de idiomas no esta declarado; no se puede asumir calidad multilingue sin evaluacion propia.
- La entrada de imagen se limita a formato PPM binario P6, lo que exige conversion previa desde PNG/JPEG.
- El contexto de 256K requiere flags especificos (--kv-q8, --rope-fp64, --embed-host) y deja solo 617 MiB/GPU de margen en Dual V100-16GB, por lo que no hay holgura para cargas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/MidhatN/Qwen3.8-27B-V100-FP6-Diamond
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime voltasm: https://github.com/midhatn/voltasm
- Codec de referencia: https://huggingface.co/MidhatN/Qwen3.8-27B-V100-FP6-Diamond/blob/main/vfp6_codec.py
- Informe de evaluacion: https://huggingface.co/MidhatN/Qwen3.8-27B-V100-FP6-Diamond/blob/main/diamond_eval_report.json
- Drafters DFlash2: https://huggingface.co/MidhatN/Qwen3.8-27B-V100-FP6-Diamond/tree/main/dflash2
