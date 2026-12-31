# JustANormalTinkerer/hayai-ocr-v2.8-hypernova

## Resumen

Hayai OCR v2.8 Hypernova es un modelo de reconocimiento óptico de caracteres (OCR) de visión-lenguaje de aproximadamente 165 millones de parámetros, publicado por JustANormalTinkerer bajo licencia Apache 2.0. Está diseñado específicamente para transcribir texto recortado procedente de manga, cómics y gráficos estilizados, y cubre en un único checkpoint cuatro idiomas: japonés, chino, coreano e inglés, además de un modo opcional de furigana en japonés que genera marcado `<ruby>...<rt>...</rt></ruby>`.

El modelo combina un codificador visual SigLIP2 NaFlex (`max_scale=2.5`) con un decodificador causal GQA de 12 capas, lo que le permite transcribir texto vertical, horizontal, curvado y de varias líneas densas en una sola pasada, sin necesidad de un detector de líneas independiente. Frente a la versión v2.7 Supernova, esta entrega incorpora aprendizaje por refuerzo sobre todo el codificador (DAPO / Dr.GRPO) para corregir el espaciado de palabras en coreano y casos límite difíciles, añade soporte de furigana y un enrutador bayesiano MBR con puerta de confianza (`auto_bayes` / `auto_max`).

