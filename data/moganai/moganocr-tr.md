# moganai/MoganOCR-TR

## Resumen

MoganOCR-TR es un modelo de visión-lenguaje de 2.000 millones de parámetros especializado en OCR de documentos turcos, desarrollado por moganai. Toma una imagen de página y la transcribe completa en orden de lectura como Markdown, con tablas en HTML, fórmulas en LaTeX y cabeceras/pies en etiquetas `header` y `footer`. Es un ajuste completo (fine-tune) de Qwen3.5-2B, incluyendo el codificador visual, entrenado sobre 357.763 páginas, de las cuales el 77 % son turcas.

El modelo resulta relevante ahora porque ocupa la cuarta posición global en el benchmark TurkishOCR-Bench (puntuación 89,9) y es el primero entre los modelos específicos de OCR, por delante de modelos generalistas cientos de veces mayores. En texto turco exclusivamente queda en segunda posición, solo por detrás de GPT-6.1 Sol. Su tamaño reducido (2B) permite despliegue en GPUs de consumo y su licencia Apache 2.0 facilita el uso comercial.

El prompt obligatorio es una única instrucción fija en turco («Sayfayı markdown olarak yaz.») y el modelo está diseñado para inferencia greedy con el modo de pensamiento desactivado. El repositorio incluye además una cabeza MTP propia que acelera la decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (derivado de Qwen3.5-2B, codificador visual incluido) |
| Parametros totales | 2B (según model card: «2B-parameter») |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (configuración vLLM); el procesador acepta imágenes de hasta 4.194.304 píxeles por defecto |
| Tipos de cuantizacion | No disponible explícitamente; los pesos se distribuyen en safetensors (bfloat16 para inferencia) y no se documentan formatos cuantizados |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `mtp.safetensors` como cabeza de decodificación especulativa) |

## Arquitectura y entrenamiento

MoganOCR-TR es un ajuste completo de Qwen3.5-2B, incluyendo el codificador visual, sobre un corpus de 357.763 páginas, el 77 % de ellas en turco. La arquitectura hermana es un transformer multimodal de tipo imagen-texto que acepta una imagen por turno y genera texto, con algoritmo de procesamiento de imagen configurado por encima de 4 millones de píxeles (una página A4 a 200 dpi entra sin reescalado, unas 3.800 imágenes-token visuales). El modelo base Qwen3.5-2B aporta la capacidad de razonamiento y el tokenizador; el ajuste se centra en transcribir páginas a Markdown fiel, corrigiendo errores típicos de OCR (unión de palabras con guion al final de línea, orden de lectura, tablas HTML con celdas combinadas, fórmulas LaTeX en línea y en bloque).

