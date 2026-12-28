# ggufvault/chandra-ocr-2-GGUF

## Resumen
chandra-ocr-2-GGUF es la version cuantizada en formato GGUF del modelo multimodal datalab-to/chandra-ocr-2, preparada por el usuario ggufvault para su ejecucion local con llama.cpp, Ollama, LM Studio y otros runtimes compatibles. El modelo base es un modelo de vision-lenguaje orientado a OCR de documentos, conversion de PDF e imagenes a Markdown y analisis de layout, construido sobre la arquitectura Qwen3_5ForConditionalGeneration.

El repositorio distribuye cuantizaciones estaticas K-quants (Q6_K, Q5_K_M y Q4_K_M) junto con el proyector multimodal mmproj necesario para procesar imagenes. Con 5.300 millones de parametros declarados en la model card (4.962.050.048 parametros de pesos segun los metadatos del Hub), el modelo ocupa un tamano de repositorio de 12,4 GB, lo que permite desplegarlo en GPUs de consumo con las variantes de menor precision.

Su relevancia radica en que reproduce en local un rendimiento competitivo en tareas de extraccion documental: en los benchmarks del modelo base obtiene un 85,8 % global en el olmOCR Benchmark, por delante de alternativas como dots.ocr 1.5 (83,9 %), olmOCR 2 (82,4 %) y Mistral OCR API (72,0 %), con resultados destacados en tablas (92,1 %) y texto pequeno en columnas largas (93,7 %). La ficha se publica el 28 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal vision-lenguaje, transformer con proyector mmproj) |
| Parametros totales | 5,30B (model card); 4.962.050.048 pesos segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); variantes iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponibles en metadatos; el benchmark del modelo base cubre 43 idiomas |
| Licencia | openrail |
| Formato de pesos | GGUF (con archivo mmproj para vision) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo image-text-to-text que combina un codificador visual con un modelo de lenguaje y un proyector multimodal (mmproj) que alinea las representaciones de imagen con el espacio de tokens del LLM. La plantilla de chat es ChatML de Qwen, lista para modo thinking y compatible con `--jinja`, copiada del modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. La model card de esta cuantizacion solo documenta el proceso de calibracion de las K-quants: un corpus denominado vlm_multimodal, compuesto por sondas de OCR, GUI y graficos, junto con Bartowski v5 y teknium/OpenHermes-2.5, orientado a prompts de layout OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal. Las cuantizaciones se generan con llama.cpp acompañadas del proyector mmproj.

## Capacidades
- OCR de documentos: extraccion de texto de PDF, escaneos antiguos, articulos de arXiv y documentos con multiples columnas.
- Conversion a Markdown: reconstruccion de estructura documental, incluyendo encabezados, pies de pagina y tablas.
- Analisis de layout: deteccion de columnas, texto pequeno en lineas largas y regiones de documento.
- Comprension de tablas: extraccion y estructura de tablas complejas (92,1 % en el benchmark de tablas del modelo base).
- Analisis de graficos: interpretacion de charts y grounding de coordenadas.
- Conversacion multimodal: pipeline image-text-to-text con soporte conversacional.
- Multilingue: el modelo base reporta evaluacion en 43 idiomas, aunque la lista exacta de idiomas soportados no esta disponible en los metadatos de esta cuantizacion.
- Modo thinking: plantilla de chat preparada para razonamiento extendido mediante etiquetas think.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso
- Digitalizacion de archivos historicos: procesar escaneos antiguos y convertirlos a Markdown estructurado, aprovechando el 51,1 % de acierto en la categoria Old Scans del benchmark, superior a olmOCR 2 (47,7 %) y Mistral OCR API (29,3 %).
- Extraccion de tablas financieras o cientificas: el 92,1 % en el benchmark de tablas lo hace adecuado para pipelines de ingestion que necesitan convertir tablas de PDF a formatos estructurados.
- Procesamiento de articulos academicos de arXiv: con un 86,9 % en la categoria ArXiv, sirve para construir bases de conocimiento a partir de preprints y papers con formulas y layout complejo.
- Analisis de graficos en informes: la calibracion incluye sondas de charts, por lo que el modelo puede describir graficos y localizar elementos mediante grounding de coordenadas.
- OCR multilingue en documentos corporativos: el modelo base reporta 89,3 % en espanol, 94,8 % en aleman y 85,1 % en catalan, lo que permite procesar documentacion en distintos idiomas europeos.
- Asistente conversacional sobre imagenes en local: al ser un modelo image-text-to-text con plantilla ChatML, puede integrarse en interfaces tipo Open WebUI para consultas interactivas sobre capturas o documentos.
- Extraccion de texto denso en columnas: el 93,7 % en Long tiny text lo hace util para revistas, periodicos y documentos legales con tipografia pequena.

## Benchmarks y rendimiento
Los siguientes resultados corresponden al modelo base datalab-to/chandra-ocr-2 antes de la cuantizacion (figuras de referencia de la model card). No se han publicado resultados de benchmarks especificos para las versiones GGUF.

