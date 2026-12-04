# mithulaartigala/Prompt-Resampler-9B-SFT-Alpha-8K-FP8

## Resumen

Prompt-Resampler-9B-SFT-Alpha-8K-FP8 es la version cuantizada en FP8 de un ajuste fino supervisado (SFT) sobre Qwen3.5-9B instruct, desarrollado por el usuario independiente mithulaartigala. El modelo esta especializado en *prompt resampling*: una tecnica de aumento de datos que genera variaciones de un prompt preservando su tarea subyacente (cambiando nombres, cifras, escenarios o lugares de forma coherente). El objetivo es producir pares prompt original / prompt reescrito de forma fiable para aumentar datasets de entrenamiento y evaluacion.

El modelo parte de Qwen3.5-9B (IT) y se entrena mediante LoRA (r=32, alpha=64) con Unsloth Studio sobre el dataset `mithulaartigala/prompt-resampling-alpaca-gsm8k`, con una longitud de secuencia de 8.192 tokens. La model card indica que conserva el formato de chat nativo y las capacidades de Qwen3.5, y que prioriza la fiabilidad del resampling reduciendo el consumo de tokens de razonamiento. Esta version concreta distribuye los pesos en FP8 con bloques E4M3 de 128x128 y activaciones FP8 dinamicas, manteniendo los pesos de vision y la cabeza MTP original en BF16.

