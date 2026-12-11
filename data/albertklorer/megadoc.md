# albertklorer/megadoc

## Resumen

MegaDoc es un modelo de visión-lenguaje (VLM) especializado en el parseo de documentos, desarrollado por Albert Klorer. Se construye a partir de `Qwen/Qwen3.8-27B` mediante un ajuste fino con LoRA de rango 32 fusionado sobre los pesos base, con el objetivo de convertir un PDF o una secuencia de imágenes de varias páginas en un único documento Markdown estructurado en una sola petición. Frente a los enfoques de OCR por página con post-procesado, MegaDoc aborda el problema del parseo extremo a extremo preservando el orden de lectura, las tablas que cruzan páginas y las figuras a lo largo de todo el documento.

El modelo tiene 27.781.427.952 parámetros (aproximadamente 27,8 mil millones) en `bfloat16`, con una ventana de contexto de 262.144 tokens, lo que permite ingerir documentos extensos con decenas de páginas en una única inferencia. La adaptación se realizó con solo 256 documentos revisados (1.646 páginas), lo que convierte el caso en un ejemplo de adaptación de bajo dato sobre un modelo base potente.

Su relevancia actual radica en los resultados publicados: alcanza 86,09 en MPDocBench-Parse (frente a 73,05 del modelo base) y 91,93 en OmniDocBench v1.6 en zero-shot (frente a 84,63 del base), situándose por delante de sistemas de agentes multimodelo y de VLMs de documento completo en la métrica global, y primero en tablas que cruzan páginas con 92,67. La licencia Apache 2.0 y la ausencia de modificaciones arquitectónicas facilitan su despliegue en infraestructura estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basada en Qwen3.8-27B (sin modificaciones arquitectonicas) |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (entrenado y servido en bfloat16; el autor no documenta cuantizaciones) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

MegaDoc mantiene la arquitectura estándar de `Qwen/Qwen3.8-27B`, un transformer vision-lenguaje, sin ninguna modificación estructural. El ajuste se realizó mediante LoRA de rango 32 fusionado en los pesos base, en `bfloat16`, y el autor declara explícitamente cero modificaciones arquitectónicas y cero post-procesado en la inferencia. El pipeline es `image-text-to-text`: el modelo recibe imágenes de página y devuelve Markdown con fórmulas en LaTeX, tablas en HTML y etiquetas de figura con coordenadas normalizadas sobre una rejilla de 1000x1000.

El entrenamiento se llevó a cabo sobre 256 documentos revisados que suman 1.646 páginas, con 16 pasos y tamaño de lote 32. El informe técnico incluye un estudio de escalado del conjunto de entrenamiento (32, 64, 128 y 256 documentos) que muestra cómo la puntuación global en MPDocBench-Parse sube de 73,05 (base) a 84,24 con 32 documentos y a 86,09 con 256. No se documentan en la información disponible detalles sobre la composición del corpus, el uso de RLHF o DPO, ni innovaciones como decodificación especulativa o atención lineal. La inferencia recomendada es greedy (`temperature=0`, `top_p=1`) con el modo de razonamiento desactivado (etiquetas think deshabilitadas).

## Capacidades

- Parseo de documentos de varias páginas a Markdown estructurado en una sola petición, incluyendo documentos de hasta 64 imágenes por prompt según la configuración de vLLM indicada.
- OCR de texto con preservación de estructura: encabezados, párrafos y listas.
- Conversión de fórmulas matemáticas a LaTeX, con fórmulas en línea delimitadas por `\(...\)` y fórmulas en bloque por `\[...\]`.
- Conversión de tablas a HTML envuelto en etiquetas `<table>`, incluyendo tablas que cruzan páginas.
- Detección de figuras con cajas delimitadoras normalizadas a 1000x1000 y sintaxis Markdown específica `![](pageN_x1_y1_x2_y2.jpg)`.
- Preservación del orden de lectura a lo largo del documento.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de conversación multimodal (pipeline `conversational`, `image-text-to-text`).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso con agentes en la información disponible.

## Casos de uso

- Digitalización de archivos PDF corporativos: MegaDoc convierte contratos, informes y manuales de varias páginas en Markdown en una sola pasada, manteniendo el orden de lectura y las tablas que cruzan páginas, lo que simplifica la indexación posterior en sistemas RAG.
- Extracción de tablas financieras: con 92,67 en tablas truncadas de MPDocBench-Parse, es adecuado para convertir estados de resultados y balances multi-página en HTML estructurado que luego se parsea a datos tabulares.
- Procesamiento de literatura científica: la conversión de fórmulas a LaTeX (91,77 en OmniDocBench v1.6) permite ingerir papers con ecuaciones y figuras en pipelines de investigación y gestión de referencias.
- Construcción de corpus para entrenamiento: al generar Markdown limpio con fórmulas y tablas, se puede usar para crear datasets de texto a partir de documentos escaneados en inglés y chino.
- Automatización de facturación y albaranes: el parseo de documentos administrativos con tablas y campos estructurados se beneficia del contexto de 262.144 tokens para procesar lotes de páginas en una sola llamada.
- Migración de documentación técnica: conversión de manuales y guías con figuras a Markdown para su publicación en wikis o repositorios, usando las etiquetas de figura con coordenadas para recortar y reubicar imágenes.
- Atención al cliente interna sobre base documental: el Markdown estructurado generado alimenta bases de conocimiento consultables, con la ventaja de que el modelo conserva encabezados y jerarquía del documento original.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card.

MPDocBench-Parse (420 documentos, 3.135 páginas):

