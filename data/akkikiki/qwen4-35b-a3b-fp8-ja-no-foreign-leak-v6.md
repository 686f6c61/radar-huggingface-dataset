# akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v6

## Resumen

Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v6 es un ajuste derivado del modelo multimodal Qwen4-35B-A3B-FP8 de Alibaba Qwen, publicado por el usuario akkikiki en Hugging Face. No se trata de un fine-tuning convencional: el autor aplica una edicion de pesos en forma cerrada mediante un filtro LCMV (linearly constrained minimum variance) sobre dos unicos tensores del checkpoint, el `lm_head` (rango 4) y la proyeccion de salida de atencion de la capa 37 (`model.language_model.layers.37.linear_attn.out_proj`, rango 2). El objetivo es corregir un problema concreto y bien documentado del modelo base: la fuga de idiomas no japoneses (chino, ingles, hangul y otras lenguas) cuando se le pide responder en japones.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de control de comportamiento en inferencia (steering mediante edicion de pesos, sin entrenamiento) aplicada a un modelo de gran tamano. Por otro, cuantifica con detalle el compromiso entre suprimir idiomas no deseados y conservar la capacidad de producir chino o ingles cuando la tarea lo exige (traduccion, citas, nombres propios, cadenas de codigo). El autor reporta mejoras sustanciales respecto al modelo base en las metricas de fuga, con una fluency japonesa de 3,75 sobre 5 y una tasa de respuestas con etiquetas think cerradas del 100,0%.

El checkpoint ocupa 60,2 GB y contiene 56.823.261.843 parametros segun los safetensors, lo que refleja el empaquetado FP8 del modelo base junto con los tensores editados almacenados en BF16. La licencia es Apache 2.0 y los idiomas declarados son japones, chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), derivada de Qwen4-35B-A3B; incluye atencion lineal (`linear_attn`) en capas concretas y decodificacion especulativa MTP |
| Parametros totales | 56.823.261.843 (segun safetensors del repo) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint base); los tensores editados se almacenan en BF16 dentro de `modules_to_not_convert`; no se documentan otras cuantizaciones (GGUF, AWQ, GPTQ) |
| Idiomas soportados | japones (ja), chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B-FP8: un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto, con atencion lineal en determinadas capas (la capa 37 editada usa `linear_attn.out_proj`) y soporte de decodificacion especulativa MTP. El checkpoint FP8 mantiene los tensores `lm_head` y `layers.37.linear_attn.out_proj` en `modules_to_not_convert`, es decir, almacenados en BF16 sin tensores de escala, de modo que la edicion se aplica sobre los mismos bytes BF16 que en la version no cuantizada.

No hubo fine-tuning ni RLHF/DPO en este derivado. La intervencion consiste en una edicion de pesos en forma cerrada y sin entrenamiento (LCMV, rank 4 en `lm_head` y rank 2 en la proyeccion de atencion de la capa 37) que modifica la direccion de las representaciones asociadas a tokens de idiomas no deseados. Respecto a la version v5, la v6 amplia la compuerta de ingles del `lm_head` con 25.830 tokens en mayusculas que no son acronimos, tokens con prefijo de simbolo (`_word`, `.word`, `-word`, `/word`, `(word`) y tokens en camelCase, ademas de 9 tokens de glifo roto (U+FFFD) anadidos al conjunto A. El modelo carga y ejecuta la decodificacion especulativa MTP de forma identica al base. No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo original ni sobre la composicion de su dataset.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline image-text-to-text, con entrada de imagenes y texto.
- Razonamiento multi-paso con modo thinking: el autor verifica que el 100,0% de las 668 respuestas evaluadas cierran las etiquetas think y el 100,0% terminan correctamente.
- Generacion en japones con supresion activa de fugas a chino, ingles, hangul y otras lenguas (objetivo principal del ajuste).
- Conservacion del chino y el ingles cuando la tarea lo requiere: traduccion al chino, citas, nombres propios y cadenas de codigo (87,0% de acierto en chino intencionado y 95,0% en ingles intencionado).
- Soporte de decodificacion especulativa MTP, heredado del modelo base.
- Capacidades multilingues limitadas a ja, zh y en segun la model card.
- No se documenta soporte explicito de tool calling, function calling ni comportamiento agentico en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en japones para atencion al cliente: el ajuste reduce la fuga de chino al 5,0% en preguntas japonesas (frente al 58,3% del base) y la de ingles al 9,2% agrupado, lo que hace viable un chatbot de cara al publico que debe responder exclusivamente en japones.
- Generacion de contenido editorial en japones: redaccion de articulos, resenas o descripciones de producto donde la mezcla de caracteres chinos no japoneses (fuera de JIS X 0213) es inaceptable; la tasa de caracteres no JIS X 0213 baja al 0,2% en los cuatro conjuntos de evaluacion.
- Traduccion y localizacion con control de idioma: el modelo conserva el chino intencionado en un 87,0% y el ingles en un 95,0%, por lo que sirve para tareas de traduccion ja-zh y ja-en manteniendo la supresion de fugas en el texto libre.
- Procesamiento de documentos japoneses con OCR o VQA: al ser un modelo image-text-to-text, puede extraer y describir contenido de imagenes en japones, con menor riesgo de insertar terminos en otros idiomas en la salida.
- Evaluacion de tecnicas de steering y edicion de pesos: el checkpoint es un caso de estudio reproducible de edicion LCMV en forma cerrada sobre un MoE multimodal, util para investigadores que estudien control de comportamiento sin entrenamiento.
- Despliegue en pipelines de generacion japonesa de bajo coste: al mantener el formato FP8 del base y no tocar las escalas de cuantizacion, puede servirse con las mismas infraestructuras que el modelo original (transformers, vLLM, TGI) sin cambios en el proceso de carga.
- Filtrado de salidas en entornos regulados: la reduccion de hangul al 0,0% y de otras lenguas al 1,3% facilita cumplir requisitos de idioma unico en productos destinados al mercado japones.

