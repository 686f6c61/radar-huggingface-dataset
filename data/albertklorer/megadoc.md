# albertklorer/megadoc

## Resumen

MegaDoc es un modelo de visión-lenguaje (VLM) especializado en el parseo de documentos de múltiples páginas a Markdown estructurado. Lo desarrolla Albert Klorer y se construye sobre Qwen/Qwen3.8-27B mediante un ajuste fino con LoRA de rango 32 fusionado, sin modificaciones arquitectónicas ni post-procesado. Su propuesta central es resolver el parseo de un PDF o secuencia de imágenes completo en una única petición, manteniendo coherencia entre páginas (tablas que cruzan de una página a otra, orden de lectura, encabezados).

El modelo se entrenó sobre 256 documentos revisados (1.646 páginas) y reporta 86,09 en MPDocBench-Parse, una mejora de +13,04 puntos sobre el modelo base, además de 91,93 en OmniDocBench v1.6 en modo zero-shot (+7,30 sobre la base). Con 27.781.427.952 parámetros y una ventana de contexto de 262.144 tokens, está pensado para entornos de producción documental donde la fidelidad estructural (fórmulas LaTeX, tablas HTML, figuras con bounding boxes) es crítica.

Es relevante ahora porque compite directamente con pipelines de OCR por página seguidos de post-procesado, ofreciendo una alternativa end-to-end en una sola pasada y liderando la métrica de tablas truncadas entre páginas (92,67). La licencia Apache 2.0 y su compatibilidad con vLLM facilitan su adopción en infraestructura existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basada en Qwen/Qwen3.8-27B (LoRA rango 32 fusionado, sin modificaciones) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | bfloat16 (referencia); no se documentan otras en la informacion disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MegaDoc parte de Qwen/Qwen3.8-27B, un VLM con torre de visión y decodificador de lenguaje, y aplica un ajuste fino supervisado con LoRA de rango 32 que posteriormente se fusiona en los pesos base en bfloat16. No introduce cambios arquitectónicos ni módulos adicionales: toda la especialización proviene de los datos y del prompt de conversión. El entrenamiento se realizó sobre 256 documentos multi-página revisados manualmente (1.646 páginas en total), orientados a la conversión de documentos completos a Markdown en una sola petición.

La innovación principal no es arquitectónica sino de flujo: el modelo procesa secuencias de hasta 64 imágenes por prompt dentro de una ventana de 262.144 tokens, lo que permite mantener coherencia entre páginas para tablas que se extienden, orden de lectura y jerarquía de encabezados. El prompt de referencia especifica el formato de salida (LaTeX para fórmulas, HTML para tablas, sintaxis `![](pageN_x1_y1_x2_y2.jpg)` para figuras con coordenadas normalizadas a una rejilla de 1000x1000) y se aplica con decodificación greedy y thinking desactivado. No se documenta en la información disponible el uso de RLHF o DPO, ni el volumen total de tokens de entrenamiento.

## Capacidades

- Parseo de documentos completos (PDF o secuencias de imágenes) a Markdown estructurado en una sola petición.
- Reconocimiento de texto (OCR) con preservación de estructura: encabezados, párrafos, listas.
- Conversión de fórmulas matemáticas a LaTeX, con delimitadores `\(...\)` para inline y `\[...\]` para bloque.
- Conversión de tablas a HTML envuelto en etiquetas `<table>`, incluyendo tablas que cruzan páginas.
- Detección de figuras con coordenadas de bounding box normalizadas y emisión de etiquetas Markdown con nombre de página.
- Determinación del orden de lectura en documentos multi-columna.
- Procesamiento multi-página con contexto largo (hasta 262.144 tokens y 64 imágenes por prompt en la configuración probada).
- Modo conversacional (pipeline image-text-to-text) con soporte de etiquetas think desactivables mediante `enable_thinking=False`.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.

## Casos de uso

- Digitalización de contratos y expedientes multi-página: el modelo convierte un PDF completo en Markdown en una sola pasada, preservando tablas que cruzan páginas y el orden de lectura, lo que reduce la necesidad de pipelines de OCR por página con post-procesado.
- Extracción de tablas financieras: gracias a su rendimiento en tablas truncadas entre páginas (92,67 en MPDocBench), es adecuado para informes anuales y balances donde las tablas se extienden a lo largo de varias páginas.
- Conversión de artículos científicos a Markdown con LaTeX: la puntuación de 91,77 en fórmulas de OmniDocBench lo hace útil para ingerir papers en repositorios de conocimiento o sistemas RAG.
- Ingesta documental para RAG: al generar Markdown estructurado con encabezados y tablas HTML, el resultado se puede fragmentar y indexar directamente en bases vectoriales, mejorando la recuperación frente a texto plano de OCR.
- Procesamiento de manuales técnicos y documentación de producto: la detección de figuras con bounding boxes permite conservar referencias visuales dentro del Markdown generado, útil para wikis internas y portales de soporte.
- Archivado y migración de documentación heredada: digitalización de escaneos con upscaling Lanczos a 1.536 px en el lado corto, reproducible mediante el script de referencia incluido en la model card.
- Automatización de flujos editoriales: conversión de maquetas o pruebas de impresión a Markdown para revisión y control de versiones en repositorios Git.

