# 13fragments/kurrent-transcriber-1b

## Resumen

Kurrent Transcriber 1B es un modelo de visión-lenguaje de aproximadamente 1.010 millones de parámetros (1,01 B) desarrollado por 13fragments, especializado en reconocimiento de texto manuscrito histórico alemán (HTR) a nivel de página completa. Se obtiene como fusión de dos modelos base: LightOnOCR-3-1B (de LightOn, licencia Apache-2.0) y LightOnOCR-3-1B-Historic-German-Handwriting (de b-straub), y está afinado para transcribir escrituras alemanas históricas como Kurrent, Sütterlin y manos relacionadas, línea por línea y tal como aparecen escritas, sin modernización silenciosa ni traducción.

El modelo resuelve un problema concreto de las humanidades digitales y los archivos: la transcripción masiva de documentos manuscritos alemanes de los siglos XIX y XX. Acepta imágenes de página completa (sin recorte previo de líneas) a través de un procesador de imagen de 1540 px y devuelve texto con soporte opcional de salida diplomática (`--raw` / `raw_text`), que preserva la ſ larga, marcas originales y tablas HTML. La versión 1.1.1 (diciembre de 2026) refina la versión 1.1 para recuperar la transcripción de tablas HTML perdida durante el entrenamiento GRPO, manteniendo la precisión en prosa y la estabilidad sin bucles.

