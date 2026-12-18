# IteraCompute/Swift-Qwen4-35B-A3B-NVFP4

## Resumen

Swift-Qwen4-35B-A3B-NVFP4 es una cuantizacion de precision mixta del modelo multimodal ukisai/Swift-Qwen4-35B-A3B, publicada por IteraCompute. Se trata de un modelo de arquitectura MoE (Mezcla de Expertos) con un backbone de 35B parametros, una tabla de embeddings por capa (PLE) de 20B parametros, 2B para decodificacion especulativa (MTP) y un codificador visual, lo que suma 56,8B parametros totales. El pipeline declarado es image-text-to-text, por lo que soporta entrada de imagen y texto.

La relevancia de esta version radica en su eficiencia: cuantiza los 60 GiB de expertos enrutados FusedMoE a NVFP4 (grupo de 16) y comprime la tabla PLE de 38,15 GiB en BF16 a FP8-E4M3 (19,07 GiB), reduciendo los pesos residentes en GPU a 24,57 GiB y el tamano total en disco a 43,64 GiB (frente a 105,84 GiB del modelo base en BF16). Esto permite ejecutar el modelo en una unica GPU de 32 GB (RTX 5090) o 40 GB (A100).

El modelo base incorpora un modo de razonamiento eficiente que reduce los tokens de pensamiento medianos en un 54,2% respecto a Qwen4-35B-A3B, manteniendo mejoras de +7,0 pp en Terminal-Bench 2.1 y +7,1 pp en LiveCodeBench. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet (linear attention), QSA sparse attention, Hyper-Connections y decodificacion especulativa MTP |
| Parametros totales | 56,8B (35B backbone MoE + 20B tabla PLE + 2B MTP + codificador visual) |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, group_size=16) para expertos FusedMoE; FP8-E4M3 para tabla PLE; BF16 para el resto de subsistemas |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, library_name: vllm) |

## Arquitectura y entrenamiento

El modelo base combina 30 capas de Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas de QSA sparse attention con indexer, mas 40 capas MoE con 256 expertos enrutados por capa y un experto compartido por capa. Incluye 334 mezcladores Hyper-Connection y un modulo MTP (Multi-Token Prediction) para decodificacion especulativa. La cuantizacion de IteraCompute actua solo sobre los expertos enrutados FusedMoE (80 pilas 3D, 20.480 slices de experto) en NVFP4 con escalas FP8-E4M3 por bloque y weight_global_scale FP32 por experto; el resto de subsistemas (atencion lineal, atencion dispersa, expertos compartidos, routers, mezcladores, codificador visual, embed_tokens, lm_head y MTP) se preserva en BF16 nativo.

El modelo base fue entrenado con un modo de razonamiento eficiente que reduce los tokens de pensamiento en un 54,2% (mediana) y un 48,2% (media) respecto a Qwen4-35B-A3B. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion se realizo desde el commit fijado b4be5d497ee6c2ac6312aa32f88fdfead364422e con verificacion estructural y SHA256SUMS.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente (etiquetas think).
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante codificador visual integrado.
- Generacion de codigo, con mejoras reportadas en LiveCodeBench (+7,1 pp sobre Qwen4-35B-A3B).
- Ejecucion de tareas de terminal y agentes (Terminal-Bench 2.1, +7,0 pp sobre Qwen4-35B-A3B).
- Soporte multilingue: ingles, chino y otros idiomas.
- Decodificacion especulativa nativa mediante modulo MTP (31 tensores preservados en BF16).
- Atencion lineal (Gated DeltaNet) para eficiencia en contextos largos y atencion dispersa QSA.
- No se menciona explicitamente soporte de tool calling o function calling en la informacion disponible.

## Casos de uso

