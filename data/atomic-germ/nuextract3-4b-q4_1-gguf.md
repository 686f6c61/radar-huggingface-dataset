# Atomic-Germ/NuExtract3-4B-Q4_1-GGUF

## Resumen

NuExtract3-4B es un modelo vision-language de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por NuMind, especializado en comprensión de documentos. Combina extracción estructurada de información con conversión de imágenes a Markdown de alta calidad, lo que lo hace adecuado para pipelines de extracción, OCR y preprocesado de RAG sobre escaneos, recibos, formularios, facturas, contratos y tablas. La arquitectura se etiqueta como `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5, adaptada para tareas multimodales de documento.

El modelo acepta entradas multimodales (texto, imágenes o ambas) y produce salidas JSON estructuradas a partir de una plantilla JSON más instrucciones, o Markdown limpio a partir de documentos. Soporta modos de inferencia con y sin razonamiento, es multilingüe en documentos y permite generación de plantillas de extracción a partir de lenguaje natural o del propio documento de entrada.

Esta ficha describe la cuantización GGUF Q4_1 publicada por Atomic-Germ bajo licencia Apache 2.0, derivada del modelo base `numind/NuExtract3`. Es relevante para desarrolladores que necesitan ejecutar un VLM de extracción documental en hardware modesto sin renunciar a las capacidades del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (etiqueta `qwen3_5`), derivada de Qwen 3.5 |
| Parámetros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_1 (esta publicación); el modelo base admite otras cuantizaciones GGUF no detalladas |
| Idiomas soportados | multilingüe (documentos); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta publicación); el modelo base en safetensors |

## Arquitectura y entrenamiento

NuExtract3-4B es un modelo vision-language de tipo transformer con una torre visual y un decodificador de lenguaje, construido sobre una base etiquetada como `qwen3_5`. El modelo está diseñado para razonamiento sobre documentos: procesa imágenes de páginas, texto o combinaciones de ambos, y genera JSON estructurado o Markdown. Soporta dos modos de inferencia, con razonamiento (etiquetas think) y sin razonamiento, lo que permite ajustar latencia y coste según la tarea.

El modelo base `numind/NuExtract3` fue entrenado por NuMind con un enfoque que combina extracción estructurada y conversión de documento a Markdown. La model card menciona una variante entrenada con RL (`NuExtract3.4_4B-RL`) evaluada en su benchmark interno de extracción estructurada, lo que indica uso de aprendizaje por refuerzo en la fase de alineamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas como DPO. La salida de Markdown emplea HTML para tablas, LaTeX para matemáticas y bloques `<figure>` para imágenes.

## Capacidades

- Extracción estructurada de información: entrada (texto e imágenes) más plantilla JSON más instrucciones, con salida JSON.
- Conversión de documento a Markdown: salida con encabezados, tablas en HTML, matemáticas en LaTeX y figuras con descripción.
- Entradas multimodales: texto, imágenes o texto más imágenes, incluyendo documentos con múltiples imágenes.
- Comprensión de documentos variados: escaneos, recibos, formularios, facturas, contratos, tablas, pósteres de películas y planos.
- OCR integrado en el pipeline de extracción y conversión.
- Modos de razonamiento y no razonamiento (etiquetas think).
- Generación de plantillas de extracción a partir de lenguaje natural o del documento de entrada.
- Capacidades multilingües sobre documentos.
- Soporte conversacional según las etiquetas del modelo.
- Compatibilidad con endpoints según las etiquetas de la publicación.

## Casos de uso

- Procesado de facturas y recibos: el modelo recibe la imagen del documento y una plantilla JSON con los campos deseados (importe, fecha, proveedor, líneas de detalle) y devuelve el JSON rellenado, lo que permite automatizar la contabilidad de cuentas a pagar.
- Digitalización de formularios y contratos: con extracción estructurada se pueden mapear campos arbitrarios definidos por plantilla, útil para gestión documental y cumplimiento normativo.
- Preprocesado de RAG: la conversión de documento a Markdown genera texto limpio con tablas en HTML y matemáticas en LaTeX, lo que mejora la calidad de la indexación y la recuperación en sistemas de preguntas y respuestas sobre corpus documentales.
- OCR de documentos escaneados: al combinar OCR con razonamiento visual, el modelo puede extraer datos de escaneos de baja calidad o con layouts complejos donde un OCR clásico fallaría.
- Extracción de tablas y planos: la evaluación interna incluye planos y tablas, por lo que el modelo es adecuado para digitalizar información tabular y esquemas técnicos.
- Generación automática de plantillas de extracción: a partir de la descripción en lenguaje natural de los campos necesarios o del propio documento, el modelo propone la plantilla JSON, lo que reduce el trabajo manual en pipelines nuevos.
- Despliegue en local con cuantización Q4_1: al estar en formato GGUF, puede ejecutarse en entornos con recursos limitados para tareas de extracción por lotes sin depender de APIs externas.

## Benchmarks y rendimiento

Los resultados publicados corresponden al benchmark interno de extracción estructurada de NuMind (aproximadamente 600 documentos de tipos diversos). La puntuación media se calcula comparando los árboles JSON predicho y de referencia. La variante evaluada es `NuExtract3.4_4B-RL`, no directamente esta cuantización Q4_1.

| Modelo | Puntuación media | Fallos | Tokens medios de razonamiento | Tokens medios de respuesta |
|---|---|---|---|---|
| NuExtract3.4_4B-RL | 0,651 ± 0,019 | 27 | 2036 | 1856 |
| gemma-4-E4B-it | 0,538 ± 0,023 | 31 | 3005 | 1287 |
| Qwen3.5-9B | 0,479 ± 0,030 | 170 | 22409 | 1257 |
| Qwen3.5-4B | 0,417 ± 0,031 | 229 | 27177 | 1201 |
| GLM-4.6V-Flash | 0,435 ± 0,026 | 153 | 2989 | 1357 |
| Nemotron-3-Nano-Omni | 0,387 ± 0,028 | 204 | 25827 | 522 |
| Ministral-3-3B | 0,240 ± 0,022 | 344 | 27586 | 362 |

Para la conversión de documento a Markdown, NuMind evaluó 100 documentos con layouts y tablas complejos usando Gemini 3 Flash como juez comparativo frente al documento original. Los rankings coincidieron con votos humanos, pero los resultados numéricos concretos no se incluyen en la información disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_1, los pesos de 4,2 B ocupan aproximadamente 2,5-3 GB; sumando la torre visual y los buffers de contexto, se estima un consumo de 4-6 GB de VRAM para contextos moderados.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en modelos con 6-8 GB o más de VRAM, como RTX 3060, RTX 4060 y superiores, siempre que el contexto no sea muy largo.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para el modelo base en safetensors; transformers con soporte GGUF para prototipado.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia cualitativa, el benchmark del modelo base empleó vLLM con temperatura 0,25 y hasta 65 000 tokens de salida, lo que indica que las tareas de extracción pueden generar respuestas largas y requerir tiempos de inferencia considerables.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación extracción | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NuExtract3-4B (esta cuantización) | 4,2 B | no disponible | 0,651 (variante RL) | Apache 2.0 | GGUF en HF |
| Qwen3.5-4B | no disponible | no disponible | 0,417 | no disponible | HF |
| Gemma-4-E4B-it | no disponible | no disponible | 0,538 | no disponible | HF |
| GLM-4.6V-Flash | no disponible | no disponible | 0,435 | no disponible | HF |

NuExtract3-4B destaca en su categoría por superar a modelos de mayor tamaño como Qwen3.5-9B en extracción estructurada, con muchas menos peticiones fallidas (27 frente a 170) y un consumo de tokens de razonamiento mucho menor. La licencia Apache 2.0 facilita su uso comercial en comparación con alternativas con licencias más restrictivas.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden a la variante `NuExtract3.4_4B-RL`; el rendimiento de esta cuantización Q4_1 puede degradarse ligeramente respecto al modelo en precisión completa.
- Riesgo de alucinación en campos extraídos: como todo modelo generativo, puede inventar valores ausentes en el documento, por lo que se recomienda validación posterior en producción.
- El razonamiento en modelos pequeños puede provocar bucles de repetición y agotar el límite de tokens de salida, como señala la propia model card; conviene limitar la longitud de salida y monitorizar fallos de deserialización JSON.
- La lista concreta de idiomas soportados no está disponible; aunque el modelo se declara multilingüe, la cobertura por idioma no está cuantificada.
- La longitud de contexto no está publicada; los documentos con muchas imágenes o salidas muy largas pueden superar la ventana del modelo.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el enlace de licencia del modelo base para condiciones adicionales.
- El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación de esta cuantización concreta.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/Atomic-Germ/NuExtract3-4B-Q4_1-GGUF
- Modelo base: https://huggingface.co/numind/NuExtract3
- Licencia del modelo base: https://huggingface.co/numind/NuExtract3/blob/main/LICENSE
- Plataforma y API: https://nuextract.ai/
- Blog de NuMind: https://numind.ai/blog
- Discord: https://discord.gg/3tsEtJNCDe
- GitHub: https://github.com/numindai/nuextract
- Demo en Spaces: https://huggingface.co/spaces/numind/NuExtract-3-4B
