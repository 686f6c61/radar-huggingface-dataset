# 335ibro/oathburn-j2s10-ghost-gpu

## Resumen

`335ibro/oathburn-j2s10-ghost-gpu` es un checkpoint publicado en Hugging Face por el usuario 335ibro, con licencia Apache 2.0 y 134.515.008 parámetros según los metadatos del Hub. La model card incluida no describe el checkpoint en sí: reproduce íntegramente la documentación de SmolLM2 de Hugging Face, un modelo de 135M de parámetros con arquitectura de transformer decoder. No hay información que confirme la relación exacta entre este repositorio y SmolLM2, más allá de la coincidencia de tamaño y del texto copiado. El repositorio tiene 0 descargas y 0 likes, y se creó el 1 de enero de 2027.

El modelo se presenta para generación de texto y conversación en inglés, con pesos en safetensors y código personalizado (`custom_code`). Su relevancia práctica es limitada por ahora: al no existir model card propia, benchmarks propios ni un identificador de modelo base claro, solo puede evaluarse como un checkpoint derivado o reempaquetado de un modelo pequeño de 135M.

La información disponible permite caracterizar el tamaño y las capacidades esperables de la familia SmolLM2-135M, pero no verificar si este checkpoint conserva exactamente esas propiedades. Cualquier uso en producción debería ir precedido de una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (según la model card de SmolLM2 incluida) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; la model card muestra inferencia en precisión completa y bfloat16/float16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Según los metadatos y la model card reproduciendo SmolLM2, se trata de un transformer decoder de 135M de parámetros. La model card indica que el modelo base de SmolLM2-135M se entrenó con 2 billones de tokens usando FineWeb-Edu, DCLM y The Stack, además de conjuntos filtrados propios. También señala que la versión instruct se obtuvo mediante SFT con datasets públicos y propios, seguido de DPO con UltraFeedback. Para el modelo de 1.7B se menciona soporte de function calling mediante Synth-APIGen-v0.1, pero no se afirma lo mismo para el tamaño de 135M.

No hay información específica sobre el entrenamiento de `oathburn-j2s10-ghost-gpu`: no se indica si es un fine-tuning, un checkpoint intermedio, un reempaquetado de SmolLM2-135M o un modelo diferente. Tampoco se detallan innovaciones técnicas propias, datos de entrenamiento adicionales ni el procedimiento de alineación aplicado a este checkpoint concreto.

## Capacidades

- Generación de texto y conversación en inglés, según la pipeline declarada (`text-generation`, `conversational`).
- Razonamiento básico e instrucciones simples, si el checkpoint conserva el comportamiento de SmolLM2-135M-Instruct.
- Soporte de código y matemáticas muy limitado a este tamaño; en los benchmarks publicados de SmolLM2-135M-Instruct, GSM8K 5-shot es 1.4.
- Tool calling y function calling: no confirmado para este checkpoint; la model card de SmolLM2 solo lo menciona explícitamente para el modelo de 1.7B.
- Uso en agentes y razonamiento multi-paso: no disponible o no confirmado.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales como visión, audio o modo de razonamiento explícito: no disponibles.
- Carga mediante `transformers`, con soporte de `text-generation-inference` y `endpoints_compatible` según los tags.

## Casos de uso

- Experimentación y prototipado local: el modelo ocupa alrededor de 0.3 GB en el repositorio y puede cargarse en CPU o en una GPU consumer para probar pipelines de generación de texto con `transformers`.
- Generación de texto corto en inglés: útil para completar frases, redactar borradores breves o generar variantes de texto en aplicaciones donde no se requiera alta precisión factual.
- Clasificación o etiquetado ligero mediante prompts: puede emplearse como base para tareas de extracción o clasificación simple en inglés, siempre que se valide el rendimiento en el dominio concreto.
- Evaluación de técnicas de despliegue: por su tamaño reducido, sirve para probar integraciones con TGI, endpoints compatibles o infraestructura de inferencia antes de escalar a modelos mayores.
- Base para fine-tuning ligero: 134 millones de parámetros permiten ajustes con recursos modestos en tareas específicas en inglés, aunque el checkpoint no documenta su procedencia ni su comportamiento previo.
- Filtrado o generación de datos sintéticos a pequeña escala: puede generar textos de entrenamiento o respuestas candidatas que después se revisan y filtran manualmente o con otro modelo.
- Educación y demostraciones: adecuado para explicar cómo funciona un transformer decoder pequeño y cómo se carga un modelo safetensors con código personalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de `335ibro/oathburn-j2s10-ghost-gpu` en la información disponible. La model card incluida reproduce las tablas de SmolLM2, que se muestran a continuación como referencia de la familia, no como evaluación verificada de este checkpoint.

