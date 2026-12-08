# ethantodd4l/Swift-1.5-Qwen3.8-27b-Quark-RTN-MXFP4

## Resumen

Swift-1.5-Qwen3.8-27b-Quark-RTN-MXFP4 es una cuantizacion de 4 bits del modelo multimodal ukisai/Swift-1.5-Qwen3.8-27b, publicada por el usuario ethantodd4l. El checkpoint empaqueta los pesos del decodificador del modelo de lenguaje en formato OCP MXFP4 (elementos E2M1 con escalas E8M0 por bloque de 32 elementos) dentro del mismo contenedor Quark que emplea la referencia de AMD amd/Qwen3.8-27B-Quark-AWQ-MXFP4. La motivacion es reducir el peso en disco y la huella de memoria para servir el modelo en hardware ROCm con kernels W4A8, manteniendo el torre de vision, el lm_head, las normas, los embeddings y los parametros de estado de GDN en BF16.

El modelo base es un transformer multimodal de tipo image-text-to-text con arquitectura etiquetada como qwen3_5, que combina atencion estandar con capas GDN (gated delta network) y un modulo MTP (multi-token prediction). El checkpoint cuantizado declara 15.606.149.872 parametros reales en safetensors y ocupa 19,8 GB en un unico fichero. La cuantizacion es puramente weight-only por RTN (round-to-nearest), sin calibracion, aplicada a las 496 capas lineales del decodificador.

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantizacion reproducible para modelos Qwen3.5-like en MXFP4 sobre ROCm; por otro, el autor publica una evaluacion comparativa en GSM8K frente a una version FP8 W8A8 del mismo modelo base, lo que permite valorar el coste de precision de bajar a 4 bits. La licencia es swift-open-license-1.0, una licencia propia del autor del modelo base que hay que revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5) con capas GDN y modulo MTP; decodificador de lenguaje cuantizado |
| Parametros totales | 15.606.149.872 (segun safetensors); el nombre comercial indica 27b |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 weight-only (RTN, sin calibracion); activaciones dinamicas MXFP4 declaradas, servidas como FP8 (W4A8) |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (license: other) |
| Formato de pesos | safetensors (un unico model.safetensors, 19,8 GB); contenedor Quark |

## Arquitectura y entrenamiento

El checkpoint no incluye informacion sobre el entrenamiento del modelo base; la model card solo describe el proceso de cuantizacion. El modelo base ukisai/Swift-1.5-Qwen3.8-27b es un transformer multimodal con pipeline image-text-to-text, que segun las etiquetas combina capas de atencion con capas GDN (gated delta network, un tipo de atencion lineal con estado recurrente) y un modulo MTP de prediccion multi-token. El checkpoint cuantizado conserva 1695 tensores con el mismo conjunto de claves, formas, dtypes y quantization_config que el contenedor de referencia Quark de AMD.

La cuantizacion aplica RTN (round-to-nearest) con escalas E8M0 redondeadas hacia arriba por bloque de 32 elementos a las 496 capas lineales del decodificador. Quedan sin cuantizar el torre de vision (model.visual.*), el lm_head, los 15 tensores del modulo MTP (en BF16), las normas, los embeddings y los parametros de convolucion y estado de GDN. El autor documenta que un primer intento con AWQ produjo escalas de suavizado patologicas en la capa 7 (rango 0,0083 a 120,8), con un error relativo de salida de aproximadamente 324 al cuantizar a bloques MXFP4 de 32 elementos; por eso rehizo las 496 lineales desde el base BF16 con RTN plano y restauro los 64 pesos post_attention_layernorm. La verificacion incluye una comparacion de logits next-token contra el base BF16 para el prompt "The capital of France is": error relativo 0,159, correlacion 0,991, top-1 "Paris" con logit identico (17,75) y solapamiento top-5 de 4 sobre 5.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat y niveles de razonamiento (reasoning_effort) que activan modos thinking y non-thinking.
- Razonamiento matematico y resolucion de problemas de varios pasos, evaluado en GSM8K con resultados superiores al 92 % en modo non-thinking y cercanos al 96 % en modo thinking.
- Procesamiento de imagen y texto (pipeline image-text-to-text), ya que el torre de vision se conserva en BF16.
- Prediccion multi-token (MTP) mediante los 15 tensores BF16 del modulo, cargables con RADIANCE_QUARK_BF16_MTP=1 en el runtime radiance.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo thinking y el MTP son compatibles con flujos agenticos.

