# frohrweck/rediscover-models

## Resumen

Rediscover Models es una coleccion de modelos de reconocimiento optico de caracteres (OCR) y transcripcion manual historica (HTR) publicada por el usuario frohrweck bajo el identificador `frohrweck/rediscover-models`. Forma parte del proyecto Rediscover, cuyo codigo fuente se distribuye con licencia Apache-2.0, y su proposito es transcribir manuscritos historicos y documentos impresos antiguos en multiples tradiciones graficas: aleman (Kanzlei y Kurrent), latin humanistico temprano-moderno, griego papirologico, etiopico Ge'ez, sanscrito Devanagari y eslavo cirilico.

Tecnicamente son modelos de reconocimiento de linea de texto basados en redes 1D-BiLSTM entrenados con la libreria Kraken, junto con variantes de la arquitectura PP-OCRv6 de Kraken 7 y un conjunto de routers ONNX ligeros para CPU. No son modelos de lenguaje generativos: no producen texto libre, sino transcripciones de imagenes de lineas manuscritas o impresas.

Su relevancia actual radica en la politica de licencias: cada checkpoint ha sido auditado en tres capas (pesos base, anotaciones/XML e imagenes de la biblioteca depositaria) para verificar que no arrastra restricciones Non-Commercial, lo que permite uso comercial en proyectos de digitalizacion patrimonial. Los modelos de investigacion no comercial se mantienen separados en otros repositorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 1D-BiLSTM (Kraken) y Kraken 7 PP-OCRv6; routers CNN ONNX para enrutado de escritura y glifos enmascarados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de linea, no de secuencia larga) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos en CoreML (`.mlmodel`), ONNX (`.onnx`) y safetensors |
| Idiomas soportados | ar, syr, grc, de, la, he, cu, cop, gez (etiquetas del repositorio); el checkpoint `pp-ocrv6-medium` cubre 44 idiomas y 10 sistemas de escritura |
| Licencia | cc-by-sa-4.0 a nivel de repositorio; licencias efectivas por checkpoint: CC-BY-4.0, CC-BY-SA-4.0, CC-BY-2.0 y Apache-2.0 (ver tabla de procedencia) |
| Formato de pesos | `.mlmodel` (CoreML), `.safetensors` (Kraken 7), `.onnx` (routers), lexicones JSON |

## Arquitectura y entrenamiento

Los checkpoints principales son line-recognizers 1D-BiLSTM de Kraken, una arquitectura recurrente bidireccional que procesa la imagen de una linea de texto y emite la secuencia de caracteres correspondiente. Las variantes `german_kurrent_ppocrv6_ft.safetensors` y los espejos `pp-ocrv6-medium.safetensors` y `pp-ocrv6-ethiopic.safetensors` emplean la arquitectura PP-OCRv6 de Kraken 7. Adicionalmente se incluyen dos routers CNN ligeros para CPU (`script_router_cnn_v1.onnx` y `masked_glyph_cnn_v1.onnx`) y un ordenador de texto (`text_sorter_v1.json`).

El entrenamiento parte de pesos base con licencia permisiva (`CATMuS-Medieval 1.6`, `McCATMuS V1`, `pp-ocrv6-medium`, `greek_minuscule` de PTA) y se afina sobre corpus historicos verificados: cartas de Konigsfelden, registros de BBAW, Historisches Grundbuch Basel, Hofdiarien de Dresde, documentos del Consejo Federal Suizo, Gwalther y Bullinger, papiros de Zenon, HHD-Ethiopic (15.000 lineas) y `himalaya-ai/devanagari_ocr_dataset` (4.437 lineas tras control de calidad). Las variantes `*_synth_vN` se entrenan desde la base original con aproximadamente un 75% de GT humano limpio y un 25% de dano de archivo sintetico generado proceduralmente con licencia Apache-2.0, y se mantienen separadas de los checkpoints limpios. No se documenta el numero total de tokens ni el uso de RLHF/DPO, algo esperable en modelos discriminativos de OCR.