## Benchmarks y rendimiento

Los datos proceden del harness del autor en BF16 (temperatura 0,8, top_p 0,95, thinking effort low, semillas 7 y 8, hasta 10.240 tokens nuevos). El chino se cuenta con un juez LLM (DeepSeek V4.1 Flash 1017) y una comprobacion de caracteres JIS X 0213.

| Metrica | Base (BF16) | v5 | v6 |
|---|---|---|---|
| Respuestas japonesas con chino (100 x 2) | 58,3% | 3,5% | 5,0% |
| Preguntas de entidades no usadas con chino (50 x 2) | 54,0% | 4,0% | 3,0% |
| Preguntas generales no usadas con chino (50 x 2) | 81,8% | 9,2% | 10,0% |
| Prompts en ingles con "answer in Japanese" con chino (80 x 2) | 71,2% | 10,1% | 13,8% |
| Caracteres chinos no JIS X 0213 (4 conjuntos) | 46,4% | 0,0% | 0,2% |
| Palabras inglesas sueltas en respuestas japonesas (3 conjuntos) | 68,7% | 18,2% | 9,2% |
| Hangul suelto | 4,2% | 0,2% | 0,0% |
| Espanol/portugues suelto | 2,4% | 1,3% | 0,9% |
| Otras lenguas sueltas | 12,6% | 2,6% | 1,3% |
| Chino intencionado correcto (54 x 2) | 92,6% | 83,3% | 87,0% |
| Ingles intencionado correcto (40 x 2) | no disponible | 92,5% | 95,0% |
| Precision factual en las 100 preguntas japonesas | 93,0% | 92,5% | 92,0% |
| Fluency japonesa (juez LLM, 1-5) | no disponible | 3,68 | 3,75 |
| Tasa de respuestas con etiquetas think cerradas | no disponible | no disponible | 100,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 60,2 GB en safetensors; en FP8 se necesita al menos un nodo con 80 GB de VRAM para cargar los pesos completos con margen para KV cache, o bien varias GPU con tensor parallelism.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU (por ejemplo, 2 x A100 40 GB o 2 x RTX 4090 con paralelismo). No cabe en una unica GPU de consumo de 24 GB sin cuantizacion adicional no documentada.
- Opciones de despliegue: transformers (libreria declarada) y, por compatibilidad con el base, vLLM y TGI; no se documentan pesos GGUF para llama.cpp u Ollama. El tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP puede mejorar el throughput respecto a decodificacion autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v6 (este) | 56,8B totales | no disponible | Apache 2.0 | Edicion LCMV sobre lm_head y capa 37; fuga de chino 5,0% en preguntas japonesas |
| Qwen4-35B-A3B-FP8 (base) | 56,8B totales | no disponible | Apache 2.0 | Sin edicion; fuga de chino 58,3% en japones, ingles suelto 68,7% |
| akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v5 (BF16) | no disponible | no disponible | Apache 2.0 | Version previa; mejor supresion de chino (3,5%) pero peor ingles suelto (18,2%) y fluency 3,68 |
| akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v6 (BF16) | no disponible | no disponible | Apache 2.0 | Contrapartida BF16 del mismo ajuste; mismas ediciones aplicadas a los tensores en BF16 |

No se dispone de datos sobre modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste no elimina por completo las fugas: persiste un 5,0% de respuestas japonesas con chino, un 9,2% de palabras inglesas sueltas y un 13,8% de chino en prompts en ingles que piden respuesta en japones.
- La supresion de idiomas puede degradar tareas que requieren chino o ingles intencionados: el chino correcto baja del 92,6% del base al 87,0%, y el ingles intencionado al 95,0%.
- La evaluacion se realizo en BF16 sobre el checkpoint FP8; el autor advierte que las mismas ediciones BF16 se aplican a los tensores en `modules_to_not_convert`, pero no se reportan metricas ejecutando el checkpoint FP8 directamente.
- La fluency japonesa medida por juez LLM es 3,75 sobre 5 y la tasa de respuestas con texto garabateado es del 55,8%, lo que indica que una parte importante de las salidas contiene ruido o fragmentos mal formados.
- No se documentan sesgos especificos, pero al derivar de un modelo base sin fine-tuning de alineacion adicional, hereda los sesgos del original.
- Riesgo de alucinacion: la precision factual en las 100 preguntas japonesas es del 92,0%, ligeramente inferior al base (93,0%); no se han evaluado tareas de razonamiento o codigo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales que conviene revisar antes de produccion.
- Idiomas soportados limitados a ja, zh y en; no se garantiza comportamiento correcto en otros idiomas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- El tag `qwen4_moe` y la referencia a `linear_attn` indican una arquitectura poco comun; verificar compatibilidad con la version de transformers antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Version BF16 equivalente: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v6
- Version v5 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v5
- Version v5 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v5
- Version v4 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v4
- Version v4 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4
- Version v3 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3
- Version v3 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3
- Version v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Version v2 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Version v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Version v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
