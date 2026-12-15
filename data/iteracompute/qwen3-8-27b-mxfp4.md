# IteraCompute/Qwen3.8-27B-MXFP4

## Resumen

IteraCompute/Qwen3.8-27B-MXFP4 es una version cuantizada en formato OCP MXFP4 (W4A16, group_size=32, escalas E8M0) del modelo multimodal Qwen/Qwen3.8-27B, publicado por IteraCompute bajo licencia Apache-2.0. El checkpoint reduce el peso del modelo base de 51,75 GiB en BF16 a 18,47 GiB (-64,3%), lo que permite desplegar un modelo de 27.000 millones de parametros y 64 capas en una unica GPU de 24 GB (RTX 4090, RTX 3090, A10G, L4 via Marlin, Blackwell RTX 5090 o AMD ROCm).

La cuantizacion se aplica a 400 matrices lineales densas del bloque LLM, mientras que se preservan en BF16 nativo todos los tensores del codificador de vision (297 tensores), los parametros de las puertas y convoluciones del mecanismo Gated DeltaNet (48 tensores), los embeddings, el lm_head, las normalizaciones y todos los tensores de decodificacion especulativa MTP. El modelo conserva asi el pipeline image-text-to-text y las capacidades de razonamiento del modelo base, con una fidelidad de cuantizacion medida de 18,957 dB de SQNR medio (minimo 18,25 dB).

Su relevancia actual radica en que ofrece una via de despliegue estandarizada y abierta (compressed-tensors, compatible con vLLM) para modelos multimodales de gran tamano en hardware de consumo o de gama profesional, sin depender de formatos propietarios. El pipeline de cuantizacion, los scripts de verificacion estructural y los hashes SHA256 son publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal Gated DeltaNet y capas de atencion estandar; multimodal (image-text-to-text); clase Qwen3_5ForConditionalGeneration, 64 capas |
| Parametros totales | 27B (segun nombre del modelo base; recuento no verificado en la informacion disponible) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OCP MXFP4 (E8M0 MSE, W4A16, group_size=32) para 400 matrices lineales; BF16 nativo para vision, DeltaNet, embeddings, lm_head, norms y MTP |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (5 shards, 1.599 tensores, 18,47 GiB), libreria vllm, formato compressed-tensors |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B emplea una arquitectura hibrida de 64 capas que combina atencion lineal recurrente Gated DeltaNet con capas de atencion estandar, e integra un codificador de vision para tareas image-text-to-text. Ademas incluye tensores MTP (multi-token prediction) para decodificacion especulativa. IteraCompute no ha reentrenado el modelo: parte del commit fijado 37561816e66b5b9153b1b64c10968c18c1e6f4a0 del modelo base y aplica una cuantizacion post-entrenamiento.

