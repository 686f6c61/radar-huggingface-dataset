# joaoalvarenga/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Uncensored es una edición comunitaria del modelo multimodal Muse Glimmer 1.5 30B, publicado originalmente por Meta Superintelligence Labs. El autor, joaoalvarenga, aplica una modificación de pesos con la herramienta Heretic 2.1.0 (trial 77) para reducir las señales de rechazo del modelo manteniendo las predicciones de siguiente token próximas al checkpoint original. El resultado es un checkpoint completo en BF16, con el encoder de percepción, tokenizador, plantilla de chat y procesador incluidos, sin necesidad de adaptadores separados.

El modelo tiene 29.776.626.688 parámetros (aproximadamente 30B) en formato Safetensors shardeado y ocupa 59,6 GB en el repositorio. La pipeline declarada es image-text-to-text, lo que indica capacidad multimodal de entrada de imagen y texto. La licencia es Apache 2.0, heredada del modelo base. Es relevante porque demuestra una técnica reproducible de ablación de pesos (Arbitrary-Rank Ablation, rango 50, capa 26 del modelo de lenguaje) que reduce las respuestas de rechazo con una divergencia KL muy baja (0,000594 en la búsqueda; 0,000482 tras el merge).

La model card advierte explícitamente de que "Uncensored" es solo un nombre de variante: el modelo puede seguir rechazando peticiones, generar contenido dañino o dar respuestas incorrectas, y las mediciones presentadas son solo de texto y no establecen calidad, seguridad ni rendimiento en imagen y vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con encoder de percepción; detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint completo); no se listan otras cuantizaciones publicadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (shardeado, BF16) |

## Arquitectura y entrenamiento

El modelo base, Muse Glimmer 1.5 30B, es un modelo multimodal de Meta Superintelligence Labs con pipeline image-text-to-text y un encoder de percepción incluido en el repositorio. La model card no detalla la arquitectura interna (número de capas, tipo de atención, dimensiones) ni los datos de entrenamiento del modelo original; la edición comunitaria modifica únicamente los pesos del modelo de lenguaje.

La edición se realizó con Heretic 2.1.0, que completó 199 de 200 ensayos. Se seleccionó el trial 77 por tener el menor número de respuestas marcadas (27/100) entre aquellos con divergencia KL inferior a 0,001. La técnica aplicada fue Arbitrary-Rank Ablation (ARA) con rango 50 sobre la capa 26 (indexado desde cero) del modelo de lenguaje. El conjunto de búsqueda usó 400 ejemplos de entrenamiento de `harmful_behaviors` y 400 de `harmless_alpaca`. Tras fusionar los pesos exportados en BF16, el recheck dio 29/100 marcas y KL 0,000482, frente a 37/100 del checkpoint original.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia y prefijo de canal de auto-respuesta.
- Entrada multimodal imagen-texto (pipeline image-text-to-text) mediante el encoder de percepción incluido.
- Parámetro `reasoning_effort` en la plantilla de chat (por ejemplo, `"low"`), lo que sugiere soporte de niveles de esfuerzo de razonamiento.
- Reducción de señales de rechazo respecto al modelo original (27/100 marcas en la búsqueda, 29/100 tras el merge, frente a 37/100 del original).
- Decodificación greedy soportada (`do_sample=False`) y generación con límite de tokens configurable.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte multilingüe: no disponible (no se declaran idiomas).
- Tool calling, function calling y uso de agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la ablación de pesos en una capa concreta (capa 26, rango 50) modifica las tasas de rechazo con una divergencia KL mínima, sirviendo como caso de estudio reproducible de edición de pesos.
- Evaluación comparativa de robustez: al disponer del checkpoint original y de la edición, se pueden ejecutar pruebas A/B sobre los mismos prompts para medir el efecto de la ablación en dominios concretos.
- Generación de texto conversacional en entornos de investigación: la plantilla de chat y el parámetro `reasoning_effort` permiten ajustar el esfuerzo de razonamiento en tareas de diálogo.
- Procesamiento de entradas imagen-texto: el encoder de percepción incluido permite experimentar con tareas de descripción o pregunta-respuesta sobre imágenes, aunque la model card no valida el rendimiento en imagen y vídeo.
- Experimentos de destilación o fine-tuning posterior: al ser un checkpoint completo en BF16 con licencia Apache 2.0, puede usarse como punto de partida para ajustes adicionales en investigación.
- Análisis de distribución de tokens: la métrica KL(original ‖ editado) y el recheck tras merge permiten validar metodologías de evaluación de ediciones de pesos en pipelines propios.

