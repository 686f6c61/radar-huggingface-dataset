# IteraCompute/MiniCPM-V-4.7-35B-A3B-NVFP4

## Resumen

MiniCPM-V-4.7-35B-A3B-NVFP4 es una version cuantizada en NVFP4 del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B, publicada por IteraCompute. Se trata de un modelo de vision-lenguaje con arquitectura MoE dispersa (35B parametros totales, 3B activos) que combina un tower de vision con un backbone de atencion hibrida (Gated DeltaNet lineal mas atencion completa) y 256 expertos enrutados por capa a lo largo de 40 capas. La cuantizacion NVFP4 (E2M1, group_size=16, escalas FP8-E4M3) reduce el checkpoint de 65,59 GiB en BF16 a 22,46 GiB, una compresion del 65,8 %, permitiendo ejecutarlo en una unica GPU de 32 GB como la RTX 5090 o en A100/L40S de 40-48 GB.

La relevancia de esta variante radica en que preserva en BF16 nativo todos los subsistemas sensibles a la precision: los 453 tensores del vision tower, los 6 tensores del merger multimodal, los 30 bloques Gated DeltaNet, los 10 bloques de atencion completa, los 40 expertos compartidos, los 40 routers, embeddings y lm_head. Solo se cuantizan los 80 stacks 3D de FusedMoE (20.480 slices de experto), lo que mantiene una fidelidad de pesos de 20,459 dB de SQNR medio. El modelo esta pensado para despliegue en vLLM con el formato compressed-tensors y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPMV4_7ForConditionalGeneration, MoE disperso con atencion hibrida (Gated DeltaNet lineal + atencion completa) y tower de vision |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, group_size=16) con escalas FP8-E4M3 y weight_global_scale FP32 por experto; W4A16 en FusedMoE; resto en BF16 nativo |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato compressed-tensors), 6 shards, 1.312 tensores, 22,46 GiB |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V-4.7-35B-A3B emplea una arquitectura MoE dispersa de 40 capas con 256 expertos enrutados por capa y 40 expertos compartidos. La atencion es hibrida: 30 capas usan Gated DeltaNet (atencion lineal) y 10 capas usan atencion completa, lo que reduce el coste computacional en contextos largos. El componente multimodal incluye un vision tower de 453 tensores y un merger de 6 tensores que proyectan las representaciones visuales al espacio del modelo de lenguaje. El tag qwen3_5_moe sugiere que el backbone de lenguaje deriva de la familia Qwen3.5 MoE.

