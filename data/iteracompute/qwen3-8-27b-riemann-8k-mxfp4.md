# IteraCompute/Qwen3.8-27B-Riemann-8K-MXFP4

## Resumen

IteraCompute/Qwen3.8-27B-Riemann-8K-MXFP4 es una cuantizacion weight-only en formato OCP MXFP4 (perfil W4A16) generada por IteraCompute sobre el modelo multimodal WaltonFuture/Qwen3.8-27B-Riemann-8K, un modelo de 27B parametros orientado a razonamiento matematico y vision-lenguaje. El objetivo de la cuantizacion es reducir la huella de pesos de 50,96 GiB en BF16 a 17,68 GiB (-65,3 %), de modo que el modelo quepa en una unica GPU de 24 GB (RTX 4090) o en un Mac de 32 GB.

La cuantizacion emplea el formato `compressed-tensors` con 400 matrices lineales cuantizadas a MXFP4 (12,04 GiB empaquetados) y preserva 5,64 GiB de modulos sensibles en BF16/FP32 nativo: torre de vision, gates DeltaNet, embeddings, lm_head y normalizaciones. El modelo subyacente pertenece a la familia Qwen3.5/Qwen3.8 con licencia MIT y contexto de 8192 tokens (segun la configuracion de despliegue recomendada).

