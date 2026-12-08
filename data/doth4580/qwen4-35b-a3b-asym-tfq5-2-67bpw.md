# doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.67bpw

## Resumen

`doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.67bpw` es una cuantizacion asimetrica agresiva del modelo `Qwen/Qwen4-35B-A3B`, publicada por el usuario doth4580. El modelo base es un MoE hibrido de Qwen que combina Gated DeltaNet (GDN), atencion dispersa QSA con contexto de hasta 1M tokens, hyper-connections de 4 flujos, tablas PLE de 128 dimensiones y un ViT de 27 capas para vision. La cuantizacion reduce el BF16 original de 113,68 GB a 29,48 GB (27,45 GiB), un factor de compresion de 3,86x, manteniendo los subespacios criticos en BF16 intactos.

La innovacion principal es el esquema `Asym-TFQ5` (Trellis Quantization): una asignacion no lineal de bits por matriz dentro de los expertos SwiGLU enrutados, calibrada con informacion de Hessiano y codificacion trellis de 16 estados (`L=16`). Se asignan 2,00 bpw a `gate_proj`, 2,50 bpw a `up_proj` y 3,50 bpw a `down_proj`, aprovechando que la compuerta SiLU amortigua las preactivaciones negativas antes de multiplicarse por `up_proj`, mientras que `down_proj` proyecta directamente sobre el residual sin gating y tolera peor el error.

El resultado es una variante "Compact" pensada para desplegarse en una sola GPU Blackwell GB10 de 128 GiB, con perdida de fidelidad medida frente al BF16 de referencia: PPL de 6,1134 (mejor que el BF16 en la evaluacion held-out), KL de 0,14763 nats a T=1,0 y acuerdo top-1 del 88,74%. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido GDN + QSA + hyper-connection de 4 flujos + PLE + ViT + MTP nativo |
| Parametros totales | 3.325.242.003 (segun safetensors del repo cuantizado) |
| Parametros activos | 35B segun nomenclatura del modelo base (A3B) |
| Longitud de contexto | 1M tokens (atencion QSA del modelo base) |
| Tipos de cuantizacion | Trellis asimetrica TFQ5: gate 2,00 bpw, up 2,50 bpw, down 3,50 bpw; PLE 4,50 bpw NVFP4; subespacios no enrutados en BF16 |
| Idiomas soportados | en, zh, code |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con contenedor TFP5 v5 / PWV5 v5 (Tensor Core) |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un transformer MoE hibrido con 40 capas de backbone mas una capa MTP (multi-token prediction). Combina 30 subcapas de Gated DeltaNet (atencion lineal con estado recurrente) y 10 subcapas de atencion dispersa QSA con soporte de contexto de 1M tokens. Incorpora hyper-connections de 4 flujos (`attn_hyper_connection`, `mlp_hyper_connection`, `hyper_connection_mixer`) que mezclan residuales entre flujos, una tabla Per-Layer Embedding (PLE) de 160.003.584 filas por 128 dimensiones, y un ViT de 27 capas para entrada de imagen. Los expertos enrutados son SwiGLU top-8 con matrices `[256, 512, 2048]` en gate y up, y `[256, 2048, 512]` en down.

La cuantizacion aplica calibracion de Hessiano en dos etapas (Stage-2 post-cuantizacion sobre `down_proj`), codificacion trellis de 16 estados con tasa variable por matriz (`rate_x2` de 4, 5 y 7), y proteccion explicita de las capas de frontera L00, L01, L38 y L39 a 2,5/2,5/3,5 bpw, y de la capa MTP a 2,5/3,0/3,5 bpw. Los 31.488 matrices de expertos cuantizadas se verifican con hash XXH64. Las 64 secuencias de evaluacion (65.472 predicciones) se validan sin solapamiento de 32-gramas con el corpus de calibracion de 393.216 tokens.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con ViT de 27 capas en BF16.
- Generacion de codigo en ingles y chino, con soporte de lenguajes de programacion.
- Razonamiento multi-paso y decodificacion especulativa mediante la cabeza MTP nativa.
- Capacidades bilingues en ingles y chino; el tag `code` indica entrenamiento especifico en codigo.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en la model card).
- Modo de pensamiento (thinking) del modelo base Qwen4, no cuantizado en el trunk MTP.
- Atencion lineal GDN para eficiencia en contextos largos, combinada con atencion dispersa QSA.

## Casos de uso

- Despliegue en una sola GPU Blackwell GB10 de 128 GiB: el modelo completo cabe en memoria de dispositivo con la tabla PLE en NVFP4 y los subespacios criticos en BF16, sin necesidad de offload a CPU.
- Analisis de documentos largos con vision: gracias a los 1M tokens de contexto y al ViT de 27 capas, se pueden procesar PDFs escaneados, informes o contratos completos con preguntas cruzadas entre texto e imagen.
- Generacion de codigo en produccion: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests o explicacion de errores en repositorios grandes.
- Atencion al cliente automatizada multilingue (en/zh): conversaciones multi-turno con contexto de 1M tokens permiten mantener historial completo de cliente sin truncamiento.
- Razonamiento agentico con decodificacion especulativa: la cabeza MTP protegida a 2,5/3,0/3,5 bpw mantiene la tasa de aceptacion del draft, lo que reduce latencia en bucles de agente.
- Investigacion en cuantizacion: el esquema Asym-TFQ5 sirve como referencia reproducible para estudiar el impacto de la asignacion asimetrica de bits en MoEs SwiGLU con calibracion Hessiana.
- Procesamiento de imagenes medicas o tecnicas: el ViT en BF16 sin cuantizar preserva la calidad de extraccion de caracteristicas visuales para tareas de captioning o VQA especializado.
- Servicio de traduccion tecnica en/zh: aunque el modelo no declara soporte multilingue amplio, el par en/zh esta cubierto de forma nativa.

