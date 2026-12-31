# ggufvault/chandra-ocr-2-GGUF

## Resumen

Chandra OCR 2 es un modelo multimodal de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) y conversión de documentos a Markdown, desarrollado por Datalab. Esta ficha cubre la versión cuantizada en GGUF publicada por ggufvault, que permite ejecutar el modelo localmente con llama.cpp, Ollama, LM Studio y otros runtimes compatibles. El modelo resuelve el problema de extraer texto estructurado —tablas, ecuaciones, encabezados, layouts complejos— a partir de imágenes de documentos y PDFs escaneados.

La arquitectura es `Qwen3_5ForConditionalGeneration`, con aproximadamente 5.300 millones de parámetros (los metadatos del Hub reportan 4.962.050.048 pesos). El pipeline es `image-text-to-text`, e incluye proyector multimodal (`mmproj`) para el procesamiento de imágenes. La relevancia actual radica en que ofrece una alternativa local y cuantizada a APIs comerciales de OCR como Mistral OCR o Datalab API, con resultados competitivos en benchmarks propios y soporte multilingüe.

La versión cuantizada está disponible en formatos estáticos K-Quant (`Q6_K`, `Q5_K_M`, `Q4_K_M`) y cuenta con una familia separada de cuantizaciones ponderadas iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc.) en un repositorio hermano. El tamaño total del repositorio es de 12,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text) |
| Parametros totales | ~5,30B (metadatos del Hub: 4.962.050.048) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF |
| Idiomas soportados | 43 idiomas en el benchmark multilingüe del modelo base (no se listan explícitamente en la ficha) |
| Licencia | openrail |
| Formato de pesos | GGUF (con archivo mmproj para el proyector de visión) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal de tipo image-text-to-text con proyector de visión que transforma las representaciones de imagen en tokens consumibles por el modelo de lenguaje. El tamaño de aproximadamente 5,3B parámetros lo sitúa en la gama media de modelos de visión-lenguaje, adecuada para despliegue local en GPU de consumo con cuantización agresiva.

La información disponible sobre el entrenamiento del modelo base es limitada: no se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de la cuantización indica que el corpus de calibración utilizado por ggufvault es `vlm_multimodal` (mezcla de probes OCR/GUI/charts, Bartowski v5 y OpenHermes-2.5), orientado a prompts de layout OCR, análisis de gráficos, coordinate grounding y diálogo multimodal. La plantilla de chat es ChatML compatible con razonamiento (etiquetas think), extraída del modelo base.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos y PDFs escaneados.
- Conversión de documentos a Markdown preservando estructura (encabezados, listas, párrafos).
- Detección y extracción de tablas, incluidas tablas complejas de múltiples columnas.
- Reconocimiento de fórmulas matemáticas y documentos de ArXiv (texto con LaTeX).
- Análisis de layouts: orden de lectura en documentos de múltiples columnas, encabezados y pies de página.
- Coordinate grounding y análisis de gráficos.
- Diálogo multimodal conversacional (pipeline image-text-to-text).
- Soporte multilingüe: el benchmark del modelo base evalúa 43 idiomas, con resultados notables en árabe, bengalí, catalán, checo, alemán y español.
- Plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y flag `--jinja`.
- Compatible con endpoints añadidos por los tags del Hub (`endpoints_compatible`).

## Casos de uso