## Benchmarks y rendimiento

MPDocBench-Parse (420 documentos, 3.135 páginas):

| Sistema | Overall | Text | Trunc. Text | Formula CDM | Table TEDS | Trunc. Table | Figure F1 | Reading Order | Heading TEDS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3.8-27B | 73,05 | 91,7 | 81,5 | 86,60 | 74,88 | 54,18 | 60,96 | 85,2 | 49,46 |
| Unlimited-OCR-2 | 84,59 | 94,8 | 90,0 | 89,39 | 87,78 | 89,54 | 72,91 | 92,3 | 60,10 |
| Logics-Parsing-V3 | 85,26 | 95,8 | 93,5 | 91,35 | 87,74 | 88,05 | 71,84 | 91,6 | 62,33 |
| MegaDoc | 86,09 | 95,0 | 93,2 | 88,93 | 87,35 | 92,67 | 77,11 | 89,8 | 64,66 |
| PaddleOCR-VL-1.8 (page OCR + post-proc) | 87,80 | 95,5 | 94,0 | 87,76 | 88,01 | 88,80 | 77,20 | 93,1 | 77,71 |

OmniDocBench v1.6 zero-shot (1.651 páginas):

| Sistema | Overall | Text | Formula | TEDS | TEDS-S | Order |
|---|---:|---:|---:|---:|---:|---:|
| Base Qwen3.8-27B | 84,63 | 0,072 | 77,48 | 83,59 | 86,86 | 0,171 |
| MegaDoc | 91,93 | 0,036 | 91,77 | 87,59 | 90,39 | 0,129 |

Nota: en OmniDocBench las columnas Text y Order son métricas de error (menor es mejor), según la notación de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55,6 GB solo para pesos, más memoria para el contexto y las imágenes; en la práctica requiere GPUs de 80 GB o superiores para contexto completo.
- GPUs probadas por el autor: NVIDIA B300, H200 y B200 en una sola GPU; con 2× 80 GB se recomienda `--tensor-parallel-size 2`.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en bfloat16 con contexto largo. No se documentan cuantizaciones alternativas en la información disponible.
- Despliegue recomendado: vLLM con `--dtype bfloat16 --max-model-len 262144 --limit-mm-per-prompt '{"image": 64}'`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MPDocBench-Parse | Licencia | Enfoque |
|---|---|---|---|---|---|
| MegaDoc | 27,8B | 262.144 | 86,09 | Apache 2.0 | End-to-end multi-página |
| Unlimited-OCR-2 | no disponible | no disponible | 84,59 | no disponible | End-to-end documento completo |
| Logics-Parsing-V3 | no disponible | no disponible | 85,26 | no disponible | End-to-end documento completo |
| PaddleOCR-VL-1.8 | no disponible | no disponible | 87,80 | no disponible | OCR por página + post-procesado |

MegaDoc lidera entre los sistemas end-to-end de documento completo en MPDocBench-Parse y en tablas truncadas entre páginas (92,67), aunque PaddleOCR-VL-1.8 con post-procesado obtiene una puntuación global superior (87,80) y mejor orden de lectura (93,1) y encabezados (77,71). Los datos de parámetros, contexto y licencia de los competidores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte para castellano ni otras lenguas.
- Riesgo de alucinación inherente a los VLM generativos: puede inventar texto, fórmulas o tablas en documentos de baja calidad o con tipografías poco comunes.
- El rendimiento reportado depende de reproducir exactamente el flujo de inferencia: upscaling Lanczos a 1.536 px en el lado corto, colocación del prompt en la primera página y decodificación greedy con thinking desactivado. Sin upscaling, la puntuación baja de 86,09 a 84,44.
- El contexto de 262.144 tokens y hasta 64 imágenes por prompt implica un coste de memoria elevado y limita el despliegue a GPUs de gama alta.
- No se documentan sesgos específicos ni evaluaciones de robustez fuera de los benchmarks de parseo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no existe validación independiente de los resultados reportados.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) que permitan desplegarlo en hardware más modesto.

## Enlaces

- Hugging Face: https://huggingface.co/albertklorer/megadoc
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Contacto del autor: albertjklorer@gmail.com
