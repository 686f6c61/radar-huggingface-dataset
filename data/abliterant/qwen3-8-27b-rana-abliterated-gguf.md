# abliterant/Qwen3.8-27B-RANA-abliterated-GGUF

## Resumen

Qwen3.8-27B-RANA-abliterated-GGUF es el paquete de cuantizaciones en formato GGUF del modelo Qwen3.8-27B-RANA-abliterated, una variante del Qwen/Qwen3.8-27B de Qwen a la que el autor (abliterant) ha aplicado una tecnica de "abliteration" o eliminacion de la direccion de rechazo (refusal-direction ablation). El resultado es un modelo multimodal de 27B de parametros que, a diferencia del checkpoint original, no aplica la alineacion de seguridad de Qwen y, por tanto, genera contenido que el modelo base rechazaria.

El repositorio incluye 15 cuantizaciones (desde Q8_0, 28,60 GB, hasta IQ2_M, 10,00 GB) mas una referencia BF16 dividida en ficheros, y expone por separado el proyector de vision (`mmproj-*`) y la cabeza de decodificacion especulativa MTP (`mtp-*`), siguiendo el mismo esquema que ggml-org/Qwen3.8-27B-GGUF. Esta pensado para ejecutarse con llama.cpp y aplicaciones compatibles, con un contexto nativo declarado de 262k tokens (aunque el ejemplo de servido registrado usa 32.768 tokens como limite validado en GGUF).

Su relevancia actual es doble: por un lado, es una referencia practica de cuantizacion con matrices de importancia (imatrix) de un modelo multimodal de 27B; por otro, es un modelo de investigacion explicitamente orientado a red-teaming, interpretabilidad y evaluacion de robustez del comportamiento de rechazo, no a uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language, pipeline `image-text-to-text` con proyector `mmproj`) |
| Parametros totales | 26.895.998.464 (dato de metadatos del Hub) |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | Contexto nativo 262k tokens; ejemplo de servido validado con 32.768 tokens en GGUF |
| Tipos de cuantizacion | 15 cuantizaciones: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ3/Q3, IQ2/Q2 (hasta IQ2_M); referencia BF16 dividida; MTP en Q8_0; proyector de vision en BF16 |
| Idiomas soportados | No disponible (el campo de idiomas no aparece en los metadatos; el modelo base es Qwen3, multilingue) |
| Licencia | Apache-2.0 (heredada de Qwen) |
| Formato de pesos | GGUF (este repo); BF16 safetensors, FP8 y MLX en repos de la misma familia |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal basado en Qwen/Qwen3.8-27B, con un cabezal de vision separado (`mmproj-*`) que permite entrada de imagenes junto con texto (entrada image-text-to-text). Incluye una cabeza MTP (Multi-Token Prediction) util para decodificacion especulativa en llama.cpp mediante `--spec-type draft-mtp`. La alineacion por rechazo del checkpoint original de Qwen fue eliminada mediante abliteration sobre la direccion de rechazo, segun declara el autor en las notas de investigacion.

No se proporcionan en la informacion disponible datos concretos de entrenamiento: numero de tokens, composicion del dataset, ni si hubo pasos de RLHF o DPO adicionales tras la ablacion. El autor indica que la cuantizacion se realizo con matrices de importancia (imatrix) y que las pruebas de la release se hicieron con llama.cpp en el commit `4b1a27f` sobre GPU CUDA RTX PRO 6000 Blackwell. El detalle metodologico completo se remite a la model card del checkpoint BF16.

## Capacidades

