# gfejer/tuck-qwen3-1.7b-v2-q4

## Resumen

Tuck qwen3 1.7b v2 q4 es un ajuste fino del modelo Qwen3 1.7B de Alibaba, desarrollado por el autor independiente gfejer para la aplicación macOS Tuck, una utilidad de barra de menús que renombra y archiva documentos descargados según su contenido, ejecutándose íntegramente en local. El modelo no es un asistente conversacional general: está especializado en una tarea concreta de clasificación documental y generación de metadatos, devolviendo un objeto JSON con tres campos (tipo de documento, título y emisor) a partir del nombre de archivo, la URL de origen, los metadatos y los primeros 2.000 caracteres del texto.

Se trata de un ajuste QLoRA sobre el modelo base cuantizado a 4 bits, con rango 16, aplicado a las 28 capas y a todas las proyecciones de atención y MLP, durante aproximadamente 2 épocas sobre 5.208 ejemplos. El adaptador se fusiona con el modelo base y se cuantiza a 4 bits en formato MLX, dando un artefacto de 0,97 GB pensado para Macs con 8 GB de memoria. Los pesos suman 1.720.574.976 parámetros.

Su relevancia es acotada pero clara: demuestra un caso de destilación de un modelo grande (DeepSeek V4.1-Flash como profesor) hacia un modelo pequeño ejecutable en hardware de consumo, con un formato de prompt y decodificación restringida a un esquema JSON. La model card indica que esta versión está superada por tuck-qwen3-1.7b-v7s-q4 y que se mantiene por compatibilidad con versiones antiguas de la aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste QLoRA sobre base cuantizada a 4 bits |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrada limitada a 2.000 caracteres de texto por diseno) |
| Tipos de cuantizacion | 4 bits (MLX), artefacto de 0,97 GB |
| Idiomas soportados | hungaro (hu) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo parte de Qwen3 1.7B, un transformer decoder-only, y se ajusta mediante QLoRA con la libreria mlx-lm sobre la versión base cuantizada a 4 bits. La configuración del adaptador es rango 16, aplicado a las 28 capas y a todas las proyecciones de atención y MLP, con un total de 1.300 pasos, batch 8, tasa de aprendizaje 1e-4 con decaimiento coseno y 80 pasos de calentamiento. La pérdida se calcula únicamente sobre la respuesta. Tras el entrenamiento, el adaptador se fusiona con el modelo base y se cuantiza de nuevo a 4 bits.

Los datos de entrenamiento son aproximadamente 5.208 documentos. Incluyen documentos públicos reales: PDFs del corpus CC-MAIN-2021-31 de Digital Corpora y archivos de Office de Common Crawl, mayoritariamente de sitios húngaros y educativos. También se generaron documentos sintéticos con el modelo profesor (facturas, recibos, extractos, billetes, reservas, cartas, contratos, formularios y material de curso), algunos simulando escaneos y fotos, además de capturas de páginas web públicas y algunas fotos de Wikimedia Commons. Parte de los datos pasó por OCR de Apple Vision para que el modelo viera ruido de OCR real. Las etiquetas se destilaron de DeepSeek V4.1-Flash, cuyos términos permiten la destilación. No se usaron archivos personales del autor para entrenar ni etiquetar, solo para evaluación.

## Capacidades

- Clasificación de documentos en un vocabulario cerrado de tipos: invoice, statement, contract, ticket, booking, certificate, form, letter, guide, lecture, notes, exercise, exam, homework, essay, presentation, book, article, whitepaper, datasheet, manual, spec, spreadsheet, screenshot, photo, image y other.
- Generación de un título descriptivo del documento y del emisor, devueltos como objeto JSON con los campos docType, title e issuer.
- Extracción de información a partir de nombre de archivo, URL de origen, tipo de archivo, metadatos y hasta 2.000 caracteres de texto.
- Robustez ante ruido de OCR, al haber sido entrenado con texto procesado por Apple Vision.
- Manejo de documentos en húngaro e inglés, manteniendo los títulos en el idioma del documento.
- Generación con decodificación greedy y restricción a esquema JSON (título de hasta 80 caracteres, emisor de hasta 60) en el flujo de la aplicación.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking más allá de la etiqueta think vacía incluida en el formato del prompt.

## Casos de uso

- Renombrado automático de documentos descargados: la aplicación Tuck usa el modelo para generar un nombre de archivo descriptivo a partir del tipo, título y emisor, sustituyendo nombres genéricos como "download.pdf" por etiquetas legibles y consistentes.
- Archivado y clasificación en carpetas: los tres campos devueltos permiten que código determinista construya la ruta de destino; la fecha se toma siempre de la descarga, nunca del modelo, lo que evita errores de fechas inventadas.
- Clasificación de facturas y recibos: el modelo reconoce el tipo invoice y extrae el emisor y un título con el concepto facturado, útil para organizar documentación financiera personal o de pequeña empresa.
- Procesamiento de correspondencia y contratos: identifica cartas, contratos y formularios, y extrae el emisor, lo que facilita separar comunicaciones oficiales de otro material.
- Organización de material educativo: distingue apuntes, ejercicios, exámenes, presentaciones y artículos, un caso alineado con la composición del dataset de entrenamiento (sitios educativos húngaros).
- Digitalización de documentos escaneados con OCR: al haber visto ruido de OCR durante el entrenamiento, tolera texto imperfecto procedente de escaneos y fotos de documentos.
- Despliegue en Macs de 8 GB de memoria: con un consumo pico de 1,8 GB y unos 0,3 s por documento (mediana en M5 Pro), es adecuado para procesamiento local sin conexión ni envío de datos a la nube.

