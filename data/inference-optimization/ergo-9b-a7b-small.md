# inference-optimization/Ergo-9B-A7B-small

## Resumen

Ergo-9B-A7B-small es un checkpoint derivado de Amazon-FMR/Ergo-bf16, publicado por el usuario inference-optimization. No se trata de un modelo entrenado para producir respuestas utiles, sino de una version reducida creada especificamente para validar la carga y la correccion de inferencia de la arquitectura Ergo en vLLM y en transformers. El autor lo describe como un modelo de pruebas: conserva las dimensiones ocultas, el vocabulario y el esquema de atencion del original, pero recorta drasticamente el numero de capas y de expertos.

La arquitectura es de tipo MoE con atencion hibrida: capas con sliding window de 512 tokens combinadas con atencion global cada cuatro capas, un bloque denso inicial con activacion ReLU al cuadrado y bloques MoE con experto compartido. El checkpoint tiene 9.060.713.520 parametros totales (9,06B), de los cuales aproximadamente 7,45B se activan por token, ya que la mayor parte del peso restante corresponde a los embeddings y a la cabeza de lenguaje, que no se han modificado respecto al modelo base.

Su relevancia es instrumental: sirve como banco de pruebas ligero para verificar que una implementacion de serving (vLLM, transformers) carga correctamente tensores, dtypes, sharding y configuracion de un modelo Ergo antes de desplegar el modelo completo de 64 capas y 256 expertos. No debe confundirse con un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM (transformer MoE con atencion hibrida sliding window / global) |
| Parametros totales | 9.060.713.520 (9,06B) |
| Parametros activos | 7,45B (MoE, 8 expertos por token de 16) |
| Longitud de contexto | no disponible (sliding window de 512 tokens en 3 de 4 capas; atencion global en la capa 3) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en safetensors, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (4 shards, 22,4 GB, con model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo replica el patron de capas del Ergo original en un unico periodo de cuatro capas: la capa 0 usa atencion de ventana deslizante de 512 tokens con MLP denso y activacion ReLU al cuadrado; las capas 1 y 2 combinan ventana deslizante con MoE y experto compartido; la capa 3 usa atencion global completa con MoE y experto compartido. Las dimensiones se mantienen identicas al original: hidden_size de 8192, 64 cabezas de atencion, 8 cabezas KV, head_dim de 128, intermediate sizes de 32768 (bloque denso), 4096 (MoE) y 8192 (experto compartido), y vocabulario de 262144 tokens. Se reduce num_hidden_layers de 64 a 4 y num_experts de 256 a 16, manteniendo 8 expertos activos por token.

El proceso de creacion, segun la model card, consistio en generar pesos inicializados aleatoriamente con transformers 5.26.0, ajustar sobre un dataset de texto de juguete durante 45 epocas hasta una perdida de aproximadamente 0,30 (perplejidad cercana a 1,35), y posteriormente convertir el checkpoint para que dtypes, sharding, formato de configuracion y ficheros de tokenizer coincidieran exactamente con el modelo original, incluido el layout de serving (layers.*.attention.wqkv, layers.*.feed_forward.gate_kernel, tok_embeddings, output) y las normas en fp32, escalas residuales, sesgo de router y embeddings. No se incluyen capas MTP. No hay datos de entrenamiento a escala, RLHF ni DPO: el ajuste es puramente de sobreajuste a un corpus minimo de prueba.

## Capacidades

- Carga y ejecucion correctas en transformers y vLLM, incluyendo tensor parallelism de 1, 2 y 8.
- Reproduccion del texto de juguete sobre el que fue ajustado (por ejemplo, la frase inicial sobre las leyes de la aviacion y las abejas).
- Verificacion de dtypes, sharding e indexado de safetensors de la arquitectura Ergo.
- Prueba de seleccion de backend MoE en vLLM (con aviso de usar moe_backend="triton" en H100 con FlashInfer).
- Generacion de texto generica: tecnicamente posible, pero sin calidad util fuera del corpus de juguete.
- Tool calling, function calling, agentes, razonamiento multi-paso, vision, audio y capacidades multilingues: no disponibles o no soportadas de forma funcional.

## Casos de uso

- Validacion de pipelines de serving: comprobar que vLLM carga un checkpoint Ergo con el layout de tensores correcto antes de pasar al modelo completo de 64 capas y 256 expertos, reduciendo el coste de GPU y el tiempo de iteracion.
- Pruebas de tensor parallelism: verificar que el particionado en TP=1, TP=2 y TP=8 produce perplejidades y generaciones identicas, como documenta el autor en H100.
- Integracion continua de infraestructura: usar el modelo como fixture ligero en tests automatizados de despliegue (arranque de servidor, health checks, compatibilidad de tokenizer) sin consumir recursos de un modelo grande.
- Depuracion de backends MoE: reproducir el problema de seleccion automatica de FlashInferCuteDSLSm90Experts en H100 y comprobar que la opcion moe_backend="triton" resuelve la incompatibilidad.
- Validacion de conversiones de formato: servir como referencia para comprobar que scripts de conversion (dtypes, sharding, config) preservan la estructura esperada por el runtime.
- Pruebas de compatibilidad de tokenizer: verificar el manejo del vocabulario de 262144 tokens y de los ficheros de tokenizer copiados del modelo original en distintas versiones de transformers.
- Benchmarking de latencia de infraestructura: medir tiempos de arranque, carga de shards y overhead de atencion hibrida con un checkpoint de 22,4 GB en lugar de uno de escala completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta validacion de correccion:

| Prueba | Tensor parallel | Perplejidad | Generacion |
|---|---|---|---|
| vLLM en H100 | 1 | 1,000096 | "According to all known laws of aviation, there is no way a bee should be able to fly." |
| vLLM en H100 | 2 | 1,000096 | "According to all known laws of aviation, there is no way a bee should be able to fly." |
| vLLM en H100 | 8 | 1,000096 | "According to all known laws of aviation, there is no way a bee should be able to fly." |
| transformers | no aplica | 1,0001002550125122 (umbral de exito <= 10,0) | Texto completo sobre las abejas |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en safetensors ocupa 22,4 GB; en bf16 se necesita al menos ese espacio mas overhead de activaciones y cache KV. Con cuantizacion no hay variantes publicadas.
- GPU recomendadas: el autor valida en H100; por tamano, cabria en A100 de 40/80 GB y en H100 de 80 GB. En consumer, una RTX 4090 de 24 GB queda al limite y probablemente requiera offload o cuantizacion no publicada.
- Cabe en consumer GPU: posiblemente en GPUs de 24 GB con cuantizacion, pero no hay artefactos cuantizados disponibles; en bf16 no cabe con holgura.
- Opciones de despliegue: vLLM (validado, con moe_backend="triton" en H100 con FlashInfer) y transformers con device_map="auto". No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documenta correccion, no rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| Ergo-9B-A7B-small | 9,06B totales / 7,45B activos | sliding window 512 + global | amazon-ergo-open-weight-license | Pruebas de carga e inferencia |
| Amazon-FMR/Ergo-bf16 (base) | 64 capas, 256 expertos | no disponible | amazon-ergo-open-weight-license | Modelo completo de referencia |
| Alternativas de proposito general de ~9B | no disponible | no disponible | no disponible | no disponible |

La unica comparacion significativa es con su modelo base: Ergo-9B-A7B-small mantiene dimensiones ocultas, atencion y tipos de capa, pero reduce capas de 64 a 4 y expertos de 256 a 16, por lo que no es un sustituto funcional del original. No se dispone de datos para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El propio autor indica que el modelo solo sirve para probar carga e inferencia y que no tiene capacidades utiles mas alla de reproducir su datos de entrenamiento de juguete.
- Sobreajuste extremo: perplejidad cercana a 1,0 y perdida de 0,30 tras 45 epocas sobre un corpus minimo; las respuestas fuera de ese corpus careceran de calidad.
- Riesgo de alucinacion muy alto y sin control: no ha pasado por RLHF, DPO ni ajuste de instrucciones.
- No incluye capas MTP, por lo que no permite validar decodificacion especulativa multi-token del modelo original.
- Idiomas soportados no documentados; no debe asumirse cobertura multilingue.
- En H100 con FlashInfer, vLLM selecciona FlashInferCuteDSLSm90Experts, que Ergo no soporta; es necesario forzar moe_backend="triton".
- Licencia amazon-ergo-open-weight-license: es una licencia "other" derivada del modelo base; deben revisarse los terminos del fichero LICENSE.md antes de cualquier uso, incluido el comercial.
- Sin variantes cuantizadas publicadas, lo que limita el despliegue en hardware consumer.
- No apto para produccion en tareas de usuario final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inference-optimization/Ergo-9B-A7B-small
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia (LICENSE.md en el repositorio del modelo): https://huggingface.co/inference-optimization/Ergo-9B-A7B-small/blob/main/LICENSE.md
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Libreria transformers: https://github.com/huggingface/transformers
