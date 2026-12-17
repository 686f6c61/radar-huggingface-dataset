# expandaix/expand-extract-large

## Resumen

Expand Extract large es un modelo de extracción estructurada de información desarrollado por expandaix. Se construye sobre el modelo base google/gemma-4-12B-it mediante un adaptador LoRA (rango 32 en todas las capas lineales del modelo de lenguaje) y unas cabezas de extracción entrenadas específicamente para la tarea. El modelo recibe un documento en texto plano junto con un conjunto de campos tipados (texto, número, fecha, hora, fecha-hora, duración o lista) y devuelve un valor por campo, o `null` cuando el documento no contiene la información solicitada.

La propuesta técnica combina las cabezas de extracción con el modelo de lenguaje: las cabezas leen el documento una vez y redactan todos los campos, principalmente señalando el texto que responde a cada uno; después el modelo escribe todos los campos en paralelo como continuaciones independientes de un prompt compartido y toma los tokens de los borradores cuando coinciden con lo que él mismo escribiría. El resultado son respuestas greedy del propio modelo obtenidas en unas pocas pasadas por petición.

Es relevante porque aborda un problema práctico de producción (extracción de datos estructurados de documentos con tipado estricto y manejo explícito de campos ausentes) con una latencia medida de 0,272 segundos por petición en una A100 y un Extract Index de 89,45 sobre las 1.997 peticiones de SQuAD 2.0 con preguntas barajadas. Forma parte de una familia de tres tamaños (small, medium y large) sobre distintos modelos base de Gemma 4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje transformer (Gemma 4 12B) con adaptador LoRA (rango 32 en todas las capas lineales) y cabezas de extracción entrenadas |
| Parámetros totales | No disponible (modelo base Gemma 4 12B; el repo pesa 0,7 GB, correspondiente al adaptador y las cabezas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (la model card no especifica; el modelo base es Gemma 4 12B-it) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, heads.safetensors) con configuración PEFT |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre google/gemma-4-12B-it, con rango 32 aplicado a todas las capas lineales del modelo de lenguaje, más unas cabezas de extracción separadas (`heads.safetensors`) cuya configuración lee el código desde `turion_extract.json`. El mecanismo de inferencia descrito en la model card es un esquema de borrador y verificación: las cabezas leen el documento una vez y generan borradores para todos los campos (mayoritariamente apuntando al texto que responde a cada campo); después el modelo escribe todos los campos en paralelo como continuaciones independientes del prompt compartido, tomando los tokens de los borradores cuando coinciden con lo que el modelo generaría. Las respuestas finales son las respuestas greedy del propio modelo en unas pocas pasadas por petición.

El entrenamiento utiliza los splits de entrenamiento de seis datasets públicos (SQuAD 2.0, DROP, TAT-QA, CUAD, CORD v2 y Few-NERD) más documentos sintéticos, excluyendo explícitamente cualquier documento que aparezca en el conjunto de evaluación Extract Index. El adaptador y las cabezas se entrenaron conjuntamente en una primera fase; después se reentrenaron las cabezas sobre las propias respuestas del modelo con el adaptador congelado. El pipeline de entrenamiento está disponible en el repositorio de GitHub del proyecto. La arquitectura de las cabezas y el diseño del prompt provienen de Turion Extract alpha (Turion AI, Apache-2.0).

## Capacidades

