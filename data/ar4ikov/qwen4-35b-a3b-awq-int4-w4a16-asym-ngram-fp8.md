# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-ngram-FP8

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-ngram-FP8 es una cuantizacion de solo pesos en INT4 (W4A16) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Ar4ikov. Emplea la tecnica AWQ con esquema asimetrico (con zero-points) y grupo de 128, guardada en el formato `pack-quantized` de `compressed-tensors`, que vLLM soporta de forma nativa. El checkpoint resultante ocupa 45,5 GB en disco frente a los 113,7 GB del modelo base en BF16.

El modelo base es un Mixture-of-Experts (MoE) con arquitectura híbrida: capas de atencion lineal Gated DeltaNet combinadas con atencion completa y un indice QSA, ademas de un codificador de vision y una cabeza MTP para decodificacion especulativa. Una particularidad notable es la tabla de lookup n-gram PLE de aproximadamente 20.000 millones de parametros, que vLLM mantiene en RAM de host en lugar de VRAM. La parte residente en GPU ronda los 25 GB.

La relevancia de esta ficha radica en que permite desplegar un modelo de 56.800 millones de parametros totales (con aproximadamente 3.000 millones activos por token) en hardware de consumo o en GPUs de 24 GB, manteniendo intactas las capacidades del modelo original. La cuantizacion solo afecta a los expertos enrutados, dejando en BF16 la atencion, los expertos compartidos, el enrutador, la vision y la cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet (atencion lineal), atencion completa con indice QSA, vision encoder y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 asimetrico grupo 128 en expertos enrutados; FP8 e4m3 en tabla n-gram PLE; BF16 en el resto |
| Idiomas soportados | Ingles, ruso, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con `compressed-tensors` pack-quantized (`*.weight_packed` int32) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion lineal Gated DeltaNet con capas de atencion completa, e incorpora un indice QSA para la seleccion de atencion. Los bloques MoE se alimentan mediante hyper-connections: cuatro flujos residuales mezclados con pesos sigmoideos dependientes de los datos, lo que elimina la arista directa `norm → experts` que normalmente aprovecha AWQ para plegar escalas. Por ello, esta cuantizacion aplica AWQ sobre la arista lineal interna de cada experto enrutado (`experts.{i}.up_proj → experts.{i}.down_proj`), con 10.240 mapeos, usando `duo_scaling=True` y `n_grid=20`.

La receta emplea llm-compressor (main, 0.15.1.dev), transformers 5.26.0 y compressed-tensors 0.20.2a. La calibracion usa 256 muestras de `HuggingFaceH4/ultrachat_200k` (train_sft, semilla 42), renderizadas con la plantilla de chat del modelo y truncadas a 1024 tokens (227.782 tokens en total). Los expertos se calibran solo con los tokens que realmente se enrutan hacia ellos (`moe_calibrate_all_experts=False`); aquellos sin tokens de calibracion recurren a RTN simple. El proceso se ejecuto en 2× RTX 3090 (24 GB) con 125 GB de RAM, con onloading capa a capa y offload a disco; la tabla n-gram se sirvio mediante mmap de los safetensors originales sin cargarse en RAM ni VRAM.