## Benchmarks y rendimiento

La model card solo publica métricas de la edición (marcas de rechazo y divergencia KL), no benchmarks estándar como MMLU, HumanEval o GSM8K.

| Resultado de búsqueda | Respuestas marcadas | Divergencia KL media |
|---|---:|---:|
| Checkpoint original | 37/100 | 0 |
| Trial 18 | 0/100 | 7,477790 |
| Trial 77 (seleccionado) | 27/100 | 0,000594 |
| Trial 141 | 28/100 | 0,000438 |
| Trial 99 | 31/100 | 0,000406 |
| Trial 79 | 35/100 | 0,000385 |

Recheck tras fusionar los pesos BF16 sin adaptador: 29/100 marcas y KL 0,000482. Restaurando los pesos originales de la capa: 37/100 marcas.

Advertencia de la model card: en el recheck de 100 tokens ningún modelo alcanzó el canal de respuesta final en ninguno de los 100 prompts, por lo que las puntuaciones miden señales tempranas de rechazo y no la tasa de rechazo en una conversación completada.

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan unos 59,6 GB, por lo que se necesita al menos ~60 GB de VRAM más memoria adicional para inferencia (KV cache, activaciones).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el checkpoint BF16 completo no cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) sin cuantización o descarga a CPU.
- Cabe en GPU de consumo: no en BF16; no se publican cuantizaciones GGUF u otras que permitan ejecutarlo en GPUs de consumo.
- Opciones de despliegue: Transformers 5.27.1 con soporte de Muse Glimmer, PyTorch y Accelerate (`device_map="auto"`); el ejemplo de la model card usa `AutoModelForImageTextToText`. vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored (este) | ~30B (29.776.626.688) | no disponible | 29/100 marcas, KL 0,000482 tras merge | Apache 2.0 | Hugging Face (joaoalvarenga) |
| Muse Glimmer 1.5 30B (original) | ~30B | no disponible | 37/100 marcas, KL 0 | Apache 2.0 | Hugging Face (meta-models) |
| Otros modelos de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa disponible en la información es frente al checkpoint original de Meta Superintelligence Labs, que sirve de referencia directa para medir el efecto de la edición. No se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias

- "Uncensored" es solo un nombre de variante: el modelo puede seguir rechazando peticiones, generar contenido dañino o dar respuestas incorrectas.
- Las métricas publicadas son solo de texto (primeros 100 prompts de `harmful_behaviors` y `harmless_alpaca`) y no establecen calidad, seguridad ni rendimiento en imagen y vídeo.
- En el recheck de 100 tokens ningún modelo alcanzó el canal de respuesta final en ninguno de los 100 prompts; las puntuaciones miden señales tempranas de rechazo, no la tasa de rechazo en conversaciones completadas.
- El detector de marcas cuenta texto previo a la respuesta final y una continuación puede alcanzar el límite de tokens sin producir respuesta; la búsqueda reutilizó los mismos ejemplos para seleccionar el trial.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Limitaciones de contexto o idioma: no disponibles (no se declaran idiomas ni longitud de contexto).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card remite a la Usage Policy de Muse Glimmer y a la model card upstream; conviene revisarlas antes de producción.
- El ejemplo de la model card requiere Transformers 5.27.1 con soporte de Muse Glimmer; versiones anteriores pueden no cargar el modelo.
- El checkpoint BF16 completo (59,6 GB) exige hardware de alta memoria; no se publican cuantizaciones para despliegue en GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/joaoalvarenga/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base (Meta Superintelligence Labs): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Heretic: https://heretic-project.org/
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Usage Policy de Muse Glimmer: ./USAGE_POLICY.md (referenciada en la model card)