## Casos de uso

- Evaluacion de cuantizacion en produccion: sirve como checkpoint de referencia para medir la perdida de precision de MXFP4 RTN frente a BF16 y FP8 W8A8 en tareas de razonamiento, usando el protocolo check-source con semilla y filtros fijos.
- Despliegue en hardware ROCm con memoria limitada: al ocupar 19,8 GB en disco y usar kernels W4A8, permite servir el modelo en GPUs AMD con menos VRAM que la version BF16, con tensor-parallel 2 segun la verificacion del autor.
- Razonamiento matematico y aritmetico: con un 95,75 % en GSM8K thinking strict y 92,42 % en non-thinking strict (configuracion W4A8 + fp16 KV), es adecuado para asistentes de resolucion de problemas paso a paso y tutoria matematica.
- Analisis de documentos con imagen y texto: al conservar el torre de vision en BF16, puede emplearse en tareas de extraccion y descripcion de contenido visual combinado con preguntas en lenguaje natural.
- Chat conversacional con control de esfuerzo de razonamiento: la plantilla permite elegir entre modos none, medium y xhigh, lo que facilita ajustar latencia y coste por consulta en atencion al cliente o asistentes internos.
- Investigacion en tecnicas de cuantizacion: el autor documenta el fallo de AWQ por escalas patologicas y la receta RTN que lo corrige, lo que convierte el checkpoint en un caso de estudio para quienes trabajan con MXFP4 y contenedores Quark.
- Integracion en pipelines con vLLM Radiance: el checkpoint se ha servido con vLLM 0.28.0, gfx1201, tensor-parallel 2, atencion R4D y RadianceMxfp4W4A8LinearKernel, lo que lo hace apto para entornos de inferencia ya basados en ese stack.

## Benchmarks y rendimiento

Resultados en GSM8K (split de test completo de 1319 items, 5-shot, semilla 1234) segun la model card:

| Checkpoint (configuracion de servicio) | Thinking strict | Thinking flexible | Non-thinking strict | Non-thinking flexible |
|---|---:|---:|---:|---:|
| Este modelo, W4A8 + fp8 KV | 94,996 % | 94,845 % ±1,18 | 92,115 % | 92,343 % ±1,44 |
| Este modelo, W4A8 + fp16 KV (produccion) | 95,754 % | 95,603 % ±1,11 | 92,418 % | 92,646 % ±1,41 |
| Swift-1.5-Qwen3.8-27b BF16 (base) | pendiente | pendiente | pendiente | pendiente |
| Swift-1.5-Qwen3.8-27b-FP8 (W8A8, fp8 KV) | 85,75 % | 85,67 % ±1,89 | 85,97 % | 88,70 % ±1,71 |

Protocolo de chat (check-source gsm8k-chat, 200 items, semilla 1234, extraccion flexible):

| Pesos | Activaciones | KV cache | none | medium | xhigh | Tokens medios none/med/xhigh |
|---|---|---|---:|---:|---:|---|
| BF16 (base) | BF16 | fp16 | 97,5 % | 98,5 % | 98,5 % | 178 / 328 / 427 |
| FP8 W8A8 | fp8 dinamico por token | fp16 | 98,5 % | 98,0 % | 99,5 % | 162 / 328 / 452 |
| FP8 W8A8 | fp8 dinamico por token | fp8 | 97,0 % | 98,0 % | 98,0 % | 168 / 305 / 481 |
| MXFP4 RTN (este modelo) | fp8 WMMA (W4A8) | fp16 | 96,5 % | 98,0 % | 97,0 % | 148 / 317 / 500 |
| MXFP4 RTN (este modelo) | fp8 WMMA (W4A8) | fp8 | 96,5 % | 99,0 % | 96,5 % | 162 / 308 / 497 |