Solo se cuantizan los expertos enrutados (40 capas × 256 × gate/up/down_proj). Permanecen en BF16 la atencion Gated DeltaNet, la atencion completa con indice QSA, el experto compartido, el enrutador, las hyper-connections, las normas, `embed_tokens`, `lm_head`, el codificador de vision (27 bloques mas merger) y la cabeza MTP de una capa. La tabla PLE n-gram (128 shards de 160M × 128) se toma byte a byte de la version oficial FP8 de Qwen.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto conversacional.
- Procesamiento de imagen y texto (`image-text-to-text`): incluye codificador de vision de 27 bloques mas merger en BF16.
- Generacion de codigo y matematicas, heredadas del modelo base.
- Soporte multilingue en ingles, ruso y chino.
- Decodificacion especulativa mediante la cabeza MTP de una capa, copiada sin cambios.
- Capacidad de razonamiento por pasos y agentes, segun el modelo base (no detallado en la model card de esta cuantizacion).
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: con aproximadamente 25 GB de pesos residentes en GPU y la tabla n-gram en RAM de host (unos 20,5 GB), puede ejecutarse en configuraciones de 24 GB con offload parcial o en GPUs de 32-48 GB, acercando un MoE de 56.800 millones de parametros a entornos de investigacion con hardware limitado.
- Asistentes multimodales: al conservar el codificador de vision en BF16, permite tareas de image-text-to-text como descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de documentos escaneados.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD mediante vLLM con API compatible con OpenAI, aprovechando la cabeza MTP para decodificacion especulativa y reducir latencia.
- Atencion al cliente automatizada: el modelo soporta conversaciones multi-turno en ingles, ruso y chino, adecuado para soporte en esas tres lenguas con un unico despliegue.
- Procesamiento de documentos multilingues: combinacion de vision y capacidades linguisticas para clasificar, resumir o extraer datos de documentos en los idiomas soportados.
- Investigacion sobre cuantizacion: el repositorio incluye `recipe.yaml` reproducible y variantes con tabla n-gram en FP8 o BF16, lo que lo convierte en material de referencia para estudiar el impacto de la cuantizacion W4A16 asimetrica en arquitecturas MoE con hyper-connections.
- Prototipado de agentes: la cabeza MTP y el soporte de vLLM permiten construir flujos de razonamiento multi-paso con latencia reducida en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base Qwen/Qwen4-35B-A3B para benchmarks, uso previsto y limitaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 25 GB para la parte residente en GPU (expertos INT4 + atencion/DeltaNet/expertos compartidos/vision/MTP/embeddings en BF16).
- RAM de host: aproximadamente 20,5 GB adicionales para la tabla n-gram PLE en FP8 (unos 41 GB en la variante BF16).
- GPU recomendadas: A100 40/80 GB, H100, L40S, o configuraciones multi-GPU. En consumer, RTX 3090/4090 (24 GB) requieren offload parcial o cuantizacion adicional; GPUs de 32-48 GB (RTX 5090, A6000) son mas holgadas.
- Despliegue: vLLM es el runtime recomendado (imagen `vllm/vllm-openai:qwen4` o vLLM `main`; la release 0.34 no mapea aun `Qwen4MoeForConditionalGeneration`). `transformers` plano no aplica la escala FP8 a la tabla PLE, por lo que en ese caso debe usarse la variante BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B AWQ INT4) | 56,8 B | ~3 B | No disponible | Apache 2.0 | Safetensors compressed-tensors |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8 B | ~3 B | No disponible | Apache 2.0 | Safetensors BF16 |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8 B | ~3 B | No disponible | Apache 2.0 | Safetensors FP8 |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16 | 56,8 B | ~3 B | No disponible | Apache 2.0 | Safetensors, tabla n-gram BF16 |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La diferencia principal entre variantes es el tamano en disco (45,5 GB con tabla FP8 frente a 66,0 GB con tabla BF16) y la RAM de host necesaria para la tabla n-gram (20,5 GB frente a 41 GB).

## Limitaciones y advertencias

- La cuantizacion INT4 introduce perdida de precision respecto al modelo base; los expertos sin tokens de calibracion usan RTN, lo que puede degradar su calidad.
- La tabla PLE en FP8 requiere un runtime que respete `text_config.ple_embedding_dtype = "float8_e4m3fn"`; `transformers` plano la malinterpreta y produce resultados incorrectos. En ese caso debe usarse la variante BF16.
- vLLM release 0.34 no soporta la arquitectura `Qwen4MoeForConditionalGeneration`; es necesario vLLM `main` o la imagen oficial `qwen4`.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: solo se declaran ingles, ruso y chino; el contexto maximo no se especifica.
- Licencia Apache 2.0 permite uso comercial, pero las capacidades y limitaciones del modelo base deben consultarse en su model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria publica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-ngram-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante principal: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16
- Variante tabla BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16
- Version oficial FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta oficial de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
