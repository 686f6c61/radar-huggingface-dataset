# linroex/Qwen3.5-9B-zhtw-reply-lora

## Resumen

`linroex/Qwen3.5-9B-zhtw-reply-lora` es un adaptador LoRA de bajo rango entrenado sobre el modelo base `Qwen/Qwen3.5-9B`, publicado por el usuario linroex bajo licencia Apache 2.0. Su objetivo es forzar que el modelo responda siempre en chino tradicional (繁體中文) independientemente de si la pregunta se formula en ingles, chino simplificado o chino tradicional. El autor lo describe explicitamente como un producto experimental destinado a comparar velocidades de entrenamiento en hardware local (Framework Desktop con PyTorch ROCm), no como un modelo de proposito general.

El adaptador tiene un rango LoRA de 8 con un factor de escala de 20, aplicado sobre todas las capas lineales del transformer, y se entreno durante 585 iteraciones con un batch size de 2 y un learning rate de 1e-5 sobre un conjunto de 585 muestras. El resultado reportado por el autor es una tasa de respuesta en chino tradicional del 99,1 % sobre 216 preguntas de evaluacion, frente al 38,0 % del modelo base sin adaptar.

Su relevancia es limitada fuera del contexto experimental: el formato de pesos es un PyTorch personalizado que no es directamente compatible con PEFT ni con mlx-lm, lo que obliga a implementar manualmente la logica de fusion (`base(x) + 20 * (x @ lora_a @ lora_b)`). No obstante, sirve como ejemplo reproducible de ajuste de comportamiento linguistico mediante LoRA de rango minimo sobre un modelo de ~9B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.5-9B |
| Parametros totales | No disponible (adaptador LoRA de rango 8; repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible (formato de pesos personalizado en safetensors) |
| Idiomas soportados | Chino tradicional (objetivo de entrenamiento); entrada en ingles, chino simplificado y chino tradicional |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con formato PyTorch personalizado (`weights.safetensors`), incompatible con PEFT y mlx-lm |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y escala 20 aplicado a todas las capas lineales del modelo base `Qwen/Qwen3.5-9B` (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). Cada capa lineal ajustada dispone de dos matrices: `lora_a` de dimensiones (in × 8) y `lora_b` de dimensiones (8 × out). La salida se calcula como `base(x) + 20 * (x @ lora_a @ lora_b)`, lo que implica que el adaptador no se puede cargar con las utilidades estandar de PEFT ni con mlx-lm sin una implementacion manual de esa formula.

El entrenamiento se realizo con learning rate 1e-5, batch size 2 y 585 iteraciones sobre un conjunto de 585 muestras, en un Framework Desktop con PyTorch ROCm. El autor no detalla la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el objetivo declarado es unicamente el cambio de idioma de respuesta, no la mejora de calidad o correccion del contenido.

## Capacidades

- Generacion de texto en chino tradicional como idioma de respuesta forzado, independientemente del idioma de la pregunta.
- Cambio de idioma de respuesta: el autor reporta 100 % de respuestas en chino tradicional ante preguntas en ingles, 97,2 % ante preguntas en chino simplificado y 100 % ante preguntas en chino tradicional.
- Capacidades heredadas del modelo base Qwen3.5-9B (razonamiento, codigo, matematicas, tool calling, agentes), aunque no evaluadas por el autor en este adaptador.
- No se documentan capacidades de vision, audio ni modo de pensamiento especificas del adaptador.

## Casos de uso

- Normalizacion de idioma en asistentes conversacionales: el adaptador se usaria como capa de ajuste sobre Qwen3.5-9B para garantizar que las respuestas salgan siempre en chino tradicional en un chatbot orientado a usuarios de Taiwan, Hong Kong o Macao, evitando que el modelo base responda en chino simplificado o en ingles.
- Experimentos de investigacion sobre LoRA de rango minimo: sirve como referencia reproducible para estudiar hasta que punto un rango 8 con escala 20 es suficiente para imponer un comportamiento linguistico global sobre un modelo de ~9B parametros.
- Benchmarking de velocidad de entrenamiento en hardware local: el autor lo diseno explicitamente para comparar velocidades de entrenamiento en Framework Desktop con ROCm, por lo que es util como caso de prueba en estudios de eficiencia de fine-tuning.
- Evaluacion de formatos de pesos no estandar: al no ser compatible con PEFT ni mlx-lm, permite probar pipelines de carga personalizados que implementen la formula `base(x) + 20 * (x @ lora_a @ lora_b)`.
- Filtrado o reescritura de respuestas en pipelines de datos: en un pipeline de generacion sintetica en chino tradicional, el adaptador podria forzar el idioma de salida antes de un postprocesado o validacion posterior.
- Docencia y demostraciones de fine-tuning: como ejemplo didactico de como un LoRA de rango muy bajo puede cambiar un comportamiento de idioma medible con una metrica simple (proporcion de respuestas en el idioma objetivo).

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 216 preguntas, midiendo unicamente la proporcion de respuestas en chino tradicional:

| Metrica | Adaptador LoRA | Modelo base Qwen3.5-9B |
|---|---|---|
| Respuestas en chino tradicional (global, 216 preguntas) | 99,1 % | 38,0 % |
| Respuestas en chino tradicional ante pregunta en ingles | 100 % | No disponible |
| Respuestas en chino tradicional ante pregunta en chino simplificado | 97,2 % | No disponible |
| Respuestas en chino tradicional ante pregunta en chino tradicional | 100 % | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte explicitamente que la metrica solo comprueba el idioma de la respuesta, no la correccion del contenido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base Qwen3.5-9B y de la cuantizacion elegida (no documentada).
- GPU recomendadas: no disponible. El entrenamiento se realizo en un Framework Desktop con PyTorch ROCm, lo que sugiere hardware de consumo con aceleracion AMD, pero el autor no especifica el modelo de GPU.
- Cabe en GPU de consumo: no disponible; el modelo base de ~9B parametros suele requerir cuantizacion para caber en GPUs de 16-24 GB, pero no se aportan datos concretos.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI no son directamente aplicables al adaptador por su formato de pesos personalizado; seria necesario cargar el modelo base y aplicar manualmente la formula LoRA.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con otros adaptadores LoRA de cambio de idioma. A modo orientativo:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| linroex/Qwen3.5-9B-zhtw-reply-lora | LoRA rango 8 sobre Qwen3.5-9B | No disponible | Apache 2.0 | Safetensors personalizado | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | No disponible en la informacion | Safetensors estandar | Hugging Face |
| Otros adaptadores LoRA de idioma | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion proporcionada modelos comparables adicionales con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La evaluacion del autor solo comprueba el idioma de la respuesta, no la correccion factual ni la calidad del contenido; un 99,1 % de respuestas en chino tradicional no implica respuestas correctas.
- El formato de pesos es un PyTorch personalizado incompatible con PEFT y mlx-lm; su uso en produccion exige implementar manualmente la logica de fusion LoRA.
- El adaptador se entreno con solo 585 muestras y 585 iteraciones, lo que limita su generalizacion a dominios y estilos no vistos.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en idiomas distintos del chino tradicional y el ingles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado antes de desplegar.
- El autor lo describe como producto experimental de benchmarking de velocidad de entrenamiento, no como modelo listo para produccion.
- No se documentan requisitos de hardware, latencia ni throughput, por lo que cualquier estimacion de despliegue seria especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/linroex/Qwen3.5-9B-zhtw-reply-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision del modelo base citada por el autor: `c202236235762e1c871ad0ccb60c8ee5ba337b9a`