Se trata de una release Alpha: el autor advierte explicitamente de que puede fallar con prompts de estructura no vista o de gran longitud. Con 9.653 millones de parametros y licencia Apache 2.0, esta pensado para integrarse como servicio auxiliar en pipelines de generacion de datos, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, familia qwen3_5) con capacidad de vision y cabeza MTP |
| Parametros totales | 9.653.104.368 (aproximadamente 9,65 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (longitud de entrenamiento; `--max-model-len 8192` en vLLM) |
| Tipos de cuantizacion | FP8 fine-grained (bloques de peso E4M3 de 128x128, activaciones FP8 dinamicas); vision y MTP head en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA (r=32, alpha=64) sobre Qwen3.5-9B instruct, entrenado con Unsloth Studio sobre el dataset `mithulaartigala/prompt-resampling-alpaca-gsm8k`, que combina ejemplos de tipo Alpaca con problemas de GSM8K. La longitud de secuencia de entrenamiento es de 8.192 tokens. La model card indica que se preservaron el formato de chat nativo y las capacidades de Qwen3.5, y que el entrenamiento se centro en la fiabilidad del resampling y en reducir los tokens dedicados al razonamiento.

La contribucion tecnica de esta release es la distribucion en FP8: pesos en bloques E4M3 de 128x128 con activaciones FP8 dinamicas, mientras que los pesos de vision y la cabeza MTP (multi-token prediction) se mantienen en BF16. El modelo se distribuye con `AutoModelForImageTextToText` de Transformers, lo que confirma que conserva el modulo de vision del modelo base, aunque la tarea entrenada es exclusivamente de texto. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con el formato de chat nativo de Qwen3.5.
- Prompt resampling: reescritura de prompts preservando la tarea y alterando variables (nombres, cifras, lugares, escenarios) de forma contextualmente coherente.
- Razonamiento hibrido: la model card etiqueta el modelo como `hybrid-reasoning` y menciona un uso reducido de tokens de razonamiento durante el resampling.
- Soporte de plantilla de chat con roles system/user y generacion con `apply_chat_template`.
- Capacidad de vision heredada del modelo base (pesos en BF16), aunque no se documenta su uso en esta tarea.
- Cabeza MTP (multi-token prediction) conservada del modelo base en BF16.
- Despliegue compatible con endpoints: text-generation-inference, vLLM y Unsloth Studio.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte multilingue: solo ingles.

## Casos de uso

- Aumento de datasets de instrucciones: dado un conjunto de prompts semilla, el modelo genera variantes que mantienen la tarea pero cambian entidades y cifras, ampliando la diversidad de un corpus de entrenamiento sin reetiquetar manualmente.
- Generacion de variantes para evaluacion: crear versiones parafraseadas de un benchmark (por ejemplo, problemas aritmeticos de GSM8K) para medir la robustez de otro modelo frente a cambios superficiales del enunciado.
- Data augmentation en dominios matematicos: reescribir problemas de palabras conservando la estructura aritmetica y el resultado esperado, util para entrenar modelos de razonamiento matematico.
- Creacion de plantillas de prompt para QA: transformar un prompt generico en variantes adaptadas a distintos contextos (soporte, ventas, educacion) manteniendo la intencion original.
- Preprocesado en pipelines de sintesis de datos: integrar el modelo como servicio OpenAI-compatible (vLLM o Unsloth Studio) que recibe un prompt y devuelve su resample, encadenado con un generador de respuestas.
- Generacion de casos de prueba para sistemas de clasificacion: producir variantes de un prompt de entrada para comprobar que un clasificador o router de intenciones es estable ante cambios de entidades.
- Curacion de datasets de seguridad: crear variantes de prompts sensibles cambiando el escenario para evaluar filtros de contenido con mayor cobertura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma de forma cualitativa que el modelo de 9B rinde "significativamente mejor" que la version Mini de 2B, sin cifras.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan aproximadamente 9,65 GB (9.653 millones de parametros a 1 byte por parametro, mas los tensores de vision y MTP en BF16); con cache KV para 8.192 tokens y overhead de runtime, se recomienda un minimo de 16 GB de VRAM y 24 GB para margen comodo.
- GPU recomendadas: cualquier GPU con soporte FP8 nativo, como H100, H200, L40S o Ada Lovelace (RTX 4090, RTX 6000 Ada); en Ampere (A100) el FP8 no tiene aceleracion nativa y se degrada el rendimiento.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantizacion adicional o descarga parcial, siempre que el backend soporte FP8 fine-grained.
- Opciones de despliegue: vLLM (`vllm serve ... --load-format safetensors --max-model-len 8192`), Unsloth Studio con API compatible con OpenAI en el puerto 8888, y Transformers con `AutoModelForImageTextToText`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prompt-Resampler-9B-SFT-Alpha-8K-FP8 | 9,65 B | 8.192 | Resampling de prompts (fine-tune de Qwen3.5-9B) | Apache 2.0 | Hugging Face |
| Prompt-Resampler-9B-SFT-Alpha-8K (BF16) | 9,65 B | 8.192 | Mismo modelo sin cuantizar | Apache 2.0 | Hugging Face |
| Prompt-Resampler Mini (2B, Alpha) | no disponible | no disponible | Version reducida del mismo enfoque | no disponible | Hugging Face |
| Qwen3.5-9B (IT) | 9 B (aproximado) | no disponible | Modelo generalista base | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Release Alpha: el autor advierte de que ciertos comportamientos pueden no cumplir las expectativas y que el modelo puede fallar en prompts con estructura no vista o de gran longitud.
- Solo ingles: no se documenta soporte de otros idiomas, por lo que el resampling en castellano no esta garantizado.
- Riesgo de alucinacion: al reescribir prompts puede alterar involuntariamente la tarea, las restricciones o los valores numericos, invalidando el par original/resample.
- Problema conocido de realismo: la model card menciona escenarios poco realistas generados por el modelo y recomienda anadir una instruccion adicional al system prompt para mitigarlo.
- Dependencia del system prompt: el modelo requiere el system prompt incluido en el repositorio (`default_system_prompt.md`); su uso sin el puede degradar la calidad del resampling.
- Contexto limitado a 8.192 tokens: prompts largos quedan fuera del regimen de entrenamiento y son un punto debil declarado.
- FP8 requiere hardware compatible: en GPUs sin aceleracion FP8 nativa el rendimiento cae y algunos backends pueden no soportar la cuantizacion fine-grained.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5 conviene verificar las condiciones de la licencia del modelo base y de los datos de entrenamiento.
- Bajo nivel de adopcion: 8 descargas y 0 likes en el momento de la consulta, sin validacion externa de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mithulaartigala/Prompt-Resampler-9B-SFT-Alpha-8K-FP8
- Modelo base (BF16): https://huggingface.co/mithulaartigala/Prompt-Resampler-9B-SFT-Alpha-8K
- Dataset de entrenamiento: https://huggingface.co/datasets/mithulaartigala/prompt-resampling-alpaca-gsm8k
- System prompt por defecto: https://huggingface.co/mithulaartigala/Prompt-Resampler-9B-SFT-Alpha-8K-FP8/blob/main/default_system_prompt.md
- Unsloth Studio: https://unsloth.ai
- vLLM: https://github.com/vllm-project/vllm
