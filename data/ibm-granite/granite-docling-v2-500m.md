# ibm-granite/granite-docling-v2-500m

## Resumen

Granite Docling V2 500M es un modelo vision-lenguaje especializado en conversión de documentos, desarrollado por el equipo Docling de IBM (bajo la organización `ibm-granite`). Su tarea no es la conversación general, sino transformar la imagen de una página en **DocLang**, un vocabulario XML que registra el tipo, la posición (bounding box) y el orden de lectura de cada elemento, además de su contenido: encabezados, párrafos, listas, tablas con celdas combinadas, fórmulas LaTeX, código, imágenes con sus pies y el texto impreso dentro de ellas, y cabeceras y pies de página.

El modelo es un finetune de `ibm-granite/granite-4.0-350m` con 576,6 millones de parámetros totales (576.574.722 según los pesos en safetensors), empaquetado para `transformers` y `vLLM`. Sucesor de SmolDocling y Granite-Docling 258M, introduce dos innovaciones destacables: un **enrutador de densidad de visión aprendido** que lee 64 tokens por tesela en páginas normales y re-codifica páginas densas (periódicos, tipografía CJK pequeña) a 256 tokens por tesela, y un esquema de salida donde cada etiqueta y cada coordenada es un único token, lo que reduce drásticamente el coste de secuencia frente a HTML.

Es relevante ahora porque ofrece una precisión (94,0 % de contenido 1 − NED agregado sobre 20.502 páginas de diez benchmarks) superior a sistemas de mayor tamaño como Nemotron 3.5 Parse (0,6B) y Unlimited-OCR 2 (3,3B), manteniendo un rendimiento de unas 18,5 páginas por segundo en una sola H100 con decodificación especulativa MTP. Todo ello bajo licencia Apache 2.0 y con soporte de 12 idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (finetune de `ibm-granite/granite-4.0-350m`); codificador visual con enrutador de densidad adaptativo |
| Parámetros totales | 576.574.722 (576,6 M) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo solo publica safetensors; el tamaño del repo es 1,2 GB) |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Granite 4.0 350M y añade capacidad visual para la tarea `image-text-to-text`. La entrada es una imagen de página; la salida es DocLang, un XML donde cada elemento se abre con su tipo, seguido de su bounding box como cuatro *location tokens* (`x0 y0 x1 y1` sobre una rejilla de 512 × 512 desde la esquina superior izquierda) y de su contenido. Las tablas usan tokens de celda OTSL (`<ched/>` para cabecera, `<fcel/>` para celda rellena, `<nl/>` para salto de fila, más tokens de fusión); las fórmulas se emiten en LaTeX y el formato en línea (negrita, superíndice, escritura manual) se marca dentro del texto corrido. Cada etiqueta y cada coordenada ocupa un único token, de modo que la estructura completa de una página cuesta muchos menos tokens que un HTML equivalente.

La innovación central en el lado visual es el **presupuesto de visión adaptativo**: un enrutador de densidad aprendido decide, por página, entre 64 tokens por tesela (páginas ordinarias) y 256 tokens por tesela (páginas densas como periódicos o impresión CJK pequeña), re-codificando solo cuando la página lo necesita. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información no está disponible en los materiales consultados. Sí se documenta que la salida DocLang se convierte sin pérdida a un `DoclingDocument` mediante `docling-core`, y de ahí a Markdown, HTML o JSON.

## Capacidades

- Conversión de página completa a DocLang en una sola generación, con tipo, bounding box y orden de lectura por elemento.
- Reconocimiento de layout: encabezados, párrafos, listas numeradas, cabeceras y pies de página, notas al pie.
- Tablas con estructura completa de celdas, incluidas celdas combinadas y de cabecera, con tokens OTSL.
- Reconocimiento de fórmulas en LaTeX, tanto en bloque como en línea.
- Detección de código y marcado de formato en línea (negrita, subíndice, superíndice, escritura manual).
- Lectura de imágenes: conserva el tipo de imagen, su pie y el texto impreso dentro de ella; el prompt `[<detailed>]` añade una descripción.
- Prompts selectivos: se puede pedir solo las tablas, solo las fórmulas o solo el texto con cajas, y el modelo no decodifica nada más.
- Multilingüe en 12 idiomas, con mejora explícita frente a Granite-Docling 258M en chino, japonés, coreano, hindi, ruso y árabe, y en páginas mixtas chino-inglés.
- Lectura de escritura manual en notas y formularios, con precisión inferior a la del texto impreso.
- Exportación a Markdown, HTML o JSON vía `docling-core`.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso de agentes; la tarea es de parseo estructurado.

## Casos de uso