La cuantizacion usa busqueda de escalas MSE por bloque (E8M0, group_size=32) sobre las 400 matrices lineales densas del LLM, con un error RMSE aproximado del 11,28% y un SQNR medio de 18,957 dB. Los subsistemas sensibles se mantienen en BF16 byte a byte: los 297 tensores del codificador de vision, los 48 parametros de decaimiento y convolucion de Gated DeltaNet (linear_attn.in_proj_a, in_proj_b, A_log, dt_bias, conv1d), embed_tokens, lm_head, todas las normalizaciones y todos los tensores mtp.*. El checkpoint ocupa 12,04 GiB en capas cuantizadas y 6,43 GiB en tensores BF16 preservados. No se dispone de datos sobre el dataset de entrenamiento original, el numero de tokens ni si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): el pipeline declarado es image-text-to-text y el codificador de vision se conserva en BF16 nativo.
- Razonamiento (tag "reasoning" en el modelo) y conversacion multiturno (tag "conversational").
- Procesamiento de imagenes: OCR, interpretacion de graficos y razonamiento sobre interfaces graficas, segun el autor, gracias a la preservacion integra del codificador de vision.
- Contexto largo estable: las puertas y convoluciones de Gated DeltaNet se mantienen en BF16 para preservar la estabilidad en secuencias largas.
- Decodificacion especulativa mediante tensores MTP preservados en BF16.
- Capacidades multilingues: ingles, chino y multilingue.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Despliegue en una unica GPU de 24 GB: el checkpoint de 18,47 GiB cabe en RTX 4090, RTX 3090, A10G o L4 mediante Marlin, lo que permite servir un modelo multimodal de 27B en estaciones de trabajo o nodos de gama profesional sin GPU de 80 GB.
- Analisis de documentos con OCR y graficos: el codificador de vision en BF16 nativo permite extraer texto de imagenes, interpretar tablas y razonar sobre graficos en pipelines de digitalizacion documental.
- Asistencia conversacional multimodal: el pipeline image-text-to-text y el tag conversational permiten construir asistentes que reciben imagenes y texto en conversaciones multiturno.
- Razonamiento sobre capturas de interfaz: el autor destaca el razonamiento sobre GUI; el modelo puede usarse para automatizar tareas de inspeccion de pantallas y generacion de pasos de accion.
- Inferencia con decodificacion especulativa: los tensores MTP preservados permiten acelerar la generacion en vLLM mediante multi-token prediction.
- Evaluacion y desarrollo en entornos AMD ROCm: al ser un formato OCP MXFP4 estandar y compatible con ROCm, sirve para probar modelos multimodales de gran tamano en hardware AMD.
- Investigacion sobre cuantizacion: el pipeline abierto, los scripts de validacion y los hashes SHA256 permiten reproducir y auditar el proceso de cuantizacion MXFP4 sobre un modelo hibrido con atencion lineal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (capas lineales) | 18,957 dB |
| SQNR minimo | 18,25 dB |
| RMSE de cuantizacion | ~11,28% |
| Reduccion de tamano vs BF16 | -64,3% (51,75 GiB a 18,47 GiB) |

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 18,47 GiB (19,83 GB); con overhead de activaciones y KV cache, el autor indica que cabe en una GPU de 24 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A10G y L4 mediante Marlin; Blackwell RTX 5090; AMD ROCm. El modelo base en BF16 requiere 1x 80 GB (A100/H100) o 2x 48 GB.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 de 24 GB, y en RTX 5090.
- Opciones de despliegue: vLLM (libreria declarada, backend Marlin para W4A16); no se documentan otras opciones como llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponible.
- Alternativa NVFP4: IteraCompute publica una build hermana NVFP4 de 16,69 GiB orientada a tensor cores FP4 nativos de Blackwell (RTX 5090/B200).

## Comparativa con modelos similares

| Modelo | Tamano en disco | Reduccion vs BF16 | Formato | GPU objetivo | Licencia |
|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (BF16) | 51,75 GiB | Referencia | BF16 | 1x 80 GB A100/H100 o 2x 48 GB | Apache-2.0 |
| IteraCompute/Qwen3.8-27B-NVFP4 | 16,69 GiB | -67,8% | ModelOpt NVFP4 | 1x 24-32 GB NVIDIA Blackwell (RTX 5090) | Apache-2.0 |
| IteraCompute/Qwen3.8-27B-MXFP4 | 18,47 GiB | -64,3% | OCP MXFP4 (compressed-tensors) | 1x 24 GB (RTX 4090, A100, Blackwell, AMD ROCm) | Apache-2.0 |

La diferencia clave entre las dos builds cuantizadas es la portabilidad: MXFP4 es un formato abierto compatible con Marlin en NVIDIA y con ROCm en AMD, mientras que NVFP4 esta orientado a tensor cores FP4 nativos de Blackwell. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A16 introduce perdida de precision en las 400 matrices lineales del LLM (SQNR medio 18,957 dB, RMSE ~11,28%); no hay benchmarks publicados que cuantifiquen el impacto en tareas downstream.
- El recuento de parametros de 27B procede del nombre del modelo base y no esta verificado en la informacion proporcionada.
- La longitud de contexto no se especifica; aunque las puertas de DeltaNet se preservan en BF16 para estabilidad en contexto largo, no hay cifra publicada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son inherentes al modelo base Qwen3.8-27B.
- Cobertura idiomatica declarada limitada a ingles, chino y multilingue generico; no hay evaluacion por idioma.
- El despliegue documentado se limita a vLLM con backend Marlin; otros runtimes (llama.cpp, Ollama, TGI) no estan verificados.
- La build NVFP4 hermana es mas pequena (16,69 GiB) pero requiere hardware Blackwell para aprovechar tensor cores FP4; en GPUs no Blackwell, MXFP4 es la opcion recomendada por el autor.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3.8-27B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Qwen3.8-27B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build hermana NVFP4: https://huggingface.co/IteraCompute/Qwen3.8-27B-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pipeline de cuantizacion (GitHub): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