El autor advierte que, con 200 items, el intervalo del 95 % es de aproximadamente 1,5 puntos, por lo que las diferencias de precision entre configuraciones caen dentro del ruido. Las senales consistentes son la direccion del KV cache (fp16 supera a fp8 en todos los pares) y los recuentos de tokens. No se han publicado resultados de AIME, MATH-500 ni de benchmarks de vision en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 19,8 GB en MXFP4; con KV cache fp16 y overhead de runtime, se recomienda un minimo de 24 GB para una sola GPU y 2x24 GB para tensor-parallel 2.
- GPU recomendadas: la verificacion del autor se realizo en gfx1201 (familia RDNA 4 de AMD) con tensor-parallel 2; tambien es desplegable en GPUs AMD con soporte ROCm y en GPUs NVIDIA con kernels MXFP4 compatibles, aunque no se documenta en la model card.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o mas (por ejemplo, RTX 4090 o Radeon RX 7900 XTX) con cuantizacion MXFP4 y KV cache fp16, aunque el rendimiento no esta medido en esas tarjetas.
- Opciones de despliegue: vLLM Radiance (vLLM 0.28.0) con RadianceMxfp4W4A8LinearKernel; transformers con dequantizacion a BF16 para inspeccion; llama.cpp, Ollama y TGI no estan documentados para este formato.
- Latencia y throughput: no disponibles de forma directa. El autor mide que el kernel de emulacion W4A16 en vLLM alcanza aproximadamente 0,3 tok/s en 2 GPUs ROCm, lo que descarta ese modo para produccion; el modo W4A8 es el recomendado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (thinking strict) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (MXFP4 RTN, W4A8) | 15,6 B (safetensors) | no disponible | 95,754 % | swift-open-license-1.0 | Hugging Face |
| Swift-1.5-Qwen3.8-27b-FP8 (W8A8) | no disponible | no disponible | 85,75 % | swift-open-license-1.0 | Hugging Face |
| Swift-1.5-Qwen3.8-27b BF16 (base) | no disponible | no disponible | pendiente | swift-open-license-1.0 | Hugging Face |
| amd/Qwen3.8-27B-Quark-AWQ-MXFP4 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a la familia del propio modelo base porque la informacion proporcionada no incluye datos de modelos de otros desarrolladores. El checkpoint FP8 W8A8 del mismo base muestra una precision notablemente inferior en GSM8K thinking strict (85,75 % frente a 95,754 %), aunque el autor no explica esa diferencia y el base BF16 aun no tiene resultados publicados.

## Limitaciones y advertencias

- La cuantizacion MXFP4 RTN puede degradar capas sensibles a valores atipicos; el autor documenta que AWQ fallo en la capa 7 y que hubo que restaurar los 64 pesos post_attention_layernorm desde el base.
- Las activaciones declaradas son MXFP4 (A4), pero en ROCm se sirven como FP8 (W4A8), por lo que la numerica servida no es identica bit a bit a un kernel W4A4.
- El modo weight-only W4A16 es correcto en precision pero inviable en rendimiento (aproximadamente 0,3 tok/s en 2 GPUs ROCm).
- No hay datos publicados de benchmarks de vision, AIME, MATH-500 ni de capacidades multilingues.
- No se documenta soporte de tool calling ni de function calling.
- La licencia swift-open-license-1.0 es una licencia propia del autor del modelo base; hay que revisar sus terminos antes de cualquier uso comercial.
- El intervalo de confianza en las pruebas de chat de 200 items es de aproximadamente 1,5 puntos, por lo que las diferencias de precision entre configuraciones no son concluyentes.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluacion especifica de fidelidad factual en la informacion disponible.
- El checkpoint tiene 36 descargas y 1 like, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ethantodd4l/Swift-1.5-Qwen3.8-27b-Quark-RTN-MXFP4
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- Referencia Quark de AMD: https://huggingface.co/amd/Qwen3.8-27B-Quark-AWQ-MXFP4
- Runtime vLLM Radiance: https://github.com/magiccodingman/vllm-radiance
- Herramienta de evaluacion check-source: https://github.com/ewtodd/check-source
- Resultados crudos de evaluacion: https://huggingface.co/datasets/ethanwtodd/check-source-results
