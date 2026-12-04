# ebfio/GLM-5.3-Abliterated-FLARE

## Resumen

GLM-5.3-Abliterated-FLARE es un runtime core empaquetado por el usuario ebfio para servir el modelo GLM-5.3-Abliterated (una variante "abliterated" del GLM-5.3 de zai-org) sobre una unica GPU NVIDIA GB300 Blackwell Ultra. No se trata de un modelo en formato convencional de pesos, sino de un paquete que combina pesos cuantizados en ModelOpt NVFP4, kernels CUDA compilados para arquitectura SM103 y grafos de ejecucion CUDA capturados, todo ello bajo el runtime propietario Flare de NVIDIA (hyperflare-inference). El modelo subyacente es un transformer MoE de 753B parametros con 78 capas, 256 expertos enrutados, atencion MLA pura y un indexador compartido DSA (DeepSeek Sparse Attention), con una ventana de contexto nativa de 202.752 tokens.

La relevancia de este paquete radica en que permite ejecutar el modelo completo de 753B en una sola GPU GB300 (250,7 GiB de HBM3e) apoyandose en la memoria Grace LPDDR5X (496 GiB) mediante NVLink-C2C, sin necesidad de una GPU auxiliar RTX PRO 6000 ni de particionado tensor (TP1). Incorpora decodificacion especulativa por difusion de bloques DFlash2 con k=7 y un esquema de cache de expertos en Grace que promueve expertos calientes a HBM de forma dinamica.

El paquete esta publicado bajo licencia MIT y el modelo base GLM-5.3 tambien es MIT. El repositorio ocupa 483,6 GB e incluye la rama `main` (tarjeta indice, binario `flare` para aarch64, receta Parallax y fichero de publisher) y la rama `gb300` con el runtime core de aproximadamente 450 GiB. Advertencia importante: Transformers, vLLM, SGLang y llama.cpp no pueden cargar estos ficheros; para pesos NVFP4 en safetensors convencionales debe usarse el repositorio base ebfio/GLM-5.3-Abliterated-NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GlmMoeDsaForCausalLM), 78 capas, MLA pura + shared-indexer DSA, 256 expertos enrutados |
| Parametros totales | 753B |
| Parametros activos | no disponible |
| Longitud de contexto | 202.752 tokens nativos |
| Tipos de cuantizacion | NVFP4 (ModelOpt), W4A4 en MegaMoE |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Runtime core Flare (pesos NVFP4 + kernels CUDA SM103 + grafos CUDA capturados); no compatible con safetensors/GGUF estandar |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 78 capas y 256 expertos enrutados, que combina atencion MLA (Multi-head Latent Attention) pura con un indexador compartido DSA (DeepSeek Sparse Attention) para reducir el coste de atencion en contextos largos. El paquete Flare anade una capa de ejecucion especifica para SM103: un kernel MegaMoE NVFP4 fusionado con `tcgen05` (W4A4) que opera sobre pesos en HBM y en Grace via C2C, un mover TinyLFU de 8 SM sin limite que promueve expertos calientes desde Grace LPDDR5X a 32 slots movibles mas 1 de repuesto en HBM, y un stager de prefill TMA selectivo de 1 buffer con `prefill_chunk = 4096` que solapa la carga de expertos frios con la atencion MLA.

La decodificacion especulativa usa DFlash2 con k=7 (difusion de bloques paralela, `M <= 16` empaquetado), con un drafter GQA split-K y un anillo KV FP8 circular en Triton, mas un `lm_head` compartido con MXFP8 online. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base GLM-5.3. La variante "abliterated" implica una modificacion de los pesos orientada a eliminar rechazos, pero no se detalla el procedimiento en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base GLM-5.3.
- Procesamiento de contextos muy largos: hasta 202.752 tokens nativos, con cache de prefijo en Grace de 180,5 GiB (51.377 slots, aproximadamente 3,29M tokens).
- Decodificacion especulativa DFlash2 con k=7 para acelerar la generacion.
- Servicio concurrente: agregado de 83,77 tok/s en C4 (cuatro peticiones concurrentes) en GPU.
- Modo "abliterated": pesos modificados para reducir respuestas de rechazo (comportamiento no documentado en detalle).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Servicio de inferencia de un modelo de 753B en una sola GPU: el paquete permite desplegar el modelo completo en una GB300 sin TP ni GPU auxiliar, adecuado para laboratorios con un unico nodo DGX Station GB300.
- Procesamiento de documentos extensos: con 202.752 tokens de contexto y una cache de prefijo de 180,5 GiB en Grace, se pueden analizar contratos, informes o bases de codigo completas en una sola pasada sin truncar.
- Atencion al cliente multi-turno: la cache de prefijo persistente en Grace (51.377 slots) permite mantener conversaciones largas y reutilizar contexto entre sesiones, reduciendo el coste de reprocesamiento.
- Generacion de codigo asistida: hereda las capacidades de codigo del modelo base GLM-5.3, aunque la integracion en pipelines CI/CD no esta documentada en este paquete.
- Investigacion sobre decodificacion especulativa: el runtime incluye DFlash2 con k=7 y parametros ajustables (`--mtp-draft-tokens`, `--mtp-adaptive-verification-alpha`), util para estudiar tecnicas de aceleracion en produccion.
- Evaluacion de estrategias de offload a memoria Grace: el mover TinyLFU y el stager TMA permiten medir el impacto de la jerarquia HBM/LPDDR5X en cargas de trabajo MoE reales.
- Despliegue en entornos con restricciones de energia: al no requerir GPU auxiliar, evita el throttling de `vsloshd` en DGX Station y mantiene el limite de 1.300 W de la GB300.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del runtime, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K no publicados).

