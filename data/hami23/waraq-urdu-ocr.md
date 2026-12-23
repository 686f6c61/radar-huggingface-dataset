# Hami23/waraq-urdu-ocr

## Resumen

Waraq (ورق, "página") es un modelo de visión-lenguaje de 2.000 millones de parámetros especializado en OCR de urdu impreso en caligrafía nastaliq, desarrollado por el usuario Hami23 (repositorio GitHub asociado: Hamikha/waraq). Se obtiene mediante ajuste fino supervisado de Qwen3-VL-2B-Instruct y está diseñado para transcribir texto urdu a partir de imágenes de artículos de periódico y líneas de libros.

Su relevancia radica en que el nastaliq es una escritura cursiva con solapamiento vertical y ligaduras complejas que degrada gravemente el rendimiento de los OCR genéricos y de los modelos de visión-lenguaje sin especializar. Waraq se distribuye bajo licencia Apache-2.0, lo que permite uso comercial, y según la model card alcanza el menor error de carácter (CER) entre los modelos abiertos comercialmente utilizables evaluados en diciembre de 2026 en tres de cuatro conjuntos de prueba públicos.

El modelo se ofrece en formato GGUF cuantizado Q8_0 para llama.cpp (1,7 GiB más un proyector multimodal de 0,8 GiB) y en safetensors en precisión completa (4,0 GiB) para Transformers o para nuevo ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformers, imagen-texto-a-texto), derivada de Qwen3-VL-2B-Instruct |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF, resultados publicados); F16 para el proyector multimodal; la cuantizacion a 4 bits se descarto por perdida de precision (11,29 % CER en periodicos de baja resolucion) |
| Idiomas soportados | Urdu (ur) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4,0 GiB), GGUF Q8_0 (1,7 GiB) y proyector multimodal GGUF F16 (0,8 GiB) |

## Arquitectura y entrenamiento

Waraq es un modelo de visión-lenguaje de 2B parámetros construido sobre Qwen3-VL-2B-Instruct, un modelo de la familia Qwen3-VL con codificador visual y modelo de lenguaje acoplados. El ajuste fino se realizó sobre el conjunto de datos PuristanLabs1/urdu-ocr-1M y datos de wikimedia/wikipedia, según las etiquetas y metadatos de la model card. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La model card describe un componente de lectura propio (reader) que forma parte del pipeline de inferencia: amplía el texto pequeño y, si la primera lectura entra en un bucle, vuelve a leer la imagen por franjas. Este segundo paso se activó en 10 de 3.763 imágenes evaluadas. La generación se detiene a los 2.048 tokens por lectura. Para la evaluación se aplicó una normalización ligera del urdu conservando diacríticos, con el script `score.py` del repositorio GitHub.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) de urdu impreso en caligrafía nastaliq, orientado a artículos de periódico y líneas de libros.
- Transcripción de imágenes de texto a texto plano en urdu.
- Procesamiento de imágenes de baja resolución mediante ampliación previa del texto pequeño.
- Recuperación de lecturas atascadas en bucles mediante relectura por franjas.
- Salida en JSON y procesamiento por carpetas a través de la herramienta de línea de comandos `waraq` del repositorio GitHub.
- Integración con Transformers mediante `AutoModelForImageTextToText` y `AutoProcessor`.
- Inferencia con llama.cpp a través de los archivos GGUF.
- No se documentan capacidades de tool calling, razonamiento multietapa, agentes ni multimodalidad más allá de imagen-texto.

## Casos de uso

- Digitalización de archivos de periódicos en urdu: el modelo transcribe artículos completos a partir de imágenes escaneadas, con un CER del 4,89 % en periódicos nítidos y del 10,17 % en baja resolución, lo que lo hace adecuado para proyectos de preservación documental con revisión humana posterior.
- Construcción de corpus de texto urdu para entrenamiento de modelos: la salida de Waraq puede alimentar pipelines de generación de datasets a partir de hemerotecas digitalizadas, aprovechando su licencia Apache-2.0 para uso comercial.
- OCR de líneas de libros impresos: con un CER del 12,55 % en el conjunto UTRSet-Real, sirve para digitalizar líneas de texto en libros impresos en nastaliq, aunque requiere corrección posterior dado el WER del 42,62 %.
- Procesamiento por lotes en servidores sin GPU de gran tamaño: el archivo GGUF Q8_0 de 1,7 GiB más el proyector de 0,8 GiB permiten ejecutar la inferencia con llama.cpp en hardware modesto, lo que facilita el despliegue en entornos de digitalización con recursos limitados.
- Integración en aplicaciones de lectura asistida: mediante la API de Transformers, el modelo puede incorporarse a una aplicación que reciba una fotografía de una página y devuelva el texto transcrito, con la salvedad de que solo cubre urdu.
- Evaluación comparativa de OCR para urdu: el repositorio incluye `score.py` para calcular CER y WER sobre imágenes propias, lo que permite validar el modelo frente a otros sistemas en un corpus específico antes de adoptarlo en producción.
- Extracción de texto de recortes de prensa para análisis de contenido: el pipeline admite salida JSON y procesamiento por carpetas, lo que facilita la ingesta automatizada de recortes en bases de datos de investigación.

