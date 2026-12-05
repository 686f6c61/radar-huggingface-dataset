# 13fragments/kurrent-transcriber-1b

## Resumen

Kurrent Transcriber 1B es un modelo de visión-lenguaje especializado en el reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) sobre documentos históricos alemanes, en particular escrituras Kurrent y Sütterlin. Lo desarrolla el usuario 13fragments y se distribuye con licencia CC BY-SA 4.0. Su función es transcribir páginas completas de archivo línea a línea tal y como están escritas, sin modernización silenciosa ni traducción, produciendo un borrador diplomático que el investigador debe revisar contra el escaneo original.

El modelo parte de LightOnOCR-3-1B (Apache-2.0) de LightOn y de la variante LightOnOCR-3-1B-Historic-German-Handwriting de Bernhard Straub, combinados mediante un merge de pesos de visión. La versión 1.1 (diciembre de 2026) refina ese punto de partida con un ajuste de todos los parámetros (532 tensores entrenables: 222 de visión y 310 del modelo de lenguaje) mediante dos etapas de GRPO y WiSE-FT sobre subconjuntos de fuentes públicas de manuscritos alemanes.

Con aproximadamente 1.010 millones de parámetros, un procesador de imagen de 1540 px y una entrada de página completa (sin recorte de líneas), está pensado para ejecutarse en hardware modesto: existe una conversión GGUF Q8_0 de 1,09 GB que corre en CPU y en Apple Silicon sin GPU NVIDIA. Es relevante para proyectos de humanidades digitales que necesitan transcripción masiva de corpus archivísticos en local, con control sobre los pesos y sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en LightOnOCR-3-1B (transformers, imagen-texto-a-texto) |
| Parametros totales | 1.005.647.872 (~1,01B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (texto y mmproj), mmproj BF16 opcional; BF16 en vLLM |
| Idiomas soportados | Aleman (de) |
| Licencia | CC BY-SA 4.0 (pesos); codigo de inferencia Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF para llama.cpp |
| Procesador de imagen | 1540 px, fijo, con paso de mascara de borde |
| Tamano del repo | 4,0 GB |
| Version | v1.1 (diciembre 2026); v1.0 archivada en Zenodo |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje de tipo imagen-texto-a-texto construido sobre LightOnOCR-3-1B, que combina un codificador de visión con un modelo de lenguaje de aproximadamente mil millones de parámetros. La entrada es únicamente la imagen de la página completa, procesada por un procesador de imagen fijo de 1540 px con un paso de mascara de borde; no requiere recorte previo de líneas. La versión 1.1 parte de un merge de pesos de visión entre un ajuste propio no publicado y LightOnOCR-HGH de Bernhard Straub, y lo refina con todos los 532 tensores entrenables (222 de visión, 310 de lenguaje) mediante dos etapas de GRPO (optimización de política con recompensa) y WiSE-FT sobre subconjuntos de las mismas fuentes públicas de manuscritos alemanes. A precisión bfloat16, 469 de los 532 tensores difieren de v1.0 (202 de visión y 267 de lenguaje; 63 permanecen idénticos). El tokenizador y el procesador de imagen no cambian respecto a la versión anterior.

Los datos de entrenamiento provienen de tres conjuntos públicos de la Universidad de Berna: dh-unibe/image-text_kurrent-xix, dh-unibe/image-text_historisches-grundbuch-basel_xix-xx y dh-unibe/image-text_german-20th-century. El número exacto de tokens de entrenamiento no está disponible en la información proporcionada. Una innovación destacable es el modo de salida diplomática (`--raw` / `raw_text`), que preserva la ſ larga y las marcas originales en lugar de mapearlas al texto de lectura moderno.

## Capacidades

- Transcripción de páginas completas de manuscritos históricos alemanes (Kurrent, Sütterlin y manos relacionadas), línea a línea y en el orden escrito.
- Salida diplomática opcional (`--raw` / `raw_text`) que conserva la ſ larga y las marcas originales sin modernizar.
- Procesamiento de página completa como imagen única, sin recorte de líneas ni segmentación previa.
- Ejecución offline en CPU y Apple Silicon mediante la ruta GGUF con llama.cpp.
- Despliegue en servidores vLLM con BF16 para obtener los resultados de referencia reportados.
- Compatibilidad directa con el código de LightOnOCR-3-1B, LightOnOCR-HGH y v1.0: misma arquitectura, mismo procesador y misma entrada, solo cambia el identificador del modelo.
- Interfaz de línea de comandos (`transcribe.py`) que acepta una carpeta local o un PDF, ejecutable con `uv`.
- Capacidad conversacional declarada en los tags del modelo, orientada a la tarea de transcripción.
- No soporta otros idiomas distintos del alemán, ni extracción automática de entidades sin verificación.

## Casos de uso

- Digitalización masiva de archivos parroquiales y registros civiles: el modelo transcribe páginas completas de Kurrent del siglo XIX en lote, procesando carpetas o PDFs con `transcribe.py`, lo que permite generar borradores de miles de páginas antes de la revisión humana.
- Investigación genealógica: transcripción de registros de nacimiento, matrimonio y defunción en escritura alemana antigua para su indexación posterior, con la salida en modo diplomático para preservar grafías originales.
- Humanidades digitales y corpus lingüísticos: generación de transcripciones alineadas con el escaneo para estudios de paleografía, variación ortográfica y evolución de la lengua alemana, gracias a la conservación de la ſ larga.
- Procesamiento de fondos administrativos históricos: el caso de estudio publicado sobre la encuesta médica bávara de 1858-1861 (26.325 páginas) demuestra su uso para transcribir series documentales completas de forma local y sin coste por página.
- Trabajo de campo sin infraestructura GPU: investigadores con portátiles pueden usar la conversión GGUF Q8_0 (1,09 GB) en CPU x86 de ocho núcleos (unas 21,9 s por página) o en un Apple M1 Pro (8,2 s por página) para transcribir in situ.
- Archivos y bibliotecas con requisitos de soberanía de datos: al ejecutarse offline con pesos abiertos, permite transcribir documentos sensibles sin enviarlos a servicios externos, cumpliendo políticas institucionales de confidencialidad.
- Preparación de evidencia documental para historia local o policial: el caso de estudio "The Fourth Man" ilustra la transcripción de expedientes policiales de 1883-1893 como borrador previo a la verificación manual.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER normalizado mediano (`cer_norm`) | 0,070 | vLLM BF16 en GPU |
| CER normalizado mediano en estratos dificiles | 0,061 | vLLM BF16 en GPU |
| Similitud de texto media vs. vLLM | 0,92 | GGUF en Apple M1 Pro, prueba de 8 paginas |
| Latencia por pagina | 8,2 s (mediana) | Apple M1 Pro, GGUF Q8_0, prueba de 8 paginas |
| Latencia por pagina | 21,9 s | CPU x86 de 8 nucleos, GGUF Q8_0 |

El autor indica que la puntuacion de 0,070 de CER mediano corresponde solo al motor vLLM BF16 en GPU y que no existe una puntuacion sellada para la ruta GGUF ni para CPU. La version 1.1 no cuenta con una revision de fabricacion por doble IA (la revision `0/53` aplica solo a v1.0). No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB para los pesos de 1,01B parámetros, más el coste del procesador de imagen a 1540 px y el caché de activaciones; el total práctico dependerá del motor y del tamaño de lote.
- GPU recomendadas: cualquier GPU con suficiente memoria para BF16, como A100, H100, L40S o RTX 4090; el modelo es lo bastante pequeño para GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con al menos unos pocos GB de VRAM en BF16; en la ruta GGUF Q8_0 (1,09 GB) funciona incluso sin GPU NVIDIA.
- Opciones de despliegue: vLLM (BF16, resultados de referencia), transformers, llama.cpp con los GGUF, y la CLI `transcribe.py` con `uv`; también existe un Space de demostración en Hugging Face.
- Latencia y throughput: 8,2 s por página en Apple M1 Pro y 21,9 s por página en CPU x86 de ocho núcleos con GGUF Q8_0; el rendimiento en vLLM no se detalla en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kurrent Transcriber 1B v1.1 | ~1,01B | No disponible | HTR aleman (Kurrent/Sütterlin), página completa | CC BY-SA 4.0 | Hugging Face, GGUF, Space |
| LightOnOCR-3-1B | ~1B | No disponible | OCR/HTR general | Apache-2.0 | Hugging Face |
| LightOnOCR-3-1B-Historic-German-Handwriting | ~1B | No disponible | HTR aleman histórico | No disponible | Hugging Face |

Los dos modelos base comparten arquitectura, procesador e interfaz de entrada con Kurrent Transcriber 1B, por lo que son intercambiables cambiando el identificador del modelo. No se dispone de datos de benchmarks comparativos entre ellos en la información proporcionada.

## Limitaciones y advertencias

- La salida es un borrador: el autor exige verificar cada línea contra el escaneo antes de usarla; no debe emplearse como evidencia archival, legal o genealógica sin revisión.
- Solo admite alemán; no procesa otros idiomas.
- No está pensado para recortes de una sola línea (las líneas adyacentes se filtran) ni para dobles páginas sin separar; hay que dividirlas en páginas individuales.
- La extracción automática de entidades sin verificación está fuera de alcance.
- La puntuación de 0,070 de CER mediano solo aplica a vLLM BF16 en GPU; no hay paridad demostrada en CPU ni en GGUF.
- No se ha ejecutado una revisión de fabricación por doble IA para v1.1; la revisión existente corresponde a v1.0.
- La licencia CC BY-SA 4.0 de los pesos impone compartir bajo la misma licencia las obras derivadas, lo que condiciona el uso comercial y la redistribución de adaptaciones.
- Riesgo de alucinación y de modernización no deseada en pasajes ilegibles o dañados; el modo `raw_text` mitiga la pérdida de grafías pero no garantiza la fidelidad en zonas degradadas.
- El modelo se autodeclara "no clasificado" en la divulgación de benchmarks (resultados autoevaluados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/13fragments/kurrent-transcriber-1b
- Version GGUF: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF
- Demo Space: https://huggingface.co/spaces/13fragments/german-handwriting-ocr
- Coleccion "German handwriting: Kurrent and Sütterlin": https://huggingface.co/collections/13fragments/german-handwriting-kurrent-and-sutterlin-6afdcf54bc1c33e08c19ac1b
- Modelo base LightOnOCR-3-1B: https://huggingface.co/lightonai/LightOnOCR-3-1B
- Modelo base LightOnOCR-HGH: https://huggingface.co/b-straub/LightOnOCR-3-1B-Historic-German-Handwriting
- Dataset de la encuesta medica bavara: https://huggingface.co/datasets/13fragments/bavarian-physikatsberichte
- Caso de estudio "Reading a Kingdom's Medical Survey": https://13fragments.com/blog/bavarian-medical-survey/
- Caso de estudio "The Fourth Man": https://13fragments.com/blog/the-fourth-man/
- Archivo Zenodo de v1.0: https://doi.org/10.5281/zenodo.24342061
- Paper referenciado (arxiv:2601.14251): no disponible como enlace directo en la informacion proporcionada
