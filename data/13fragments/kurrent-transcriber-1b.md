# 13fragments/kurrent-transcriber-1b

## Resumen

Kurrent Transcriber 1B es un modelo de visión-lenguaje de 1.005.647.872 parámetros (aproximadamente 1,01 B) publicado por 13fragments, especializado en reconocimiento de escritura manuscrita histórica alemana (Kurrent, Sütterlin y manos relacionadas). Su tarea es la transcripción diplomática a nivel de página completa, línea por línea, de documentos de archivo, incluyendo la generación de marcado HTML `<table>` para registros tabulares de archivo y *Kirchenbücher* (libros parroquiales), sin modernización silenciosa ni traducción.

El modelo es un merge (`base_model_relation: merge`) entre LightOnOCR-3-1B (lightonai) y LightOnOCR-3-1B-Historic-German-Handwriting (b-straub), compartiendo arquitectura Mistral3, procesador de imágenes y entrada (solo la imagen de la página) con ambos. La versión 1.2 añade refinamiento multi-escala (1540 px y 2044 px) para tablas de archivo y registros parroquiales, manteniendo el tamaño de ~1,01 B y el image processor por defecto de 1540 px.

Su relevancia actual radica en que permite transcripción de borrador de páginas completas de manuscritos históricos alemanes en hardware local, con pesos abiertos bajo licencia CC BY-SA 4.0 y una ruta GGUF para CPU/portátil mediante llama.cpp, lo que acerca el HTR archivístico a instituciones con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mistral3 (visión-lenguaje, según metadata `mistral3` del Hub) |
| Parámetros totales | 1.005.647.872 (~1,01 B) |
| Parámetros activos | no disponible (no consta como MoE) |
| Longitud de contexto | Salida por defecto 4.096 tokens (entrada 1540 px); configuración extendida 8.192 tokens de salida (entrada 2044 px, requiere contexto >= 16.384 en el backend) |
| Tipos de cuantización | BF16 (pesos safetensors); GGUF Q8_0 (`text-q8_0.gguf` y `mmproj-q8_0.gguf`, 1,09 GB) y `mmproj-bf16.gguf` (1,47 GB) en el repositorio GGUF |
| Idiomas soportados | Alemán (`de`) |
| Licencia | CC BY-SA 4.0 (pesos); CLI y `inference/` Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Mistral3 con un adaptador multimodal de visión (image-text-to-text), heredada de LightOnOCR-3-1B. La versión 1.2 es un merge de pesos y un refinamiento multi-escala (1540 px + 2044 px) respecto a la 1.1.1, manteniendo el image processor por defecto de 1540 px; 465 de 532 tensores BF16 difieren respecto a la v1.1.1 (200 de visión y 265 de lenguaje) y 477 de 532 respecto a la v1.0. La entrada es una imagen de página completa procesada por un paso fijo de máscara de borde; no se requiere recorte por líneas.

Los datos de entrenamiento declarados son los datasets de la Universidad de Berna: `dh-unibe/image-text_kurrent-xix`, `dh-unibe/image-text_historisches-grundbuch-basel_xix-xx` y `dh-unibe/image-text_german-20th-century`. No se dispone de más detalles del corpus (número de tokens, composición exacta, si hubo RLHF/DPO). La versión 1.2.1 es un parche solo de cliente sobre los mismos pesos v1.2 (`model.safetensors` sin cambios): actualiza `kurrent-transcribe` a 1.4.1 (guarda `lg-v2.1`) y `transcribe.py` a 1.2.1, añade detección de eliminaciones catastróficas de tiradas (>= 90 % de texto eliminado -> `incomplete: "repetition"`), señalización de 12 o más marcadores `...` consecutivos sin alterar el texto, una precomprobación de alineación de 28 px, `--crop-edges L,T,R,B` y telemetría observacional de salida, geometría y confianza.

## Capacidades