- Despliegue en una unica GPU de consumo: el modelo cabe en 24,57 GiB de VRAM con la tabla PLE en RAM o SSD, lo que permite ejecutarlo en una RTX 5090 de 32 GB para prototipado y desarrollo local.
- Razonamiento eficiente en produccion: el modo de pensamiento reduce los tokens generados en un 54,2%, lo que abarata el coste por consulta en tareas de razonamiento multi-paso sin perder precision en benchmarks de codigo y terminal.
- Analisis de imagenes y documentos: al ser multimodal image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Agentes de terminal y automatizacion: las mejoras en Terminal-Bench 2.1 lo hacen adecuado para agentes que ejecutan comandos y resuelven tareas de sistema.
- Generacion de codigo asistida: con mejoras en LiveCodeBench, puede integrarse en pipelines de desarrollo para autocompletado, revision o generacion de pruebas.
- Servicio multilingue en ingles y chino: atiende consultas en ambos idiomas con un unico checkpoint, util para productos con base de usuarios en Asia y mercados anglosajones.
- Investigacion en cuantizacion: el artefacto incluye scripts de validacion, SHA256SUMS y telemetria SQNR, lo que lo convierte en referencia reproducible para estudiar cuantizacion NVFP4 en MoE.

## Benchmarks y rendimiento

Los unicos datos de rendimiento proporcionados son relativos al modelo base Qwen4-35B-A3B (no al checkpoint cuantizado):

| Metrica | Swift-Qwen4-35B-A3B vs Qwen4-35B-A3B |
|---|---|
| Tokens de pensamiento (mediana) | -54,2% |
| Tokens de pensamiento (media) | -48,2% |
| Terminal-Bench 2.1 | +7,0 pp |
| LiveCodeBench | +7,1 pp |
| SQNR medio de pesos (cuantizacion NVFP4) | 20,476 dB (min 20,41 dB) |
| RMSE de cuantizacion | ~9,47% |

No se han publicado resultados de benchmarks absolutos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 24,57 GiB de pesos residentes en GPU con la tabla PLE (19,07 GiB en FP8) descargada a RAM o SSD mediante `--engram-config '{"disk_offload":true}'` en vLLM.
- GPU recomendadas: RTX 5090 (32 GB) o A100 (40 GB) para una sola GPU; el modelo base en BF16 requeria ~67,69 GiB en GPU (96 GB o 2x48/80 GB).
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB gracias a la cuantizacion NVFP4 y el offload de la tabla PLE.
- Opciones de despliegue: vLLM (libreria declarada, con soporte compressed-tensors y NVFP4), con configuracion de offload de PLE.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | VRAM GPU | Formato |
|---|---|---|---|---|---|
| IteraCompute/Swift-Qwen4-35B-A3B-NVFP4 | 56,8B totales (3B activos) | No disponible | Apache-2.0 | 24,57 GiB | NVFP4 + FP8 PLE |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 56,8B totales (3B activos) | No disponible | Apache-2.0 | ~67,69 GiB | BF16 |
| IteraCompute/Swift-Qwen4-35B-A3B-MXFP4 | 56,8B totales (3B activos) | No disponible | Apache-2.0 | No disponible | MXFP4 |

La diferencia principal entre NVFP4 y MXFP4 es el esquema de microescalado: NVFP4 usa group_size=16 con escalas FP8-E4M3, mientras que MXFP4 emplea otro formato de bloque. No se dispone de datos de rendimiento comparativo entre ambas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce un error de reconstruccion de pesos con SQNR medio de 20,476 dB y RMSE de ~9,47%, lo que puede degradar tareas sensibles a precision numerica.
- Los subsistemas criticos (atencion lineal, atencion dispersa, routers, expertos compartidos, vision y MTP) se mantienen en BF16, pero los expertos enrutados si estan cuantizados.
- Requiere vLLM con soporte de compressed-tensors y NVFP4; no es directamente compatible con llama.cpp, Ollama o TGI segun la informacion disponible.
- El offload de la tabla PLE a RAM o SSD implica dependencia de ancho de banda de host y puede aumentar la latencia en comparacion con mantenerla en GPU.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni longitud de contexto maxima.
- El soporte de tool calling y function calling no se menciona explicitamente; conviene verificarlo antes de usarlo en pipelines de agentes.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base ukisai/Swift-Qwen4-35B-A3B.
- El recuento de parametros no esta verificado por la plataforma; no se deben inferir tamanos de pesos o VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Swift-Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante MXFP4: https://huggingface.co/IteraCompute/Swift-Qwen4-35B-A3B-MXFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
