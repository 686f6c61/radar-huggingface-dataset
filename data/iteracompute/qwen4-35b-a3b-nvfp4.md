# IteraCompute/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion de precision mixta del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por IteraCompute bajo licencia Apache 2.0. El objetivo es permitir la ejecucion del modelo original (113,68 GB en BF16) en una unica GPU de consumo de 32 GB, concretamente una RTX 5090, reduciendo los pesos residentes en VRAM de 67,69 GiB a 24,58 GiB (-63,7%). Se distribuye como checkpoint compatible con vLLM mediante `compressed-tensors` en formato NVFP4 W4A16.

El modelo base combina una arquitectura hibrida de atencion lineal Gated DeltaNet y atencion dispersa QSA con un backbone MoE de 40 capas y 256 expertos enrutados, ademas de una tabla de embeddings n-gram por capa (PLE) de 20B parametros y un cabezal de decodificacion especulativa MTP. Aunque se denomina "35B-A3B", el checkpoint contiene 40.717.134.483 parametros reales en safetensors, con un tamano de repositorio de 46,9 GB.

La relevancia de esta publicacion radica en que mantiene en BF16 nativo todas las capas sensibles (atencion, vision, routers, shared experts, MTP) y solo cuantiza a NVFP4 las 30.720 matrices de expertos enrutados, ademas de comprimir la tabla PLE a FP8-E4M3 de forma identica al checkpoint FP8 oficial. Esto permite desplegar un modelo multimodal con contexto de 1M tokens en hardware de gama de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal Gated DeltaNet + atencion dispersa QSA, vision encoder y decodificacion especulativa MTP |
| Parametros totales | 40.717.134.483 (segun safetensors); el autor indica 56,8B contando backbone MoE 35B + PLE 20B + MTP 2B + vision encoder |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | NVFP4 E2M1 con group_size=16 para expertos enrutados, FP8-E4M3 para tabla PLE, BF16 nativo para el resto |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), disenado para vLLM |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina 30 capas de atencion lineal Gated DeltaNet con 10 capas de atencion dispersa QSA (incluyendo un modulo indexer), conectadas mediante hyper-connections de 4 flujos. El backbone es un MoE de 40 capas con 256 expertos enrutados por capa (30.720 matrices en total) y un tamano activo de 3B parametros. Incorpora ademas un encoder de vision de 27 bloques para entrada image-text-to-text y 31 tensores MTP/NextN para decodificacion especulativa. La tabla PLE (Per-Layer N-gram Embedding) de 20B parametros actua como memoria de lookup externa que vLLM carga en RAM de host o en SSD NVMe.

Esta cuantizacion concreta no reentrena el modelo: parte del commit fijado `849378c8db0d4537b7c6731738147378729d8920` de Qwen/Qwen4-35B-A3B y aplica cuantizacion post-entrenamiento. Los expertos enrutados se comprimen a NVFP4 con escalas de bloque FP8-E4M3 y escalas globales FP32 por experto (compartidas entre `gate_proj` y `up_proj` para los kernels MoE fusionados de vLLM), alcanzando un SQNR medio de reconstruccion de pesos de 20,479 dB (RMSE relativo aproximado del 9,46%). La tabla PLE se cuantiza a FP8 con `weight_scale = 0.005126953125`, identica bit a bit al checkpoint FP8 oficial. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multilingue (ingles, chino y otros idiomas).
- Procesamiento multimodal image-text-to-text mediante encoder de vision de 27 bloques.
- Razonamiento multi-paso y soporte de agentes gracias al contexto de 1M tokens.
- Decodificacion especulativa MTP/NextN para acelerar la inferencia.
- Capacidad de lookup n-gram via tabla PLE de 20B parametros.
- No se especifica en la informacion disponible soporte explicito de tool calling ni function calling.

## Casos de uso