- Transcripción a nivel de página de escritura manuscrita histórica alemana: Kurrent, Sütterlin y manos relacionadas.
- Salida diplomática opcional (`--raw` / `raw_text`) que preserva la `ſ` larga y las marcas originales.
- Generación de marcado HTML `<table>` para registros tabulares de archivo y *Kirchenbücher*.
- No moderniza ni traduce el texto de forma silenciosa; transcribe línea por línea tal como está escrito.
- Entrada de página completa sin recorte previo por línea.
- Ejecución en local o en servidores vLLM, con ruta GGUF para CPU/portátil mediante llama.cpp.
- Modo conversacional según la etiqueta `conversational` del Hub.
- No soporta otros idiomas distintos del alemán (los registros parroquiales daneses degradan a 2044 px).

## Casos de uso

- Digitalización de libros parroquiales (*Kirchenbücher*): el modelo reconoce tablas de bautismos, matrimonios y defunciones y las emite como HTML `<table>`, lo que facilita la carga estructurada en bases de datos genealógicas tras revisión humana.
- Reconstrucción de registros de archivo del siglo XIX: la entrada de página completa con 1540 px y 4.096 tokens de salida permite procesar registros administrativos o catastrales alemanes (`historisches-grundbuch-basel`) página a página sin recortes previos.
- Estudios históricos y humanidades digitales: la salida diplomática (`--raw`) conserva la `ſ` larga y las marcas originales, lo que resulta adecuado para transcripciones académicas que deben reflejar la grafía de la fuente.
- Procesamiento por lotes de corpus completos en hardware modesto: la ruta GGUF (1,09 GB con Q8_0) permite ejecutar la transcripción en un portátil o CPU (21,9 s/página en 8 hilos x86, 8,2 s/página en M1 Pro según la prueba de humo de la v1.1).
- Integración en pipelines de investigación: la CLI `transcribe.py` acepta una carpeta local o un PDF, de modo que se puede encadenar la transcripción con revisión manual y extracción posterior de entidades.
- Refinamiento de tablas densas y diarios de a bordo: la configuración 2044 px / 8.192 tokens de salida sobre backends con contexto >= 16.384 mejora tablas de archivo densas (14 de 15 volúmenes BSB-90 a 8192) cuando el escaneo es legible.
- Control de calidad previo: la precomprobación de alineación de 28 px (`kurrent-transcribe-check-server`) y los indicadores `incomplete` permiten detectar automáticamente páginas mal alineadas o salidas truncadas antes de la revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para las versiones 1.2 y 1.1.1 (el autor indica explícitamente que no se ejecutó el Kurrent Pages Benchmark para esas versiones). Los datos cualitativos reportados en la model card son los siguientes:

| Prueba | Resultado reportado | Notas |
|---|---|---|
| Tablas reales POPP | 21/21 | Mejora de −17,2 / −18,2 pp frente a versión anterior |
| Tablas reales BSB-90 | 42/60 y 41/60 | 14/15 volúmenes a 8192 tokens |
| *Kirchenbücher* tabulares (Wikimedia) | 6/6 | A 1540 px / 4096 tokens; 0 tablas de prosa o Standesamt espurias |
| Paridad BF16 en GGUF | Fallo (10/12 estricto a 1540/4096) | No hay paridad BF16 en tablas vía GGUF |
| Velocidad GGUF Q8_0 | 21,9 s/página (8 hilos x86); 8,2 s/página (M1 Pro) | Prueba de humo de la v1.1 |

