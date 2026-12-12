# 13fragments/kurrent-transcriber-1b

## Resumen

Kurrent Transcriber 1B es un modelo de visión-lenguaje de aproximadamente 1.010 millones de parámetros (1,01B), desarrollado por 13fragments, especializado en el reconocimiento de texto manuscrito histórico alemán (HTR) a nivel de página completa. Concretamente, transcribe documentos escritos en Kurrent, Sütterlin y otras grafías alemanas históricas, línea por línea y tal como aparecen escritas, sin modernización silenciosa ni traducción. Resuelve un problema muy específico del ámbito de las humanidades digitales y los archivos: la digitalización y transcripción de corpus manuscritos alemanes de los siglos XIX y XX.

El modelo parte de LightOnOCR-3-1B (Apache-2.0) y de la variante LightOnOCR-3-1B-Historic-German-Handwriting de Bernhard Straub, y se ha refinado mediante un *merge* de pesos de visión seguido de dos etapas de GRPO y WiSE-FT con todos los tensores entrenables (532 en total: 222 de visión y 310 del modelo de lenguaje). La versión 1.1, publicada en diciembre de 2026, mantiene el mismo tamaño, el mismo procesador de imagen de 1540 px y el mismo cliente de inferencia que la 1.0.

Es relevante ahora porque ofrece pesos abiertos (CC BY-SA 4.0) para una tarea tradicionalmente cubierta por servicios propietarios o modelos de propósito general con resultados mediocres en grafías históricas, y porque incluye una ruta GGUF que permite ejecución offline en portátiles sin GPU NVIDIA, además de un espacio de demostración en el navegador y un corpus de trabajo con más de 26.000 páginas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal visión-lenguaje (familia Mistral3, según tags) |
| Parámetros totales | 1.005.647.872 (≈1,01B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (referencia); GGUF Q8_0 (`text-q8_0.gguf` + `mmproj-q8_0.gguf`), `mmproj-bf16.gguf` opcional |
| Idiomas soportados | alemán (de) |
| Licencia | CC BY-SA 4.0 (pesos); código de inferencia Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo imagen-a-texto construido sobre LightOnOCR-3-1B, con un codificador de visión y un modelo de lenguaje acoplados. El procesador de imagen trabaja a 1540 px y aplica un paso fijo de máscara de borde; la entrada es la imagen de la página completa, sin recorte de líneas. La versión 1.1 parte de un *merge* de pesos de visión entre un ajuste fino propio no publicado y LightOnOCR-HGH, y se refina después con todos los 532 tensores entrenables (222 de visión, 310 de lenguaje) mediante dos etapas de GRPO y WiSE-FT sobre subconjuntos de las mismas fuentes públicas de escritura manuscrita alemana. En precisión bfloat16, 469 de los 532 tensores difieren de la v1.0 (202 de visión y 267 de lenguaje; 63 permanecen idénticos). El tokenizador y el procesador de imagen no cambian respecto a la versión anterior.

Los datos de entrenamiento provienen de los conjuntos públicos `dh-unibe/image-text_kurrent-xix`, `dh-unibe/image-text_historisches-grundbuch-basel_xix-xx` y `dh-unibe/image-text_german-20th-century`. El número exacto de tokens o de páginas de entrenamiento no está disponible en la información proporcionada. La innovación técnica destacable es el uso de GRPO (optimización de política con recompensa de grupo) aplicado a una tarea de transcripción, junto con WiSE-FT para preservar capacidades del modelo base durante el ajuste. El modelo conserva la capacidad de producir salida diplomática sin mapear mediante `--raw` / `raw_text`, preservando la ſ larga y las marcas originales.

## Capacidades

- Transcripción de páginas completas de manuscrito histórico alemán (Kurrent, Sütterlin y grafías relacionadas), línea por línea y respetando el orden de escritura.
- Salida diplomática opcional (`--raw` / `raw_text`) que conserva la ſ larga y las marcas originales sin mapear.
- Procesamiento de la imagen de página completa como única entrada, sin necesidad de recortador de líneas.
- Ejecución offline en CPU mediante la ruta GGUF con llama.cpp.
- Compatibilidad *drop-in* con LightOnOCR-3-1B, LightOnOCR-HGH y la v1.0: misma arquitectura, mismo procesador y misma entrada, de modo que basta cambiar el identificador del modelo.
- Interfaz de línea de comandos (`transcribe.py`) que acepta una carpeta local o un PDF.
- Capacidad multilingüe limitada al alemán; no cubre otras lenguas.
- No se documentan en la información disponible capacidades de *tool calling*, razonamiento multi-paso ni modo *thinking*.

## Casos de uso

- Digitalización de archivos históricos: transcribir páginas completas de registros parroquiales, protocolos notariales o libros de cuentas en Kurrent para generar borradores revisables por paleógrafos, aprovechando que el modelo acepta la página entera sin recorte de líneas.
- Investigación en humanidades digitales: procesar corpus manuscritos alemanes de los siglos XIX y XX y obtener texto alineado con la imagen para análisis lingüístico o histórico, con la salida diplomática disponible para estudios paleográficos.
- Genealogía documental: transcribir actas y registros familiares manuscritos en Sütterlin, con revisión manual obligatoria de cada línea contra el escaneo antes de usar el resultado como evidencia.
- Procesamiento por lotes en servidor: desplegar el modelo con vLLM en BF16 sobre GPU para transcribir colecciones completas, usando el código de `inference/` para reproducir los resultados de referencia.
- Trabajo de campo sin GPU: usar la ruta GGUF en un portátil (por ejemplo, Apple M1 Pro a unos 8,2 s por página) para transcribir in situ en archivos o bibliotecas sin conexión.
- Extracción asistida de entidades: generar transcripciones preliminares que alimenten pipelines de extracción de nombres, fechas y lugares, siempre con verificación humana posterior, dado que la extracción automática sin verificar queda fuera del alcance declarado.
- Docencia y formación paleográfica: emplear el espacio de demostración en el navegador para que estudiantes comparen su lectura con la transcripción automática de una página de ejemplo de 1829.

## Benchmarks y rendimiento

Los resultados son autodeclarados por el autor y no están clasificados en un ranking independiente. La métrica principal es `cer_norm` (tasa de error de caracteres normalizada) medida con el motor vLLM en BF16 sobre GPU.

| Métrica | Valor | Condiciones |
|---|---|---|
| `cer_norm` mediano | 0,070 | vLLM BF16 GPU |
| `cer_norm` mediano en estratos difíciles | 0,061 | vLLM BF16 GPU |
| Similitud media de texto GGUF frente a vLLM | 0,92 | llama.cpp, prueba de humo de 8 páginas |
| Latencia por página | 8,2 s (mediana) | Apple M1 Pro, GGUF Q8_0 |
| Latencia por página | 21,9 s | CPU x86 de 8 núcleos, GGUF Q8_0 |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval u otros) en la información disponible. La puntuación de referencia de 0,070 solo aplica al motor vLLM BF16 sobre GPU; no hay paridad de benchmark demostrada para CPU o GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB para los pesos de 1,01B parámetros, más el coste del codificador de visión y de las activaciones a 1540 px; el total no está cuantificado en la información disponible.
- GPU recomendadas: no se especifican modelos concretos; el benchmark de referencia se ejecutó con vLLM en BF16 sobre GPU.
- Ejecución en GPU de consumo: no confirmada explícitamente en la información disponible; el tamaño de 1,01B sugiere que es viable en GPU de consumo con suficiente memoria, pero no se aportan datos.
- Ejecución sin GPU NVIDIA: ruta GGUF mediante llama.cpp con descarga por defecto de 1,09 GB (`text-q8_0.gguf` + `mmproj-q8_0.gguf`) o pareja opcional de 1,47 GB con `mmproj-bf16.gguf`.
- Opciones de despliegue: vLLM (motor de referencia para los resultados publicados), transformers (usado por el espacio de demostración), llama.cpp (ruta GGUF) y el cliente `transcribe.py` con `uv`.
- Latencia y throughput: 8,2 s por página en Apple M1 Pro y 21,9 s por página en CPU x86 de 8 núcleos con GGUF Q8_0; sin datos de throughput para vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kurrent Transcriber 1B v1.1 | ≈1,01B | no disponible | HTR alemán histórico a nivel de página | CC BY-SA 4.0 (pesos) | Hugging Face, GGUF, Space |
| LightOnOCR-3-1B | ≈1B (según modelo base) | no disponible | OCR/HTR generalista | Apache-2.0 | Hugging Face |
| LightOnOCR-3-1B-Historic-German-Handwriting | ≈1B (según modelo base) | no disponible | HTR de manuscrito alemán histórico | no disponible en la información proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- La salida es un borrador: el propio autor indica que debe revisarse cada línea contra el escaneo antes de usarla.
- Fuera de alcance: evidencia archivística, legal o genealógica sin revisión; extracción automática de entidades sin verificación; recortes de una sola línea (las líneas adyacentes se filtran); pliegos de dos páginas sin dividir; y cualquier idioma distinto del alemán.
- La puntuación de 0,070 de `cer_norm` mediano solo es válida para vLLM BF16 sobre GPU; no hay paridad de benchmark demostrada para CPU o GGUF.
- La revisión de fabricación con doble IA no se ejecutó para la v1.1 (la revisión `0/53` corresponde únicamente a la v1.0).
- Licencia CC BY-SA 4.0 en los pesos: impone atribución y compartir igual, lo que condiciona el uso comercial y la distribución de derivados; el código de inferencia es Apache-2.0.
- Riesgo de alucinación y de modernización no documentado cuantitativamente en la información disponible; el modo `--raw` mitiga la pérdida de marcas originales, pero no garantiza fidelidad absoluta.
- Sesgos conocidos: no documentados en la información proporcionada.
- El modelo está entrenado y evaluado sobre fuentes públicas concretas (Kurrent del XIX, libro de registro de Basilea de los siglos XIX-XX y alemán del siglo XX), por lo que su generalización a otras manos, regiones o épocas no está cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/13fragments/kurrent-transcriber-1b
- Versión GGUF: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF
- Espacio de demostración: https://huggingface.co/spaces/13fragments/german-handwriting-ocr
- Colección "German handwriting: Kurrent and Sütterlin": https://huggingface.co/collections/13fragments/german-handwriting-kurrent-and-sutterlin-6afdcf54bc1c33e08c19ac1b
- Modelo base LightOnOCR-3-1B: https://huggingface.co/lightonai/LightOnOCR-3-1B
- Modelo base LightOnOCR-HGH: https://huggingface.co/b-straub/LightOnOCR-3-1B-Historic-German-Handwriting
- Caso de estudio "Reading a Kingdom's Medical Survey": https://13fragments.com/blog/bavarian-medical-survey/
- Dataset del caso de estudio (26.325 páginas): https://huggingface.co/datasets/13fragments/bavarian-physikatsberichte
- Caso de estudio "The Fourth Man": https://13fragments.com/blog/the-fourth-man/
- Archivo Zenodo de la v1.0: https://doi.org/10.5281/zenodo.24342061
- Paper citado en los tags (arXiv:2601.14251): https://arxiv.org/abs/2601.14251
- Cliente de transcripción: https://huggingface.co/13fragments/kurrent-transcriber-1b/resolve/main/transcribe.py
- uv (gestor de ejecución): https://docs.astral.sh/uv/
