# JustANormalTinkerer/hayai-ocr-v2.8-hypernova-bad-rc

## Resumen

Hayai OCR v2.8 Hypernova es un modelo compacto de OCR a nivel de recorte (crop) desarrollado por JustANormalTinkerer, especializado en transcripcion de texto japones, chino, coreano e ingles, con un modo opcional de furigana japones que emite etiquetas `<ruby>` y `<rt>`. Con unos 165,4 millones de parametros en pesos y un repo de 0,7 GB, combina un codificador visual SigLIP2 NaFlex con un decodificador causal GQA de 12 capas para transcribir texto denso, estilizado, vertical, horizontal y curvo en una sola pasada, sin necesidad de un detector de lineas independiente.

El modelo se presenta como un checkpoint unificado que integra preentrenamiento sintetico multilingue, ajuste fino sobre datos reales multilingues, aprendizaje por refuerzo con Dr. GRPO y fusion de pesos en el espacio de parametros. Su relevancia actual radica en que alcanza resultados de estado del arte en JMangaBench_Hard v1.1 (score 96,94; CER del 3,57 %; EM del 90,81 %), superando la entrada numero 1 previa de la tabla, con un rendimiento de aproximadamente 173 imagenes por segundo en una Tesla T4 en FP16.

La arquitectura emplea una geometria NaFlex con `max_scale=2.5` y un enrutador adaptativo de un solo paso (`max_patches="auto"`) que asigna cada recorte a uno de los niveles {128, 192, 256, 512} segun la geometria de escalado, agrupando los lotes para minimizar el padding. Esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de digitalizacion de manga y documentos CJK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador visual SigLIP2 NaFlex (`max_scale=2.5`) + decodificador causal GQA de 12 capas |
| Parametros totales | 165.424.465 (segun metadatos del Hub; la model card indica ~158M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (la model card no especifica longitud de contexto; el decodificador genera hasta `max_new_tokens=192` en las evaluaciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), japones (ja), chino (zh), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con `custom_code`) |

## Arquitectura y entrenamiento

El modelo empareja un codificador visual SigLIP2 NaFlex, configurado con una geometria de escalado `max_scale=2.5`, con un decodificador causal de atencion de grupo por consultas (GQA) de 12 capas. La transcripcion se realiza en una unica pasada sobre el recorte de imagen, sin detector de lineas separado, lo que simplifica el pipeline de inferencia. El enrutador adaptativo `max_patches="auto"` selecciona el numero de parches por recorte entre {128, 192, 256, 512} a partir de la geometria de escalado NaFlex, ordenando y agrupando los lotes por nivel para reducir el padding tanto en el codificador visual como en el decodificador.

El entrenamiento combina cuatro fases: preentrenamiento sintetico multilingue (incluyendo casos limite de japones y coreano y furigana japones), ajuste fino sobre datos reales multilingues, aprendizaje por refuerzo con Dr. GRPO y fusion de pesos en el espacio de parametros hasta obtener un checkpoint unificado. Los conjuntos de datos declarados son `animetext-ocr-jp-only-v2`, `hayai-synth-multilingual`, `hayai-finetuning-dataset-curated-15k` y `hayai-finetuning-dataset-final-final`. El modelo soporta un modo furigana opcional (`furigana=True`) que emite tokens `<furigana>`, `<ruby>` y `<rt>`. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de los nombres de los conjuntos.

## Capacidades

- Transcripcion OCR de texto en japones, chino, coreano e ingles a partir de recortes de imagen (burbujas de dialogo, cajas de narracion, carteles y SFX).
- Manejo de texto denso, estilizado, vertical, horizontal y curvo en una sola pasada.
- Modo furigana japones opcional que transcribe la lectura ruby mediante las etiquetas `<ruby>` y `<rt>`.
- Enrutamiento adaptativo de resolucion (`max_patches="auto"`) con niveles {128, 192, 256, 512} para equilibrar precision y velocidad.
- Pipeline `image-to-text` compatible con la libreria `transformers` (requiere `custom_code` y `processing_hayai.py`).
- Capacidad multilingue en los cuatro idiomas declarados (en, ja, zh, ko).
- No se declara soporte de tool calling, function calling, razonamiento multi-paso ni capacidades de audio o vision general mas alla del OCR.

## Casos de uso

