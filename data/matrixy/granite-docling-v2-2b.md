# matrixy/granite-docling-v2-2b

## Resumen

Granite Docling V2 2B es un modelo compacto de visión-lenguaje desarrollado por el equipo Docling de IBM, publicado en Hugging Face bajo el identificador `matrixy/granite-docling-v2-2b`. Su función es convertir la imagen de una página (documento escaneado, PDF renderizado o fotografía) en DocLang, un vocabulario XML que registra el tipo, la posición y el orden de lectura de cada elemento junto con su contenido: encabezados, párrafos, listas, tablas con celdas combinadas, fórmulas en LaTeX, código, imágenes con pies y texto impreso, y cabeceras y pies de página. Es el sucesor de SmolDocling y de Granite-Docling 258M.

El modelo parte de `ibm-granite/granite-4.0-1b` como base afinada y suma un codificador visual, alcanzando 2.683.522.544 parámetros totales según los pesos en safetensors (repo de 5,4 GB). La propuesta diferencial es que la estructura forma parte de la salida: cada etiqueta y cada coordenada del bounding box se codifican como un único token, de modo que una página completa consume muchos menos tokens que su equivalente en HTML y el resultado se puede validar mecánicamente y exportar sin pérdida a Markdown, HTML o JSON mediante `docling-core`.