Es relevante ahora porque permite ejecutar localmente un modelo de razonamiento de 27B con capacidades de vision en hardware de consumo, algo que la version BF16 no permite, manteniendo protegidas las capas criticas para la fidelidad numerica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con DeltaNet gates y torre de vision) |
| Parametros totales | 27B (segun denominacion del modelo base; recuento no proporcionado) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor usado en `--max-model-len` en la guia de despliegue) |
| Tipos de cuantizacion | MXFP4 (W4A16, `compressed-tensors`), weight-only; modulos sensibles en BF16/FP32 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (4 shards, 17,68 GiB), `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B-Riemann-8K, con arquitectura Qwen3_5ForConditionalGeneration, orientada a razonamiento matematico y entrada imagen-texto. La model card menciona explicitamente gates DeltaNet (`in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`), lo que indica componentes de tipo linear attention/DeltaNet combinados con la atencion clasica en una arquitectura hibrida orientada a vision-lenguaje.

Esta cuantizacion no modifica los datos de entrenamiento del modelo base. IteraCompute aplico una cuantizacion arquitectura-consciente: 400 matrices lineales se comprimen a OCP MXFP4 (W4A16) y 5,64 GiB de modulos sensibles (model.visual.*, gates DeltaNet, embeddings, lm_head y normas) permanecen en BF16/FP32. La verificacion se realizo mediante SQNR de reconstruccion offline por tensor, con un valor medio de 18,956 dB, minimo de 18,25 dB y un RMSE equivalente del 11,28 %, ademas de comprobaciones de cero NaN/Inf y sumas SHA256.

## Capacidades

- Generacion de texto con modo de razonamiento (etiquetas think segun los tags `reasoning` y `math` del modelo base).
- Razonamiento matematico avanzado (el sufijo Riemann-8K apunta a entrenamiento/ajuste en matematicas).
- Capacidades de vision-lenguaje: procesamiento de imagen y texto combinados (pipeline `image-text-to-text`).
- Conversacion multi-turno (tag `conversational`).
- Multilingue limitado a ingles y chino.
- Compatible con endpoints OpenAI/Anthropic mediante la plataforma de IteraCompute, y con despliegue en vLLM usando `compressed-tensors`.
- No se documenta soporte explicito de tool calling ni function calling en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: resolucion de problemas y explicaciones paso a paso aprovechando el ajuste matematico (Riemann-8K) y el modo de razonamiento, con contexto de 8192 tokens suficiente para enunciados extensos.
- Analisis de documentos tecnicos con imagenes: extraccion y razonamiento sobre tablas, graficos y formulas en PDF o capturas, usando el soporte multimodal y la torre de vision preservada en BF16.
- Asistente de escritorio local con IteraBot: ejecucion en una RTX 4090 de 24 GB o Mac de 32 GB para tareas de codigo, matematicas y vision sin dependencia de API externa.
- Procesamiento de OCR y captura estructurada: convertir imagenes en texto estructurado y posteriormente aplicar razonamiento sobre el resultado en una misma cadena.
- Investigacion academica en castellano tecnicos en ingles/chino: analisis de papers en ingles o chino con formulas visuales, resumiendo y contrastando metodologias.
- Despliegue en vLLM para servicios por lotes: servir el modelo con `--max-model-len 8192` en una sola GPU de 24 GB, reduciendo coste frente a una instancia BF16.
- Evaluacion comparativa de cuantizaciones: uso del modelo como base para medir perdida de precision MXFP4 frente a BF16/NVFP4 en tareas de matematicas y vision.

## Benchmarks y rendimiento

La model card no declara resultados de benchmarks de tareas (model-index con lista de resultados vacia).

| Metrica | Valor |
|---|---|
| Tareas (MMLU, HumanEval, GSM8K, etc.) | no disponible |
| SQNR medio de reconstruccion de pesos | 18,956 dB |
| SQNR minimo | 18,25 dB |
| RMSE equivalente | 11,28 % |

## Requisitos de hardware

- VRAM minima para pesos: 17,68 GiB (18,98 GB); con activaciones y cache KV a 8192 tokens, aproximadamente 20-22 GB, orientado a una RTX 4090 de 24 GB.
- GPU objetivo declarada: 1x RTX 4090 de 24 GB o Mac de 32 GB (memoria unificada).
- Opcion sin GPU: API en iteracompute.com.
- Despliegue soportado: vLLM con `compressed-tensors` (comando de la model card: `vllm serve IteraCompute/Qwen3.8-27B-Riemann-8K-MXFP4 --dtype auto --max-model-len 8192`).
- Llama.cpp, Ollama y TGI no se mencionan para este formato MXFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos de rendimiento del modelo base ni de esta cuantizacion, por lo que la comparativa se limita a datos estructurales.

| Modelo | Parametros | Contexto | Precision | Huella de pesos | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-Riemann-8K-MXFP4 | 27B | 8192 | MXFP4 W4A16 + BF16 selectivo | 17,68 GiB | MIT |
| Qwen3.8-27B-Riemann-8K (BF16) | 27B | no disponible | BF16 | 50,96 GiB | MIT |
| Qwen3.8-27B-Riemann-8K-NVFP4 (IteraCompute) | 27B | no disponible | NVFP4 | no disponible | MIT |

## Limitaciones y advertencias

- Solo se han evaluado metricas de reconstruccion de pesos (SQNR); no hay evaluacion de precision en tareas cognitivas (matematicas, vision). La propia model card advierte de ejecutar evaluacion downstream antes de produccion.
- Riesgo de degradacion adicional en tareas sensibles a precision numerica (matematicas de alto nivel) por la cuantizacion a 4 bits en 400 matrices lineales.
- Riesgo de alucinacion habitual en modelos de razonamiento, no cuantificado.
- Cobertura linguistica limitada a ingles y chino; no hay soporte documentado de castellano.
- Ventana de contexto maxima documentada de 8192 tokens; no se debe exceder en despliegue.
- Compatibilidad restringida: el formato `compressed-tensors` MXFP4 requiere versiones recientes de vLLM/transformers; no funciona con llama.cpp ni Ollama de forma directa.
- La licencia MIT se hereda del modelo base; no se imponen restricciones de uso comercial adicionales segun la documentacion disponible.
- Los servicios API de IteraCompute aplican una tarifa de servicio de pago del 8 % no reembolsable en canales externos, segun sus terminos.
- El recuento de parametros "27B" proviene de la denominacion del modelo, no de un recuento verificado por IteraCompute.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3.8-27B-Riemann-8K-MXFP4
- Modelo base: https://huggingface.co/WaltonFuture/Qwen3.8-27B-Riemann-8K
- Revision fijada del modelo base: 22952f157a4a7ebbf05c66886be5cde1b8243e7c
- Edicion NVFP4: https://huggingface.co/IteraCompute/Qwen3.8-27B-Riemann-8K-NVFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- IteraBot: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