Es relevante ahora porque ofrece pesos abiertos (CC BY-SA 4.0) y código de inferencia Apache-2.0, con rutas de ejecución tanto en servidores vLLM como en portátiles sin GPU NVIDIA mediante una variante GGUF publicada aparte. El modelo está pensado como generador de borradores de archivo que deben revisarse línea a línea contra el escaneo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (derivada de LightOnOCR-3-1B, etiqueta `mistral3` en transformers) |
| Parámetros totales | 1.005.647.872 (~1,01 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (pesos principales); GGUF Q8_0 (`text-q8_0.gguf` + `mmproj-q8_0.gguf`, 1,09 GB) y `mmproj-bf16.gguf` opcional (1,47 GB) en el repositorio GGUF separado |
| Idiomas soportados | Alemán (`de`) |
| Licencia | CC BY-SA 4.0 (pesos); código de inferencia Apache-2.0 |
| Formato de pesos | Safetensors (transformers); GGUF en repositorio separado |

Datos adicionales: procesador de imagen de 1540 px; pipeline `image-text-to-text`; tamaño del repositorio 6,0 GB; 624 descargas y 1 like en el Hub en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo es un vision-language transformer con codificador visual y modelo de lenguaje, heredado de la familia LightOnOCR-3-1B (etiqueta `mistral3` en transformers). La entrada es únicamente la imagen de la página, procesada con un paso fijo de máscara de borde y un procesador de imagen de 1540 px; no requiere un cortador de líneas previo. La versión 1.1.1 se construye a partir de la versión 1.1 mediante dos ejecuciones de SFT de parámetros completos de 50 pasos con anclaje Forward-KL a nivel de token solo en prosa (`lambda = 1.0` y `lambda = 5.0`) contra la versión 1.1 congelada en BF16, sobre 600 tablas HTML alemanas sintéticas y 600 páginas de ensayo de prosa procedentes de 6 fuentes parentales A existentes. Los dos resultados se interpolaron 50/50 en float32 y se almacenaron en bfloat16.

A nivel de precisión de almacenamiento bfloat16, 470 de 532 tensores difieren de la versión 1.1 (202 de visión y 268 de lenguaje; 62 idénticos) y 469 de 532 difieren de la versión 1.0 (202 de visión y 267 de lenguaje; 63 idénticos). El tokenizador y el procesador de imagen no cambian. Los datos de entrenamiento declarados incluyen los conjuntos `dh-unibe/image-text_kurrent-xix`, `dh-unibe/image-text_historisches-grundbuch-basel_xix-xx` y `dh-unibe/image-text_german-20th-century`. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO más allá de la mención a GRPO en la versión 1.1.

## Capacidades

- Transcripción de páginas completas de manuscritos alemanes históricos (Kurrent, Sütterlin y manos relacionadas) línea por línea, tal como están escritas.
- Salida diplomática opcional (`--raw` / `raw_text`) que preserva la ſ larga y las marcas originales.
- Recuperación de tablas HTML (`lg-v2` con cliente 1.4.0): 17/60 tablas ciegas frente a 0/60 en la versión 1.1, sin prosa espuria (0/30).
- Procesamiento de imágenes de página completa sin recorte previo de líneas.
- Entrada multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Ejecución offline en portátil o CPU mediante la ruta GGUF con `llama.cpp`.
- Estabilidad sin bucles en conjuntos de desarrollo internos (cero bucles declarados).
- No soporta otros idiomas distintos del alemán; no se declara soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Digitalización masiva de archivos históricos: el modelo transcribe páginas completas de registros parroquiales, padrones y expedientes en Kurrent o Sütterlin sin necesidad de segmentar líneas, lo que reduce el preprocesamiento en pipelines de digitalización de gran volumen. El caso de estudio de los 26.325 páginas de la encuesta médica bávara de 1858-1861 ilustra este uso.
- Borrador para transcripción genealógica: para documentos de los siglos XIX y XX, el modelo genera un borrador línea a línea que el genealogista revisa contra el escaneo, ahorrando el trabajo mecanográfico inicial.
- Extracción de tablas de registros contables o catastrales: con la versión 1.1.1 y el cliente `lg-v2`, el modelo recupera tablas HTML (17/60 tablas ciegas) que pueden parsearse posteriormente para extraer entidades y cifras, siempre con verificación manual.
- Procesamiento en portátil sin GPU: mediante el par GGUF Q8_0 (1,09 GB) y `llama.cpp`, un investigador puede transcribir páginas en un Apple M1 Pro (mediana de 8,2 s por página en la prueba de humo de la versión 1.1) o en una CPU x86 de 8 núcleos (21,9 s por página), sin depender de servidores.
- Servicio de transcripción en servidor con vLLM: para instituciones que ya disponen de infraestructura vLLM, el modelo es un reemplazo directo de LightOnOCR-3-1B o LightOnOCR-HGH cambiando solo el ID del modelo, con los mismos procesadores y entrada.
- Análisis de corpus históricos con salida diplomática: la opción `--raw` permite conservar la ſ larga y las marcas originales, útil para estudios filológicos que necesitan fidelidad gráfica en lugar de texto normalizado.
- Revisión de expedientes policiales o administrativos: el caso de estudio "The Fourth Man" (expediente policial de 1883 a 1893) muestra el uso para obtener borradores de lectura de documentos manuscritos extensos antes de la revisión humana.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Kurrent Pages Benchmark (mediana `cer_norm`) | 0,070 | Corresponde a la versión 1.1, no a la 1.1.1; no se ejecutó una prueba sellada para 1.1.1 |
| Tablas HTML ciegas (v1.1.1) | 17/60 | Frente a 0/60 en la versión 1.1; 0/30 de prosa espuria |
| Latencia GGUF en Apple M1 Pro | 8,2 s/página (mediana) | Prueba de humo de 8 páginas de la versión 1.1; sin puntuación de benchmark sellada |
| Latencia GGUF en CPU x86 de 8 núcleos | 21,9 s/página | Ruta Q8_0 con `llama.cpp` |

No se han publicado resultados de benchmarks en la información disponible para la versión 1.1.1 en el Kurrent Pages Benchmark. La model card advierte explícitamente de que la fila de 0,070 pertenece a la etiqueta `v1.1` y que no se realizó una ejecución sellada para 1.1.1.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma explícita; con 1,01 B de parámetros, los pesos en BF16 ocupan aproximadamente 2 GB, a lo que hay que sumar el codificador visual y las activaciones.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona servidores vLLM con BF16 como ruta de referencia para los resultados de benchmark.
- Ejecución en GPU de consumo: no se declara compatibilidad explícita con RTX 4090 u otras GPU de consumo; la ruta alternativa documentada es GGUF en CPU o Apple Silicon.
- Opciones de despliegue: vLLM (ruta de referencia para BF16), `llama.cpp` con GGUF (ruta para portátil/CPU), transformers (usada en la demo Space) y el script `transcribe.py` con `uv` para carpetas locales o PDF.
- Latencia y throughput: 8,2 s/página (mediana) en Apple M1 Pro y 21,9 s/página en CPU x86 de 8 núcleos con Q8_0; sin datos de throughput en vLLM.
- Tamaño de descarga GGUF: 1,09 GB por defecto (`text-q8_0.gguf` + `mmproj-q8_0.gguf`); 1,47 GB con `mmproj-bf16.gguf` opcional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kurrent Transcriber 1B v1.1.1 | ~1,01 B | No disponible | HTR alemán histórico (Kurrent/Sütterlin), página completa | CC BY-SA 4.0 (pesos) | Hugging Face, GGUF, demo Space |
| LightOnOCR-3-1B | No disponible en la información | No disponible | OCR general (modelo base) | Apache-2.0 | Hugging Face |
| LightOnOCR-3-1B-Historic-German-Handwriting | No disponible en la información | No disponible | HTR alemán histórico (modelo base) | No disponible | Hugging Face |

El modelo es un reemplazo directo de LightOnOCR-3-1B y LightOnOCR-3-1B-Historic-German-Handwriting: misma arquitectura, mismo procesador y misma entrada (solo la imagen de página). No se dispone de datos de benchmarks comparativos entre estos tres modelos en la información proporcionada.

## Limitaciones y advertencias

- El resultado es un borrador: la model card indica que debe revisarse cada línea contra el escaneo antes de usarlo.
- Fuera de alcance: evidencia archivística, legal o genealógica sin revisión; extracción automática de entidades sin verificación; recortes de una sola línea (las líneas adyacentes se cuelan); dobles páginas sin dividir; idiomas distintos del alemán.
- No hay ejecución sellada del Kurrent Pages Benchmark para la versión 1.1.1; la puntuación de 0,070 pertenece a la versión 1.1.
- No se declaran afirmaciones de precisión de celdas en tablas reales sin anotar.
- No se garantiza paridad con BF16 en las rutas GGUF/CPU; las decisiones de tabla a nivel de página pueden diferir de vLLM BF16.
- Se declara un bucle latino de 1/200 en Bullinger y un intercambio de columnas en el pliego `confirm`.
- Licencia CC BY-SA 4.0 en los pesos: impone atribución y compartir igual, lo que condiciona el uso comercial y la redistribución de derivados.
- El código de inferencia (`transcribe.py` e `inference/`) es Apache-2.0, distinto de la licencia de los pesos.
- Riesgo de alucinación no cuantificado en la información disponible; la naturaleza generativa del modelo y la advertencia de revisión manual lo hacen implícito.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/13fragments/kurrent-transcriber-1b
- Variante GGUF: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF
- Demo Space: https://huggingface.co/spaces/13fragments/german-handwriting-ocr
- Colección "German handwriting: Kurrent and Sütterlin": https://huggingface.co/collections/13fragments/german-handwriting-kurrent-and-sutterlin-6afdcf54bc1c33e08c19ac1b
- Modelo base LightOnOCR-3-1B: https://huggingface.co/lightonai/LightOnOCR-3-1B
- Caso de estudio "Reading a Kingdom's Medical Survey": https://13fragments.com/blog/bavarian-medical-survey/
- Dataset de la encuesta médica bávara: https://huggingface.co/datasets/13fragments/bavarian-physikatsberichte
- Caso de estudio "The Fourth Man": https://13fragments.com/blog/the-fourth-man/
- Artículo arXiv referenciado en los tags: arxiv:2601.14251
- Datasets de entrenamiento: https://huggingface.co/datasets/dh-unibe/image-text_kurrent-xix, https://huggingface.co/datasets/dh-unibe/image-text_historisches-grundbuch-basel_xix-xx, https://huggingface.co/datasets/dh-unibe/image-text_german-20th-century