Advertencia del autor: la parseabilidad del marcado `<table>` no equivale a exactitud a nivel de celda. No se reportan MMLU, HumanEval ni GSM8K por ser un modelo especializado en OCR/HTR.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 2 GB por los pesos de 1,01 B más overhead de activaciones y el procesador de imagen; el repositorio completo ocupa 8,1 GB (incluye variantes y scripts).
- GPU recomendadas: A100, H100 o RTX 4090 para lotes de producción con vLLM; el modelo cabe en cualquier GPU de consumo con 4 GB o más en BF16.
- Consumer GPU: sí, en tarjetas con 4 GB o más (por ejemplo RTX 3060, RTX 4090); en CPU mediante GGUF Q8_0 (1,09 GB de descarga con `mmproj-q8_0.gguf`).
- Opciones de despliegue: llama.cpp (b12651), vLLM, transformers; el Space de demostración usa transformers con resultados ligeramente distintos de vLLM.
- Latencia y throughput: 21,9 s/página en CPU x86 de 8 hilos y 8,2 s/página en M1 Pro con GGUF Q8_0 (prueba de humo v1.1); no se reportan cifras de throughput en GPU.
- Para 2044 px / 8.192 tokens de salida se recomienda un backend con al menos 16.384 de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Notas |
|---|---|---|---|---|
| Kurrent Transcriber 1B (este) | ~1,01 B | 1540 px / 4096; 2044 px / 8192 | CC BY-SA 4.0 | Especializado en Kurrent y Sütterlin alemán, salida diplomática y tablas HTML |
| lightonai/LightOnOCR-3-1B | no disponible | no disponible | no disponible | Base general de OCR; el modelo actual reutiliza su arquitectura y procesador |
| b-straub/LightOnOCR-3-1B-Historic-German-Handwriting | no disponible | no disponible | no disponible | Base especializada en escritura manuscrita histórica alemana; el actual es un merge de ambos |

Los datos de parámetros, contexto y licencia de los dos modelos base no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La salida es un borrador: el autor pide verificar cada línea contra el escaneo antes de usarla. No debe emplearse como evidencia de archivo, legal o genealógica sin revisión.
- Solo alemán: no soporta otros idiomas y los registros parroquiales daneses degradan a 2044 px.
- No admite recortes de una sola línea (hay sangrado de líneas adyacentes; hay que pasar páginas completas) ni dobles páginas sin dividir.
- La parseabilidad del marcado HTML `<table>` no garantiza exactitud a nivel de celda; no se ha verificado la precisión celular en tablas de archivo sin anotar.
- No hay ejecución gold del Kurrent Pages Benchmark para las versiones 1.2 ni 1.1.1; las cifras de tablas corresponden a conjuntos públicos, no a un banco sellado.
- La ruta GGUF no mantiene paridad BF16 en tablas (10/12 estricto) y no puede presumir paridad en CPU.
- Licencia CC BY-SA 4.0 en los pesos: cualquier trabajo derivado debe compartirse bajo la misma licencia; el CLI y `inference/` son Apache-2.0.
- La versión 1.2.1 no cambia los pesos de la 1.2 (solo cliente), por lo que los avisos de la v1.2 siguen aplicando.
- No se dispone de datos sobre sesgos del modelo ni de tasas de alucinación medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/13fragments/kurrent-transcriber-1b
- Repositorio GGUF: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF
- Demo Space: https://huggingface.co/spaces/13fragments/german-handwriting-ocr
- Colección "German handwriting: Kurrent and Sütterlin": https://huggingface.co/collections/13fragments/german-handwriting-kurrent-and-sutterlin-6afdcf54bc1c33e08c19ac1b
- Dataset bavarés 1858–1861: https://huggingface.co/datasets/13fragments/bavarian-physikatsberichte
- Caso de estudio "Reading a Kingdom's Medical Survey": https://13fragments.com/blog/bavarian-medical-survey/
- Caso de estudio "The Fourth Man": https://13fragments.com/blog/the-fourth-man/
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-1B
- Modelo base: https://huggingface.co/b-straub/LightOnOCR-3-1B-Historic-German-Handwriting
- Paper referenciado (arXiv:2601.14251): https://arxiv.org/abs/2601.14251
- Documentación de uv: https://docs.astral.sh/uv/
- Datasets: `dh-unibe/image-text_kurrent-xix`, `dh-unibe/image-text_historisches-grundbuch-basel_xix-xx`, `dh-unibe/image-text_german-20th-century` (mencionados en la model card sin enlace directo)
