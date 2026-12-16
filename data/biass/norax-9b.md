# biass/NORAX-9B

## Resumen

NORAX 9B es un modelo de lenguaje conversacional de 9.000 millones de parámetros desarrollado por el usuario biass y publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como un modelo autónomo (*standalone*) afinado para el seguimiento de instrucciones bilingüe (italiano e inglés), la generación de salida estructurada y tareas de asistente con calibración de longitud.

El modelo se distribuye en formato safetensors con código personalizado (`trust_remote_code=True`), lo que implica que la arquitectura real no es la estándar de Transformers y requiere ejecutar código del repositorio. Con 8.953.803.264 parámetros según los metadatos del Hub y un tamaño de repositorio de 17,9 GB, es coherente con pesos en precisión bf16/fp16.

Su relevancia es limitada pero concreta: cubre el nicho de modelos conversacionales de ~9B con soporte nativo de italiano, un idioma con menos oferta que el inglés en modelos abiertos, y con licencia permisiva para uso comercial. No obstante, el repositorio no incluye información sobre arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de tipo transformer para generación de texto; requiere `trust_remote_code`) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no disponibles) |
| Idiomas soportados | Italiano (it) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo más allá de identificarlo como un modelo de generación de texto de tipo transformer con código personalizado (`custom_code` en los tags y `trust_remote_code=True` en el quickstart). No se especifica si emplea atención estándar, atención lineal, decodificación especulativa u otra innovación técnica.

Tampoco se publican datos sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación. La única información disponible es que se trata de un modelo *instruction-tuned* y *conversational*, afinado para seguimiento de instrucciones bilingüe, salida estructurada y respuestas con longitud calibrada.

## Capacidades

- Generación de texto conversacional multi-turno en italiano e inglés.
- Seguimiento de instrucciones (*instruction following*) con énfasis declarado en la calibración de la longitud de las respuestas.
- Generación de salida estructurada (el autor menciona *structured output*, aunque no detalla formatos concretos como JSON o XML).
- Tareas de asistente con respuestas de longitud controlada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (*thinking mode*): no disponible.

## Casos de uso

- Asistente conversacional en italiano: el modelo está afinado específicamente para instrucciones en italiano e inglés, lo que lo hace adecuado para productos dirigidos al mercado italiano que necesiten un chatbot con licencia permisiva.
- Generación de salida estructurada: para pipelines que requieran respuestas en formatos parseables (por ejemplo, extracción de campos o clasificación con formato fijo), el autor declara soporte para *structured output*.
- Atención al cliente automatizada: su naturaleza conversacional y su calibración de longitud permiten respuestas concisas en entornos de soporte, siempre que se valide el comportamiento real del modelo.
- Aplicaciones bilingües italiano-inglés: útil en organizaciones que operen en ambos idiomas y quieran un único modelo para ambas lenguas.
- Prototipado de asistentes con respuestas de longitud controlada: la calibración de longitud declarada puede resultar útil en interfaces donde respuestas demasiado largas degradan la experiencia de usuario.
- Despliegue con licencia Apache 2.0 en productos comerciales: la licencia permisiva permite integrar el modelo en productos propietarios sin obligaciones de redistribución del código, aunque conviene revisar el código personalizado por el que se opta con `trust_remote_code`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, aproximadamente 18 GB de VRAM solo para pesos (17,9 GB de repositorio), más overhead de activaciones y KV cache. En cuantización de 8 bits rondaría los 9-10 GB; en 4 bits, unos 5-6 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bf16. Para cuantización de 4 bits podría caber en GPUs consumer de 8-12 GB, pero sin cuantizaciones oficiales es una estimación.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en bf16; en GPUs de 8-12 GB solo con cuantización no oficial.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. No hay información sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI; el uso de código personalizado puede limitar la compatibilidad con motores de inferencia optimizados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, arquitectura) que permitan una comparativa rigurosa con alternativas de ~9B. La siguiente tabla recoge únicamente lo verificable a partir de la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| NORAX 9B | ~8,95B | No disponible | Apache 2.0 | it, en | Requiere `trust_remote_code`; sin benchmarks publicados |
| Alternativas de ~9B | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos comparables en la información disponible |

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni otras tareas, lo que impide evaluar su calidad frente a alternativas.
- Arquitectura no documentada: el uso de código personalizado (`trust_remote_code=True`) implica ejecutar código del autor del repositorio, con el riesgo de seguridad asociado; conviene auditar el código antes de desplegarlo en producción.
- Contexto desconocido: no se indica la longitud de contexto, lo que impide planificar casos de uso que requieran ventanas largas.
- Idiomas limitados: solo italiano e inglés; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinación; es esperable el comportamiento típico de un modelo de 9B sin datos de alineación documentados.
- Sesgos conocidos: no disponibles; no se describe la composición del dataset de entrenamiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- Licencia Apache 2.0: permisiva para uso comercial, pero el código personalizado puede tener condiciones propias que deben revisarse en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/biass/NORAX-9B