- Extracción estructurada de campos tipados: texto, número (con unidad y decimales opcionales), fecha, hora, fecha-hora, duración y lista.
- Manejo explícito de campos ausentes: devuelve `null` cuando el documento no contiene la información.
- Instrucciones por campo: cada campo puede incluir una descripción textual (`instructions`) para desambiguar qué se debe extraer.
- Procesamiento de documentos en texto plano como entrada, con múltiples campos extraídos en una sola petición.
- Generación de texto conversacional (pipeline `text-generation`), heredada del modelo base.
- Capacidad multilingüe: no disponible en la información proporcionada (el modelo base es Gemma 4 12B-it, pero la model card no detalla idiomas).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Extracción de datos de facturas: el modelo recibe el texto de una factura y un esquema con campos como número de factura, total con unidad y decimales, fecha de emisión, plazo de pago en días y número de orden de compra. Devuelve cada valor tipado o `null` si no aparece, lo que permite alimentar sistemas de contabilidad sin parseo ad hoc.
- Procesamiento de contratos (CUAD): extracción de cláusulas y metadatos contractuales con campos tipados y listas, aprovechando que el entrenamiento incluye el dataset CUAD y que el modelo maneja campos ausentes de forma explícita.
- Digitalización de recibos y tickets (CORD v2): extracción de importes, fechas y líneas de producto desde el texto OCR de recibos, con el campo `list` para elementos repetidos.
- Preguntas sobre documentos financieros (TAT-QA): extracción de cifras y magnitudes con unidad y decimales desde informes financieros, donde el tipado numérico evita errores de formato.
- Reconocimiento de entidades con esquema definido (Few-NERD): extracción de entidades de tipos arbitrarios definidos por el usuario mediante el campo `list` y las instrucciones por campo.
- Enriquecimiento de pipelines documentales a escala: con 0,272 segundos por petición en una A100 y un Extract Index de 89,45, el modelo es adecuado para procesar lotes de documentos en procesos batch donde se prioriza el rendimiento por petición sobre la flexibilidad conversacional.
- Extracción con campos condicionales: el uso de `instructions` por campo permite adaptar el esquema sin reentrenar, por ejemplo para distinguir el número de orden de compra del número de factura en documentos con campos similares.

## Benchmarks y rendimiento

La model card publica el Extract Index, medido con las preguntas de SQuAD 2.0 barajadas sobre las 1.997 peticiones, y los segundos por petición en una A100 con una petición a la vez:

| Modelo | Base | Extract Index | Segundos por petición |
|---|---|---|---|
| expand-extract-small | Gemma 4 E2B | 83,25 | 0,109 |
| expand-extract-medium | Gemma 4 E4B | 86,38 | 0,150 |
| expand-extract-large (este modelo) | Gemma 4 12B | 89,45 | 0,272 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para este modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 26 GB para este modelo, según la model card.
- GPU: la medición de latencia se realizó en una NVIDIA A100. El requisito indicado por el autor es Linux y una GPU NVIDIA.
- GPU de consumo: no disponible en la información proporcionada; con 26 GB de VRAM no cabe en GPUs de consumo de 24 GB o menos sin cuantización, y no se documentan opciones de cuantización.
- Despliegue: el paquete oficial expand-extract (Python, gestionado con uv) descarga los pesos y el modelo base fijado en el primer uso. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,272 segundos por petición en una A100 con una petición a la vez. La carga del modelo compila todas las formas de pasada, lo que tarda varios minutos.
- Requisito adicional: el modelo base Gemma 4 12B está restringido (gated), por lo que hay que aceptar los términos en su página y autenticarse con `hf auth login`.

## Comparativa con modelos similares

| Modelo | Base | Extract Index | Segundos por petición | Licencia |
|---|---|---|---|---|
| expand-extract-small | Gemma 4 E2B | 83,25 | 0,109 | Apache-2.0 |
| expand-extract-medium | Gemma 4 E4B | 86,38 | 0,150 | Apache-2.0 |
| expand-extract-large | Gemma 4 12B | 89,45 | 0,272 | Apache-2.0 |

La comparación con modelos de otras familias dedicados a extracción estructurada no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para extracción de campos tipados, no como asistente conversacional general; su uso fuera del formato de petición del Extract Index no está documentado.
- La tokenización debe usar la incluida en el repositorio (`tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`), que difiere ligeramente del tokenizador actual de Gemma 4 12B en Hugging Face.
- El modelo base Gemma 4 12B está restringido: es necesario aceptar sus términos y autenticarse antes de descargarlo.
- Requiere aproximadamente 26 GB de VRAM y una GPU NVIDIA en Linux; no se documentan alternativas de cuantización ni despliegue en CPU.
- La carga inicial compila todas las formas de pasada y tarda varios minutos, lo que afecta a arranques en frío y despliegues con escalado frecuente.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles en la información proporcionada. Al ser un modelo de extracción con salida `null` para campos ausentes, el riesgo principal es la extracción incorrecta de valores presentes en el documento, no la invención de contenido.
- La licencia Apache-2.0 del adaptador y las cabezas es compatible con uso comercial, pero el uso del modelo base está sujeto a los términos de Gemma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expandaix/expand-extract-large
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo small: https://huggingface.co/expandaix/expand-extract-small
- Modelo medium: https://huggingface.co/expandaix/expand-extract-medium
- Repositorio del paquete y pipeline: https://github.com/expandai/expand-extract
- Blog post con metodología y resultados: https://expand.ai/blog/fast-accurate-structured-data-from-documents
