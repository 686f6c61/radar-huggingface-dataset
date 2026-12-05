# naksyu/Gemma-4-E4B-LUNA-R4-66L

## Resumen

Gemma-4-E4B-LUNA-R4-66L es un checkpoint de pesos completos fusionados (merged) publicado por el usuario naksyu en Hugging Face, construido a partir de google/gemma-4-E4B-it. La modificacion consiste en una expansion de profundidad recursiva por bloques: el modelo resultante declara 66 capas ocultas (frente a la profundidad original del modelo base) con 42 capas de comparticion de clave-valor (KV) y la primera de ellas en la capa 24, ademas de una tecnica que el autor denomina "luna-recursive" y "block-recurrence". El checkpoint incorpora 180 matrices LoRA fusionadas en precision FP32 convertidas a BF16 y 14 tensores propios de un mecanismo llamado InklingMessageGate.

El modelo tiene 11.789.442.336 parametros totales segun los tensores safetensors y un repositorio de 23,6 GB. Es un modelo de generacion de texto de tipo conversacional, distribuido con codigo personalizado (custom_code) y pensado para cargarse con transformers usando trust_remote_code. Su relevancia es limitada y experimental: se trata de una publicacion de un autor individual, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y sin resultados de benchmarks publicados.

La informacion disponible no permite verificar el rendimiento real del modelo ni su calidad frente al Gemma-4-E4B-it original. La model card aporta datos del proceso de fusion y una perdida de validacion de entrenamiento (0,681131), pero no ofrece evaluaciones comparativas estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expansion de profundidad recursiva por bloques (luna-recursive, block-recurrence); 66 capas ocultas, 42 capas con KV compartida, primera capa KV compartida en la 24 |
| Parametros totales | 11.789.442.336 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con custom_code y requisito de trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y aplica una expansion de profundidad: el checkpoint fusionado declara num_hidden_layers=66, num_kv_shared_layers=42 y first_kv_shared_layer=24. La comparticion de KV en 42 capas reduce el coste de memoria de la cache de atencion en esas capas, mientras que la recurrencia por bloques ("block-recurrence") implica reutilizar bloques de capas de forma iterativa para aumentar la profundidad efectiva sin multiplicar linealmente los parametros. El autor etiqueta el resultado como "luna-recursive" y "depth-scaling".

El proceso de publicacion consistio en fusionar 180 matrices LoRA (de FP32 a BF16) en los pesos base, con una norma L2 maxima de delta de 5,404082, e incrustar 14 tensores del mecanismo InklingMessageGate. La model card reporta una verificacion de equivalencia entre el adaptador en vivo y el modelo fusionado con cosine=0,9998673, mean_abs_diff=0,075496 y top1_match=True. La mejor perdida de validacion de entrenamiento fue 0,681131, con progresion desde 1,785543 en el paso 0 hasta 0,681131 en el paso final para las tres particiones (p1, p2, p3). No se detallan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Gemma-4-E4B-it.
- Razonamiento multi-turno mediante plantilla de chat (apply_chat_template).
- Mayor profundidad efectiva por la expansion a 66 capas y la recurrencia por bloques, orientada a tareas que requieren mas pasos de computo interno.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (la arquitectura sugiere capacidad de razonamiento extendido, pero no se documenta).
- Capacidades multilingues: no disponible; el unico ejemplo de la model card usa una consulta en coreano.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion en investigacion sobre expansion de profundidad: el modelo sirve para estudiar el efecto de la recurrencia por bloques y la comparticion de KV en la calidad de generacion, comparando contra el Gemma-4-E4B-it original con la misma entrada.
- Prototipado de asistentes conversacionales: al conservar la plantilla de chat del modelo base, puede integrarse en un pipeline de transformers para generar respuestas multi-turno en entornos de prueba controlados.
- Evaluacion de tecnicas de fusion de LoRA: el checkpoint y su repositorio de adaptador separado permiten reproducir la verificacion de equivalencia (cosine, mean_abs_diff, top1_match) y validar metodologias de merge.
- Generacion de texto en laboratorio con GPU unica: sus 11,79B parametros en bfloat16 requieren aproximadamente 23,6 GB de pesos, por lo que cabe en GPUs de 24 GB o superiores para inferencia sin cuantizar.
- Estudio de eficiencia de cache KV: las 42 capas con KV compartida permiten medir el ahorro de memoria en generacion de secuencias largas frente a una arquitectura sin comparticion.
- Base para fine-tuning posterior: al ser un checkpoint de pesos completos con licencia no declarada, su uso en produccion queda condicionado a la aclaracion de licencia; en investigacion puede servir como punto de partida para ajustes adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion de entrenamiento (0,681131) y las metricas de equivalencia del merge (cosine=0,9998673, mean_abs_diff=0,075496, top1_match=True), que no son comparables con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 23,6 GB solo para pesos, mas cache KV y activaciones; se recomienda al menos 32 GB para margen operativo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, al limite y probablemente insuficiente con contexto largo sin cuantizar).
- Cabe en GPU de consumo: posible en RTX 4090 solo con cuantizacion o contextos muy cortos; no se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ) en la informacion disponible.
- Opciones de despliegue: transformers con trust_remote_code=True y device_map='auto' es el unico metodo documentado; vLLM, llama.cpp, Ollama o TGI no estan confirmados para este modelo con codigo personalizado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| naksyu/Gemma-4-E4B-LUNA-R4-66L | 11,79B | no disponible | no disponible | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face (modelo base oficial) |
| naksyu/Gemma-4-E4B-LUNA-R4-66L-LoRA | adaptador ligero | no disponible | no disponible | Hugging Face (repo del autor) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial ni las restricciones de redistribucion; el modelo base Gemma tiene su propia licencia que debe verificarse por separado.
- Idiomas no especificados: se desconoce la cobertura multilingue real y la calidad en castellano.
- Riesgo de alucinacion: inherente a los modelos de generacion de texto; no hay evaluaciones que cuantifiquen la tasa de error.
- Modelo experimental de autor individual: cero descargas y cero likes, sin validacion independiente ni benchmarks publicados.
- Requiere trust_remote_code: implica ejecutar codigo personalizado del autor, con el riesgo de seguridad asociado.
- Contexto maximo no documentado: no se puede planificar el uso en ventanas largas sin verificacion empirica.
- La perdida de validacion de 0,681131 no es comparable con metricas estandar y no garantiza calidad en tareas reales.
- La expansion a 66 capas con recurrencia puede incrementar el coste computacional por token respecto al modelo base, aunque la comparticion de KV en 42 capas mitiga el coste de cache.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L
- Repositorio del adaptador LoRA: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
