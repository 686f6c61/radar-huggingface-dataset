# IteraCompute/o11y-1-flash-MXFP4

## Resumen

o11y-1-flash-MXFP4 es una cuantizacion en OCP MXFP4 del modelo multimodal grafanalabs/o11y-1-flash, un VLM de Grafana Labs orientado a observabilidad, SRE y DevOps. Lo publica IteraCompute, que aplica una cuantizacion de precision mixta de 4 bits manteniendo en BF16 nativo los modulos sensibles (encoder de vision, compuertas de estado Gated DeltaNet, embeddings, lm_head y tensores especulativos). El resultado es un checkpoint de 18,47 GiB frente a los 51,75 GiB en BF16, una reduccion del 64,3 % que permite servir el modelo en una unica GPU de 24 GB.

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration con 64 capas hibridas (48 Gated DeltaNet y 16 de atencion completa), 333 tensores de vision y 15 tensores `mtp.*` para decodificacion especulativa. La cuantizacion usa `compressed-tensors` con MXFP4 (`group_size=32`, escalas E8M0 seleccionadas por busqueda MSE de tres candidatos por bloque) sobre 400 proyecciones elegibles, con un SQNR medio de 18,957 dB (minimo 18,25 dB).

Es relevante porque combina un formato abierto y verificable (Apache-2.0, artefacto reproducible con SHA256SUMS y preflight estructural) con compatibilidad cruzada de hardware: Blackwell, Marlin en Hopper/Ampere y AMD ROCm. La model card no declara el numero de parametros totales ni la longitud de contexto, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal (Qwen3_5ForConditionalGeneration): 64 capas, 48 Gated DeltaNet + 16 de atencion completa; encoder de vision con 333 tensores |
| Parametros totales | No disponible (el recuento de parametros en Hugging Face no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OCP MXFP4 (`group_size=32`, escalas E8M0 con busqueda MSE), 400 proyecciones cuantizadas; BF16/FP32 nativo en encoder de vision, Gated DeltaNet, embeddings, lm_head, QK-Norms, RMSNorms y tensores `mtp.*` |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 1.599 tensores; 18,47 GiB) |

## Arquitectura y entrenamiento

El modelo base es un VLM de Grafana Labs con arquitectura hibrida: 48 capas de Gated DeltaNet (atencion lineal con compuertas de estado) combinadas con 16 capas de atencion completa, mas un encoder de vision de 333 tensores y 15 tensores `mtp.*` para decodificacion especulativa. La cuantizacion de IteraCompute se aplica sobre 400 proyecciones elegibles (12,04 GiB) y preserva 6,43 GiB de modulos en BF16/FP32 nativo: todas las capas `model.visual.*`, las 48 compuertas de estado Gated DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), los 15 tensores `mtp.*`, los 248K de `embed_tokens`, `lm_head`, QK-Norms y todas las RMSNorms.

El proceso de cuantizacion es reproducible: parte del commit fijado `fa9d1604b16a9f6bbbca0604132d75925a3a186c`, usa cuantizacion en streaming, incluye `scripts/validate_artifact.py` como preflight estructural y publica `SHA256SUMS` y `quantization-run.json`. La seleccion de escalas E8M0 se hace por busqueda MSE de tres candidatos por bloque, con un RMSE aproximado del 11,28 %. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Inspeccion de paneles de Grafana, trazas y graficas de metricas, gracias al encoder de vision preservado integramente en BF16.
- Razonamiento orientado a observabilidad, SRE y DevOps (etiquetas del modelo: observability, sre, devops).
- Decodificacion especulativa mediante los 15 tensores `mtp.*` preservados en precision nativa.
- Capacidades multilingues: ingles, chino y multilingue.
- Conversacional multi-turno (pipeline `conversational`).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Analisis de paneles de Grafana: el modelo puede recibir capturas de dashboards y generar explicaciones de anomalias o resumenes de estado, ya que el encoder de vision se mantiene en BF16 sin perdida de fidelidad.
- Asistente de SRE en guardias: interpretacion de graficas de metricas y trazas junto a texto de alertas para proponer hipotesis de causa raiz, con despliegue en una sola GPU de 24 GB.
- Triaje de incidentes en produccion: combinacion de imagenes de dashboards con descripciones textuales de sintomas para generar resumenes estructurados de incidentes.
- Revision de configuraciones y pipelines DevOps: generacion y explicacion de manifiestos, consultas de metricas y definiciones de alertas, con soporte multilingue para equipos en ingles y chino.
- Documentacion tecnica de observabilidad: redaccion de runbooks y post-mortems a partir de capturas de trazas y metricas.
- Despliegue en entornos con hardware heterogeneo: al ser MXFP4 con soporte Marlin y ROCm, permite servir el mismo checkpoint en GPUs NVIDIA Blackwell, Hopper/Ampere y AMD, util en flotas mixtas.
- Prototipado en estacion de trabajo: el checkpoint de 18,47 GiB cabe en una RTX 5090 o similar de 24 GB, lo que facilita evaluacion local antes de escalar.

