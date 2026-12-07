# atakans/Qwen3.8-27B-NVFP4-BF16head

## Resumen

Qwen3.8-27B-NVFP4-BF16head es una cuantizacion de precisión mixta del modelo Qwen/Qwen3.8-27B, publicada por el usuario atakans. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a reducir el coste de memoria e incrementar el rendimiento en inferencia sobre hardware Blackwell, concretamente en una estación DGX Spark (GB10). El resultado es un checkpoint de 18.800 millones de parámetros reales almacenados en safetensors, con un tamaño de repositorio de 23,8 GB, frente a los 29 GiB que ocupa la version FP8 oficial de Qwen.

La receta combina tres formatos: las capas MLP en NVFP4 con escalas estaticas de peso calibradas mediante ModelOpt 0.47.0 y el algoritmo Local-Hessian, la atencion completa y lineal en FP8, y el lm_head, los embeddings, el modulo de vision y el MTP en BF16. Esta mezcla busca conservar la fidelidad del token de salida (el lm_head en BF16 mantiene la coincidencia top-1 con el modelo original en el 91,1 %) a cambio de 1,7 GiB adicionales y una perdida de velocidad de decodificacion de aproximadamente el 13 % respecto a la version NVFP4 de NVIDIA.

Su relevancia actual reside en que permite ejecutar un modelo multimodal de tipo image-text-to-text con 131.072 tokens de contexto en una unica GPU de gama profesional para escritorio, con un rendimiento medido de 10,9 tokens por segundo en decodificacion a una sola peticion y un TTFT de 2,97 segundos con un prompt de 8.000 tokens. La licencia Apache 2.0 del modelo base facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion completa y lineal (familia Qwen3.5), capas MLP en NVFP4, atencion en FP8, lm_head/embeddings/vision/MTP en BF16 |
| Parametros totales | 18.800.348.400 (segun safetensors); el nombre comercial indica 27B |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (valor usado en el comando de servicio recomendado) |
| Tipos de cuantizacion | NVFP4 (MLP), FP8 (atencion), BF16 (lm_head, embeddings, vision, MTP) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 23,8 GB, 22 GiB en carga) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B pertenece a la familia Qwen3.5 e incorpora atencion completa y lineal combinadas, ademas de un modulo de vision para entrada image-text-to-text y un modulo MTP (multi-token prediction). Sobre esa arquitectura, esta version aplica una cuantizacion post-entrenamiento de precision mixta: las capas MLP se convierten a NVFP4 con escalas de peso estaticas obtenidas por calibracion Local-Hessian y un barrido de escalas FP8, mientras que las capas de atencion se mantienen en FP8 y el lm_head, los embeddings, el codificador de vision y el MTP permanecen en BF16.

El conjunto de calibracion empleado consta de 512 muestras de cnn_dailymail y 512 muestras de Nemotron post-training v1, procesadas con ModelOpt 0.47.0. La receta completa esta disponible en el archivo recipe.yaml del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta cuantizacion no los detalla.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline declarado image-text-to-text.
- Procesamiento de imagenes junto con texto gracias al modulo de vision conservado en BF16.
- Razonamiento con modo de pensamiento, compatible con el parser `qwen3` en vLLM para separar el razonamiento de la respuesta final.
- Prediccion multi-token (MTP), util para decodificacion especulativa y aceleracion de la generacion.
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos y conversaciones extensas.
- Soporte de tool calling y function calling heredado del modelo base Qwen, aunque no se detalla explicitamente en la model card de esta cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: la ventana de 131.072 tokens permite procesar informes, contratos o articulos cientificos completos junto con sus figuras en una sola peticion, sin fragmentacion.
- Asistente conversacional multimodal en local: desplegado con vLLM sobre una DGX Spark, puede atender conversaciones multi-turno con entrada de imagenes y texto manteniendo el contexto completo en memoria.
- Generacion de codigo asistida: el modelo base Qwen destaca en tareas de programacion y esta cuantizacion conserva el lm_head en BF16 para reducir la degradacion en la seleccion de tokens, lo que ayuda en la generacion de identificadores y sintaxis precisa.
- Procesamiento por lotes en hardware de sobremesa: con 22 GiB de peso, cabe en una unica GPU Blackwell de consumo profesional, lo que permite ejecutar pipelines de resumen, extraccion de entidades o clasificacion sin depender de clústeres.
- Investigacion en cuantizacion: el repositorio incluye recipe.yaml y metricas de perplejidad y divergencia KL frente a BF16, lo que lo convierte en una referencia reproducible para estudiar el impacto de NVFP4 en modelos multimodales.
- Razonamiento en varios pasos con modo think: integrable en agentes que necesitan descomponer problemas y exponer el razonamiento por separado mediante el parser qwen3 de vLLM.
- Despliegue en entornos con restricciones de memoria: al ocupar 22 GiB frente a los 29 GiB de la version FP8, libera espacio para cache KV y permite contextos mas largos en la misma GPU.