- Generacion de texto en modo conversacional y modo pensamiento (thinking activado por defecto).
- Razonamiento de cadena larga: el autor indica que las peticiones tecnicas complejas pueden necesitar 20.000-50.000 tokens de razonamiento, por lo que conviene ampliar `-c`.
- Entrada multimodal imagen-texto mediante el proyector `mmproj-*` (vision-language).
- Decodificacion especulativa con cabeza MTP (`--spec-type draft-mtp`) para acelerar la generacion en llama.cpp.
- Capacidad de generar contenido que el modelo base rechaza, por la ablacion de la direccion de rechazo (orientado a investigacion de seguridad).
- Multilingue: no declarado en los metadatos de este repo, aunque el modelo base Qwen3 es multilingue.
- Tool calling / function calling y soporte de agentes: no se detalla en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de robustez: usar el modelo para generar respuestas ante prompts adversarios y medir tasas de rechazo y adherencia a politicas frente al checkpoint base con alineacion intacta.
- Investigacion de interpretabilidad: analizar la direccion de rechazo comparando activaciones del modelo ablacionado y del original, y validar tecnicas de edicion de pesos.
- Investigacion academica sobre seguridad de LLM: servir el modelo con llama.cpp (`llama-server`) para estudiar comportamientos no filtrados y documentar riesgos.
- Evaluacion de cuantizaciones con LLMs multimodales: el repositorio ofrece 15 cuantizaciones desde Q8_0 hasta IQ2_M con la metrica KLD por fichero, util para estudios de degradacion por cuantizacion en modelos con vision.
- Desarrollo de pipelines de vision-lenguaje en local: uso del proyector `mmproj` con llama.cpp para tareas de comprension de imagenes en entornos aislados y sin red.
- Benchmarking de decodificacion especulativa: comparar throughput con y sin `--spec-type draft-mtp` usando la cabeza MTP incluida, sobre hardware Blackwell o consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que se ejecutaron comprobaciones funcionales y de rechazo unicamente sobre la cuantizacion Q4_K_M, y remite el detalle de evaluacion a la model card del BF16.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: unos 28,60 GB en Q8_0; 10,00 GB en IQ2_M; Q4_K_M y Q5_K_M son las opciones habituales cuando la memoria es escasa (el fichero Q4_K_M descargado por defecto junto con `mmproj` BF16 y MTP Q8_0).
- Recomendadas: RTX PRO 6000 Blackwell (hardware de pruebas declarado), A100 40/80 GB, H100 para Q8_0 o contexto muy largo.
- Consumer: el modelo cabe en GPUs consumer de 16 GB solo con cuantizaciones IQ3/Q3 o IQ2/Q2, con coste visible de calidad; en 24 GB (RTX 4090) cabe Q4_K_M con margen limitado.
- Despliegue: llama.cpp (commit `4b1a27f`, `llama-server`), con soporte de descarga automatica via `-hf`; formatos alternativos de la misma familia: FP8 para vLLM/SGLang y MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa MTP puede reducir la latencia, pero no hay cifras publicadas en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-RANA-abliterated-GGUF | 26,9B | 262k nativos; 32k validados en GGUF | Si (`mmproj`) | Apache-2.0 | GGUF, BF16, FP8, MLX |
| Qwen/Qwen3.8-27B | 27B | 262k | Si (modelo base multimodal) | Apache-2.0 | Repos Qwen oficiales |
| ggml-org/Qwen3.8-27B-GGUF | 27B | 262k | Si (mismo layout `mmproj-*`) | Apache-2.0 | GGUF oficial de ggml-org |

No se dispone de datos de rendimiento comparados en la informacion proporcionada; la diferencia principal frente a sus comparables es la eliminacion de la alineacion por rechazo, no una mejora de capacidades.

## Limitaciones y advertencias

- Se trata de un modelo de investigacion con la alineacion de seguridad eliminada: generara contenido que el modelo base rechaza, y el autor lo desaconseja fuera de interpretabilidad, red-teaming y evaluacion de robustez.
- Riesgo elevado de alucinacion y de respuestas daninas por la ausencia de filtros de rechazo; no apto para produccion sin moderacion externa.
- La ablacion puede degradar capacidades generales respecto al Qwen3.8-27B original; no se reportan metricas comparadas en este repo.
- El limite de contexto validado en GGUF es de 32.768 tokens en los ejemplos, no los 262k nativos; usarlo por encima requiere verificar el comportamiento en el propio entorno.
- `min_p` debe fijarse explicitamente a 0 en llama.cpp, ya que el valor por defecto es 0,05 y afecta al muestreo recomendado por Qwen.
- Licencia Apache-2.0 heredada de Qwen, pero el uso debe cumplir ademas la legislacion aplicable y los terminos de la plataforma donde se despliegue.
- Las comprobaciones funcionales y de rechazo solo se ejecutaron en Q4_K_M; otras cuantizaciones no fueron validadas de forma equivalente.
- Idiomas soportados no declarados en los metadatos del repo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-GGUF
- Modelo base BF16: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF oficial de referencia: https://huggingface.co/ggml-org/Qwen3.8-27B-GGUF
- Repo FP8: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-FP8
- Repo MLX: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-MLX
- Perfil del autor: https://huggingface.co/abliterant
- Web del autor: https://abliterant.ai/
- Notas de investigacion sobre la ablacion: https://abliterant.ai/research/rana-refusal-ablation
- Catalogo de modelos del autor: https://abliterant.ai/models