- Despliegue local en GPU de consumo: ejecutar un modelo multimodal de 40B+ parametros en una unica RTX 5090 de 32 GB, dejando unos 7,4 GiB de margen para la cache KV, gracias a los 24,58 GiB de pesos residentes en VRAM.
- Analisis de documentos largos: procesar contratos, informes o repositorios completos de hasta 1M tokens en una sola pasada, aprovechando la ventana de contexto extendida y la atencion hibrida eficiente.
- Asistencia multimodal sobre imagenes: responder preguntas sobre capturas, diagramas o documentos escaneados combinando el encoder de vision con el backbone MoE.
- Servicio de inferencia con vLLM: desplegar el modelo con `--engram-config '{"disk_offload":true}'` para offload de la tabla PLE a SSD NVMe, adecuado para entornos de prototipado y demos.
- Investigacion en cuantizacion: servir como referencia reproducible para estudiar el impacto de NVFP4 frente a MXFP4 en modelos MoE multimodales, con scripts y artefactos de validacion publicos.
- Procesamiento multilingue EN/ZH: tareas de traduccion, resumen y generacion en ingles y chino con un unico checkpoint.
- Generacion aumentada con contexto masivo: pipelines RAG que inyectan grandes volumenes de contexto sin truncamiento, beneficiandose de la ventana de 1M tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio de reconstruccion de pesos (expertos) | 20,479 dB |
| RMSE relativo de pesos | ~9,46% |
| Cobertura de matrices de expertos cuantizadas | 30.720 / 30.720 |
| SQNR NVFP4 vs MXFP4 | +1,58 dB a favor de NVFP4 |
| Reduccion de VRAM vs BF16 | -63,7% |
| Reduccion de VRAM vs FP8 oficial | -33,5% |

## Requisitos de hardware

- VRAM estimada: 24,58 GiB de pesos residentes en GPU (16,89 GiB expertos + 7,69 GiB resto en BF16), mas cache KV. La tabla PLE de 19,07 GiB se carga en RAM de host o SSD NVMe.
- GPU minima: una RTX 5090 de 32 GB (arquitectura Blackwell, necesaria para NVFP4). El checkpoint FP8 oficial no cabe en 32 GB.
- Alternativas de mayor capacidad: A100 80 GB, H100 80 GB o configuraciones multi-GPU de 48/80 GB.
- Opciones de despliegue: vLLM (libreria principal, con soporte `compressed-tensors` y `--engram-config` para disk offload). No se menciona compatibilidad con llama.cpp, Ollama ni TGI.
- Almacenamiento: 46,9 GB de repositorio; se recomienda SSD NVMe para el offload de la tabla PLE.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Qwen4-35B-A3B-NVFP4 | 40,7B (3B activos) | 1M | 24,58 GiB | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B nominales | 1M | 67,69 GiB | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B nominales | 1M | 36,96 GiB | Apache 2.0 | Hugging Face |
| IteraCompute/Qwen4-35B-A3B-MXFP4 | 40,7B (3B activos) | 1M | 23,64 GiB | Apache 2.0 | Hugging Face |

La variante MXFP4 ofrece 0,94 GiB menos de VRAM pero menor fidelidad de pesos (NVFP4 supera a MXFP4 en 1,58 dB de SQNR). Frente al FP8 oficial, esta cuantizacion reduce un 33,5% la VRAM y habilita GPUs de 32 GB.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce un RMSE relativo de pesos de aproximadamente el 9,46% en los expertos enrutados, lo que puede degradar la calidad frente al BF16 en tareas sensibles.
- Requiere hardware Blackwell (RTX 5090 o superior) para soporte nativo de NVFP4; no es desplegable en GPUs Ampere o Ada sin fallback a Marlin u otros kernels.
- Dependencia estricta de vLLM y `compressed-tensors`; no hay soporte documentado para otros runners.
- La tabla PLE necesita 19,07 GiB adicionales en RAM o SSD, lo que eleva los requisitos totales del sistema mas alla de la VRAM.
- Riesgo de alusionacion inherente al modelo base; no se han publicado evaluaciones especificas de esta cuantizacion.
- Sesgos del modelo base no documentados en la informacion disponible; cobertura linguistica limitada principalmente a ingles y chino.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B.
- El checkpoint tiene solo 145 descargas y 2 likes, por lo que su validacion en produccion por la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MXFP4: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-MXFP4
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Coleccion de modelos FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