## Benchmarks y rendimiento

La model card publica tasas de error de carácter (CER) y de palabra (WER) en porcentaje; menor es mejor. Los resultados de Waraq corresponden al archivo GGUF Q8_0 y al lector del repositorio GitHub.

| Modelo | Licencia | Periodico nitido (829) | Periodico baja resolucion (829) | Lineas impresas, UTRSet-Real test (2.096) | Libro de 1908 (9 regiones) |
|---|---|---:|---:|---:|---:|
| Waraq, Q8_0 | Apache-2.0 | 4,89 / 18,74 | 10,17 / 27,42 | 12,55 / 42,62 | 33,00 / 72,03 |
| Qwen4-35B-A3B, Q4_K_M | Apache-2.0 | 7,32 / 21,88 | 12,42 / 30,24 | 17,80 / 50,08 | 26,19 / 63,10 |
| OmgItsAmmer v3, Q8_0 | Apache-2.0 | 7,71 / 34,08 | 11,54 / 37,08 | 17,42 / 46,11 | 70,16 / 100,93 |
| kingabzpro DeepSeek-OCR-2 Urdu | Apache-2.0 | 18,43 / 41,50 | 110,62 / 145,01 | 80,33 / 112,10 | 268,40 / 279,64 |
| DeepSeek-OCR-2 | Apache-2.0 | 39,09 / 63,54 | 121,94 / 148,99 | 105,92 / 144,72 | 237,52 / 258,88 |
| Qaari 0.1 | Apache-2.0 | 46,74 / 81,71 | 98,05 / 105,77 | 89,68 / 123,76 | 79,29 / 99,17 |
| Qwen3-VL-2B-Instruct (base) | Apache-2.0 | 55,27 / 82,01 | 95,82 / 100,99 | 42,36 / 82,27 | 93,73 / 104,96 |
| OmgItsAmmer v4nc | No comercial | 7,28 / 28,74 | 11,84 / 34,11 | 8,19 / 31,16 | 27,07 / 69,38 |

Ventaja de Waraq frente al siguiente modelo comercialmente utilizable, en puntos de CER con intervalo bootstrap pareado al 95 %:

| Conjunto | Ventaja |
|---|---|
| Periodico nitido | 2,43 [1,66; 3,43] sobre Qwen4-35B-A3B |
| Periodico baja resolucion | 1,37 [0,68; 2,40] sobre OmgItsAmmer v3 |
| Lineas impresas, UTRSet-Real test | 4,87 [4,20; 5,55] sobre OmgItsAmmer v3 |
| Libro de 1908 | 6,81 [3,11; 10,70] por detras de Qwen4-35B-A3B |