| Sistema | Overall | Text | Trunc. Text | Formula CDM | Table TEDS | Trunc. Table | Figure F1 | Reading Order | Heading TEDS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3.8-27B | 73,05 | 91,7 | 81,5 | 86,60 | 74,88 | 54,18 | 60,96 | 85,2 | 49,46 |
| Unlimited-OCR-2 | 84,59 | 94,8 | 90,0 | 89,39 | 87,78 | 89,54 | 72,91 | 92,3 | 60,10 |
| Logics-Parsing-V3 | 85,26 | 95,8 | 93,5 | 91,35 | 87,74 | 88,05 | 71,84 | 91,6 | 62,33 |
| X2Knowledge (agente) | 85,95 | 94,7 | 91,7 | 89,05 | 89,63 | 89,77 | 75,40 | 89,1 | 68,24 |
| MegaDoc | 86,09 | 95,0 | 93,2 | 88,93 | 87,35 | 92,67 | 77,11 | 89,8 | 64,66 |
| PaddleOCR-VL-1.8 (OCR por página + post-proc.) | 87,80 | 95,5 | 94,0 | 87,76 | 88,01 | 88,80 | 77,20 | 93,1 | 77,71 |

OmniDocBench v1.6 zero-shot (1.651 páginas):

| Sistema | Overall | Text | Formula | TEDS | TEDS-S | Order |
|---|---:|---:|---:|---:|---:|---:|
| Base Qwen3.8-27B | 84,63 | 0,072 | 77,48 | 83,59 | 86,86 | 0,171 |
| MegaDoc | 91,93 | 0,036 | 91,77 | 87,59 | 90,39 | 0,129 |

Escalado del conjunto de entrenamiento en MPDocBench-Parse:

| Documentos | Épocas | Overall |
|---|---:|---:|
| 0 (base) | 0 | 73,05 |
| 32 | 16 | 84,24 |
| 64 | 8 | 84,86 |
| 128 | 4 | 86,05 |
| 256 | 2 | 86,09 |

## Requisitos de hardware

- VRAM estimada: al servir en `bfloat16` con 27,8 B de parámetros, se requieren del orden de 55-60 GB solo para pesos, más la caché KV para hasta 262.144 tokens, lo que en la práctica exige GPUs de 80 GB o superiores.
- El autor indica que el modelo se ha probado en una única GPU NVIDIA B300, H200 o B200, y recomienda `--tensor-parallel-size 2` sobre 2 GPUs de 80 GB.
- No se documenta despliegue en GPU de consumo (RTX 4090, 24 GB) en la información disponible; el tamaño del modelo en bfloat16 no cabe en una sola GPU consumer sin cuantización, y el autor no publica recetas de cuantización.
- Opciones de despliegue: vLLM con `--dtype bfloat16 --max-model-len 262144 --limit-mm-per-prompt '{"image": 64}'`; no se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Detalle de reproducción: escalado Lanczos de páginas con lado corto inferior a 1.536 px hasta 1.536 px (con tope de 3.072x2.048), prompt en la página 1 seguido de `\n\nPage 1:` y `Page N:` en las siguientes, decodificación greedy y modo de razonamiento desactivado. Sin escalado, la puntuación baja a 84,44.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MPDocBench-Parse (Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MegaDoc | ~27,8 B | 262.144 | 86,09 | Apache 2.0 | Hugging Face |
| Base Qwen3.8-27B | ~27,8 B | no disponible | 73,05 | no disponible | Hugging Face |
| Unlimited-OCR-2 | no disponible | no disponible | 84,59 | no disponible | no disponible |
| Logics-Parsing-V3 | no disponible | no disponible | 85,26 | no disponible | no disponible |
| X2Knowledge (agente) | no disponible | no disponible | 85,95 | no disponible | no disponible |
| PaddleOCR-VL-1.8 (OCR por página + post-proc.) | no disponible | no disponible | 87,80 | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano u otras lenguas no está documentado y probablemente sea inferior.
- El ajuste se hizo con solo 256 documentos y 1.646 páginas, lo que puede limitar la generalización a dominios no representados (documentos manuscritos, formularios muy heterogéneos, layouts atípicos).
- Riesgo de alucinación inherente a los VLM: el modelo puede inventar texto o fórmulas en regiones de baja calidad o en páginas con ruido, y no se documentan mecanismos de verificación.
- Dependencia del preprocesado: la puntuación de referencia (86,09) exige el escalado Lanczos descrito; sin él baja a 84,44, por lo que la reproducibilidad depende de seguir la receta exacta.
- El modo de razonamiento debe desactivarse (etiquetas think deshabilitadas) y la decodificación debe ser greedy para reproducir los resultados; otras configuraciones no están validadas.
- En la comparativa global, PaddleOCR-VL-1.8 con OCR por página y post-procesado supera a MegaDoc en Overall (87,80 frente a 86,09) y en Heading TEDS (77,71 frente a 64,66), por lo que MegaDoc no es líder absoluto en todas las métricas.
- Requisitos de hardware elevados: el servicio en bfloat16 con contexto completo exige GPUs de 80 GB o superiores; no hay recetas publicadas para cuantización o GPU de consumo.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.8-27B, cuyos términos no se detallan en la información disponible.
- El repositorio tiene 55,6 GB y solo 50 descargas, con nula tracción comunitaria (0 likes) en el momento de la consulta; la validación externa es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/albertklorer/megadoc
- Informe técnico: https://huggingface.co/albertklorer/megadoc/blob/main/megadoc_technical_report.pdf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