## Benchmarks y rendimiento

Resultados de fidelidad publicados en la model card frente al BF16 de referencia y a la cuantizacion NVFP4 de RadixArk:

| Metrica | Asym-TFQ5-2.67bpw | BF16 (Gold) | NVFP4 (RadixArk) |
|---|---|---|---|
| Tamano en disco | 29,48 GB | 113,68 GB | 46,92 GB |
| Compresion vs BF16 | 3,86x | 1,00x | 2,42x |
| PPL held-out (248.320 vocab, FP64) | 6,1134 | 6,2611 (referencia) | no disponible |
| Delta PPL | -0,1477 | 0 | no disponible |
| KL(T=1,0) nats | 0,14763 | 0 | no disponible |
| KL(T=0,7) nats | 0,20797 | 0 | no disponible |
| Acuerdo top-1 | 88,74% | 100% | no disponible |
| H_SNR down_proj | 21,6-26,0 dB (media 22,41 dB) | n/a | no disponible |
| SNR tabla PLE | 21,21 dB | n/a | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 30 GB para pesos en el contenedor TFP5, mas overhead de activaciones y KV cache. Para contexto de 1M tokens con 40 capas y atencion hibrida, el KV cache puede anadir decenas de GB adicionales.
- GPU recomendadas: NVIDIA GB10 (Blackwell) con 128 GiB para despliegue completo en dispositivo; A100 80GB o H100 80GB como alternativas con posible offload parcial de la tabla PLE.
- Cabe en consumer GPU: no en RTX 4090 (24 GB) sin offload agresivo; si en configuraciones multi-GPU o en GPUs profesionales con 48 GB o mas.
- Opciones de despliegue: el contenedor TFP5 v5/PWV5 v5 requiere runtime custom (libreria `custom`); no es compatible directamente con llama.cpp, Ollama o vLLM sin conversion previa. La model card menciona soporte de `--ple-offload ssd` para streaming de la tabla PLE.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato |
|---|---|---|---|---|---|
| Asym-TFQ5-2.67bpw (este) | 35B-A3B (3,3B en safetensors) | 1M | 29,48 GB | Apache 2.0 | TFP5 v5 |
| Asym-TFQ5-3.00bpw | 35B-A3B | 1M | 30,75 GB | Apache 2.0 | TFP5 v5 |
| Asym-TFQ5-4.00bpw | 35B-A3B | 1M | 34,88 GB | Apache 2.0 | TFP5 v5 |
| RadixArk NVFP4 | 35B-A3B | 1M | 46,92 GB | no disponible | NVFP4 |
| Qwen4-35B-A3B (BF16) | 35B-A3B | 1M | 113,68 GB | Apache 2.0 | safetensors BF16 |

Dentro de la propia familia Asym-TFQ5, la variante 2,67bpw ofrece el mejor equilibrio tamano/fidelidad: es un 4,3% mas pequena que la 3,00bpw y un 15,5% mas pequena que la 4,00bpw, con un acuerdo top-1 de 88,74% frente al 90,28% y 92,51% respectivamente. Frente a NVFP4, es un 37,2% mas pequena.

## Limitaciones y advertencias

- La cuantizacion introduce un acuerdo top-1 del 88,74% frente al BF16, lo que implica que aproximadamente 1 de cada 9 tokens predichos difiere del modelo original; en tareas de codigo o matematicas esto puede degradar la correccion.
- La tabla PLE a 4,50 bpw NVFP4 con SNR de 21,21 dB puede afectar a la calidad de representaciones de tokens poco frecuentes en el vocabulario de 248.320 entradas.
- El modelo solo declara soporte de en, zh y code; el rendimiento en otros idiomas, incluido el castellano, no esta verificado y probablemente sea deficiente.
- El formato TFP5 v5/PWV5 v5 requiere un runtime custom especifico; no hay soporte estandar en ecosistemas como llama.cpp, Ollama o vLLM, lo que limita la portabilidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales que conviene revisar antes de desplegar en produccion.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion; en contextos de 1M tokens la atencion dispersa QSA puede perder informacion en posiciones intermedias.
- El repositorio tiene solo 61 descargas y 1 like en el momento de la ficha, lo que indica validacion comunitaria muy limitada.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar el rendimiento downstream frente a otras cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.67bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4.00bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw
- Variante 3.33bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.33bpw
- Variante 3.00bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw
- Variante 2.33bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.33bpw
- Paper SealKV (arXiv:2612.02036): https://arxiv.org/abs/2612.02036
- Paper adicional (arXiv:2611.22019): https://arxiv.org/abs/2611.22019
- Cuantizacion NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