- Digitalización de archivos históricos: el modelo está optimizado para escaneos antiguos (benchmark "Old Scans"), por lo que puede convertir documentos de archivo en Markdown buscable y preservar la estructura de columnas y encabezados.
- Procesamiento de documentación científica: extracción de texto de PDFs de ArXiv con fórmulas matemáticas, tablas y referencias, adecuado para alimentar bases de conocimiento o pipelines de RAG.
- Automatización de facturas y formularios con tablas: el alto rendimiento en la categoría "Tables" (92,1% en el benchmark del modelo base) lo hace apropiado para extraer datos estructurados de documentos contables.
- Accesibilidad y lectura de documentos en 43 idiomas: conversión de material escaneado en árabe, bengalí, catalán u otras lenguas a texto digital.
- Punto de integración en pipelines locales sin API externa: al disponer de GGUF con mmproj, puede ejecutarse en llama.cpp, Ollama o LM Studio y evitar el envío de documentos confidenciales a servicios en la nube.
- Análisis de gráficos y documentos con columnas múltiples: el modelo incluye capacidades de chart analysis y de documentos de varias columnas, útil para informes financieros o prensa escaneada.
- Procesamiento OCR asistido por IA en entornos de escritorio: integración con clientes como Jan u Open WebUI para consultar visualmente documentos largos en conversaciones multi-turno.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base `datalab-to/chandra-ocr-2` antes de la cuantización (datos copiados de su model card):

| Modelo | ArXiv | Old Scans Math | Tables | Old Scans | Headers/Footers | Multi column | Long tiny text | Base | Overall |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Datalab API | 90,4 | 90,2 | 90,7 | 54,6 | 91,6 | 83,7 | 92,3 | 99,9 | 86,7 ± 0,8 |
| Chandra 2 | 86,9 | 89,1 | 92,1 | 51,1 | 91,4 | 82,1 | 93,7 | 99,9 | 85,8 ± 0,8 |
| dots.ocr 1.5 | 85,9 | 85,5 | 90,7 | 48,2 | 94,0 | 85,3 | 81,6 | 99,7 | 83,9 |
| Chandra 1 | 82,2 | 80,3 | 88,0 | 50,4 | 90,8 | 81,2 | 92,3 | 99,9 | 83,1 ± 0,9 |
| olmOCR 2 | 83,0 | 82,3 | 84,9 | 47,7 | 96,1 | 83,7 | 81,9 | 99,6 | 82,4 |
| dots.ocr | 82,1 | 64,2 | 88,3 | 40,9 | 94,1 | 82,4 | 81,2 | 99,5 | 79,1 ± 1,0 |
| olmOCR v0.3.0 | 78,6 | 79,9 | 72,9 | 43,9 | 95,1 | 77,3 | 81,2 | 98,9 | 78,5 ± 1,1 |
| Datalab Marker v1.10.0 | 83,8 | 69,7 | 74,8 | 32,3 | 86,6 | 79,4 | 85,7 | 99,6 | 76,5 ± 1,0 |
| Deepseek OCR | 75,2 | 72,3 | 79,7 | 33,3 | 96,1 | 66,7 | 80,1 | 99,7 | 75,4 ± 1,0 |
| Mistral OCR API | 77,2 | 67,5 | 60,6 | 29,3 | 93,6 | 71,3 | 77,1 | 99,4 | 72,0 ± 1,1 |
| GPT-4o (Anchored) | 53,5 | 74,5 | 70,0 | 40,7 | 93,8 | 69,3 | 60,6 | 96,8 | 69,9 ± 1,1 |
| Qwen 3 VL 8B | 70,2 | 75,1 | 45,6 | 37,5 | 89,1 | 62,1 | 43,0 | 94,3 | 64,6 ± 1,1 |
| Gemini Flash 2 (Anchored) | 54,5 | 56,1 | 72,1 | 34,0 | 64,7 | 61,5 | 71,5 | 95,6 | 63,8 ± 1,2 |

Benchmark multilingüe parcial (43 idiomas, extracto de la model card):

| Idioma | Datalab API | Chandra 2 | Chandra 1 | Gemini 2.5 Flash | GPT-5 Mini |
|---|:---:|:---:|:---:|:---:|:---:|
| ar | 67,6% | 68,4% | 34,0% | 84,4% | 55,6% |
| bn | 85,1% | 72,8% | 45,6% | 55,3% | 23,3% |
| ca | 88,7% | 85,1% | 84,2% | 88,0% | 78,5% |
| cs | 88,2% | 85,3% | 84,7% | 79,1% | 78,8% |
| da | 90,1% | 91,1% | 88,4% | 86,0% | 87,7% |
| de | 93,8% | 94,8% | 83,0% | 88,3% | 93,8% |
| el | 89,9% | 85,6% | 85,5% | 83,5% | 82,4% |
| es | 91,8% | 89,3% | 88,7% | 86,0% (dato truncado en la fuente) | — |