- Digitalización masiva de archivos PDF escaneados: el modelo convierte cada página en DocLang y de ahí a Markdown o JSON, preservando orden de lectura y coordenadas para auditoría; a 18,5 páginas por segundo en una H100, un lote de 100.000 páginas es viable en pocas horas con varias GPU.
- Extracción de tablas financieras y técnicas: los tokens OTSL conservan celdas combinadas y de cabecera, lo que permite reconstruir la tabla completa en lugar de una transcripción plana, algo crítico en informes anuales y fichas de producto.
- Ingesta de documentación científica para RAG: la conversión de fórmulas a LaTeX y la separación de secciones y figuras con sus pies facilitan el chunking semántico y la recuperación precisa en corpus de papers.
- Procesamiento de prensa y documentos densos: el enrutador de densidad re-codifica a 256 tokens por tesela las páginas de periódico o de tipografía CJK pequeña, donde los modelos de OCR convencionales pierden texto.
- Automatización de formularios manuscritos: lectura de notas y formularios rellenados a mano, con salida estructurada que se puede mapear a campos de base de datos mediante el esquema DocLang.
- Enriquecimiento de repositorios documentales multilingües: al cubrir 12 idiomas y páginas mixtas, un mismo pipeline sirve para corpus en español, alemán, árabe o chino sin cambiar de modelo.
- Extracción selectiva de bajo coste: pedir únicamente las tablas o únicamente las fórmulas de un lote de páginas reduce la longitud de salida y, por tanto, el coste de inferencia en pipelines donde solo interesa un tipo de elemento.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Contenido 1 − NED agregado (20.502 páginas, 10 benchmarks) | 94,0 % |
| Distancia de edición frente a Granite-Docling 258M | 6,0 % frente a 23,3 % (casi cuatro veces menor) |
| Throughput en una H100 con vLLM y decodificación especulativa MTP | ~18,5 páginas/s |
| Throughput en una H100 sin decodificación especulativa | ~14 páginas/s |
| Comparación cualitativa | Por delante de Nemotron 3.5 Parse (0,6B) y Unlimited-OCR 2 (3,3B) en precisión agregada |

No se han publicado en la información disponible resultados desglosados por benchmark individual (MMLU, HumanEval, GSM8K u otros), ni cifras de latencia por página. La model card remite al explorador de benchmarks en `docling.ai/benchmarks` y al informe técnico para el detalle.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 576,6 M de parámetros y pesos en safetensors (repo de 1,2 GB), la inferencia en precisión nativa requiere del orden de 1,2 GB de pesos más memoria para activaciones y caché visual, por lo que cabe holgadamente en GPU de consumo.
- GPU recomendadas: H100 para el throughput documentado (~18,5 páginas/s con MTP); cualquier GPU con suficiente VRAM para los pesos sirve para inferencia básica.
- GPU de consumo: sí, cabe en tarjetas consumer con varios GB de VRAM; no se especifican modelos concretos ni cifras medidas en la información disponible.
- Opciones de despliegue: `transformers` y `vLLM` (`vllm serve`), con decodificación especulativa MTP en vLLM. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~18,5 páginas/s en una H100 con MTP y ~14 sin él, medidos sobre 2.078 páginas de ParseBench con 8–256 páginas en vuelo. No hay datos de latencia por página ni de rendimiento en otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Precisión (1 − NED agregado) | Throughput en H100 | Licencia | Notas |
|---|---|---|---|---|---|
| Granite Docling V2 500M | 0,58B | 94,0 % | ~18,5 págs/s (con MTP) | Apache 2.0 | Salida DocLang con bounding boxes y orden de lectura |
| Granite Docling V2 2B | 2B (no confirmado en la información) | No disponible | ~10 págs/s | No disponible | Hermano mayor de la misma familia; edición Flash a ~12 págs/s |
| Nemotron 3.5 Parse | 0,6B | Inferior a 94,0 % según la comparativa del autor | Inferior según la gráfica del autor | No disponible | Usa su propio drafter DFlash2 |
| Unlimited-OCR 2 | 3,3B | Inferior a 94,0 % según la comparativa del autor | Inferior según la gráfica del autor | No disponible | Sistema de mayor tamaño y menor precisión agregada |
| Granite-Docling 258M | 0,258B | Distancia de edición 23,3 % (frente al 6,0 % de V2 500M) | No disponible | No disponible | Predecesor directo |

Los datos de Nemotron 3.5 Parse y Unlimited-OCR 2 provienen únicamente de la comparativa publicada por el autor del modelo; no se dispone de mediciones independientes en la información consultada. Para el hermano 2B no se detallan parámetros ni licencia en los materiales disponibles.

## Limitaciones y advertencias

- La precisión en escritura manual es inferior a la de texto impreso, según reconoce la propia model card.
- El modelo está especializado en parseo de documentos: no es un modelo conversacional general y no se documentan capacidades de tool calling ni de agentes.
- La salida es DocLang, un formato propio; su uso práctico requiere `docling-core` para convertir a Markdown, HTML o JSON, lo que añade una dependencia al pipeline.
- Las coordenadas se expresan sobre una rejilla fija de 512 × 512; la resolución efectiva de las bounding boxes está limitada por esa rejilla.
- No se dispone de información sobre sesgos, tasas de alucinación medidas, número de tokens de entrenamiento ni composición del dataset, lo que dificulta evaluar riesgos de dominio.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar los términos de los modelos base y de los datasets de entrenamiento, no detallados en la información disponible.
- Los benchmarks de comparación con competidores proceden del propio autor; no se han verificado de forma independiente en la información consultada.
- No se documentan tipos de cuantización ni soporte en llama.cpp u Ollama, lo que limita el despliegue en entornos sin GPU o con vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Informe técnico: https://arxiv.org/abs/2611.37727
- Paper de OTSL: https://arxiv.org/abs/2305.03393
- Explorador de benchmarks: https://docling.ai/benchmarks
- Demo (Space): https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Librería docling-core: https://github.com/docling-project/docling-core
- Hermano 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-350m
- Predecesor SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Predecesor Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Ediciones comerciales en IBM watsonx: https://www.ibm.com/products/docling
