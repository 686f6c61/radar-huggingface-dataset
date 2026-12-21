# 13fragments/kurrent-transcriber-1b

## Resumen

Kurrent Transcriber 1B es un modelo de visión-lenguaje de 1.005.647.872 parámetros (aproximadamente 1,01 B) desarrollado por 13fragments, especializado en reconocimiento de texto manuscrito histórico alemán (HTR) a nivel de página completa. Transcribe documentos escritos en Kurrent, Sütterlin y manos relacionadas línea por línea tal como aparecen, sin modernización ni traducción silenciosa, e incluye marcado HTML `<table>` para registros archivísticos tabulares y libros parroquiales (*Kirchenbücher*).

El modelo se construye como un merge de `lightonai/LightOnOCR-3-1B` y `b-straub/LightOnOCR-3-1B-Historic-German-Handwriting`, manteniendo la misma arquitectura, procesador e interfaz de entrada (la imagen de página completa) que sus predecesores. La versión 1.2 (diciembre de 2026) incorpora refinamiento multi-escala (1540 px y 2044 px) para tablas archivísticas y libros parroquiales, y la 1.2.1 es un parche únicamente de cliente sobre los mismos pesos. Es relevante porque permite obtener borradores de transcripción de corpus históricos alemanes en hardware local, con una ruta GGUF para portátiles y CPU, y una ruta vLLM para servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Mistral 3 (`mistral3`, pipeline `image-text-to-text`) |
| Parametros totales | 1.005.647.872 (~1,01 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de salida por defecto (1540 px); 8.192 tokens en modo 2044 px; requiere backend con capacidad >= 16.384 para el modo de tablas densas |
| Tipos de cuantizacion | BF16 (safetensors); GGUF Q8_0 (`text-q8_0.gguf` + `mmproj-q8_0.gguf`), `mmproj-bf16.gguf` opcional |
| Idiomas soportados | Alemán (`de`) únicamente |
| Licencia | CC BY-SA 4.0 para los pesos; CLI e `inference/` bajo Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `mistral3` de LightOnOCR-3-1B: un codificador visual acoplado a un modelo de lenguaje de ~1 B de parámetros que recibe la imagen de página completa como única entrada. Se trata de un merge de pesos entre `lightonai/LightOnOCR-3-1B` y `b-straub/LightOnOCR-3-1B-Historic-German-Handwriting`, no de un entrenamiento desde cero. Según la model card, 465 de 532 tensores BF16 difieren respecto a la versión 1.1.1 (200 de visión y 265 de lenguaje) y 477 de 532 respecto a la 1.0.

Los datos de entrenamiento citados son tres conjuntos de la Universidad de Berna: `dh-unibe/image-text_kurrent-xix`, `dh-unibe/image-text_historisches-grundbuch-basel_xix-xx` y `dh-unibe/image-text_german-20th-century`. No se indica en la información disponible el número total de tokens ni si hubo RLHF o DPO. Como innovaciones técnicas destacables, la versión 1.2 añade refinamiento multi-escala (1540 px + 2044 px) para tablas y libros parroquiales, y la 1.2.1 introduce un guard `lg-v2.1` que detecta eliminaciones catastróficas de texto (>= 90 % eliminado, marcado como `incomplete: "repetition"`), señala 12 o más marcadores `...` consecutivos sin alterar el texto y añade una comprobación de alineación previa de 28 px (`kurrent-transcribe-check-server`).

## Capacidades

- Transcripción HTR de página completa de manuscritos alemanes históricos: Kurrent, Sütterlin y manos relacionadas, línea por línea tal como fueron escritas.
- Salida diplomática opcional (`--raw` / `raw_text`) que preserva la `ſ` larga y las marcas originales.
- Generación de marcado HTML `<table>` para registros archivísticos tabulares y libros parroquiales (*Kirchenbücher*).
- Procesamiento de imágenes de página completa sin recorte previo de líneas, mediante un paso fijo de máscara de bordes.
- Modo multi-escala: 1540 px / 4.096 tokens como opción general y 2044 px / 8.192 tokens para tablas densas y libros de registro de barcos.
- Integración con `llama.cpp` (GGUF) para ejecución offline en portátil o CPU, y con vLLM para servidores.
- Telemetría observacional de salida, geometría y confianza registrada por el cliente.
- No soporta otros idiomas distintos del alemán, ni visión general fuera del dominio HTR, ni tool calling o uso como agente (no disponible en la información proporcionada).

## Casos de uso

- Digitalización de libros parroquiales (*Kirchenbücher*): el modelo transcribe páginas completas de registros bautismales, matrimoniales y de defunción generando HTML `<table>`, lo que permite volcar los datos a una base de datos tras revisión humana. El modo 2044 px / 8.192 tokens está pensado específicamente para estas tablas densas.
- Archivos municipales y registros históricos: para fondos como el *Historisches Grundbuch Basel* (siglos XIX-XX), el modelo produce borradores diplomáticos con `--raw` que preservan la ortografía original, útiles como capa de acceso para investigadores antes de la transcripción definitiva.
- Proyectos de historia cuantitativa a gran escala: la model card cita como caso de estudio el volcado de las 26.325 páginas de la encuesta médica bávara de 1858-1861, un ejemplo de procesamiento masivo por lotes con `transcribe.py` sobre una carpeta local o un PDF.
- Investigación genealógica asistida: el modelo sirve como primer paso de extracción de nombres y fechas en actas manuscritas, siempre con verificación línea a línea contra el escaneo, ya que la salida es un borrador.
- Despliegue en portátil sin conexión para archiveros: la ruta GGUF Q8_0 (1,09 GB) permite transcribir páginas en un portátil con CPU (21,9 s/página en CPU x86 de 8 núcleos; 8,2 s/página en M1 Pro según la prueba de humo de v1.1).
- Procesamiento de expedientes policiales y administrativos del siglo XIX: el caso de estudio "The Fourth Man" (expediente policial de 1883 a 1893) ilustra el uso del modelo para leer series documentales manuscritas con estructura irregular.
- Integración en pipelines de humanidades digitales: los scripts de `inference/` (Apache 2.0) y la CLI permiten encadenar la transcripción con etapas posteriores de normalización o indexación, registrando telemetría de confianza por página.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para las versiones 1.2 y 1.2.1: la model card indica explícitamente que no se ejecutó ninguna pasada del Kurrent Pages Benchmark sobre datos reservados para v1.2 ni para v1.1.1. Los datos cualitativos publicados en la matriz de capacidades son los siguientes:

| Prueba | Resultado v1.2 | Notas |
|---|---|---|
| Tablas reales `POPP` | 21/21 | −17,2/−18,2 pp respecto a la referencia |
| Tablas reales `BSB-90` | 42/60 y 41/60 | 14/15 volúmenes a 8.192 tokens |
| *Kirchenbücher* tabulares de Wikimedia | 6/6 | A 1540 px / 4.096 tokens |
| Tablas de prosa/Standesamt espurias | 0 | Sin falsos positivos de tabla |
| Paridad BF16 en GGUF (tablas) | 10/12 estricto (1540/4096) | La paridad estricta falla en todas las configuraciones GGUF probadas |
| Throughput GGUF Q8_0 (CPU x86, 8 núcleos) | 21,9 s/página | `llama.cpp b12651` |
| Throughput GGUF Q8_0 (M1 Pro) | 8,2 s/página | Prueba de humo de v1.1 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB en BF16 para los ~1,01 B de parámetros, más el codificador visual y las activaciones; el repo completo ocupa 8,1 GB.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM para BF16; H100 o A100 solo si se busca máximo throughput con vLLM en servidor.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 4090, RTX 3090 o inferiores con >= 4 GB de VRAM.
- Ejecución en CPU y portátil: sí, mediante GGUF Q8_0 (1,09 GB con `text-q8_0.gguf` + `mmproj-q8_0.gguf`; 1,47 GB con `mmproj-bf16.gguf`) y `llama.cpp b12651`. En CPU x86 de 8 núcleos rinde 21,9 s/página; en M1 Pro, 8,2 s/página.
- Opciones de despliegue: transformers (ruta de referencia y demo Space), vLLM (resultados reportados por la model card), llama.cpp con GGUF, y la CLI `transcribe.py` vía `uv`.
- Latencia y throughput: los únicos datos numéricos disponibles son los de la ruta GGUF en CPU y M1 Pro citados arriba; no hay cifras de throughput en GPU en la información proporcionada.
- Requisito de contexto para tablas densas: backend con capacidad >= 16.384 tokens para el modo 2044 px / 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kurrent Transcriber 1B v1.2 | ~1,01 B | 4.096 / 8.192 tokens de salida | HTR alemán histórico (Kurrent, Sütterlin) | CC BY-SA 4.0 (pesos), Apache 2.0 (cliente) | Hugging Face, GGUF, Space |
| LightOnOCR-3-1B | ~1 B (no confirmado en la información disponible) | No disponible | OCR general | No disponible en la información proporcionada | Hugging Face |
| b-straub/LightOnOCR-3-1B-Historic-German-Handwriting | No disponible | No disponible | HTR alemán histórico | No disponible en la información proporcionada | Hugging Face |
| LightOnOCR-HGH | No disponible | No disponible | HTR alemán histórico | No disponible en la información proporcionada | Hugging Face |

Kurrent Transcriber 1B es un merge de los dos primeros modelos de la tabla y mantiene compatibilidad directa ("drop-in") con LightOnOCR-3-1B, LightOnOCR-HGH y sus propias versiones 1.0, 1.1 y 1.1.1: misma arquitectura, mismo procesador y misma entrada. No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La salida es un borrador: la model card exige verificar cada línea contra el escaneo antes de usarla.
- Uso fuera de alcance: evidencia archivística, legal o genealógica sin revisión; extracción automática de entidades sin verificación; afirmaciones de precisión a nivel de celda en tablas archivísticas sin anotar.
- No admite recortes de una sola línea: hay que alimentar páginas completas, ya que las líneas adyacentes se filtran en el resultado.
- No admite dobles páginas sin dividir: deben separarse en páginas individuales antes de la inferencia.
- Solo alemán: otros idiomas, en particular los registros parroquiales daneses, degradan su rendimiento a 2044 px.
- Sin resultados de benchmark reservado para v1.2 ni v1.1.1: no hay puntuación sellada del Kurrent Pages Benchmark para estas versiones.
- Sin paridad BF16 en la ruta GGUF/CPU: la paridad estricta falla en todas las configuraciones GGUF probadas (10/12 en tablas a 1540/4096).
- La licencia CC BY-SA 4.0 de los pesos impone compartir bajo la misma licencia las obras derivadas; el código cliente es Apache 2.0.
- Riesgo de alucinación no cuantificado en la información disponible; la versión 1.2.1 añade detección de eliminaciones catastróficas de texto (>= 90 %) y de 12 o más marcadores `...` consecutivos, lo que sugiere que estos modos de fallo se han observado en producción.
- La demo Space ejecuta transformers y su texto puede diferir ligeramente de los resultados con vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/13fragments/kurrent-transcriber-1b
- GGUF para llama.cpp: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF
- Demo Space: https://huggingface.co/spaces/13fragments/german-handwriting-ocr
- Colección "German handwriting: Kurrent and Sütterlin": https://huggingface.co/collections/13fragments/german-handwriting-kurrent-and-sutterlin-6afdcf54bc1c33e08c19ac1b
- Caso de estudio "Reading a Kingdom's Medical Survey": https://13fragments.com/blog/bavarian-medical-survey/
- Dataset asociado (encuesta médica bávara 1858-1861): https://huggingface.co/datasets/13fragments/bavarian-physikatsberichte
- Caso de estudio "The Fourth Man": https://13fragments.com/blog/the-fourth-man/
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-1B
- Modelo base (merge): https://huggingface.co/b-straub/LightOnOCR-3-1B-Historic-German-Handwriting
- Paper citado (arXiv:2601.14251): https://arxiv.org/abs/2601.14251
- Datasets de entrenamiento: https://huggingface.co/datasets/dh-unibe/image-text_kurrent-xix, https://huggingface.co/datasets/dh-unibe/image-text_historisches-grundbuch-basel_xix-xx, https://huggingface.co/datasets/dh-unibe/image-text_german-20th-century
