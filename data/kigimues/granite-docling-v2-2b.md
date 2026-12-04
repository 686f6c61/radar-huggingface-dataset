# kigimues/granite-docling-v2-2b

## Resumen

Granite Docling V2 2B es un modelo compacto de visión-lenguaje desarrollado por el equipo Docling de IBM, publicado bajo el identificador `kigimues/granite-docling-v2-2b`. Su tarea es convertir la imagen de una página en DocLang, un vocabulario XML que registra el tipo, la posición (bounding box) y el orden de lectura de cada elemento, junto con su contenido: encabezados, párrafos, listas, tablas con celdas combinadas, fórmulas en LaTeX, código, imágenes con sus pies y el texto impreso dentro de ellas, además de cabeceras y pies de página.

El modelo parte de `ibm-granite/granite-4.0-1b` como base y se afina como modelo imagen-texto, con 2.683.522.544 parámetros totales (2B nominales) y un repositorio de 5,4 GB en safetensors. Sucede a SmolDocling y a Granite-Docling 258M, y su propuesta central es que la estructura forme parte de la salida generada, de modo que una sola generación produzca un documento exportable a Markdown, HTML o JSON mediante `docling-core`.

Es relevante ahora porque combina alta precisión de contenido con velocidad de inferencia: declara un 95,8% de contenido (1 − NED) agrupado sobre 20.502 páginas de diez benchmarks, con una distancia de edición que baja del 23,3% de Granite-Docling 258M al 4,2%. Además, ofrece prompts selectivos para decodificar solo tablas, solo fórmulas o solo texto con cajas, y soporte multilingüe ampliado más allá del inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en `ibm-granite/granite-4.0-1b` (transformer), con decodificación especulativa MTP |
| Parametros totales | 2.683.522.544 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un sistema imagen-texto construido sobre el transformer `ibm-granite/granite-4.0-1b` mediante fine-tuning, según la relación `base_model_relation: finetune` de la model card. La salida se emite en DocLang, un vocabulario XML en el que cada etiqueta y cada coordenada ocupan un único token; las bounding boxes se codifican como cuatro location tokens (`x0 y0 x1 y1`) sobre una rejilla de 512 × 512 desde la esquina superior izquierda. Las tablas usan tokens de celda OTSL (`<ched/>` para cabecera, `<fcel/>` para celda rellena, `<nl/>` para salto de fila, más tokens de combinación), las fórmulas se emiten en LaTeX y el formato en línea (negrita, superíndices, escritura manual) se marca dentro del texto corrido.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se indica que DocLang es el sucesor del formato DocTags usado por SmolDocling y Granite-Docling 258M, que una página DocLang se convierte sin pérdida en un `DoclingDocument` y que el formato es lo bastante estricto para validarse mecánicamente. La innovación técnica destacada es la decodificación especulativa MTP, que eleva el rendimiento de unas 7 a unas 10 páginas por segundo en una H100 con vLLM.

## Capacidades

- Conversión de imagen de página a DocLang con tipo, bounding box y orden de lectura por elemento.
- Reconocimiento de estructura: encabezados, párrafos, listas numeradas, cabeceras y pies de página.
- Tablas con estructura completa de celdas, incluidas celdas combinadas y de cabecera, en formato OTSL.
- Fórmulas en LaTeX y marcado de matemáticas en línea, subíndices y superíndices.
- Reconocimiento de código dentro de la página.
- Imágenes: conserva tipo, pie de foto y el texto impreso dentro de ellas; el prompt `[<detailed>]` añade una descripción.
- Prompts selectivos para decodificar únicamente tablas, únicamente fórmulas o únicamente texto con cajas.
- Lectura de escritura manual en notas y formularios, con menor precisión que el texto impreso.
- Capacidades multilingües con especial mejora en chino, japonés, coreano, hindi, ruso y árabe, y en páginas mixtas chino-inglés.
- Exportación del resultado a Markdown, HTML o JSON mediante `docling-core`.
- Soporte de ejecución en Transformers, vLLM y MLX.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Digitalización de archivos documentales: procesar lotes de páginas escaneadas y obtener DocLang validable que se convierte a JSON estructurado para indexación posterior, aprovechando que cada elemento conserva su tipo y su caja.
- Extracción de tablas financieras: usar el prompt selectivo de tablas para que el modelo decodifique solo las tablas de un informe, preservando celdas combinadas y de cabecera en OTSL, y exportarlas a Markdown o JSON para su carga en hojas de cálculo o bases de datos.
- Conversión de documentación técnica a Markdown: transformar manuales con fórmulas, código y figuras en Markdown listo para un repositorio o una wiki, con las fórmulas en LaTeX y los pies de figura incluidos.
- Procesamiento de formularios manuscritos: leer notas y campos rellenados a mano en formularios administrativos, con la advertencia de que el texto impreso sigue siendo más preciso que el manuscrito.
- Pipeline RAG sobre PDFs corporativos: generar representaciones estructuradas de cada página para alimentar un sistema de recuperación, manteniendo el orden de lectura y las cajas para citar fragmentos concretos.
- Digitalización multilingüe: procesar páginas en chino, japonés, coreano o árabe, así como páginas mixtas chino-inglés, en flujos de internacionalización donde los OCR monolingües fallan.
- Enriquecimiento de figuras: usar el prompt `[<detailed>]` para obtener descripciones de las imágenes de un documento, útiles para accesibilidad o para resúmenes automáticos.
- Despliegue de alto rendimiento: servir el modelo con vLLM y decodificación especulativa MTP para alcanzar del orden de 10 páginas por segundo en una H100 en tareas de ingesta masiva.