## Benchmarks y rendimiento

La informacion disponible solo incluye metricas de fidelidad de cuantizacion, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 18,47 GiB (19,83 GB) |
| Reduccion frente a BF16 | -64,3 % (desde 51,75 GiB) |
| SQNR medio (lineal) | 18,957 dB |
| SQNR minimo | 18,25 dB |
| RMSE aproximado | 11,28 % |
| Proyecciones cuantizadas | 400 |
| Tensores totales | 1.599 en 5 shards |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 18,47 GiB; con overhead de activaciones y cache KV, la model card indica que cabe en 1 GPU de 24 GB.
- GPU recomendadas: Blackwell (RTX 5090, PRO 6000, B200), Hopper/Ampere via Marlin y AMD ROCm.
- Cabe en GPU consumer: si, en GPUs de 24 GB o superiores (RTX 5090; la model card cita tambien RTX 4090 y L4 para la variante NVFP4).
- Opciones de despliegue: vLLM (libreria declarada), con soporte Marlin y ROCm; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | SQNR medio | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| grafanalabs/o11y-1-flash (BF16) | 51,75 GiB | BF16 | Referencia | 1x 80 GB A100/H100 o 2x 32-48 GB | Apache-2.0 |
| IteraCompute/o11y-1-flash-NVFP4 | 19,18 GiB (-62,9 %) | NVFP4 (`group_size=16`, escalas FP8-E4M3) | 20,461 dB | 1x 24-32 GB RTX 5090 / 4090 / L4 | Apache-2.0 |
| IteraCompute/o11y-1-flash-MXFP4 | 18,47 GiB (-64,3 %) | OCP MXFP4 (`group_size=32`, escalas E8M0) | 18,957 dB | 1x 24 GB (Blackwell, Marlin, AMD ROCm) | Apache-2.0 |

La variante NVFP4 ofrece mayor fidelidad (20,461 dB frente a 18,957 dB) a cambio de un checkpoint ligeramente mayor y menor versatilidad de hardware; MXFP4 prioriza ahorro de VRAM y compatibilidad entre fabricantes.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad en pesos: SQNR medio de 18,957 dB y minimo de 18,25 dB, inferior al de la variante NVFP4 (20,461 dB); puede degradar tareas sensibles a precision numerica.
- El recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- No se dispone de benchmarks de tareas publicados, por lo que el impacto de la cuantizacion en calidad de respuesta no esta medido.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Idiomas: soporte declarado de ingles, chino y multilingue, sin evaluacion publicada por idioma.
- Riesgo de alucinacion inherente a modelos generativos, especialmente en interpretacion de imagenes de dashboards; se recomienda verificacion humana en contextos de guardia.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base grafanalabs/o11y-1-flash.
- El despliegue esta orientado a vLLM con kernels Marlin/ROCm; otros runtimes no estan documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/o11y-1-flash-MXFP4
- Modelo base: https://huggingface.co/grafanalabs/o11y-1-flash
- Variante NVFP4: https://huggingface.co/IteraCompute/o11y-1-flash-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