Es relevante ahora porque publica resultados muy altos en las suites JMangaBench (CER del 0,57 % en Read Main con `auto_max`) manteniendo un tamaño de 165 M de parámetros que cabe holgadamente en GPU de consumo, y porque unifica cuatro idiomas y furigana en un solo modelo, algo que las alternativas japonesas de la comparativa no ofrecen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador SigLIP2 NaFlex (`max_scale=2.5`) + decodificador causal GQA de 12 capas |
| Parametros totales | 165.424.465 (metadatos del Hub; ~165M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | en, ja, zh, ko (mas furigana en japones como modo opcional) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers, con `custom_code`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos torres acopladas: un codificador visual SigLIP2 NaFlex con `max_scale=2.5` que procesa la imagen del recorte de texto, y un decodificador causal con atención de consulta agrupada (GQA) de 12 capas que genera la transcripción carácter a carácter. La model card indica que esta configuración transcribe texto vertical, horizontal, curvado y de líneas densas en una sola pasada, sin detector de líneas separado. El pipeline declarado en el Hub es `image-to-text` y la librería `transformers`, con código personalizado (`custom_code`).

El entrenamiento se documenta a partir de cuatro datasets del mismo autor: `JustANormalTinkerer/animetext-ocr-jp-only-v2`, `JustANormalTinkerer/hayai-synth-multilingual`, `JustANormalTinkerer/hayai-finetuning-dataset-curated-15k` y `JustANormalTinkerer/hayai-finetuning-dataset-final-final`. No se especifica el número total de tokens ni la composición exacta del corpus. La innovación técnica principal de esta versión es la incorporación de refuerzo sobre el codificador completo con los algoritmos DAPO y Dr.GRPO, orientada a corregir el espaciado de palabras en coreano y casos límite; según la model card, la tasa de pérdida de espacios baja de 97,0 % a 0,2 % en `ko-synth`, de 99,2 % a 11,1 % en `ko-monitor` y de 98,9 % a 0,0 % en `realistic`. También se añade un enrutador bayesiano MBR con puerta de confianza (`auto_bayes` / `auto_max`) que decide cuándo escalar a una segunda pasada de mayor resolución; con `auto_bayes` solo se escalan el 9,98 % de los recortes en Read Main y el 9,56 % en Hard.

## Capacidades

- Transcripción OCR de texto en japones, chino, coreano e ingles en un unico checkpoint.
- Lectura de texto vertical, horizontal, curvado y de multiples lineas densas en una sola pasada.
- Manejo especifico de recortes de manga, comics y graficos estilizados: globos de dialogo, cajas de narracion, carteles y onomatopeyas (SFX).
- Modo opcional de furigana en japones que emite marcado `<ruby>...<rt>...</rt></ruby>`; con `furigana=True` alcanza 10,69 % de RubyCER y 97,2 % de TagOK, y con `furigana=False` no se observan fugas de etiquetas ruby (0 de 1.200).
- Multiples modos de inferencia: `auto` (geometria de una sola pasada), `auto_bayes` (enrutador bayesiano MBR con puerta de confianza, recomendado), `auto_max` (enrutador MBR de cinco niveles) y resoluciones fijas (`p128`, `p192`, `p256`, `p384`, `p512`).
- Procesamiento por lotes de recortes de imagen a texto con throughput medido de hasta 241,3 img/s en el modo `p128` sobre una Tesla T4 en FP16.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni vision general fuera del OCR de recortes de texto.

## Casos de uso

- Digitalizacion masiva de manga para plataformas de lectura: el modelo transcribe directamente los recortes de globos y cajas de narracion; el modo `auto_bayes` escala solo el 9,98 % de los recortes y ofrece ~105,2 img/s en T4, lo que reduce el coste por pagina frente a un OCR de proposito general.
- Traduccion asistida de manga japones en pipelines de fansub: el modo furigana permite conservar la lectura junto al kanji mediante `<ruby>` y obtener la transcripcion limpia con `furigana=False`, sin fugas de etiquetas (0 de 1.200 recortes).
- Extraccion de texto en sfx y rotulacion estilizada: la suite JMangaBench_Hard (2.939 recortes de SFX, rotulacion estilizada y manuscrita) alcanza 97,26 de score con 3,33 % de CER con `auto_max`, lo que lo hace adecuado para catalogar onomatopeyas que los OCR convencionales descartan.
- Localizacion de comics coreanos: la correccion de espaciado en coreano (EM de 11,33 % a 72,67 % en `ko-synth`) permite usar el mismo checkpoint para webtoon y comic coreano sin entrenar un modelo especifico.
- Digitalizacion de archivo de material impreso en ingles y chino: con un unico endpoint se procesan carteles, rotulacion y texto denso de varias lineas en ambos idiomas, simplificando el mantenimiento de un solo modelo en produccion.
- Indexado y busqueda sobre colecciones de comics: combinando un detector de globos con este modelo se generan transcripciones indexables por idioma; el throughput de 135,5 a 241,3 img/s en T4 permite reprocesar lotes de miles de recortes en minutos.
- Evaluacion automatica de calidad de escaneos: el uso de un recorte de referencia y la comparacion de la salida permite detectar paginas mal escaneadas o con texto ilegible sin modelos adicionales.

## Benchmarks y rendimiento

Los datos provienen de las suites JMangaBench evaluadas con los scripts oficiales `eval/score.py`, normalizacion RIN v1.2 y cero predicciones faltantes. Las velocidades se midieron en una unica Tesla T4 (FP16) con CUDA Graphs activados (`max_new_tokens=192`, `max_scale=2.5`); los valores de `auto_bayes` se estiman a partir de los tiempos medidos por nivel y las tasas exactas de escalado.

JMangaBench_Hard v1.2 (2.939 recortes, SFX, rotulacion estilizada y manuscrita):

| Modelo | Parametros | Idiomas | Score (1-NED) | CER % | EM % | EM NFKC % | img/s (T4) |
|---|---|---|---|---|---|---|---|
| manga-ocr-charspot-v2-base | 47,2M | JA | no disponible | 2,42 | 93,77 | no disponible | no disponible |
| Hayai v2.7 Supernova (`auto`) | 158M | JA/ZH/KO/EN | no disponible | 3,10 | 91,90 | no disponible | no disponible |
| manga-ocr-charspot-v2-small | 10,3M | JA | no disponible | 3,13 | 91,83 | no disponible | no disponible |
| Hayai OCR v2.8 (`auto_max`) | 165M | JA/ZH/KO/EN + furi | 97,26 | 3,33 | 91,73 [90,68; 92,67] | 90,98 | no disponible |
| Hayai OCR v2.8 (`auto_bayes`) | 165M | JA/ZH/KO/EN + furi | 97,26 | 3,37 | 91,63 [90,57; 92,58] | 90,88 | ~135,5 |
| Hayai OCR v2.8 (`p192`) | 165M | JA/ZH/KO/EN + furi | 97,10 | 3,63 | 91,22 [90,14; 92,19] | 90,51 | 189,5 |
| Hayai OCR v2.8 (`p384`) | 165M | JA/ZH/KO/EN + furi | 97,03 | 3,65 | 91,15 [90,07; 92,13] | 90,34 | 114,5 |
| Hayai OCR v2.8 (`p128`) | 165M | JA/ZH/KO/EN + furi | 96,98 | 3,92 | 91,12 [90,04; 92,09] | 90,40 | 241,3 |
| Hayai OCR v2.8 (`p256`) | 165M | JA/ZH/KO/EN + furi | 97,04 | 3,67 | 91,05 [89,97; 92,03] | 90,20 | 155,4 |
| Hayai OCR v2.8 (`p512`) | 165M | JA/ZH/KO/EN + furi | 97,01 | 3,57 | 90,98 [89,89; 91,97] | 90,17 | 93,8 |
| Hayai OCR v2.8 (`auto`) | 165M | JA/ZH/KO/EN + furi | 97,03 | 3,65 | 90,81 [89,71; 91,80] | 90,03 | no disponible |
| manga-ocr-charspot-v2-tiny | 5,3M | JA | no disponible | 3,55 | 90,81 | no disponible | no disponible |
| manga-ocr-charspot-base (v1) | 44,2M | JA | no disponible | 4,05 | 90,23 | no disponible | no disponible |
| manga-ocr-charspot-v2-nano | 1,9M | JA | no disponible | 5,28 | 87,14 | no disponible | no disponible |

JMangaBench_Read v1.3.4 Main (7.745 puntuados sobre 7.789 filas) y SFX (380 recortes):

| Suite / modo | Composite | 1-NED | CER % | EM % | EM NFKC % | Escalado | img/s (T4) |
|---|---|---|---|---|---|---|---|
| Read Main `auto_max` | 98,99 | 99,35 | 0,57 | 96,36 | 86,11 | no disponible | no disponible |
| Read Main `auto_bayes` | 98,97 | 99,34 | 0,57 | 96,32 | 85,98 | 9,98 % | ~105,2 |
| Read Main `auto` | 98,81 | 99,25 | 0,68 | 95,89 | no disponible | no disponible | no disponible |
| Read SFX `auto_bayes` | 98,42 | 96,88 | 3,00 | 92,37 | 87,63 | 7,11 % | ~141,0 |
| Read SFX `auto_max` | 98,42 | 96,88 | 3,00 | 92,37 | 87,63 | no disponible | no disponible |

Evolucion del espaciado en coreano (v2.7 frente a v2.8):

| Conjunto | Tasa de espacios perdidos (antes -> despues) | CER % | EM % |
|---|---|---|---|
| ko-synth | 97,0 % -> 0,2 % | 20,48 -> 2,48 | 11,33 -> 72,67 |
| ko-monitor | 99,2 % -> 11,1 % | 20,35 -> 10,84 | 32,00 -> 66,50 |
| realistic | 98,9 % -> 0,0 % | 7,44 -> 6,37 | 76,00 -> 81,00 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: no disponible en la model card; con 165 M de parametros y codificador SigLIP2 NaFlex el peso ronda los 0,33 GB en FP16, y el consumo real depende del tamano de lote y de la resolucion de entrada (no se publica medicion de VRAM).
- GPU recomendadas: el autor solo reporta mediciones en una Tesla T4 en FP16 con CUDA Graphs, con entre 93,8 y 241,3 img/s segun la resolucion fija, ~105,2 img/s con `auto_bayes` en Read Main y ~135,5 img/s en Hard. No se publican mediciones en A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: no disponible; el tamano del repositorio (0,7 GB) y el recuento de parametros permiten inferir que cabe en GPU de consumo de gama media, pero no hay datos medidos.
- Opciones de despliegue: la libreria declarada es `transformers` con `custom_code`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni se publican pesos GGUF u otras cuantizaciones.
- Latencia y throughput: 241,3 img/s (`p128`), 189,5 img/s (`p192`), 155,4 img/s (`p256`), 114,5 img/s (`p384`) y 93,8 img/s (`p512`) en Hard v1.2 sobre T4 FP16; en Read Main `auto_bayes` ~105,2 img/s y `auto_max` sin dato de velocidad. No se publica latencia por recorte individual.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Hard v1.2 CER % | Hard v1.2 EM % | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hayai OCR v2.8 Hypernova (`auto_max`) | 165M | JA/ZH/KO/EN + furi | 3,33 | 91,73 | apache-2.0 | Hugging Face |
| Hayai v2.7 Supernova (`auto`) | 158M | JA/ZH/KO/EN | 3,10 | 91,90 | no disponible | Hugging Face |
| manga-ocr-charspot-v2-base | 47,2M | JA | 2,42 | 93,77 | no disponible | Hugging Face |
| manga-ocr-charspot-v2-small | 10,3M | JA | 3,13 | 91,83 | no disponible | Hugging Face |
| manga-ocr-charspot-v2-tiny | 5,3M | JA | 3,55 | 90,81 | no disponible | Hugging Face |
| manga-ocr-charspot-base (v1) | 44,2M | JA | 4,05 | 90,23 | no disponible | Hugging Face |
| manga-ocr-charspot-v2-nano | 1,9M | JA | 5,28 | 87,14 | no disponible | Hugging Face |

Nota de equidad recogida en la model card: las suites JMangaBench y los modelos CharSpot v2 comparten autor, y la limpieza del 26 de diciembre de 2026 muestreo parcialmente recortes donde CharSpot v2 discrepaba de las etiquetas. Ademas, CharSpot v2 es solo japones, mientras Hayai v2.8 cubre japones, chino, coreano, ingles y furigana opcional en un unico checkpoint. La model card solo ofrece cifras de CER y EM de los modelos externos en Hard v1.2; no se aportan datos comparativos de Read Main ni de SFX para ellos.

## Limitaciones y advertencias

- El modelo espera recortes de texto (globos, cajas de narracion, carteles o SFX); para paginas completas de comic hay que ejecutar antes un detector de texto o de globos.
- No se documentan sesgos concretos, pero al estar entrenado con datos sinteticos y de dominio manga (`hayai-synth-multilingual`, `animetext-ocr-jp-only-v2`), el rendimiento fuera de ese dominio (documentos, fotografia, formularios) no esta medido.
- Riesgo de alucinacion en OCR: no se publican tasas de falsos positivos ni evaluaciones en recortes sin texto, por lo que en imagenes vacias o de baja calidad la salida puede ser incorrecta sin aviso explicito; la model card no detalla como exponer la confianza del enrutador.
- Las cifras de throughput de `auto_bayes` son estimaciones derivadas de tiempos por nivel y tasas de escalado, no mediciones directas de la ruta completa; las de `auto_max` y `auto` no incluyen velocidad.
- No se documenta longitud de contexto del decodificador ni limite de tokens de salida; los benchmarks usan `max_new_tokens=192`, lo que sugiere un techo operativo para lineas muy largas.
- La salida en modo furigana introduce etiquetas `<ruby>`/`<rt>`; hay que desactivarlo (`furigana=False`) cuando se consuma el texto en sistemas que no las esperan, aunque la model card reporta 0 % de fugas en ese modo sobre Read Main p512.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y aviso de cambios; no se mencionan restricciones adicionales de uso en la informacion disponible.
- El modelo requiere `transformers` con `custom_code` (`trust_remote_code`), lo que implica revisar el codigo remoto antes de desplegarlo.
- La model card no publica datos de VRAM, latencia individual, cuantizaciones ni soporte en motores de inferencia distintos de `transformers`.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, y fue actualizado el 30 de diciembre de 2026: es una publicacion muy reciente y con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.8-hypernova
- JMangaBench_Hard (repositorio de la suite de evaluacion): https://github.com/muscgab/JMangaBench_Hard
- Modelo de referencia de la comparativa: https://huggingface.co/muscgab/manga-ocr-charspot-v2-base
- Dataset de entrenamiento: https://huggingface.co/datasets/JustANormalTinkerer/animetext-ocr-jp-only-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/JustANormalTinkerer/hayai-synth-multilingual
- Dataset de entrenamiento: https://huggingface.co/datasets/JustANormalTinkerer/hayai-finetuning-dataset-curated-15k
- Dataset de entrenamiento: https://huggingface.co/datasets/JustANormalTinkerer/hayai-finetuning-dataset-final-final