- Digitalizacion de manga japones: el modelo transcribe directamente recortes de bocadillos y cajas de narracion, incluyendo texto vertical y estilizado, lo que permite alimentar pipelines de traduccion automatica sin un detector de lineas intermedio.
- Extraccion de SFX y rotulacion estilizada: con un score de 97,29 de 1-NED en JMangaBench_Read v1.3.3 SFX, es adecuado para inventariar onomatopeyas y efectos de sonido en catalogos de publicaciones.
- Generacion de ediciones con furigana: el modo `furigana=True` emite las etiquetas `<ruby>` y `<rt>`, util para producir versiones anotadas de textos japoneses para aprendizaje de idiomas.
- Procesamiento de documentos CJK escaneados: recortes de carteles, etiquetas y formularios en chino, coreano y japones pueden transcribirse en una sola pasada con el enrutador adaptativo, reduciendo el coste de preprocesado.
- OCR de alta velocidad en produccion: con unos 173 img/s en una Tesla T4 (FP16) y hasta 237,8 img/s en el nivel `p128`, es viable para lotes masivos de recortes en servidores con GPU modestas.
- Integracion en pipelines de traduccion automatica de comics: al devolver texto limpio con normalizacion RIN v1.2 en las evaluaciones, el modelo encaja como etapa previa a un traductor y a un compositor de rotulos.
- Indexacion de archivos historicos de publicaciones: permite extraer texto buscable de recortes almacenados durante decadas en formato imagen, con la ventaja de que el checkpoint ocupa 0,7 GB y cabe en memoria de GPU consumer.

## Benchmarks y rendimiento

Los resultados proceden de JMangaBench con los scripts oficiales `eval/score.py`, normalizacion RIN v1.2 y cero predicciones faltantes. El throughput se midio en una unica Tesla T4 (FP16) con CUDA Graphs, `max_new_tokens=192` y `max_scale=2.5`.

JMangaBench_Hard v1.1 (n = 2.980):

| Modelo | Tipo | Score (1 - NED) | CER % | EM % | EM NFKC % | img/s (T4) |
|---|---|---|---|---|---|---|
| Hayai OCR v2.8 Hypernova (`auto`) | release | 96,94 | 3,57 | 90,81 | 89,93 | ~173,4 |
| Hayai OCR v2.8 Hypernova (`p512`) | release | 96,91 | 3,59 | 90,97 | 90,07 | 98,0 |
| Hayai OCR v2.8 Hypernova (`p192`) | release | 96,92 | 3,90 | 90,77 | 89,90 | 191,9 |
| Hayai v2.7 Supernova (`p256`) | ranked #1 previo | 96,76 | 4,14 | 90,70 | 90,44 | no disponible |
| manga-ocr-ar-experimental | exp. #2 | 96,55 | 4,22 | 90,10 | 89,83 | no disponible |
| PaddleOCR-VL-1.6 manga LoRA v8_preview | ranked #3 | 94,72 | 6,03 | 86,21 | 70,47 | no disponible |
| GPT-6.1 Sol (referencia LLM) | ref. | 97,49 | 2,45 | 93,46 | 93,12 | no disponible |
| Claude Opus 5.5 (referencia LLM) | ref. | 94,19 | 5,77 | 85,50 | 84,90 | no disponible |

JMangaBench_Read v1.3.3 Main (n = 7.789) y SFX (n = 380):

| Benchmark | Configuracion | Metrica | Valor | img/s |
|---|---|---|---|---|
| Read Main | `max_patches="auto"` | Composite / 1-NED / CER / EM / EM NFKC | 98,56 / 99,03 / 1,55 % / 95,08 % / 85,57 % | ~127 |
| Read Main | `p256` | Composite / CER / EM | 98,55 / 1,58 % / 94,95 % | 124,8 |
| Read SFX | `max_patches="auto"` | 1-NED / CER / EM | 97,29 / 2,66 % / 93,16 % | ~174 |
| Read SFX | `p192` | 1-NED / CER / EM | 97,62 / 2,33 % / 94,47 % | 186,5 |

Desglose de JMangaBench_Hard v1.1 en modo `auto`: subconjunto `agreed` (n = 2.130) score 98,60, CER 1,69 %, EM 95,68 %; subconjunto `human` (n = 850) score 92,78, CER 7,66 %, EM 78,59 %; subconjunto `box_adjusted` (n = 75) score 90,04, CER 11,62 %, EM 74,67 %.

