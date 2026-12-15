# IteraCompute/MiniCPM-V-4.7-35B-A3B-MXFP4

## Resumen

MiniCPM-V-4.7-35B-A3B-MXFP4 es una cuantizacion de precision mixta OCP MXFP4 del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B, publicada por IteraCompute. Se trata de un modelo vision-language de arquitectura MoE (35B parametros totales, 3B activos) orientado a tareas image-text-to-text, con soporte para vLLM y formato compressed-tensors. El build reduce el checkpoint BF16 de 65,59 GiB a 21,53 GiB (-67,2%), manteniendo en BF16 nativo el vision tower, el merger, las capas de atencion hibrida, los expertos compartidos y los routers.

La relevancia de esta variante reside en que permite desplegar un modelo multimodal de 35B en una unica GPU de 24-32 GB, tanto en Blackwell como en Hopper/Ampere mediante Marlin y en AMD ROCm. La cuantizacion se aplica exclusivamente a los 80 stacks de expertos enrutados FusedMoE (20.480 slices) con group_size=32 y escalas E8M0 calibradas por busqueda MSE, alcanzando un SQNR medio de 18,989 dB (minimo 17,95 dB).

La licencia Apache-2.0 y la publicacion del pipeline de cuantizacion en abierto facilitan la reproducibilidad y el uso comercial. El modelo base esta etiquetado con arquitectura qwen3_5_moe y capacidades multilingues (en, zh, multilingual).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (vision-language) con atencion hibrida: 30 capas Gated DeltaNet + 10 capas de atencion completa; vision tower + merger |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre A3B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, escalas E8M0 MSE) en expertos FusedMoE; BF16 nativo en vision tower, merger, DeltaNet, atencion completa, shared experts, routers, embed_tokens y lm_head |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 5 shards, 1.232 tensores |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V-4.7-35B-A3B combina un vision tower con un backbone MoE de tipo qwen3_5_moe. La torre de vision y el merger se mantienen en BF16 nativo (453 tensores model.vision_tower.* y 6 tensores model.merger.*). El backbone alterna 30 capas Gated DeltaNet con 10 capas de atencion completa, e incluye 40 expertos compartidos y 40 routers, todos preservados en BF16. Los 80 stacks de expertos enrutados FusedMoE son los unicos modulos cuantizados a MXFP4.

La cuantizacion se realizo desde el commit fijado 98e79ba972b586ac6146d3505771ce1467e199ba del modelo base, con verificacion estructural previa (scripts/validate_artifact.py), SHA256SUMS bit-exact y un fichero quantization-run.json. El proceso de calibracion de escalas E8M0 se basa en busqueda MSE por bloque, con un RMSE aproximado del 11,23%. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multimodal image-text-to-text.
- Razonamiento visual sobre imagenes (descripcion, VQA, OCR y comprension de documentos, segun el pipeline image-text-to-text).
- Procesamiento de texto en ingles, chino y otros idiomas (etiqueta multilingual).
- Soporte de conversaciones multi-turno (etiqueta conversational).
- Capacidad MoE con 3B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- No se dispone de informacion explicita sobre tool calling, function calling, modo thinking, audio ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Despliegue en una unica GPU de 24-32 GB: el checkpoint de 21,53 GiB permite servir el modelo en RTX 4090, RTX 5090, A100 40 GB, L40S o GPUs AMD ROCm, algo inviable con el BF16 de 65,59 GiB en una sola tarjeta.
- Analisis de documentos e imagenes en produccion: el pipeline image-text-to-text con torre de vision en BF16 nativo es adecuado para extraccion de informacion de capturas, formularios o paginas escaneadas en flujos de back-office.
- Asistente conversacional multimodal: la etiqueta conversational y el soporte multilingue permiten atender chat con imagenes en ingles y chino, con la ventaja de coste de un MoE de 3B activos.
- Inferencia de bajo coste en cluster heterogeneo: al soportar Marlin (Hopper/Ampere), Blackwell y ROCm, el mismo artefacto puede desplegarse en flotas mixtas sin recuantizar.
- Evaluacion e investigacion reproducible: el pipeline abierto en IteraCompute/qwen4-35b-a3b-quant y los SHA256SUMS permiten auditar la cuantizacion y reproducir el build en entornos de investigacion.
- Prototipado rapido con vLLM: la integracion nativa con vLLM (library_name: vllm) y compressed-tensors simplifica el arranque de un servidor multimodal en una sola GPU consumer o profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento numerico son de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint MXFP4 | 21,53 GiB (23,11 GB) |
| Reduccion frente a BF16 (65,59 GiB) | -67,2% |
| SQNR medio (lineal) | 18,989 dB |
| SQNR minimo | 17,95 dB |
| RMSE de cuantizacion | ~11,23% |
| Slices de expertos cuantizados | 20.480 (80 stacks FusedMoE) |
| Tensores totales | 1.232 en 5 shards |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 21,53 GiB, por lo que se necesita al menos 24 GB de VRAM para pesos mas overhead de activaciones y KV cache; 32 GB ofrece margen comodo.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200), Hopper/Ampere mediante Marlin (A100 40/80 GB, H100, L40S) y AMD ROCm.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB) con vLLM y kernels Marlin/MXFP4.
- Opciones de despliegue: vLLM (soporte nativo via compressed-tensors); no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | Licencia | Notas |
|---|---|---|---|---|---|
| openbmb/MiniCPM-V-4.7-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | 65,59 GiB | Apache-2.0 | Requiere 1x80 GB o 2x48 GB |
| IteraCompute/MiniCPM-V-4.7-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | 22,46 GiB | Apache-2.0 | SQNR 20,459 dB; orientado a Blackwell (group_size=16, escalas FP8-E4M3) |
| IteraCompute/MiniCPM-V-4.7-35B-A3B-MXFP4 (este) | 35B totales / 3B activos | no disponible | 21,53 GiB | Apache-2.0 | SQNR 18,989 dB; multiplataforma (Blackwell, Marlin, ROCm) |

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce perdida de fidelidad en los expertos enrutados (SQNR medio 18,989 dB, minimo 17,95 dB); puede degradar tareas sensibles a precision numerica frente al BF16.
- El recuento de parametros (35B totales, 3B activos) proviene del nombre del modelo y no ha sido verificado; no debe inferirse VRAM a partir de el.
- El modelo base puede alucinar en tareas de comprension visual o generacion abierta; no se han publicado evaluaciones de benchmarks que permitan cuantificar el riesgo.
- La longitud de contexto no esta documentada en la informacion disponible.
- El soporte multilingue se declara como en, zh, multilingual; el rendimiento en castellano no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base debe cumplir tambien su propia licencia (Apache-2.0) y las condiciones de los kernels MXFP4/Marlin de terceros.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- El despliegue requiere versiones de vLLM con soporte de compressed-tensors y kernels MXFP4; en GPUs sin soporte nativo puede depender de Marlin o de fallbacks con menor rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/MiniCPM-V-4.7-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Variante NVFP4 hermana: https://huggingface.co/IteraCompute/MiniCPM-V-4.7-35B-A3B-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio del pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute (modelos): https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
