# IteraCompute/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-MXFP4

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-MXFP4 es una version cuantizada en OCP MXFP4 del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, publicado por IteraCompute. El modelo base parte de Qwen/Qwen3.5-0.8B y fusiona 16 especialistas de dominio mediante tecnicas de model merging, con una arquitectura hibrida que combina capas DeltaNet (Gated DeltaNet) y capas de atencion completa, ademas de un codificador visual de 12 bloques para entradas de imagen y texto.

La aportacion principal de esta variante es la compresion: IteraCompute reduce el artefacto de 1,63 GiB en BF16 a 0,95 GiB (-41,8 %) usando cuantizacion MXFP4 con grupo de 32 y exponente compartido E8M0 seleccionado por busqueda MSE de tres candidatos. Mantiene en BF16 nativo las partes sensibles (codificador visual, tensores de decodificacion especulativa MTP, compuertas DeltaNet y normas), de modo que el modelo pueda ejecutarse en GPU de borde de 2 a 4 GB en NVIDIA Blackwell, Ampere, Ada, Hopper (via Marlin W4A16) y AMD ROCm con vLLM.

Es relevante porque demuestra el uso de formato FP4 abierto (OCP MXFP4) sobre un modelo multimodal pequeno con Excelencia de fusion de dominios, reduciendo requisitos de memoria sin sacrificar la estructura multimodal ni el soporte de decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida: 24 capas mixtas DeltaNet (Gated DeltaNet) + atencion completa, con codificador visual de 12 bloques y tensores MTP de decodificacion especulativa |
| Parametros totales | No disponible (el conteo del repositorio no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32768 tokens segun el ejemplo de despliegue de vLLM |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, group_size=32, exponente compartido E8M0 en uint8 mediante busqueda MSE de 3 candidatos); 150 matrices lineales cuantizadas, resto en BF16 |
| Idiomas soportados | en, zh, fr, th, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (1 shard, 0,95 GiB / 1,02 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de 24 capas donde se alternan capas Gated DeltaNet (un mecanismo de estado recurrente con compuertas) y capas de atencion completa, optimizada para inferencia de contexto largo con coste de memoria reducido. Incluye un codificador visual de 12 bloques (`model.visual.*`) con fusionador para entradas imagen-texto, y un modulo de prediccion multi-token (`mtp.*`, 15 tensores) que habilita decodificacion especulativa.

El proceso de creacion del modelo original combina Qwen/Qwen3.5-0.8B con 16 especialistas de dominio mediante model merging (referencia arXiv:2612.38977). Sobre esa base, IteraCompute aplica la cuantizacion MXFP4: cuantiza 150 matrices lineales de los 24 bloques hibridos, manteniendo en BF16 el codificador visual, los tensores MTP, las compuertas DeltaNet, el embedding compartido de 248K entradas y las normas (0,70 GiB en total). La fidelidad de reconstruccion medida es SQNR media de 18,916 dB (minimo 18,19 dB, RMSE equivalente 11,33 %), verificada con SHA256SUM y sin valores NaN o Inf.

## Capacidades

- Generacion multimodal imagen-texto (pipeline image-text-to-text) con codificador visual dedicado.
- Razonamiento y generacion de texto en contexto conversacional multi-turno.
- Salida multilingue en ingles, chino, frances y tailandes, con soporte multilingue adicional.
- Decodificacion especulativa mediante tensores MTP presentes en el modelo.
- Fusion de 16 dominios especializados heredada del modelo base, orientada a tareas de dominio general.
- Compatibilidad con endpoints de inferencia y despliegue en vLLM.
- Se desconoce soporte explicito de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de borde en dispositivos con 2 a 4 GB de VRAM: al ocupar solo 0,95 GiB en MXFP4, el modelo cabe en GPU integradas o portatiles con AMD ROCm o NVIDIA Ampere/Ada, permitiendo ejecutar un asistente multimodal local sin dependencia de nube.
- Atencion al cliente multi-turno multilingue: con hasta 32768 tokens de contexto y cobertura de en/zh/fr/th, puede sostener conversaciones largas con historial extenso en mercados internacionales.
- Procesamiento de documentos con imagenes: el codificador visual permite extraer informacion de capturas, formularios o facturas y resumirlas en texto en el dispositivo, adecuado para entornos con requisitos de privacidad.
- Aplicaciones moviles o de escritorio con IA generativa: el formato safetensors + compressed-tensors es compatible con vLLM y sirve como componente de aplicaciones tipo asistente de escritorio (por ejemplo, IteraBot), ejecutandose sin servidor.
- Pipelines de inferencia en contenedores edge: el tamaño reducido (1 shard, 1,02 GB) facilita distribuir el modelo en imagenes Docker o despliegues en dispositivos embebidos con GPU NVIDIA o ROCm.
- Prototipado de decodificacion especulativa: al preservar los tensores MTP en BF16, es un candidato adecuado para experimentos de tecnicas de decodificacion especulativa con fidelidad cuantizacion-verificada (SQNR 18,9 dB).
- Experimentos academicos de model merging y cuantizacion FP4: reproduce el pipeline de cuantizacion con notebook de Colab publico y auditoria SHA256SUM, util para investigacion sobre formatos OCP MXFP4 en modelos multimodales pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor devuelve una lista vacia de resultados; la unica metrica de rendimiento publicada es la fidelidad de reconstruccion de pesos (SQNR medio 18,916 dB, minimo 18,19 dB, RMSE equivalente 11,33 %).

## Requisitos de hardware

- VRAM estimada para inferencia: minimo 2 a 4 GB en una sola GPU (modelo MXFP4 de 0,95 GiB / 1,02 GB, mas 0,70 GiB de tensores BF16 protegidos y margen de activaciones para contexto largo).
- GPU recomendadas: NVIDIA Blackwell (SM100+, soporte nativo MXFP4), Ampere/Ada/Hopper via Marlin W4A16, y GPU AMD con ROCm.
- Cabe en GPU de consumo: si, orientado explicitamente a edge GPU de 2 a 4 GB (RTX / Radeon consumer).
- Opciones de despliegue: vLLM (>=0.8.5) con compressed-tensors y transformers (>=4.51.0), con el ejemplo `vllm serve` indicado por el autor; otros motores no documentados: no disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada (el soporte de decode especulativo via MTP y la reduccion de memoria sugieren mejoras, pero sin cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| IteraCompute/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-MXFP4 | No disponible (0,95 GiB en disco) | 32768 tokens | Apache-2.0 | Hugging Face, vLLM | Version MXFP4, soporte Blackwell/Ampere/Ada/Hopper/ROCm |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | No disponible (1,63 GiB en BF16) | No disponible | Apache-2.0 | Hugging Face | Modelo base en BF16, sin cuantizar |
| IteraCompute/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-NVFP4 | No disponible | No disponible | Apache-2.0 | Hugging Face | Variante NVFP4 del mismo modelo; disponible en la coleccion del autor |
| Qwen/Qwen3.5-0.8B | No disponible (0,8B en el nombre) | No disponible | No disponible | Hugging Face | Modelo base sin fusion de 16 dominios |

No se dispone de datos de rendimiento comparados para evaluar diferencias de calidad entre las variantes.

## Limitaciones y advertencias

- No se han publicado benchmarks que cuantifiquen la degradacion de calidad tras la cuantizacion; solo se reporta SQNR de pesos (18,916 dB), que no mide calidad de generacion.
- El conteo de parametros y el tamano exacto del modelo base no estan verificados; no deben inferirse VRAM a partir de ellos.
- Riesgo de alucinacion inherente a modelos de 0,8B de parametros y a la fusion de dominios; conviene evaluar antes de uso en produccion.
- Cobertura idiomatica limitada documentada a en, zh, fr y th (mas multilingue generico); no se garantiza calidad en espanol.
- La cuantizacion FP4 exige GPUs modernas: Blackwell para aceleracion nativa, Marlin W4A16 en Ampere/Ada/Hopper, y ROCm para AMD; entornos sin soporte pueden tener rendimiento deficitario o incompatibilidad.
- La licencia Apache-2.0 heredada permite uso comercial con atribucion, pero se recomienda revisar los terminos del modelo upstream inclusionAI y de Qwen/Qwen3.5-0.8B.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: es un lanzamiento reciente sin validacion de la comunidad.
- Las etiquetas mencionan capacidades de imagen-texto, pero no hay documentacion de limites concretos sobre resolucion de imagen, numero de imagenes por peticion o formato de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-MXFP4
- Modelo base (fusion 16 en 1): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Modelo Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Version NVFP4: https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-NVFP4
- Paper citado: arXiv:2612.38977
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Coleccion FP4 y FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/43_colab_uni_merge_qwen3_5_0_8b_domainmix_16in1_nvfp4_mxfp4.ipynb
- IteraBot Desktop: https://iteracompute.com/harness/ y https://apps.microsoft.com/detail/9MT45W3LQC6N