| Metrica | SmolLM2-135M-8k | SmolLM-135M |
|---|---:|---:|
| HellaSwag | 42.1 | 41.2 |
| ARC (Average) | 43.9 | 42.4 |
| PIQA | 68.4 | 68.4 |
| MMLU (cloze) | 31.5 | 30.2 |
| CommonsenseQA | 33.9 | 32.7 |
| TriviaQA | 4.1 | 4.3 |
| Winogrande | 51.3 | 51.3 |
| OpenBookQA | 34.6 | 34.0 |
| GSM8K (5-shot) | 1.4 | 1.0 |

| Metrica | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---:|---:|
| IFEval (Average prompt/inst) | 29.9 | 17.2 |
| MT-Bench | 1.98 | 1.68 |
| HellaSwag | 40.9 | 38.9 |
| ARC (Average) | 37.3 | 33.9 |
| PIQA | 66.3 | 64.0 |
| MMLU (cloze) | 29.3 | 28.3 |
| BBH (3-shot) | 28.2 | 25.2 |
| GSM8K (5-shot) | 1.4 | 1.4 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.54 GB en bfloat16 o float16 para 134,5 millones de parámetros; alrededor de 1 GB incluyendo overhead de activaciones y tokenizer. En la model card de SmolLM2 se muestra un footprint de 723,56 MB para el checkpoint de 135M en un ejemplo de carga.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU para pruebas y prototipado.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna, incluidas GTX/RTX de gamas bajas y portátiles.
- Opciones de despliegue: `transformers` con `torch_dtype=bfloat16` o `float16`; `text-generation-inference` y endpoints compatibles según los tags; llama.cpp, Ollama y TGI no están confirmados para este checkpoint concreto, aunque el tamaño permitiría su conversión si la arquitectura es compatible.
- Latencia y throughput estimados: no disponibles. Para un modelo de 135M en GPU, la latencia debería ser baja, pero no hay mediciones del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `335ibro/oathburn-j2s10-ghost-gpu` | 134,5M | No disponible | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| SmolLM2-135M / SmolLM2-135M-Instruct | 135M | No disponible en la model card | MMLU 31,5 base; IFEval 29,9 instruct | Apache 2.0 | Hugging Face, ampliamente disponible |
| SmolLM-135M / SmolLM-135M-Instruct | 135M | No disponible en la model card | MMLU 30,2 base; IFEval 17,2 instruct | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360M | No disponible en la model card | No incluido en la información disponible | Apache 2.0 | Hugging Face |

La comparación principal es con SmolLM2-135M y SmolLM2-135M-Instruct, de tamaño idéntico o casi idéntico y licencia compatible. No hay datos propios que permitan afirmar que `oathburn-j2s10-ghost-gpu` iguale o supere a esos modelos.

## Limitaciones y advertencias

- La model card del repositorio no describe el checkpoint real, sino que copia la documentación de SmolLM2. No se puede asumir que las capacidades, el contexto o la alineación de SmolLM2-135M se apliquen a este modelo.
- No se documenta la procedencia del checkpoint: autor, método de entrenamiento y relación con un modelo base no están verificados.
- Riesgo alto de alucinación y errores factuales, coherente con un modelo de 135M y con las advertencias de la propia model card de SmolLM2.
- Sesgos heredados de los datos de entrenamiento no cuantificados; no hay evaluación de sesgos para este checkpoint.
- Soporte exclusivo de inglés; el uso en castellano no está garantizado ni evaluado.
- Aparece el tag `custom_code`, que exige ejecutar código del repositorio al cargar el modelo; conviene revisar ese código antes de usarlo en entornos de producción.
- La licencia Apache 2.0 permite uso comercial, pero la falta de documentación del checkpoint dificulta evaluar su idoneidad para producción.
- No hay descargas ni validaciones de la comunidad, por lo que no existe evidencia externa de funcionamiento.
- Para cualquier aplicación real, es imprescindible evaluar el checkpoint con datos propios y compararlo contra SmolLM2-135M-Instruct.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/335ibro/oathburn-j2s10-ghost-gpu
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Modelo base de referencia SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset de SFT de SmolLM2: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset de instrucciones Argilla: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Dataset de preferencias UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Recetas de fine-tuning: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Framework de entrenamiento Nanotron: https://github.com/huggingface/nanotron/tree/main
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