## Benchmarks y rendimiento

La model card reporta una evaluación sobre 290 documentos reales con etiquetas revisadas manualmente, incluyendo un conjunto reservado de 137 documentos públicos nunca usados para ajuste. Un documento se considera correcto cuando coinciden el tipo, el título (con criterio laxo) y el emisor.

| Modelo | Precision en conjunto reservado (tipo, titulo y emisor correctos) |
|---|---|
| Tuck qwen3 1.7b v2 q4 (este modelo) | 47% |
| Tuck qwen3 4b v6 q6g32 | 58% |
| Modelo profesor (DeepSeek V4.1-Flash) | 64% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El rendimiento medido es de aproximadamente 0,3 s por documento (mediana, M5 Pro) con un pico de memoria de 1,8 GB.

## Requisitos de hardware

- VRAM o memoria unificada: el artefacto pesa 0,97 GB y el pico medido es de 1,8 GB, por lo que encaja en equipos con 8 GB de memoria unificada.
- Hardware objetivo: Macs con Apple Silicon; el modelo está en formato MLX y la librería declarada es mlx. El rendimiento reportado se midió en un M5 Pro.
- GPU dedicadas: no disponible; no se han publicado pruebas en A100, H100 ni RTX 4090, y el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en el ecosistema Apple Silicon; para NVIDIA habría que reconvertir los pesos, algo no documentado en la información disponible.
- Opciones de despliegue: mlx-lm (load y generate), con el archivo tuck-model.json que define los marcadores de chat, la versión del prompt y la longitud de entrada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,3 s por documento en M5 Pro; el throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (conjunto reservado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tuck qwen3 1.7b v2 q4 | 1.720.574.976 | no disponible | 47% | Apache 2.0 | Hugging Face, formato MLX 4 bits |
| Tuck qwen3 4b v6 q6g32 | no disponible en la informacion proporcionada | no disponible | 58% | no disponible en la informacion proporcionada | Hugging Face |
| Tuck qwen3 1.7b v7s q4 | no disponible en la informacion proporcionada | no disponible | igual de preciso que esta version, con titulos mas cortos (segun la model card) | no disponible en la informacion proporcionada | Hugging Face |
| Qwen3 1.7B (base) | 1.700 millones aprox. | no disponible | no evaluado en esta tarea | Apache 2.0 | Hugging Face |

La comparación con el modelo base no es significativa para esta tarea porque el ajuste cambia el comportamiento hacia un formato de prompt y salida específicos. El propio autor indica que la versión v7s sustituye a esta v2.

## Limitaciones y advertencias

- El modelo está construido para el prompt y el formato de entrada de Tuck; no es un modelo de chat general y su uso fuera de ese formato no está garantizado.
- Entrenado principalmente con documentos en húngaro e inglés; otros idiomas funcionan peor.
- Menos preciso que el modelo de 4B, sobre todo en el campo issuer: a veces confunde el sitio de origen del archivo con la organización emisora. La aplicación descarta un emisor que el documento no menciona.
- Los títulos pueden ser demasiado genéricos o demasiado detallados.
- Riesgo de alucinación en los campos generados: el modelo puede inventar un emisor o un título que no se corresponde con el contenido, por lo que el código de la aplicación aplica validación y longitudes máximas.
- Los tipos screenshot, photo e image siguen en el vocabulario, pero la aplicación deja las imágenes sin procesar.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ha publicado el código de la aplicación Tuck, lo que limita la reproducibilidad del flujo completo.
- Esta versión está marcada como superada por tuck-qwen3-1.7b-v7s-q4; se mantiene solo por compatibilidad con versiones antiguas de la aplicación.
- No se documentan sesgos específicos más allá de la composición del dataset (predominio de documentos húngaros y educativos), lo que puede reducir el rendimiento en otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gfejer/tuck-qwen3-1.7b-v2-q4
- Modelo base Qwen3 1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo sucesor tuck-qwen3-1.7b-v7s-q4: https://huggingface.co/gfejer/tuck-qwen3-1.7b-v7s-q4
- Modelo de 4B por defecto: https://huggingface.co/gfejer/tuck-qwen3-4b-v6-q6g32
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Digital Corpora (corpus CC-MAIN-2021-31): https://digitalcorpora.org
- Common Crawl: https://commoncrawl.org
- Wikimedia Commons: https://commons.wikimedia.org
