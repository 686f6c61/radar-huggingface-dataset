# intel-ai/Hy4-MXFP4-AutoRound

## Resumen

Hy4-MXFP4-AutoRound es una version cuantizada en MXFP4 (W4A4, group_size 32) del modelo multimodal tencent/Hy4, generada por Intel mediante su herramienta AutoRound con cuantizacion RTN (round-to-nearest). El modelo resultante conserva la arquitectura original de tencent/Hy4 —un transformer MoE multimodal con torre de vision, decodificador especulativo DFly2 y capas MTP— pero reduce el peso de los modulos lineales mas costosos a 4 bits, manteniendo en BF16 o F32 los componentes sensibles a la precision.

La relevancia de esta ficha radica en que demuestra el flujo de cuantizacion de un modelo MoE de gran escala con un conjunto de modulos cuantizados identico, modulo a modulo, al checkpoint oficial tencent/Hy4-FP8. El checkpoint pesa 428,6 GB en el repositorio y cuantiza 59.338 modulos lineales (aproximadamente el 98,5 % de los parametros), lo que permite servir el modelo en hardware con menor huella de memoria que la version BF16.

El modelo se distribuye bajo la licencia tencent-hy-license del modelo base y esta pensado para despliegue con vLLM y kernels FlashInfer, no para inferencia en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (hy_v4_vl) con torre de vision, decodificador especulativo DFly2 y capas MTP |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (W4A4, group_size 32) con activaciones dinamicas MXFP4; modulos restantes en BF16 y F32 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors (compressed-tensors, formato llm_compressor) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4 es un transformer de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto. La cuantizacion MXFP4 se aplica a las proyecciones de los expertos enrutados de las capas MoE, a las proyecciones de salida de atencion y de puerta (`o_proj`, `linear_gate`) de las capas MoE, y a las proyecciones del drafter DFly2 (atencion, MLP y correccion de estado oculto). En total, 59.338 modulos lineales, aproximadamente el 98,5 % de los parametros.

Se mantienen en BF16 la torre de vision, los embeddings de tokens, `lm_head`, la MLP densa y la atencion de la capa 0, las proyecciones de los expertos compartidos, el router MoE, las proyecciones latentes de atencion (`q_a_proj`, `q_b_proj`, `kv_a_proj_with_mqa`, `kv_b_proj`), las proyecciones del indexer, la cabeza de confianza de DFly2, las capas de fusion MTP y las normalizaciones. En F32 se conservan los parametros nativos de hyper-connection, el sink aprendible y la correccion del router. La KV cache no esta cuantizada en el checkpoint.

La cuantizacion se genero con AutoRound 0.18.0 en modo `--model_free` y esquema MXFP4, partiendo de tencent/Hy4 en BF16. El conjunto de modulos ignorados se expresa como 1.376 modulos BF16 en forma de regex compacta. El checkpoint exportado requiere una reparacion de configuracion HYV4VL (regex de targets e ignore que cubran tanto `language_model.model.*` / `visual.*` como los nombres originales) antes de servirse, ya que el `config.json` publicado almacena la configuracion cruda de AutoRound.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas imagen-texto (`image-text-to-text`).
- Soporte de tool calling y function calling, con parser dedicado `hy_v4` en vLLM (`--enable-auto-tool-choice`, `--tool-call-parser hy_v4`).
- Modo de razonamiento con parser especifico (`--reasoning-parser hy_v4`), que interpreta las etiquetas think del modelo.
- Capacidad de decodificacion especulativa mediante el drafter DFly2 incluido en el checkpoint (aunque el despliegue reportado con vLLM no la activa).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de video: el despliegue de referencia lo desactiva explicitamente (`"video":0`), por lo que la capacidad de video no esta validada en esta configuracion.

## Casos de uso

- Razonamiento visual sobre problemas de matematicas y fisica: el modelo puede resolver problemas tipo MMMU-Pro a partir de imagenes con enunciados cientificos, usando el modo de razonamiento y la ventana de generacion larga (hasta 16.384 tokens en la evaluacion reportada).
- Asistentes tecnicos con acceso a herramientas: gracias al soporte de tool calling y al parser `hy_v4`, puede integrarse en agentes que consulten APIs o ejecuten funciones en pipelines de automatizacion.
- Analisis de documentacion tecnica con imagenes: extraccion y razonamiento sobre diagramas, graficas o capturas en flujos de soporte interno.
- Evaluacion de calidad de modelos cuantizados: este checkpoint sirve como referencia para medir el impacto de MXFP4 frente a BF16 y FP8 en un MoE multimodal de gran escala.
- Despliegue en infraestructura con memoria limitada: al reducir el peso de los expertos enrutados a 4 bits, permite servir el modelo en nodos con menos VRAM que la version BF16, siempre que se disponga de vLLM con soporte compressed-tensors MXFP4 y CUDA 13.
- Investigacion en decodificacion especulativa: el checkpoint incluye el drafter DFly2, lo que permite experimentar con aceleracion de inferencia en entornos de investigacion.
- Generacion multimodal en entornos controlados: con una unica imagen por prompt (`--limit-mm-per-prompt '{"image":1,"video":0}'`), es adecuado para tareas de pregunta-respuesta sobre una imagen.

