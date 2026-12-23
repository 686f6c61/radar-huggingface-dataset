# jasonjimnz/BOE-SHEL-ministral-06-merged-v2

## Resumen

BOE-SHEL-ministral-06-merged-v2 es un modelo de lenguaje de la línea `ministral`, temática `06`, iteración `3`, publicado por el usuario `jasonjimnz`. Se trata de un fine-tune LoRA fusionado sobre la iteración anterior (`BOE-SHEL-ministral-06-merged-v1`), que a su vez deriva de un modelo base de la familia Ministral de Mistral AI. El modelo está orientado a generación de texto en castellano con temática legal (etiqueta `legal` y `es`), aunque no se documenta el corpus exacto de entrenamiento.

Con 8.019.808.256 parámetros (~8B) y un repositorio de 16,1 GB en formato safetensors, el modelo sigue el patrón de la familia Ministral 8B: arquitectura transformer densa, licencia MIT y compatibilidad con el ecosistema `transformers` y `text-generation-inference`. Su relevancia radica en ser un ejemplo de cadena de fine-tuning iterativo (cada iteración entrena sobre el merge de la anterior) aplicada a un dominio especializado como el Boletín Oficial del Estado (BOE) y normativa española.

No obstante, el modelo no incluye evaluación publicada, no declara idiomas soportados ni longitud de contexto en sus metadatos, y el dataset de entrenamiento es privado. Debe tratarse como un checkpoint experimental de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (familia Ministral/Mistral); detalles internos no disponibles |
| Parametros totales | 8.019.808.256 (~8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible en metadatos; la model card etiqueta `es` y temática `legal` |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Ministral de Mistral AI, un transformer denso de ~8B parámetros con atención estándar y tokenizador SentencePiece. No se documentan en la información disponible innovaciones específicas como atención lineal, decodificación especulativa o arquitecturas híbridas SSM.

El entrenamiento se realizó mediante fine-tuning LoRA sobre el checkpoint `ckpt-ministral-06-it2`, ejecutado en GPUs dedicadas ("Nan dedicated GPUs") con datos en formato JSONL de tipo `messages` (conversacional instruct). Posteriormente se aplicó `merge_and_unload` con PEFT en CPU para producir safetensors completos. El dataset de entrenamiento es privado (sub-dataset temático generado en RustFS) y no se publica. No se reporta número de tokens, composición del dataset, ni si hubo RLHF, DPO o SFT adicional. La cadena de iteraciones entrena cada versión sobre el merge de la anterior, lo que implica un fine-tuning acumulativo.

## Capacidades

- Generación de texto conversacional en formato instruct (pipeline `text-generation`).
- Fine-tuning orientado a temática legal española (etiqueta `legal` y `es`), presumiblemente para consultas sobre normativa y textos del BOE.
- Soporte de conversaciones multi-turno en formato `messages` (JSONL), según el método de entrenamiento.
- Compatibilidad con `transformers` y `text-generation-inference` (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no verificadas; el modelo base Ministral es multilingüe, pero el fine-tune se etiqueta solo como `es`.

## Casos de uso

- Consulta de normativa española: el modelo puede responder preguntas sobre legislación y textos del BOE en castellano, aprovechando el fine-tune temático legal, aunque sin garantía de exactitud en citas normativas.
- Asistente conversacional jurídico de primera línea: gestión de conversaciones multi-turno en formato `messages` para orientación preliminar, siempre con supervisión humana.
- Prototipado de pipelines RAG legales: como generador final en un sistema de recuperación sobre corpus del BOE, donde el contexto recuperado se inyecta en el prompt.
- Investigación sobre fine-tuning iterativo: el modelo sirve como caso de estudio de cadenas LoRA acumulativas (`v1` → `v2`) y su efecto en dominio especializado.
- Generación de borradores de resúmenes de documentos normativos: tareas de summarization sobre textos legales en castellano, con revisión posterior.
- Evaluación comparativa de modelos legales en español: como baseline experimental frente a otros fine-tunes legales, dado su licencia MIT permisiva.
- Despliegue en entornos con `text-generation-inference`: al ser `endpoints_compatible`, puede servirse con TGI en infraestructura estándar de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "sin eval registrado todavía".

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~16 GB para los pesos (8B × 2 bytes) más overhead de KV cache; en la práctica, 18-24 GB para contextos moderados.
- Cuantización a 8 bits: ~8-9 GB de VRAM; a 4 bits (si se generara GGUF): ~5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para FP16; GPUs consumer de 8-12 GB solo con cuantización 4/8 bits.
- Cabe en consumer GPU: sí, en RTX 4090/3090 en FP16 y en GPUs de 8-12 GB con cuantización (no se publican GGUF, habría que generarlos).
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI, marcado `endpoints_compatible`), vLLM (compatible con safetensors de Mistral), llama.cpp/Ollama tras conversión a GGUF (no publicada).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BOE-SHEL-ministral-06-merged-v2 | ~8B | No disponible | MIT | Hugging Face (0 descargas) | Fine-tune legal ES, sin evals |
| Ministral-8B-Instruct (Mistral AI) | ~8B | No disponible en esta ficha | Mistral Research / comercial según términos | Hugging Face | Base oficial de la familia |
| Mistral-7B-Instruct-v0.3 | ~7,2B | 32K (según model card oficial) | Apache 2.0 | Hugging Face | Alternativa generalista ampliamente evaluada |
| Llama-3.1-8B-Instruct | ~8B | 128K | Llama 3.1 Community License | Hugging Face | Alternativa generalista con evals públicos |

La comparativa se limita a modelos de tamaño similar de la misma categoría (8B instruct); no se dispone de benchmarks del modelo BOE-SHEL para comparar rendimiento numérico.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay benchmarks que respalden calidad, y la model card lo declara explícitamente.
- Dataset privado y no documentado: no se conoce composición, tamaño ni posibles sesgos del corpus de entrenamiento.
- Riesgo de alucinación en citas legales: un modelo de 8B fine-tuneado sin RLHF verificable puede inventar artículos, fechas o referencias normativas; no debe usarse como fuente de verdad legal.
- Longitud de contexto no declarada: no se puede asumir la ventana de contexto del modelo base; conviene verificar en `config.json` antes de usarlo en RAG con contextos largos.
- Idiomas no declarados en metadatos: aunque la etiqueta es `es`, el comportamiento multilingüe no está verificado.
- Licencia MIT: permisiva para uso comercial, pero el modelo base Ministral puede tener términos adicionales que el autor no documenta; conviene revisar la licencia del modelo base original.
- Cero descargas y cero likes: modelo recién publicado, sin validación comunitaria ni soporte.
- Publicación automática por un loop de entrenamiento: sin revisión humana documentada del proceso.
- Repositorio de 16,1 GB: requiere almacenamiento y ancho de banda considerables para descarga.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-ministral-06-merged-v2
- Modelo base de la iteración anterior: https://huggingface.co/jasonjimnz/BOE-SHEL-ministral-06-merged-v1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