## Requisitos de hardware

- Con 165,4 millones de parametros (0,7 GB de repo), el checkpoint en FP16 ocupa aproximadamente 0,33 GB de pesos, de modo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas de VRAM; con cuantizacion de 8 o 4 bits el consumo seria aun menor, aunque el autor no publica tablas de VRAM por cuantizacion.
- GPU recomendadas: la evaluacion se realizo en una Tesla T4 en FP16 con CUDA Graphs; por tamano, tambien es apto para RTX 4090, RTX 4070, RTX 2080 Ti, A100, H100 y GPUs integradas de gama media-alta.
- Rendimiento medido en T4 (FP16): ~173,4 img/s con `auto`, 191,9 img/s con `p192`, 159,1 img/s con `p256`, 115,2 img/s con `p384`, 98,0 img/s con `p512` y 237,8 img/s con `p128` (Hard v1.1); ~127 img/s con `auto` en Read Main y ~174 img/s en Read SFX.
- Opciones de despliegue: el modelo esta pensado para `transformers` con `custom_code` y el procesador `processing_hayai.py`; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- La latencia no se publica de forma explicita; puede estimarse a partir del throughput medido en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en JMangaBench_Hard v1.1 | Estado |
|---|---|---|---|---|---|
| Hayai OCR v2.8 Hypernova | 165,4 M | no disponible | Apache 2.0 | 96,94 (CER 3,57 %) | release, disponible en HF |
| Hayai v2.7 Supernova (`p256`) | no disponible | no disponible | no disponible | 96,76 (CER 4,14 %) | ranked #1 previo |
| PaddleOCR-VL-1.6 manga LoRA v8_preview | no disponible | no disponible | no disponible | 94,72 (CER 6,03 %) | ranked #3 |
| manga-ocr-base-CPT-flex | no disponible | no disponible | no disponible | 90,59 (CER 10,76 %) | ranked #5 |
| Claude Opus 5.5 (referencia LLM) | no disponible | no disponible | propietaria | 94,19 (CER 5,77 %) | referencia no clasificada |

El modelo supera a las alternativas OCR especializadas de manga listadas en la tabla oficial y queda por debajo de la referencia LLM GPT-6.1 Sol (97,49), aunque con un tamano de 165,4 M parametros y un throughput medido en T4 que no se reporta para esas referencias.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para recortes de texto (burbujas, cajas de narracion, carteles y SFX); para paginas completas es necesario ejecutar antes un detector de texto o de burbujas.
- El ID del repositorio incluye el sufijo `bad-rc`, lo que sugiere una release candidate sin garantias de estabilidad; conviene validar el comportamiento antes de desplegarlo en produccion.
- La model card solo informa de los idiomas en, ja, zh y ko; no hay datos sobre el rendimiento fuera de esos idiomas.
- No se publican datos sobre sesgos, alucinacion ni tasas de error por tipo de texto fuera de las metricas de JMangaBench.
- El modelo requiere `custom_code` y un procesador especifico (`processing_hayai.py`); no se declara compatibilidad con servidores de inferencia estandar como vLLM o TGI, lo que puede complicar el despliegue escalado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se entreno con datasets de terceros cuyos terminos no se detallan en la informacion disponible; conviene revisar la procedencia de los datos antes de uso comercial.
- El subconjunto `human` de JMangaBench_Hard muestra un CER del 7,66 % frente al 1,69 % del subconjunto `agreed`, lo que indica un rendimiento sensiblemente inferior en los casos considerados dificiles por anotadores humanos.
- No hay informacion publicada sobre cuantizacion, longitud de contexto ni latencias por peticion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.8-hypernova-bad-rc
- JMangaBench_Hard: https://github.com/muscgab/JMangaBench_Hard
- Dataset `animetext-ocr-jp-only-v2`: https://huggingface.co/datasets/JustANormalTinkerer/animetext-ocr-jp-only-v2
- Dataset `hayai-synth-multilingual`: https://huggingface.co/datasets/JustANormalTinkerer/hayai-synth-multilingual
- Dataset `hayai-finetuning-dataset-curated-15k`: https://huggingface.co/datasets/JustANormalTinkerer/hayai-finetuning-dataset-curated-15k
- Dataset `hayai-finetuning-dataset-final-final`: https://huggingface.co/datasets/JustANormalTinkerer/hayai-finetuning-dataset-final-final