## Benchmarks y rendimiento

Calidad frente a BF16 medida sobre WikiText-2 test (100 secuencias de 512 tokens, top-20 logprobs). La perplejidad del modelo BF16 de referencia es 8,30.

| Modelo | Ratio de perplejidad | KLD media | KLD p99 | Coincidencia top-1 |
|---|---|---|---|---|
| FP8 (Qwen) | 1,002 | 0,0046 | 0,045 | 96,5 % |
| Este modelo | 1,022 | 0,0295 | 0,309 | 91,1 % |
| NVFP4 (NVIDIA) | 1,029 | 0,0398 | 0,348 | 88,7 % |

Tamano y velocidad en una DGX Spark (GB10), con vLLM 0.30.0:

| Modelo | Tamano | Decodificacion, 1 peticion | TTFT, prompt de 8k |
|---|---|---|---|
| FP8 (Qwen) | 29 GiB | 8,5 tok/s | 3,73 s |
| Este modelo | 22 GiB | 10,9 tok/s | 2,97 s |
| NVFP4 (NVIDIA) | 21 GiB | 12,5 tok/s | 2,90 s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22 GiB solo para pesos; es necesario anadir espacio para cache KV, que crece con la longitud de contexto configurada (hasta 131.072 tokens).
- GPU recomendadas: DGX Spark (GB10), hardware Blackwell con soporte de NVFP4; tambien GPUs con suficiente memoria para alojar 22 GiB mas cache KV, como A100 40 GB o H100.
- GPU de consumo: cabe en tarjetas con 24 GB o mas (por ejemplo, RTX 4090 o RTX 5090), aunque el margen para cache KV sera limitado si se usa el contexto maximo.
- Opciones de despliegue: vLLM 0.30.0 es la via documentada y recomendada; el soporte de llama.cpp u Ollama no esta indicado y el formato NVFP4 requiere kernels especificos de vLLM sobre Blackwell.
- Comando de servicio: `vllm serve atakans/Qwen3.8-27B-NVFP4-BF16head --max-model-len 131072 --reasoning-parser qwen3`.
- Latencia y throughput medidos: 10,9 tok/s en decodificacion a una peticion y 2,97 s de TTFT con prompt de 8k en DGX Spark; el lm_head en BF16 anade unos 7 ms por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (ratio ppl) | Tamano | Velocidad (tok/s) | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (NVFP4 BF16head) | 18,8 B reales | 131.072 | 1,022 | 22 GiB | 10,9 | Apache 2.0 |
| Qwen3.8-27B-FP8 | no disponible | 131.072 | 1,002 | 29 GiB | 8,5 | Apache 2.0 |
| Qwen3.8-27B-NVFP4 (NVIDIA) | no disponible | 131.072 | 1,029 | 21 GiB | 12,5 | Apache 2.0 |

La version FP8 de Qwen ofrece la mayor fidelidad respecto a BF16 pero ocupa 7 GiB mas y es un 22 % mas lenta en decodificacion. La version NVFP4 de NVIDIA es la mas rapida y compacta, con una calidad ligeramente inferior en coincidencia top-1 (88,7 % frente a 91,1 %). Este modelo se situa en un punto intermedio: prioriza la fidelidad de salida sobre la velocidad maxima.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce degradacion medible: la coincidencia top-1 con BF16 cae al 91,1 % y la KLD p99 alcanza 0,309, frente a 0,045 de la version FP8.
- El autor no documenta evaluaciones de sesgo, toxicidad ni alucinacion para esta cuantizacion; los sesgos del modelo base Qwen3.8-27B se heredan sin mitigacion adicional.
- La model card no especifica los idiomas soportados, por lo que no se puede garantizar un rendimiento multilingue homogeneo.
- El soporte esta ligado a vLLM 0.30.0 y a hardware Blackwell con NVFP4; en GPUs sin estos kernels el checkpoint puede no cargar o degradar su rendimiento.
- El contexto maximo de 131.072 tokens requiere memoria adicional para cache KV que puede exceder la capacidad de GPUs de 24 GB.
- El repositorio tiene un uso muy limitado (49 descargas, 0 likes) y una unica fuente de validacion (las mediciones del propio autor), sin replicacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen/Qwen3.8-27B y las condiciones de uso de ModelOpt para la receta de calibracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atakans/Qwen3.8-27B-NVFP4-BF16head
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Version FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Version NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