La cuantizacion aplicada por IteraCompute afecta exclusivamente a los 80 stacks 3D de FusedMoE (20.480 slices de experto, 16,88 GiB en NVFP4), dejando 5,59 GiB en BF16 para vision, merger, atencion, expertos compartidos, routers, embeddings y lm_head. El proceso se construyo desde el commit fijado 98e79ba972b586ac6146d3505771ce1467e199ba con verificacion estructural previa, SHA256SUMS bit-exacto y un pipeline abierto en el repositorio IteraCompute/qwen4-35b-a3b-quant. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto multimodal image-text-to-text: el pipeline declarado es image-text-to-text, con soporte de entrada de imagenes y texto.
- Razonamiento visual y OCR de documentos: el vision tower y el merger se mantienen en BF16 nativo para preservar fidelidad en OCR y vision de alta resolucion.
- Procesamiento de video: la model card menciona fidelidad en video como motivo de preservar el vision tower en BF16.
- Capacidades multilingues: ingles, chino y multilingue segun los tags.
- Modo conversacional: tag conversational y pipeline image-text-to-text.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- OCR y extraccion de documentos: el modelo procesa imagenes de documentos y extrae texto estructurado; al mantener el vision tower y el merger en BF16 nativo, conserva la precision necesaria para OCR en produccion sin las perdidas tipicas de cuantizar la torre visual.
- Analisis de video y vision de alta resolucion: la preservacion del 100 % de los tensores de vision en BF16 permite tareas de inspeccion visual, subtitulado o descripcion de video en entornos con una sola GPU de 32 GB.
- Asistente multimodal en escritorio: con 22,46 GiB de pesos cabe en una RTX 5090 de 32 GB, lo que habilita un asistente de vision-lenguaje local (la model card enlaza IteraBot Desktop como caso de uso).
- Servicio de inferencia en vLLM: el formato compressed-tensors y la libreria vllm permiten desplegar el modelo como endpoint OpenAI-compatible en A100/L40S de 40-48 GB para cargas de image-text-to-text.
- Atencion al cliente con imagenes: conversaciones multi-turno donde el usuario adjunta capturas o fotos; el modelo combina comprension visual con generacion de texto en ingles y chino.
- Analisis de documentos tecnicos en entornos con VRAM limitada: frente al BF16 de 65,59 GiB que exige 80 GB, la version NVFP4 reduce el requisito a 32 GB manteniendo 20,459 dB de SQNR medio en los expertos.
- Prototipado e investigacion de MoE multimodal: el pipeline abierto de cuantizacion y los artefactos de verificacion permiten reproducir y auditar el proceso de compresion en proyectos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion: SQNR medio de 20,459 dB (minimo 20,41 dB) y RMSE aproximado del 9,48 % en los pesos cuantizados.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,46 GiB de pesos en NVFP4; con overhead de KV cache y activaciones, la model card indica que cabe en una GPU de 32 GB (RTX 5090) o en A100/L40S de 40-48 GB, y menciona que es posible en 24 GB "ajustado".
- GPU recomendadas: RTX 5090 (32 GB, Blackwell, soporte nativo NVFP4), A100 40/48 GB, L40S, RTX PRO 6000, B200.
- Cabe en consumer GPU: si, en RTX 5090 de 32 GB; en 24 GB solo de forma ajustada segun la model card.
- Opciones de despliegue: vLLM (libreria declarada), formato compressed-tensors; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openbmb/MiniCPM-V-4.7-35B-A3B (BF16) | 35B totales, 3B activos | no disponible | BF16, 65,59 GiB | Apache-2.0 | Hugging Face |
| IteraCompute/MiniCPM-V-4.7-35B-A3B-NVFP4 (este) | 35B totales, 3B activos | no disponible | NVFP4, 22,46 GiB | Apache-2.0 | Hugging Face |
| IteraCompute/MiniCPM-V-4.7-35B-A3B-MXFP4 | 35B totales, 3B activos | no disponible | MXFP4, ~21,6 GiB | Apache-2.0 | Hugging Face |

La diferencia principal entre las dos variantes cuantizadas es el esquema de microescalado: NVFP4 usa group_size=16 con escalas FP8-E4M3 y esta orientado a NVIDIA Blackwell, mientras que MXFP4 apunta a un rango mas amplio de hardware (Blackwell, Marlin, AMD ROCm) con un tamano ligeramente menor. No se dispone de datos de benchmarks comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce un error de cuantizacion en los expertos enrutados (RMSE aproximado del 9,48 %, SQNR medio de 20,459 dB); el impacto en tareas downstream no esta medido en la informacion disponible.
- El soporte NVFP4 requiere hardware compatible, principalmente NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200); en GPUs anteriores el despliegue puede no ser viable o requerir kernels alternativos.
- El recuento de parametros (35B totales, 3B activos) proviene del nombre del modelo y no ha sido verificado, segun advierte la propia informacion de Hugging Face.
- No se dispone de datos sobre sesgos, riesgo de alucinacion, longitud de contexto efectiva ni comportamiento fuera de ingles y chino.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base openbmb/MiniCPM-V-4.7-35B-A3B y de los componentes derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion en produccion.
- No se dispone de informacion sobre soporte de tool calling, agentes o modo thinking, lo que limita su uso en pipelines agenticos sin validacion previa.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/MiniCPM-V-4.7-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Variante MXFP4: https://huggingface.co/IteraCompute/MiniCPM-V-4.7-35B-A3B-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pipeline de cuantizacion (GitHub): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute (modelos): https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