| Modelo | ArXiv | Old Scans Math | Tables | Old Scans | Headers/Footers | Multi column | Long tiny text | Base | Overall |
|---|---|---|---|---|---|---|---|---|---|
| Datalab API | 90,4 | 90,2 | 90,7 | 54,6 | 91,6 | 83,7 | 92,3 | 99,9 | 86,7 ± 0,8 |
| Chandra 2 | 86,9 | 89,1 | 92,1 | 51,1 | 91,4 | 82,1 | 93,7 | 99,9 | 85,8 ± 0,8 |
| dots.ocr 1.5 | 85,9 | 85,5 | 90,7 | 48,2 | 94,0 | 85,3 | 81,6 | 99,7 | 83,9 |
| Chandra 1 | 82,2 | 80,3 | 88,0 | 50,4 | 90,8 | 81,2 | 92,3 | 99,9 | 83,1 ± 0,9 |
| olmOCR 2 | 83,0 | 82,3 | 84,9 | 47,7 | 96,1 | 83,7 | 81,9 | 99,6 | 82,4 |
| olmOCR v0.3.0 | 78,6 | 79,9 | 72,9 | 43,9 | 95,1 | 77,3 | 81,2 | 98,9 | 78,5 ± 1,1 |
| Datalab Marker v1.10.0 | 83,8 | 69,7 | 74,8 | 32,3 | 86,6 | 79,4 | 85,7 | 99,6 | 76,5 ± 1,0 |
| Deepseek OCR | 75,2 | 72,3 | 79,7 | 33,3 | 96,1 | 66,7 | 80,1 | 99,7 | 75,4 ± 1,0 |
| Mistral OCR API | 77,2 | 67,5 | 60,6 | 29,3 | 93,6 | 71,3 | 77,1 | 99,4 | 72,0 ± 1,1 |
| Qwen 3 VL 8B | 70,2 | 75,1 | 45,6 | 37,5 | 89,1 | 62,1 | 43,0 | 94,3 | 64,6 ± 1,1 |

En el benchmark multilingue de 43 idiomas, Chandra 2 obtiene, entre otros: arabe 68,4 %, bengali 72,8 %, catalan 85,1 %, checo 85,3 %, danes 91,1 %, aleman 94,8 %, griego 85,6 % y espanol 89,3 %, frente a Gemini 2.5 Flash (84,4 %, 55,3 %, 88,0 %, 79,1 %, 86,0 %, 88,3 %, 83,5 % y 86 % en los mismos idiomas donde hay dato) y GPT-5 Mini (55,6 %, 23,3 %, 78,5 %, 78,8 %, 87,7 %, 93,8 %, 82,4 %; espanol truncado en la informacion disponible).

## Requisitos de hardware
- VRAM estimada para inferencia: depende de la cuantizacion. Con ~5,3B parametros, Q4_K_M ronda los 3-3,5 GB de pesos, Q5_K_M los 3,7-4 GB y Q6_K los 4,3-4,8 GB, mas el proyector mmproj y la cache KV (calculo orientativo a partir del tamano de parametros; no confirmado en la model card).
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, una RTX 3060 de 12 GB o una RTX 4090 de 24 GB son suficientes para las tres cuantizaciones; para lotes grandes o contextos extensos se recomendarian A100 o H100, aunque no hay datos oficiales al respecto.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 6-8 GB de VRAM o superior usando Q4_K_M, y en 8-12 GB para Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (segun la model card); el repositorio esta marcado como compatible con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall olmOCR Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chandra-ocr-2-GGUF (este) | 5,3B | no disponible | 85,8 % (base Chandra 2) | openrail | GGUF local en Hugging Face |
| dots.ocr 1.5 | no disponible | no disponible | 83,9 % | no disponible | Hugging Face / repo dots.ocr |
| olmOCR 2 | no disponible | no disponible | 82,4 % | no disponible | repo olmocr |
| Mistral OCR API | no disponible | no disponible | 72,0 % | propietaria (API) | solo API |
| Qwen 3 VL 8B | 8B | no disponible | 64,6 % | no disponible | Hugging Face |

Frente a los modelos servidos por API (Datalab API, Mistral OCR API, GPT-4o, Gemini Flash 2), la principal ventaja de esta cuantizacion es la ejecucion local con licencia openrail y sin coste por llamada, a cambio de una ligera perdida de precision respecto a Datalab API (86,7 % frente a 85,8 %) y de la perdida adicional inherente a la cuantizacion, no medida en la informacion disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no se documentan sesgos en la model card.
- Riesgo de alucinacion: presente como en todo modelo generativo multimodal; en documentos con baja calidad de escaneo (Old Scans: 51,1 %) la precision cae notablemente respecto a documentos limpios (Base: 99,9 %).
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada. El rendimiento multilingue es desigual: en arabe es del 68,4 % y en bengali del 72,8 %, frente a mas del 90 % en aleman o danes.
- Restricciones de licencia: la licencia openrail establece condiciones de uso comercial y restricciones de redistribucion; conviene revisar el texto completo de la licencia antes de uso en produccion.
- Caveats de produccion: los benchmarks publicados corresponden al modelo base sin cuantizar, no a los GGUF; la degradacion por cuantizacion (especialmente en Q4_K_M) no ha sido evaluada. El repositorio tienen 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria. La calibracion usa un corpus mixto que no esta detallado en su totalidad.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/chandra-ocr-2-GGUF
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Repositorio de iQuants (variantes ponderadas): https://huggingface.co/ggufvault/chandra-ocr-2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen del benchmark olmOCR: https://huggingface.co/datalab-to/chandra-ocr-2/resolve/main/bench.png
- Imagen del benchmark multilingue: https://huggingface.co/datalab-to/chandra-ocr-2/resolve/main/multilingual.png