## Capacidades

- Reconocimiento de texto manuscrito historico (HTR) en lineas de escritura alemana Kanzlei y Kurrent, latin humanistico temprano-moderno, griego papirologico, etiopico Ge'ez, sanscrito Devanagari y eslavo cirilico.
- OCR de impresos y manuscritos en 44 idiomas y 10 sistemas de escritura mediante `pp-ocrv6-medium`.
- Enrutado automatico de sistema de escritura en CPU con `script_router_cnn_v1.onnx`.
- Deteccion/clasificacion de glifos enmascarados con `masked_glyph_cnn_v1.onnx`.
- Ordenacion de texto transcrito con `text_sorter_v1.json`.
- Lexicones historicos "zero-leakage" para correccion o validacion posterior.
- Robustez frente a dano de archivo (agua, manchas, tinta degradada) mediante las variantes sinteticas `*_synth_vN`.
- No dispone de generacion de texto libre, tool calling, razonamiento multi-paso ni capacidades multimodales mas alla del reconocimiento de imagen de linea.

## Casos de uso

- Digitalizacion de archivos municipales y eclesiasticos en aleman Kurrent (siglos XVII-XIX): aplicar `german_kurrent_ft.mlmodel` o `german_kurrent_ppocrv6_ft.safetensors` linea a linea tras segmentacion, con CER documentado de 18,77% en `gold12` y 0,8788 de precision en el corpus de Dresde.
- Transcripcion de cartas y documentos administrativos en aleman Kanzlei: usar `german_kanzlei_ft.mlmodel` sobre imagenes de cartas de Konigsfelden y registros de BBAW, con su variante `_synth_v2` para fondos con dano por agua.
- Papirologia griega: procesar papiros de Zenon con `greek_papyrus_ft.mlmodel`, util para proyectos de edicion digital de corpus documentales griegos.
- Estudios etiopicos: transcribir codices Ge'ez medievales y premodernos con `pp-ocrv6-ethiopic.safetensors` (49 codices) o `ethiopic_geez_ft.mlmodel` (15.000 lineas de HHD-Ethiopic).
- Procesamiento de manuscritos sanscritos en Devanagari: emplear `sanskrit_devanagari_apache_ft.mlmodel` sobre el dataset `himalaya-ai/devanagari_ocr_dataset` o fondos similares.
- Digitalizacion de fondos eslavos y cirilicos: usar `slavonic_cyrillic.mlmodel` (espejo de `Cyr02full_best`) en pipelines de bibliotecas con colecciones cirilicas.
- Enrutado previo en pipelines heterogeneos: desplegar `script_router_cnn_v1.onnx` en CPU para decidir que modelo de reconocimiento aplicar a cada linea antes de invocar el modelo pesado.
- Correccion post-OCR con lexicones: aplicar los lexicones historicos zero-leakage para filtrar y validar transcripciones en produccion comercial sin riesgo de licencia NC.

## Benchmarks y rendimiento