## Benchmarks y rendimiento

| Benchmark | MXFP4 |
|---|---:|
| MMMU-Pro Math (parcial, 7/10 completados) | 100,00 |
| MMMU-Pro Physics (parcial, 7/10 completados) | 100,00 |
| MMMU-Pro Overall (parcial, 14/20 completados) | 100,00 |

Estos resultados provienen de una prueba de humo interrumpida de EvalScope 1.14.0 (formato vision de MMMU-Pro, subconjuntos Math y Physics, limite 10 por subconjunto, 20 en total; temperatura 0,9, top_p 1,0, max_tokens 16.384). El servicio se detuvo tras 14 predicciones; las puntuaciones son porcentajes de acierto verificados offline solo sobre las muestras completadas (7/7 Math, 7/7 Physics, 14/14 overall). No se genero informe de EvalScope, no se ejecutaron las 6 predicciones restantes de cola larga ni AIME 2026, y el resultado parcial no es directamente comparable con una ejecucion completa de 20 muestras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 428,6 GB, pero el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada; el despliegue de referencia usa vLLM con kernels FlashInfer y CUDA 13, lo que apunta a GPUs de centro de datos (A100, H100 o superiores), aunque no se especifica modelo concreto.
- GPU de consumo: no se indica compatibilidad con RTX 4090 ni con GPUs consumer.
- Opciones de despliegue: vLLM (build con `HYV4VLForConditionalGeneration` y soporte compressed-tensors MXFP4), con `flashinfer-python==0.7.6.post1` y `transformers==5.26.0`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa DFly2 no esta habilitada en el despliegue reportado.
- Variables de entorno requeridas en el despliegue de referencia: `NCCL_NVLS_ENABLE=0`, `VLLM_ALLREDUCE_USE_FLASHINFER=0`, `VLLM_ALLREDUCE_USE_SYMM_MEM=0`, `VLLM_ALLREDUCE_USE_FLASHINFER_PCIE_IPC=0`, `VLLM_USE_BREAKABLE_CUDAGRAPH=0`, ademas de `CUDA_HOME` apuntando a CUDA 13.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-MXFP4-AutoRound | no disponible | no disponible | MXFP4 (W4A4) | tencent-hy-license | Hugging Face (intel-ai) |
| tencent/Hy4-FP8 | no disponible | no disponible | FP8 | tencent-hy-license | Hugging Face (tencent) |
| tencent/Hy4 (BF16) | no disponible | no disponible | BF16 | tencent-hy-license | Hugging Face (tencent) |

La comparativa se limita a las variantes del mismo modelo base, ya que no se proporcionan datos de modelos alternativos de la misma categoria. El checkpoint MXFP4 replica la seleccion de modulos del checkpoint oficial FP8, por lo que la diferencia principal entre ambos es el esquema de cuantizacion: MXFP4 con activaciones dinamicas frente a FP8.

## Limitaciones y advertencias

- Los pesos MXFP4 con activaciones dinamicas MXFP4 son la principal fuente de error de cuantizacion; los expertos enrutados concentran la mayor parte de los parametros cuantizados.
- El modelo puede producir salidas factualmente incorrectas y no debe usarse como fuente de informacion precisa.
- Por las limitaciones del modelo preentrenado y de los datasets de ajuste, puede generar contenido soez, sesgado u ofensivo; se recomienda realizar pruebas de seguridad antes de desplegar cualquier aplicacion.
- El `config.json` publicado usa la configuracion cruda de AutoRound (`targets: ["Linear"]` e ignore sin prefijos); es obligatorio aplicar la reparacion de namespace HYV4VL (5 regex de targets y 11 regex de ignore) antes de servir con vLLM.
- El despliegue requiere un build especifico de vLLM con `HYV4VLForConditionalGeneration`, soporte compressed-tensors MXFP4 y CUDA 13 via `CUDA_HOME` para usar kernels FlashInfer.
- La decodificacion especulativa DFly2 no esta habilitada en el despliegue reportado; el checkpoint puede servirse sin ella.
- La licencia tencent-hy-license no constituye asesoramiento legal; se recomienda consultar a un abogado antes de un uso comercial.
- La evaluacion publicada es parcial (14 de 20 muestras) y no comparable con una ejecucion completa.
- Idiomas soportados y longitud de contexto no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/Hy4-MXFP4-AutoRound
- Modelo base: https://huggingface.co/tencent/Hy4
- Checkpoint FP8 de referencia: https://huggingface.co/tencent/Hy4-FP8
- Licencia: https://huggingface.co/tencent/Hy4/blob/main/LICENSE
- AutoRound (repositorio): https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper de AutoRound: https://arxiv.org/abs/2309.05516