En cuanto a innovaciones técnicas destacables, el repositorio incluye una cabeza MTP (Multi-Token Prediction) entrenada para este modelo, activable en vLLM con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`, que acelera la decodificación 1,73× en peticiones únicas y 1,22× con 64 peticiones concurrentes sobre una RTX PRO 6000. No se documenta en la información disponible si hubo RLHF, DPO u otras etapas de alineación adicionales, ni la composición exacta del conjunto de entrenamiento más allá del porcentaje de turco.

## Capacidades

- OCR de página completa en orden de lectura, con salida en Markdown.
- Transcripción de tablas como HTML con `rowspan` y `colspan` para celdas combinadas.
- Fórmulas matemáticas en LaTeX, tanto en línea (`$...$`) como en bloque (`$$...$$`).
- Detección y marcado de cabeceras y pies de página con etiquetas `header` y `footer`.
- Transcripción literal de todo lo visible: números de página, notas al pie, marcas de agua y escritura manuscrita (sin corregir errores ortográficos del escriba).
- Manejo de documentos escaneados, boletines oficiales antiguos y modernos, libros, recibos, facturas y formularios, diapositivas y manuscritos.
- Decodificación especulativa mediante la cabeza MTP incluida, solo en vLLM.
- Capacidad multilingüe limitada a turco e inglés; el prompt de instrucción es fijo en turco.
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos de boletines oficiales (Resmî Gazete) históricos: el modelo transcribe páginas escaneadas con tipografía antigua y tablas complejas a Markdown estructurado, manteniendo la fidelidad literal necesaria para archivo legal.
- Extracción de tablas financieras de informes y facturas: el uso de HTML con `rowspan`/`colspan` permite conservar la estructura tabular para su posterior carga en bases de datos o hojas de cálculo sin volver a interpretar el layout.
- Conversión de artículos académicos turcos a Markdown con fórmulas: las fórmulas en LaTeX permiten reutilizar directamente el contenido en entornos como Pandoc, MkDocs o notebooks.
- Digitalización de libros y prensa antigua: las páginas de periódico y libro con columnas y tipos de imprenta variables entran sin reescalado gracias al límite de 4,19 M de píxeles y al procesamiento de orden de lectura.
- Extracción de datos de formularios y manuscritos: la transcripción literal y sin corrección ortográfica es adecuada para tareas de auditoría donde hay que conservar el original tal cual.
- Pipeline de OCR a gran escala con procesamiento por lotes: el tamaño de 2B permite ejecutarlo en GPUs moderadas y el formato Markdown normaliza la salida para ingesta posterior en motores de búsqueda (RAG).
- Catalogación de diapositivas y presentaciones: la salida Markdown con listas y encabezados facilita convertir transcripciones en documentación reutilizable.
- Evaluación comparativa de motores OCR: la salida determinista y el prompt fijo lo hacen reproducible para ejecutar como referencia en pruebas propias.

## Benchmarks y rendimiento

Los resultados publicados en la model card provienen de TurkishOCR-Bench (488 páginas difíciles de 368 documentos en 10 categorías, 115.116 pruebas unitarias y verdad humana verificada; métrica principal TOB = (Text_TR + Table + Formula) / 3, con TEDS para tablas, CDM para fórmulas y media geométrica de precisión en pruebas unitarias y usabilidad de página para texto turco).

| Benchmark | MoganOCR-TR | Contexto |
|---|---|---|
| TurkishOCR-Bench (TOB) | 89,9 | Puesto 4 de 18 modelos; primero entre modelos específicos de OCR |
| Texto turco (componente Text_TR) | No disponible el valor numérico | Segundo puesto global, solo detrás de GPT-6.1 Sol |

No se han publicado resultados numéricos detallados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los outputs crudos de los 18 modelos evaluados en TurkishOCR-Bench están publicados junto al benchmark en el Space `moganai/TurkishOCR-Bench`.

## Requisitos de hardware

- VRAM estimada en inferencia en bfloat16: aproximadamente 4-6 GB para los pesos de 2B más la caché KV y las imágenes-token visuales (una página A4 a 200 dpi implica unas 3.800 imágenes-token). No se publica una cifra exacta.
- GPU recomendadas: una RTX PRO 6000 se usa en las pruebas de decodificación del autor; por tamaño, caben también en RTX 4090, RTX 3090, L4 y A10.
- Cabe en GPU de consumo: sí, con 8-12 GB de VRAM es suficiente para inferencia en bfloat16; con cuantización a 8 bits o menos el requisito baja a 3-5 GB.
- Opciones de despliegue: vLLM (documentado, con `--max-model-len 32768 --limit-mm-per-prompt '{"image": 1, "video": 0}'`), Transformers con `AutoModelForImageTextToText`, y por compatibilidad de formato safetensors se puede adaptar a la mayoría de servidores de inferencia que soportan Qwen3.5-VL. No se documenta explícitamente llama.cpp u Ollama.
- Latencia y throughput: en RTX PRO 6000, la decodificación especulativa con la cabeza MTP es 1,73× más rápida en peticiones únicas y 1,22× con 64 peticiones concurrentes. No se publican cifras absolutas (tokens/s) para la versión estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoganOCR-TR | 2B | 32.768 tokens | OCR especializado (turco + inglés) | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (modelo base) | 2B | No disponible | VLM generalista | No disponible en la información | Hugging Face |
| GPT-6.1 Sol | No disponible (propietario) | No disponible | VLM generalista | Propietaria | API |
| Otros modelos de TurkishOCR-Bench (16 modelos) | Variable | Variable | Generalistas y OCR | Variable | Variable |

La comparación relevante es con Qwen3.5-2B, del que MoganOCR-TR hereda el tokenizador y el codificador visual; el fine-tune supera a modelos generalistas de cientos de veces mayor tamaño en TurkishOCR-Bench y solo queda por detrás de GPT-6.1 Sol en el componente de texto turco. No se dispone de tabla numérica completa por modelo en la información proporcionada; las puntuaciones detalladas de los 18 modelos están en el benchmark público.

## Limitaciones y advertencias

- Repetición: en algunas páginas el modelo puede quedarse repitiendo el mismo texto hasta agotar el límite de tokens; el autor sugiere `repetition_penalty=1.15` como mitigación.
- Modo de pensamiento obligatorio a desactivar: la inferencia debe ir con `enable_thinking=False` (valor por defecto del chat template); mantenerlo activo degrada la tarea.
- Prompt fijo: la instrucción debe ser siempre «Sayfayı markdown olarak yaz.»; el modelo no está entrenado para tolerar otras instrucciones.
- Inferencia greedy recomendada (`temperature=0`) y ampliación a 8.000 tokens nuevos para páginas densas.
- El benchmark está construido por el mismo equipo que el modelo: aunque se verificó que no hubiera solapamiento con el conjunto de entrenamiento y se publicaron las salidas crudas de los 18 modelos, existe un sesgo de evaluación favorable al autor.
- Las páginas del benchmark se eligieron porque los modelos fallan con ellas; las puntuaciones no son la precisión esperada en un documento medio.
- El idioma principal es turco; con inglés el rendimiento no está cuantificado en la información disponible. Los idiomas distintos de tr y en no están soportados.
- La transcripción es literal: errores ortográficos en manuscritos y marcas de agua se reproducen; no se corrige ni interpreta.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe revisarse en origen antes de redistribuir.
- No se ha comunicado el uso de datos con derechos de autor o personales en el corpus de entrenamiento ni su calendario de retención; para producción en sectores regulados conviene evaluar este punto.
- No se documentan capacidades de agente, tool calling o razonamiento multi-paso; no debe esperarse comportamiento conversacional fuera de la tarea OCR.

## Enlaces

- Hugging Face: https://huggingface.co/moganai/MoganOCR-TR
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Página del modelo en el sitio del autor: https://moganai.com/en/models/moganocr-tr
- Benchmark TurkishOCR-Bench (Space): https://huggingface.co/spaces/moganai/TurkishOCR-Bench
- Cita bibliográfica: A. Tasdemir, F. Yilmaz, M. F. Gozay, «MoganOCR-TR and TurkishOCR-Bench: A Vision-Language OCR Model and Page-Level Evaluation Set for Turkish Document Parsing», 2026.