Es relevante ahora porque la extracción fiable de documentos es una tarea de producción masiva y el modelo declara una precisión de 96,5 % en contenido (1 − NED) agrupada sobre 16.205 páginas de nueve benchmarks, por delante de sistemas hasta 2,1 veces más grandes, con un throughput de unas 10 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP. Cubre 12 idiomas y admite despliegue en Transformers, vLLM y MLX.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-lenguaje (codificador visual + transformer decoder) sobre base `ibm-granite/granite-4.0-1b` |
| Parametros totales | 2.683.522.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt (la model card menciona además hindi y ruso en la evaluación multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un sistema image-text-to-text construido por fine-tuning sobre `ibm-granite/granite-4.0-1b`, un transformer decoder de la familia Granite 4.0, al que se acopla un codificador visual para procesar la imagen de la página. La salida no es texto libre sino DocLang, un vocabulario XML en el que cada elemento abre con su tipo, seguido de su bounding box como cuatro tokens de localización (`x0 y0 x1 y1` sobre una rejilla de 512 × 512 desde la esquina superior izquierda) y después su contenido. Las tablas emplean tokens de celda OTSL (`<ched/>` para cabecera, `<fcel/>` para celda rellena, `<nl/>` para salto de fila y tokens de combinación), las fórmulas se emiten en LaTeX y el formato en línea (negrita, superíndices, escritura manual) se marca dentro del texto corrido. Al ser cada etiqueta y cada coordenada un único token, la estructura completa de una página cuesta muchos menos tokens que HTML y el formato es lo bastante estricto para validarse de forma mecánica.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí documenta que el modelo incorpora decodificación especulativa MTP (multi-token prediction), que eleva el rendimiento de aproximadamente 7 a unas 10 páginas por segundo en una H100 con vLLM, y que existe una edición Flash con mayor throughput (unas 12 páginas por segundo) disponible en las ediciones de Docling en IBM watsonx. El formato DocLang es el sucesor de DocTags, el usado por SmolDocling y Granite-Docling 258M.

## Capacidades

- Conversión de imagen de página a DocLang con tipos de elemento, bounding boxes y orden de lectura.
- Reconocimiento de layout: encabezados, párrafos, listas numeradas, notas al pie, cabeceras y pies de página.
- Reconocimiento de tablas con estructura completa de celdas, incluidas celdas combinadas y celdas de cabecera.
- Reconocimiento de fórmulas en LaTeX y de matemáticas en línea, con marcado de subíndices y superíndices.
- Detección y transcripción de código dentro del documento.
- Procesamiento de imágenes: conserva el tipo, el pie de foto y el texto impreso dentro de cada figura; el prompt `[<detailed>]` añade una descripción generada.
- Salida selectiva: se puede pedir solo las tablas, solo las fórmulas o solo el texto con cajas, y el modelo no decodifica el resto.
- Lectura de escritura manual en notas y formularios, con precisión inferior a la del texto impreso.
- Capacidades multilingües, con especial mejora frente a Granite-Docling 258M en chino, japonés, coreano, hindi, ruso y árabe, y en páginas mixtas chino-inglés.
- Exportación sin pérdida del DocLang resultante a `DoclingDocument` y de ahí a Markdown, HTML o JSON mediante `docling-core`.
- No se documenta soporte de tool calling ni de razonamiento agéntico multi-paso.

## Casos de uso

- Digitalización masiva de archivos PDF: renderizar cada página y pasarla por el modelo para obtener DocLang validable y exportarlo a Markdown o JSON, sustituyendo pipelines de OCR más fragmentados por una sola generación que ya incluye layout y orden de lectura.
- Extracción de tablas financieras y técnicas: el modelo conserva la estructura completa de celdas, incluidas combinadas y de cabecera, lo que permite reconstruir tablas complejas en hojas de cálculo o bases de datos sin post-procesado geométrico adicional.
- Conversión de documentación científica: las fórmulas se emiten en LaTeX y las figuras conservan pie y texto interno, lo que facilita migrar papers a HTML o Markdown manteniendo la notación matemática.
- Procesamiento de formularios y notas manuscritas: su capacidad declarada de lectura de escritura manual en notas y formularios lo hace apto para digitalizar encuestas, partes de trabajo o registros clínicos escaneados, aceptando que el texto impreso sigue siendo más preciso.
- Ingesta para RAG sobre documentos corporativos: al pedir únicamente el texto con cajas se reduce la decodificación al mínimo necesario, y la salida estructurada con posiciones permite trocear el documento respetando secciones y tablas antes de indexarlo.
- Archivado y cumplimiento documental multilingüe: con 12 idiomas declarados y buen rendimiento en páginas mixtas chino-inglés, sirve para normalizar expedientes de varias jurisdicciones a un formato único exportable a JSON.
- Extracción selectiva en pipelines de alto volumen: pedir solo las tablas o solo las fórmulas de un lote de páginas reduce el coste por página cuando el resto del contenido no es necesario.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Contenido de página 1 − NED (agrupado, 16.205 páginas, 9 benchmarks) | 96,5 % |
| Distancia de edición frente a Granite-Docling 258M | 3,5 % frente a 20,6 % (seis veces menor) |
| Throughput en una H100 con vLLM y decodificación especulativa MTP | ~10 páginas/s |
| Throughput en una H100 con vLLM sin MTP | ~7 páginas/s |
| Edición Flash (IBM watsonx) | ~12 páginas/s con la precisión del 2B |
| Comparación declarada | por delante de todos los sistemas comparados, incluidos modelos hasta 2,1 veces más grandes |

La model card cita como sistemas de referencia a Nemotron 3.5 Parse, dots.mocr, MinerU 2.5 Pro, Chandra, Unlimited-OCR 2 y LightOnOCR 3, pero no incluye una tabla con las cifras individuales de cada uno en la información disponible. No se han publicado en la información proporcionada resultados de MMLU, HumanEval ni GSM8K, que no son benchmarks aplicables a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,68 mil millones de parámetros, los pesos en safetensors ocupan aproximadamente 5,4 GB en el repo, por lo que en fp16 se sitúa en torno a 5-6 GB solo para pesos.
- GPU recomendadas: H100 para el throughput declarado de 7-10 páginas por segundo con vLLM; el modelo también se ejecuta en Transformers y MLX.
- GPU de consumo: por tamaño, es plausible en tarjetas con 8-12 GB de VRAM o más, aunque la model card no publica requisitos oficiales ni cifras de rendimiento en consumer GPU.
- Opciones de despliegue: `vllm serve`, Hugging Face Transformers y MLX. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: aproximadamente 10 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP, y aproximadamente 7 sin ella; la edición Flash alcanza unas 12 páginas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B | 2,68 B | no disponible | 96,5 % (1 − NED agrupado) | apache-2.0 | Hugging Face, vLLM, MLX, IBM watsonx |
| Granite Docling V2 500M | ~500 M | no disponible | 94,0 % (1 − NED) | no disponible | Hugging Face, IBM watsonx |
| Granite-Docling 258M | 258 M | no disponible | distancia de edición del 20,6 % | no disponible | Hugging Face |
| SmolDocling-256M-preview | 256 M | no disponible | no disponible | no disponible | Hugging Face |
| Nemotron 3.5 Parse | no disponible | no disponible | inferior en el gráfico accuracy-vs-speed | no disponible | no disponible |

El modelo se sitúa por delante de todos los sistemas comparados en precisión, incluidos modelos hasta 2,1 veces más grandes, y su hermano de 500M alcanza 94,0 % a unas 18,5 páginas por segundo (24 en la edición Flash), lo que ofrece un compromiso distinto entre precisión y coste. Las cifras individuales del resto de sistemas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La lectura de texto impreso sigue siendo más precisa que la de escritura manual, según reconoce la propia model card.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a documentos degradados, rotados o de baja resolución.
- Riesgo de alucinación: no evaluado en la información disponible; al generar descripciones de figuras con el prompt `[<detailed>]` el contenido descriptivo es generado y debe revisarse en contextos críticos.
- El formato de salida es estricto (DocLang): una generación malformada requiere validación mecánica y posible reintento antes de convertirla a Markdown, HTML o JSON.
- La longitud de contexto no está publicada, lo que impide estimar el tamaño máximo de página o de documento procesable en una sola pasada.
- La licencia apache-2.0 permite uso comercial, pero el modelo deriva de `ibm-granite/granite-4.0-1b` y conviene verificar las condiciones de la base y de los datasets de entrenamiento antes de un despliegue en producción.
- El repo tiene 32 descargas y 0 likes en el momento de la consulta, y el autor del espacio en Hugging Face es `matrixy`, no la organización `ibm-granite`, por lo que procede confirmar la procedencia y la integridad de los pesos antes de usarlos.
- El throughput declarado se ha medido en una H100 con vLLM y ajustes recomendados; en hardware menor o sin decodificación especulativa el rendimiento será sustancialmente inferior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matrixy/granite-docling-v2-2b
- Informe técnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Modelo hermano de 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- SmolDocling-256M-preview: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Docling Core: https://github.com/docling-project/docling-core
- Paper OTSL: https://arxiv.org/abs/2305.03393