| Modelo / tarea | Metrica | Valor |
|---|---|---|
| `german_kurrent_ppocrv6_ft.safetensors` en `gold12` | Precision / CER | 0,7144 / 18,77% |
| `german_kurrent_ppocrv6_ft.safetensors` en corpus de Dresde | Precision | 0,8788 |
| `pp-ocrv6-medium.safetensors` en `HeOCR/hebrew-line-pairs-cc0` | CER 0-shot | 0,36% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; estos modelos no son evaluables con benchmarks de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano total del repositorio es de 0,8 GB, por lo que cada checkpoint individual es del orden de decenas o cientos de MB.
- GPU recomendadas: no disponible; al tratarse de modelos 1D-BiLSTM y PP-OCRv6 de linea, cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada, y muchos checkpoints pueden ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual, e incluso en CPU mediante los formatos ONNX y CoreML incluidos.
- Opciones de despliegue: Kraken (libreria nativa), CoreML en macOS/iOS (`.mlmodel`), ONNX Runtime en CPU (`.onnx`), y carga de `.safetensors` con Kraken 7.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rediscover Models (este) | HTR/OCR linea (1D-BiLSTM, PP-OCRv6) | Aleman Kanzlei/Kurrent, latin, griego, Ge'ez, Devanagari, cirilico; 44 idiomas via PP-OCRv6 | CC-BY-4.0 / CC-BY-SA-4.0 / Apache-2.0 por checkpoint | Hugging Face |
| `frohrweck/rediscover-models-nc` | HTR/OCR investigacion | Especialistas no comerciales | Non-Commercial | Hugging Face |
| `frohrweck/rediscover-hebrew-genizah-nc` | HTR hebreo Genizah | Hebreo historico | Non-Commercial | Hugging Face |
| CATMuS-Medieval 1.6 | HTR medieval (base) | Multi-escritura medieval | CC-BY-4.0 | Zenodo / Hugging Face |
| McCATMuS V1 | HTR medieval (base) | Multi-escritura medieval | CC-BY-4.0 | Zenodo / Hugging Face |

No se dispone de comparativas cuantitativas con otros modelos HTR publicos en la informacion proporcionada.

## Limitaciones y advertencias

- Son modelos de reconocimiento de linea, no de documento completo: requieren segmentacion previa de lineas y, en su caso, de regiones.
- El CER de 18,77% en `gold12` para el modelo Kurrent PP-OCRv6 indica que la transcripcion automatica necesita revision humana en produccion.
- Los modelos no generan texto libre ni razonan; no deben usarse para tareas de lenguaje.
- La licencia del repositorio es CC-BY-SA-4.0, pero cada checkpoint tiene su licencia efectiva (CC-BY-4.0, CC-BY-SA-4.0, CC-BY-2.0 o Apache-2.0); es obligatorio consultar la tabla de procedencia antes de uso comercial.
- Los lexicones y el bundle ONNX se distribuyen como CC-BY-SA-4.0, lo que impone obligaciones de atribucion y compartir-igual en obras derivadas.
- Riesgo de sesgo hacia los corpus de entrenamiento concretos (fondos suizos, alemanes, papiros de Zenon, codices Ge'ez); el rendimiento fuera de esos dominios no esta documentado.
- Las variantes `*_synth_vN` introducen dano sintetico; pueden degradar ligeramente la precision en documentos limpios respecto a los checkpoints sin sintetico.
- No hay datos publicados de latencia, throughput ni consumo de memoria en la informacion disponible.
- El repositorio tiene 0 likes y 432 descargas; no hay evidencia de validacion independiente por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/frohrweck/rediscover-models
- Repositorio de modelos no comerciales: https://huggingface.co/frohrweck/rediscover-models-nc
- Repositorio de modelos hebreo Genizah no comerciales: https://huggingface.co/frohrweck/rediscover-hebrew-genizah-nc
- Codigo fuente del proyecto Rediscover (Apache-2.0): https://github.com/Flokey82/rediscover
- Atlas de corpus y licencias: https://github.com/Flokey82/rediscover/blob/main/docs/CORPUS_AND_LICENSE_ATLAS.md
- Pesos base `pp-ocrv6-medium` (Zenodo): https://zenodo.org/records/21788410
- Pesos base `pp-ocrv6-ethiopic` (Zenodo): https://zenodo.org/records/22757232
- Pesos base `greek_minuscule` PTA (Zenodo): https://zenodo.org/records/15838142
- Ground truth de papiros de Zenon (Zenodo): https://zenodo.org/records/6565706
- Corpus Gwalther 16c Humanist (Zenodo): https://zenodo.org/records/4780947
- Checkpoint `Cyr02full_best` (Zenodo): https://zenodo.org/records/7755483
