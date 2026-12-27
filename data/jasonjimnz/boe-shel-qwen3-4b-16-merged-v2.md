# jasonjimnz/BOE-SHEL-qwen3-4b-16-merged-v2

## Resumen

BOE-SHEL-qwen3-4b-16-merged-v2 es un modelo de generación de texto en castellano especializado en dominio legal, derivado de la familia Qwen3-4B y publicado por el usuario jasonjimnz en Hugging Face. Se trata de la tercera iteración de una cadena de ajuste fino acumulativo (chain training) sobre la línea `qwen3-4b`, temática `16`, en la que cada versión se entrena sobre el modelo fusionado de la anterior.

El modelo tiene 4.022.468.096 parámetros (aproximadamente 4,02 mil millones) y se distribuye en formato safetensors completo, resultado de fusionar (merge `merge_and_unload` de PEFT) una base más un adaptador LoRA entrenado con datos privados en un dataset JSONL con formato `messages`. La arquitectura heredada es Qwen3, un transformer causal denso, aunque la ficha del modelo no documenta detalles específicos de la arquitectura interna.

Su relevancia es limitada pero concreta: es un ejemplo de pipeline automatizado de fine-tuning legal en español y un caso de estudio de entrenamiento en cadena con fusiones LoRA sucesivas. No cuenta con evaluaciones publicadas ni métricas de rendimiento, y el dataset de entrenamiento no es público, por lo que cualquier uso en producción debe tratarse como experimental.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3), no disponible el detalle interno |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | No disponibles (tags indican `es`) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Arquitectura Qwen3 de tipo transformer causal denso, heredada del modelo base `jasonjimnz/BOE-SHEL-qwen3-4b-16-merged-v1`. El entrenamiento consiste en un fine-tuning con LoRA sobre un dataset JSONL en formato `messages`, ejecutado en GPUs dedicadas ("Nan dedicated GPUs"). Posteriormente se aplica `merge_and_unload` de PEFT en CPU para obtener los safetensors completos, evitando consumir VRAM de la GPU de inferencia (vLLM).

El dataset de entrenamiento es privado, generado como sub-dataset temático almacenado en RustFS y no publicado. La cadena de entrenamiento es acumulativa: cada iteración parte del merged de la anterior, de modo que esta v2 incorpora los pesos de la v1 más el LoRA del checkpoint `ckpt-qwen3-4b-16-it2`. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto en castellano orientada a temática legal (BOE, según los tags del modelo).
- Formato conversacional (`messages` JSONL) e instruct.
- Uso compatible con `transformers`, `text-generation-inference` y endpoints Hub (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- El modelo base Qwen3 puede tener capacidades adicionales, pero la ficha no las confirma para esta iteración ajustada.

## Casos de uso

- Prototipado de asistentes de consulta legal en español: el modelo se puede cargar con `AutoModelForCausalLM` para probar respuestas sobre temática BOE en entornos de desarrollo.
- Investigación sobre fine-tuning en cadena: sirve como ejemplo reproducible de merge acumulativo LoRA sobre Qwen3-4B para estudiar el efecto de iteraciones sucesivas en dominios especializados.
- Evaluación de pipelines automatizados de entrenamiento: útil para validar infraestructura de entrenamiento (JSONL de mensajes, merge en CPU, publicación automática).
- Generación de texto de dominio legal en español en tareas de baja criticidad: resúmenes y borradores que serán revisados por un profesional.
- Base para nuevos fine-tunings: al ser un modelo de 4B con licencia MIT y safetensors estándar, es un punto de partida cómodo para aplicar LoRA adicionales sobre temáticas legales concretas.
- Integración en endpoints TGI: el tag `endpoints_compatible` facilita desplegarlo como servicio de generación de texto en infraestructura compatible con Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "sin eval registrado todavía".

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 8 GB por los ~4,02 B de parámetros más los buffers de activación.
- En cuantización de 4 bits, cabría en GPUs consumer con 6-8 GB de VRAM (por ejemplo RTX 3060/4060), aunque el repo no incluye cuantizaciones GGUF y no se documenta la cuantización soportada.
- En fp16, sería necesaria una GPU con 8-12 GB (RTX 3080/4070 o superior).
- Tamaño del repositorio: 8,1 GB (safetensors en fp16).
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag `endpoints_compatible`). No se documenta soporte explícito de vLLM, llama.cpp ni Ollama, aunque la model card menciona vLLM como parte del flujo de entrenamiento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| BOE-SHEL-qwen3-4b-16-merged-v2 | ~4,02 B | No disponible | MIT | Hugging Face | Sin evals |
| Qwen3-4B (base) | ~4 B | No disponible en esta ficha | Apache 2.0 (según Qwen3) | Hugging Face | Benchmarks publicados por el autor base |
| BOE-SHEL-qwen3-4b-16-merged-v1 | ~4,02 B | No disponible | MIT | Hugging Face | Sin evals |

Otros modelos comparables de 4B en español o dominio legal no están documentados en la información disponible.

## Limitaciones y advertencias

- No hay evaluaciones publicadas: se desconoce su calidad real frente a la base original Qwen3-4B, incluido posible olvido catastrófico tras el fine-tuning.
- El dataset de entrenamiento es privado; no se puede auditar la composición, el sesgo ni la calidad de los datos.
- Riesgo de alucinación: el dominio legal es sensible y un modelo sin evaluaciones puede generar referencias normativas o citas incorrectas.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3-4B arrastra sus propias condiciones (no detalladas en esta ficha) que deben verificarse en la ficha de Qwen3.
- Es una iteración experimental publicada automáticamente por un loop de entrenamiento (`train/chain.py`), con 0 descargas y 0 likes: sin evidencia de validación externa.
- No se documenta la longitud de contexto, el manejo de prompts de sistema ni el formato de chat exacto (solo se menciona JSONL `messages`).
- Etiquetas think: la model card no las menciona, pero si el modelo base Qwen3 las hereda, deben manejarse en el prompt según las recomendaciones de Qwen3.
- No se recomienda su uso directo en producción legal sin validación por humanos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-16-merged-v2
- Modelo base de la iteración anterior: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-16-merged-v1
- Familia Qwen3 (referencia general): no se proporciona enlace en la información disponible.