| Metrica | Valor |
|---|---|
| Decodificacion limpia C1 (T=1.0, n=5) | 57,48 tok/s mediana (46,76 ms/step, 42,92% de aceptacion de draft) |
| Decodificacion concurrente C4 (agregado GPU) | 83,77 tok/s (54,37% de aceptacion) |
| Prefill (cache-busted) | 5,52K tok/s a 15,2K de contexto; 5,51K tok/s a 57,5K |
| Ancho de banda NVLink-C2C (M=16) | 373,8 GB/s |
| Tasa de acierto en HBM (mover TinyLFU) | 79,11% en C1; 75,59% en C4 |
| Arranque en frio | 50 s |
| KV cache activa en HBM | 377.216 tokens (19,4 GiB) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: una NVIDIA GB300 Blackwell Ultra (SM103) con 250,7 GiB de HBM3e, mas CPU Grace con 496 GiB de LPDDR5X conectada por NVLink-C2C. Arquitectura aarch64.
- No cabe en GPU de consumo (RTX 4090, etc.); el paquete requiere hardware Blackwell Ultra de centro de datos.
- Tamano del paquete: aproximadamente 450 GiB para la rama `gb300`; el repositorio completo ocupa 483,6 GB.
- Despliegue: exclusivamente mediante el binario `flare` (aarch64) incluido en `bin/linux-aarch64/`, con el runtime core descargado de la revision `gb300`. No compatible con vLLM, SGLang, llama.cpp, Ollama ni Transformers.
- Configuracion de servicio: `flare run <dir> --gpus 0 --host 0.0.0.0 --port 8001 --served-model-name GLM-5.3-Abliterated --mtp-draft-tokens 7 --mtp-adaptive-verification-alpha 0.5`.
- Latencia y throughput medidos: 46,76 ms por paso en C1, 57,48 tok/s en C1 y 83,77 tok/s agregados en C4.
- Arranque en frio de 50 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Abliterated-FLARE (este) | 753B MoE | 202.752 | Runtime core Flare (NVFP4) | MIT | Solo GB300 SM103 |
| ebfio/GLM-5.3-Abliterated-NVFP4 | 753B MoE | 202.752 | Safetensors NVFP4 (ModelOpt) | MIT | Estandar, cargable en vLLM/SGLang |
| zai-org/GLM-5.3 (base) | 753B MoE | 202.752 | Pesos originales | MIT | Estandar |
| GLM-5.3-DFlash2 (incoai) | no disponible (drafter) | no disponible | Pesos del drafter | no disponible | Estandar |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete solo funciona en una GB300 (SM103) con CPU Grace aarch64; no es portable a otras GPU ni a x86.
- Transformers, vLLM, SGLang y llama.cpp no pueden cargar estos ficheros; para esos entornos debe usarse el repositorio NVFP4 en safetensors.
- La variante "abliterated" modifica los pesos para reducir rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado o danino; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran tamano; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Idiomas soportados no documentados.
- El modelo base GLM-5.3 y este paquete son MIT, lo que permite uso comercial, pero el runtime Flare y los kernels derivados de DeepGEMM tienen sus propias licencias (MIT) que deben respetarse.
- El rendimiento medido depende de la configuracion exacta (UUID de la GB300, ausencia de GPU auxiliar, parametros de MTP); variaciones de hardware o firmware pueden alterar los resultados.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad; conviene verificar la firma del publisher (`publisher.json`) y los `SHA256SUMS` antes de desplegar.
- El arranque en frio de 50 s y el tamano de 450 GiB implican requisitos de almacenamiento y tiempos de carga considerables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ebfio/GLM-5.3-Abliterated-FLARE
- Rama gb300 (runtime core): https://huggingface.co/ebfio/GLM-5.3-Abliterated-FLARE/tree/gb300
- README de la rama gb300: https://huggingface.co/ebfio/GLM-5.3-Abliterated-FLARE/blob/gb300/README.md
- Modelo base NVFP4: https://huggingface.co/ebfio/GLM-5.3-Abliterated-NVFP4
- Modelo original: https://huggingface.co/zai-org/GLM-5.3
- Drafter DFlash2: https://huggingface.co/incoai/GLM-5.3-DFlash2
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Recetas Hyperflare: https://github.com/local-inference-lab/hyperflare-recipes
- Laboratorio: https://huggingface.co/local-inference-lab