Advertencias metodológicas de la propia model card: ninguno de los conjuntos se usó para entrenamiento; el conjunto de 9 regiones del libro de 1908 es demasiado pequeño para conclusiones firmes; se consultaron estas puntuaciones durante el desarrollo y una elección entre dos versiones se basó en ellas, aunque el checkpoint final se seleccionó en un conjunto separado; el lector de Waraq aplica ampliación y relectura por franjas que no se aplicaron a los demás modelos; y los límites de salida variaron entre modelos (2.048 tokens para Waraq, aproximadamente tres veces la longitud del texto correcto para OmgItsAmmer, Qaari y Qwen3-VL, y ajustes por defecto para los DeepSeek).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa 1,7 GiB y el proyector multimodal F16 ocupa 0,8 GiB, lo que suma unos 2,5 GiB de pesos; con la sobrecarga de contexto y del codificador visual, la inferencia con llama.cpp debería caber en GPUs de 4-6 GB de VRAM. El safetensors en precisión completa ocupa 4,0 GiB, por lo que con Transformers en bfloat16 se recomienda al menos 8 GB de VRAM.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño de pesos, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, así como para A100, H100 o L4 en despliegues de servidor.
- Cabe en GPU de consumo: sí, tanto en formato GGUF Q8_0 (unos 2,5 GiB de pesos) como en safetensors bfloat16 (4,0 GiB).
- Opciones de despliegue: llama.cpp (formato GGUF, con el proyector multimodal mmproj), Transformers con `AutoModelForImageTextToText` y `AutoProcessor`, y la herramienta de línea de comandos `waraq` del repositorio GitHub. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La generación se limita a 2.048 tokens por lectura; la relectura por franjas se activó en 10 de 3.763 imágenes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER periodico nitido | CER periodico baja resolucion | CER UTRSet-Real | CER libro 1908 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| Waraq | 2B | No disponible | 4,89 | 10,17 | 12,55 | 33,00 | Apache-2.0 | GGUF Q8_0 y safetensors |
| Qwen4-35B-A3B | 35B (MoE, 3B activos) | No disponible | 7,32 | 12,42 | 17,80 | 26,19 | Apache-2.0 | GGUF Q4_K_M |
| OmgItsAmmer v3 | 2B | No disponible | 7,71 | 11,54 | 17,42 | 70,16 | Apache-2.0 | GGUF Q8_0 |
| OmgItsAmmer v4nc | 2B | No disponible | 7,28 | 11,84 | 8,19 | 27,07 | No comercial | GGUF |
| Qwen3-VL-2B-Instruct (base) | 2B | No disponible | 55,27 | 95,82 | 42,36 | 93,73 | Apache-2.0 | safetensors |

Waraq supera a Qwen4-35B-A3B, un modelo 17 veces mayor, en los tres conjuntos de periódico y líneas impresas, pero pierde frente a él en el libro de 1908. OmgItsAmmer v4nc obtiene mejores resultados en UTRSet-Real y en el libro de 1908, pero su licencia no permite uso comercial. OmgItsAmmer v3, con licencia Apache-2.0, queda por detrás de Waraq en los cuatro conjuntos.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en urdu (código de idioma `ur`); no se documenta soporte para otros idiomas.
- El WER es elevado en todos los conjuntos (18,74 % en periódicos nítidos, 42,62 % en líneas impresas, 72,03 % en el libro de 1908), lo que indica que la segmentación de palabras en nastaliq sigue siendo un punto débil; se recomienda revisión humana en producción.
- El rendimiento en libros antiguos (1908) es notablemente inferior al de periódicos contemporáneos (33,00 % CER frente a 4,89 %), y el conjunto de evaluación de ese escenario solo tiene 9 regiones, por lo que la conclusión no es firme.
- La cuantización a 4 bits se descartó por pérdida de precisión (11,29 % CER en periódicos de baja resolución); solo se publica Q8_0 y F16 para el proyector.
- Los resultados publicados dependen del lector propio del repositorio (ampliación de texto pequeño y relectura por franjas), que no se aplicó a los modelos comparados; reproducir las cifras exige usar ese pipeline.
- La generación se trunca a 2.048 tokens por lectura, lo que puede cortar páginas densas.
- La model card advierte de que las puntuaciones se consultaron durante el desarrollo y una elección entre versiones se basó en ellas, aunque el checkpoint final se eligió en un conjunto separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-VL-2B-Instruct también es Apache-2.0, por lo que no se identifican restricciones adicionales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hami23/waraq-urdu-ocr
- Repositorio GitHub: https://github.com/Hamikha/waraq
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/PuristanLabs1/urdu-ocr-1M
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Benchmark de periódicos en urdu: https://huggingface.co/datasets/ULRs/Urdu-Newspaper-Benchmark
- UTRSet-Real (UTRNet): https://github.com/abdur75648/UTRNet-High-Resolution-Urdu-Text-Recognition
- Conjunto de evaluación del libro de 1908: https://huggingface.co/datasets/vettedlance/urdu-nastaliq-1908-eval-sample
- Qwen4-35B-A3B GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- OmgItsAmmer v3: https://huggingface.co/OmgItsAmmer/urdu-nastaliq-ocr-qwen3vl-2b-GGUF
- OmgItsAmmer v4nc: https://huggingface.co/OmgItsAmmer/urdu-nastaliq-ocr-qwen3vl-2b-v4nc-GGUF
- kingabzpro DeepSeek-OCR-2 Urdu: https://huggingface.co/kingabzpro/deepseek-ocr-2-urdu-ocr-1m-lora
- DeepSeek-OCR-2: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Qaari 0.1: https://huggingface.co/oddadmix/Qaari-0.1-Urdu-OCR-VL-2B-Instruct