## Benchmarks y rendimiento

La model card declara los siguientes datos agregados. No se proporcionan resultados por benchmark individual (MMLU, HumanEval, GSM8K u otros), por lo que no se incluyen en tabla.

| Metrica | Valor |
|---|---|
| Contenido 1 − NED agrupado (20.502 paginas, 10 benchmarks) | 95,8% |
| Distancia de edicion frente a Granite-Docling 258M | 4,2% frente a 23,3% |
| Rendimiento en H100 con vLLM y MTP | ~10 paginas/s |
| Rendimiento en H100 con vLLM sin MTP | ~7 paginas/s |
| Edicion Flash (2B) | ~12 paginas/s con la precision del 2B |

La model card indica que el modelo supera a todos los sistemas comparados, incluidos modelos de más del doble de tamaño, y sitúa por delante de dots.mocr, MinerU 2.5 Pro, Chandra, Unlimited-OCR 2 y LightOnOCR 3 en la relación precisión-velocidad representada. No se ofrecen cifras numéricas de esos competidores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.683.522.544 parámetros y pesos en safetensors, el repositorio ocupa 5,4 GB, lo que da una referencia del orden de magnitud en precisión nativa.
- GPU recomendadas: H100 para el rendimiento declarado de ~10 páginas/s con vLLM y MTP; no se detallan otras GPU en la información disponible.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo en la model card; el tamaño de pesos sugiere que podría caber en GPU con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: Transformers, vLLM (`vllm serve`) y MLX.
- Latencia y throughput: ~10 páginas/s en una H100 con vLLM y decodificación especulativa MTP, ~7 páginas/s sin MTP; la edición Flash alcanza ~12 páginas/s con la precisión del 2B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B | 2.683.522.544 | no disponible | 95,8% contenido 1 − NED | apache-2.0 | Hugging Face, vLLM, MLX, Transformers |
| Granite-Docling 258M | 258M (nominal) | no disponible | distancia de edicion 23,3% | no disponible en la informacion | Hugging Face |
| SmolDocling-256M-preview | 256M (nominal) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Granite Docling V2 500M | 500M (nominal) | no disponible | 94,0% contenido 1 − NED, ~18,5 paginas/s | no disponible en la informacion | Hugging Face |

La model card menciona además a dots.mocr, MinerU 2.5 Pro, Chandra, Unlimited-OCR 2, LightOnOCR 3 y Nemotron 3.5 Parse como sistemas comparados en la gráfica de precisión frente a velocidad, pero no aporta sus especificaciones ni sus cifras concretas.

## Limitaciones y advertencias

- El texto impreso sigue siendo más preciso que la escritura manual; la lectura de notas y formularios manuscritos es mejor que en Granite-Docling 258M pero no equiparable al texto impreso.
- El formato de salida es DocLang, un vocabulario estricto; usos fuera de ese formato requieren la conversión mediante `docling-core` y no se garantiza la validez de salidas libres.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar páginas de gran densidad o documentos de varias páginas en una sola pasada.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones de los pesos base `ibm-granite/granite-4.0-1b` antes de un despliegue comercial.
- El rendimiento declarado se mide en una H100 con vLLM y MTP; no hay datos de latencia en otras GPU ni en CPU.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicación reciente sin validación comunitaria todavía.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, por lo que no debe asumirse para flujos de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kigimues/granite-docling-v2-2b
- Informe técnico: https://arxiv.org/abs/2611.37727
- Explorador de benchmarks: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Modelo hermano de 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Predecesor SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Predecesor Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Docling Core: https://github.com/docling-project/docling-core
- Paper OTSL: https://arxiv.org/abs/2305.03393
- Ediciones IBM watsonx de Docling: https://www.ibm.com/products/docling
