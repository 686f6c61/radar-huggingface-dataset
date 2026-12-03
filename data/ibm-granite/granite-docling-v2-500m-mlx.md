# ibm-granite/granite-docling-v2-500m-mlx

## Resumen

Granite Docling V2 500M MLX es la variante para Apple Silicon (formato MLX) del modelo de conversión de documentos de IBM, desarrollado por el equipo Docling de IBM Research. Su función es transformar la imagen de una página en DocLang, un vocabulario XML que registra el tipo de cada elemento, su posición (bounding box) y el orden de lectura, además del contenido: encabezados, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas LaTeX, código, imágenes con sus pies y el texto impreso dentro de ellas, y cabeceras y pies de página.

El modelo emplea una arquitectura de tipo vision-language (image-text-to-text) con un router de densidad aprendido que asigna 64 tokens por tesela en páginas normales y re-codifica páginas densas (periódicos, tipografía CJK pequeña) a 256 tokens por tesela. Con 543,5 millones de parámetros totales, se sitúa por encima de su tamaño en precisión: 94,0 % de contenido (1 − NED) agrupado sobre 20.502 páginas de diez benchmarks, por delante de Nemotron 3.5 Parse (0,6B) y Unlimited-OCR 2 (3,3B).

Es relevante ahora porque sustituye a SmolDocling y Granite-Docling 258M con una reducción del error de edición del 23,3 % al 6,0 %, incorpora multilingüismo reforzado (chino, japonés, coreano, hindi, ruso, árabe) y lectura de manuscritos, y se distribuye con licencia Apache 2.0 en pesos bf16 de unos 1,1 GB ejecutables en un Mac mediante MLX-VLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language image-text-to-text con router de densidad de tokens de visión (familia Granite Docling V2) |
| Parámetros totales | 543.529.218 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt (la model card menciona además hindi y ruso en la mejora multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con librería MLX (repo de 1,2 GB; pesos bf16 de ~1,1 GB) |

## Arquitectura y entrenamiento

El modelo es un sistema visión-lenguaje que recibe una imagen de página y genera directamente DocLang, un vocabulario XML en el que cada etiqueta y cada coordenada ocupan un único token. Las coordenadas se expresan como cuatro location tokens (`x0 y0 x1 y1`) sobre una rejilla de 512 × 512 desde la esquina superior izquierda. Las tablas usan tokens de celda OTSL (`<ched/>` cabecera, `<fcel/>` celda rellena, `<nl/>` salto de fila y tokens de combinación), las fórmulas se emiten en LaTeX y el formato en línea (negrita, superíndice, manuscrito) se marca dentro del texto corrido. Los pies de figura se colocan dentro del elemento tabla, imagen, código o fórmula que describen.

La innovación técnica central es el presupuesto de visión adaptativo: un router de densidad aprendido lee 64 tokens por tesela en páginas ordinarias y re-codifica a 256 tokens por tesela las páginas densas. El modelo base emplea decodificación especulativa MTP (multi-token prediction) según la model card del hermano 2B. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Esta variante MLX es un fine-tune del checkpoint original `ibm-granite/granite-docling-v2-500m` para MLX-VLM en Apple Silicon, con el router de densidad incluido.

## Capacidades

- Conversión de imagen de página a DocLang con tipo de elemento, bounding box y orden de lectura en una sola generación.
- Exportación del resultado a Markdown, HTML o JSON mediante `docling-core`.
- Reconocimiento de tablas con estructura completa de celdas, incluidas celdas combinadas y de cabecera (OTSL).
- Reconocimiento de fórmulas matemáticas en LaTeX y de matemáticas en línea, subíndices y superíndices.
- Detección y lectura de imágenes: tipo, pie de figura y texto impreso dentro de ellas; el prompt `[<detailed>]` añade una descripción.
- Extracción de cabeceras y pies de página, listas numeradas, código y notas al pie.
- Decodificación selectiva: se puede pedir solo tablas, solo fórmulas o solo texto con cajas, y el modelo no decodifica el resto.
- Multilingüismo, con mejora notable frente a Granite-Docling 258M en chino, japonés, coreano, hindi, ruso y árabe, y en páginas mixtas chino-inglés.
- Lectura de manuscritos en notas y formularios, con menor precisión que el texto impreso.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión, audio: solo visión (image-text-to-text); no se documenta modo thinking ni audio.

## Casos de uso

- Digitalización de archivos documentales: procesar lotes de páginas escaneadas y obtener DocLang convertible a Markdown o JSON, preservando orden de lectura y coordenadas para reconstruir el original. El throughput de ~18,5 páginas por segundo en una H100 y la ejecución local en Mac lo hacen viable para corpus grandes.
- Extracción de tablas financieras: pedir únicamente las tablas y obtener estructura OTSL con celdas combinadas y de cabecera, apta para ingestión en hojas de cálculo o bases de datos sin post-procesado geométrico.
- Conversión de papers científicos: recuperar fórmulas en LaTeX, notas al pie y pies de figura con sus coordenadas, lo que permite reconstruir artículos en HTML o Markdown con referencias cruzadas correctas.
- Procesamiento de prensa y documentos densos: el router de densidad re-codifica a 256 tokens por tesela páginas de periódico o tipografía CJK pequeña, donde un OCR convencional pierde columnas y orden de lectura.
- Digitalización multilingüe: manejar páginas en chino, japonés, coreano, árabe o páginas mixtas chino-inglés en un mismo flujo, útil para organismos con fondos documentales heterogéneos.
- Procesamiento de formularios manuscritos: leer notas y campos rellenados a mano en formularios escaneados, con la advertencia de que el texto impreso sigue siendo más fiable.
- Indexación para RAG sobre documentos: generar Markdown estructurado con tablas y fórmulas intactas antes de trocear y vectorizar, lo que mejora la recuperación frente a extracción de texto plano.
- Ejecución local en portátiles Apple: desplegar el pipeline de conversión en un Mac sin GPU dedicada gracias a los pesos bf16 de ~1,1 GB y MLX-VLM.

## Benchmarks y rendimiento

| Métrica | Granite Docling V2 500M | Referencia |
|---|---|---|
| Contenido 1 − NED agrupado (20.502 páginas, 10 benchmarks) | 94,0 % | — |
| Distancia de edición (1 − NED) frente a Granite-Docling 258M | 6,0 % (frente a 23,3 %) | Granite-Docling 258M |
| Throughput en una H100 | ~18,5 páginas/s | — |
| Throughput edición Flash (IBM watsonx) | ~24 páginas/s | — |

Comparativas citadas en la model card: supera a Nemotron 3.5 Parse (0,6B) y Unlimited-OCR 2 (3,3B) en precisión de contenido; el hermano 2B alcanza la mayor precisión a ~10 páginas/s y su edición Flash ~12 páginas/s. No se publican en la información disponible resultados desagregados de MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: los pesos bf16 ocupan ~1,1 GB; el repo completo son 1,2 GB. La memoria adicional depende de la resolución de página y del presupuesto de tokens de visión (64 o 256 por tesela), no cuantificado en la información disponible.
- GPU recomendadas: H100 para el throughput de referencia (~18,5 páginas/s); cualquier GPU con suficiente memoria para bf16.
- Consumer GPU: sí, cabe en GPUs de consumo por tamaño de pesos; la model card no detalla modelos concretos.
- Apple Silicon: soporte nativo mediante MLX-VLM, con el router de densidad incluido; es el objetivo principal de esta variante.
- Opciones de despliegue: MLX-VLM en Apple Silicon; el checkpoint original para otros entornos; ediciones Flash en IBM watsonx. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: ~18,5 páginas/s en una H100 con la configuración recomendada por la model card (2.078 páginas de ParseBench, pico entre 8 y 256 páginas en vuelo).

## Comparativa con modelos similares

| Modelo | Parámetros | Precisión (1 − NED) | Throughput (H100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M | 543,5 M | 94,0 % | ~18,5 págs/s | Apache 2.0 | Hugging Face (MLX y original) |
| Granite Docling V2 2B | ~2 B | mayor que 500M (valor no disponible) | ~10 págs/s | no disponible en la información | Hugging Face (MLX y original) |
| Granite-Docling 258M | 258 M | 1 − NED del 23,3 % | no disponible | no disponible en la información | Hugging Face |
| Nemotron 3.5 Parse | 0,6 B | inferior a 94,0 % | no disponible | no disponible en la información | no disponible |
| Unlimited-OCR 2 | 3,3 B | inferior a 94,0 % | no disponible | no disponible en la información | no disponible |

## Limitaciones y advertencias

- El texto manuscrito se lee con menor precisión que el texto impreso, aunque mejora claramente respecto a Granite-Docling 258M.
- El rendimiento multilingüe, aunque reforzado, se documenta como mejora relativa; no se publican cifras por idioma en la información disponible.
- Riesgo de alucinación en la descripción de imágenes con el prompt `[<detailed>]` y en la interpretación de contenido ambiguo o de baja calidad de escaneo; no se documenta una evaluación específica de este riesgo.
- No se detallan sesgos conocidos ni evaluaciones de robustez en la información proporcionada.
- La longitud de contexto no está disponible, lo que impide garantizar el procesamiento de páginas extremadamente densas sin truncamiento.
- El formato MLX está orientado a Apple Silicon; para otros entornos debe usarse el checkpoint original.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- Las cifras de throughput corresponden a una H100 con la configuración recomendada; el rendimiento en hardware de consumo o en Mac no se cuantifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibm-granite/granite-docling-v2-500m-mlx
- Checkpoint original: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Hermano 2B en MLX: https://huggingface.co/ibm-granite/granite-docling-v2-2b-mlx
- Informe técnico: https://arxiv.org/abs/2611.37727
- Paper OTSL: https://arxiv.org/abs/2305.03393
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- docling-core: https://github.com/docling-project/docling-core
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Ediciones IBM watsonx de Docling: https://www.ibm.com/products/docling