No se publican resultados de benchmarks específicos para la versión cuantizada GGUF; los números anteriores son referencia del modelo base.

## Requisitos de hardware

- Los metadatos del Hub indican 4.962.050.048 pesos; el repositorio GGUF ocupa 12,4 GB en total.
- VRAM estimada (orientativa según el tamaño de ~5,3B y las cuantizaciones disponibles): aproximadamente 11-12 GB para Q6_K, ~10 GB para Q5_K_M y ~8,5 GB para Q4_K_M, más el proyector mmproj y la caché de contexto.
- GPU recomendadas para ejecución local: RTX 4070/4080/4090 en cuantizaciones Q5_K_M o Q4_K_M; A100/H100 para mayor throughput y contextos largos.
- Compatible con GPUs de consumo con 8-12 GB de VRAM (Q4_K_M es la opción más ajustada); con VRAM inferior sería necesario respaldar capas en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados en la model card); también `transformers` con el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chandra OCR 2 (esta ficha) | ~5,3B | no disponible | 85,8 (overall) | openrail | GGUF local + modelo base en HF |
| dots.ocr 1.5 | no disponible | no disponible | 83,9 | no disponible | repo del proyecto |
| olmOCR 2 | no disponible | no disponible | 82,4 | no disponible | repo olmocr |
| Mistral OCR API | no disponible | no disponible | 72,0 | comercial (API) | solo API |
| Deepseek OCR | no disponible | no disponible | 75,4 | no disponible | pesos publicados |
| Qwen 3 VL 8B | 8B | no disponible | 64,6 | no disponible | modelo abierto |

Chandra OCR 2 supera en el benchmark agregado a olmOCR 2 (82,4) y dots.ocr 1.5 (83,9), y también a alternativas comerciales como Mistral OCR API (72,0) y GPT-4o (69,9 en este benchmark). Su principal ventaja frente a APIs comerciales es la disponibilidad local en GGUF con licencia abierta.

## Limitaciones y advertencias

- La licencia `openrail` impone restricciones de uso; antes de desplegar en producción hay que revisar los términos concretos de uso comercial permitido.
- No se publican datos sobre longitud de contexto máxima: es necesario validar empíricamente en documentos extensos.
- El rendimiento en idiomas como árabe (68,4%) o bengalí (72,8%) es inferior al de modelos comerciales como Gemini 2.5 Flash; no asumir resultados uniformes en los 43 idiomas.
- En la categoría "Old Scans" el modelo base obtiene 51,1, por debajo de Datalab API (54,6); los escaneos muy degradados pueden presentar errores.
- No hay benchmarks específicos de la versión cuantizada GGUF: la cuantización introduce pérdida de precisión que puede afectar a tareas finas como fórmulas o tablas complejas.
- Como modelo generativo, existe riesgo de alucinación en textos ilegibles o documentos de baja resolución; conviene verificar el contenido extraído en flujos críticos.
- Sesgos concretos: no disponibles en la información proporcionada.
- El paquete require la carga del archivo `mmproj` para funcionalidad multimodal; su omisión degrada o anula el procesamiento de imagen.
- La plantilla de chat es ChatML con etiquetas think; algunos runtimes pueden necesitar el flag `--jinja`.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/ggufvault/chandra-ocr-2-GGUF
- Repositorio de cuantizaciones ponderadas iMatrix: https://huggingface.co/ggufvault/chandra-ocr-2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Imagen de benchmark OCR (modelo base): https://huggingface.co/datalab-to/chandra-ocr-2/resolve/main/bench.png
- Imagen de benchmark multilingüe (modelo base): https://huggingface.co/datalab-to/chandra-ocr-2/resolve/main/multilingual.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
