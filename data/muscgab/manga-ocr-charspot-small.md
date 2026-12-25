# muscgab/manga-ocr-charspot-small

## Resumen

manga-ocr-charspot-small es un modelo de OCR especializado en bocadillos de texto de manga japones, desarrollado por muscgab. A diferencia de los pipelines OCR clasicos basados en un detector de personajes seguido de un decodificador de texto (CTC o secuencia a secuencia), este modelo detecta cada caracter de un recorte ya segmentado, lo clasifica y predice el orden de lectura sin utilizar decodificador de texto, devolviendo ademas la caja delimitadora y una puntuacion por caracter.

Con 11,0 millones de parametros, es la variante intermedia de la familia CharSpot, que se completa con `base` (44,2 M) y `nano` (1,7 M). Su tamano reducido le permite ejecutarse en CPU con latencias de decenas de milisegundos por recorte, lo que resulta relevante para digitalizacion masiva de manga, pipelines de traduccion automatica o aplicaciones en cliente sin GPU dedicada.

El modelo se distribuye en ONNX (FP32 e int8) y safetensors, con licencia Apache-2.0, y esta entrenado sobre el dataset `JustANormalTinkerer/animetext-ocr`. Su actualizacion mas reciente se produjo el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de caracteres sin decodificador de texto (deteccion, clasificacion y orden de lectura en una sola pasada; segun model card) |
| Parametros totales | 10.960.143 (11,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: entrada de imagen con presupuesto de 256 celdas, definido en `config.json` |
| Tipos de cuantizacion | FP32 y 8 bits (`MatMulNBits`) en ONNX; FP32 en safetensors |
| Idiomas soportados | Japones (ja), incluyendo la politica de normalizacion de caracteres de `vocab.json` |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_fp32.onnx`, `model_fast.onnx`, `model_q8.onnx`, `model_q8_fast.onnx`, `model.onnx`) y safetensors (`model.safetensors`) |

Vocabulario: 6.817 caracteres definidos en `vocab.json`. Tamano del repositorio: 0,2 GB. El archivo por defecto FP32 ONNX ocupa 44,0 MB.

## Arquitectura y entrenamiento

La model card describe el modelo como un sistema de deteccion de caracteres para cajas de texto de manga: recibe un recorte de un bocadillo, localiza cada caracter, lo clasifica frente a un vocabulario de 6.817 simbolos y estima el orden de lectura, sin decodificador de texto dependiente del contexto. El presupuesto de entrada es de 256 celdas y la decodificacion aplica un umbral de calor de 0,30 (`heat > 0.30`), ambos especificados en `config.json`. Se ofrecen variantes con una cascada `If` 2x2 en la primera pasada (`model_fast.onnx` y `model_q8_fast.onnx`, en formato NCHW) que mejoran ligeramente la precision a cambio de un coste de computo extra.

El entrenamiento utiliza el dataset `JustANormalTinkerer/animetext-ocr`. No se ha publicado en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (para un modelo discriminativo como este, las tecnicas de alineamiento por preferencias no son directamente aplicables). El informe tecnico de la variante `nano`/v1 esta disponible en el repositorio de GitHub del proyecto. Los pesos se exportan a ballistic ONNX y a PyTorch safetensors, y el repositorio incluye una nota de procedencia de datos en `NOTICE.md`.

## Capacidades

- OCR de caracteres japoneses en recortes de bocadillos de manga: deteccion, clasificacion y puntuacion por caracter.
- Prediccion del orden de lectura dentro de la caja, con salida de cajas delimitadoras y puntuaciones (`ocr.read()` devuelve `{"text", "chars": [{"char", "box", "score"}]}`).
- Distincion entre texto impreso y no impreso (en la evaluacion se reportan ambas cifras por separado).
- Manejo de texto horizontal, ademas del vertical propio del manga japones.
- Normalizacion de caracteres segun la politica de `vocab.json`.
- Ejecucion en CPU (x86 y ARM64) y GPU via ONNX Runtime CUDA EP o PyTorch CUDA.
- No dispone de tool calling, capacidades de agente ni razonamiento de multiples pasos: es un modelo de vision puro de imagen a texto.

## Casos de uso

- Digitalizacion masiva de manga: con 11,0 M de parametros y 44 MB en FP32 ONNX, procesa cualquier recorte en CPU en 21,9 ms (Xeon 6148, 8 hilos) o 24,7 ms (M1 Pro), lo que permite indexar catalagos completos sin GPU. El modelo asume que los bocadillos ya estan segmentados por un detector previo.
- Pipelines de traduccion automatica de manga: la salida estructurada por caracter con caja y orden de lectura facilita reordenar el texto japones para alimentar un traductor; la puntuacion por caracter permite marcar incertidumbres.
- Revision de calidad con relectura: la variante `model_q8_fast.onnx` mantiene un EM de 92,76 % en JMangaBench_Read y 76,14 % en JMangaBench_Hard en ARM64 CPU a 14,1 ms, adecuada para procesar lotes grandes en portatil Apple Silicon.
- Procesamiento en el dispositivo: el modelo cabe en memoria sin problemas y la variante int8 ocupa 13,0 MB, lo que permite integrarlo en aplicaciones de escritorio o moviles junto al pipeline de deteccion de bocadillos.
- Aplicaciones de estudio de japonés: al devolver la caja y el orden de lectura de cada caracter, se pueden generar anotaciones interactivas sobre la imagen original sin recalcular el pipeline.
- Extraccion de metadatos y texto impreso: la tasa de acierto en texto impreso (EM 96,49 %) es alta, lo que lo hace adecuado para leer cartelas, rotulos editoriales o firmas con un volumen bajo de errores.
- Evaluacion comparativa de pipelines OCR: la disponibilidad de tres tamanos (`nano`, `small`, `base`) con un protocolo comun de JMangaBench permite elegir el tamano en funcion de la latencia objetivo.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con `eval/score.py` (RIN v1.2) sobre JMangaBench_Read v1.3.3 (7.789 cajas) y JMangaBench_Hard v1.1 (2.980 cajas), en cada caso con el ONNX FP32 por defecto del modelo:

| Metrica | `base` (44,2 M) | `small` (11,0 M) | `nano` (1,7 M) |
|---|---|---|---|
| Default FP32 ONNX | 176,9 MB | 44,0 MB | 6,9 MB |
| Read v1.3.3 Composite ↑ | 98,42 | 97,17 | 95,75 |
| Read v1.3.3 CER % ↓ | 0,95 | 1,37 | 2,14 |
| Read v1.3.3 EM % ↑ | 94,84 | 92,37 | 89,40 |
| EM impreso / no impreso % ↑ | 96,97 / 88,28 | 96,49 / 79,71 | 95,59 / 70,35 |
| EM horizontal % ↑ (439 cajas) | 87,70 | 75,40 | 65,83 |
| JMB-Hard v1.1 Score ↑ | 96,23 | 90,30 | 85,33 |
| JMB-Hard v1.1 CER % ↓ | 4,36 | 11,01 | 17,47 |
| JMB-Hard v1.1 EM % ↑ | 89,56 | 75,17 | 66,04 |

Latencia publicada para `small`:

| Entorno | `small` | `base` | `nano` |
|---|---|---|---|
| CPU M1 Pro FP32, 8 hilos / 4 hilos | 24,7 / 26,4 ms | 75,4 ms | 6,96 / 6,54 ms |
| CPU Xeon 6148 FP32, 8 hilos | 21,9 ms | 68,1 ms | 6,29 ms |
| GPU RTX 2080 Ti PyTorch, por imagen | 7,2 ms | 3,70 ms | 5,2 ms |
| GPU RTX 2080 Ti ONNX CUDA EP | 10,7 ms | 15,2 ms | 9,3 ms |

Rendimiento de variantes de `small` segun el repositorio (M1 Pro / Xeon 6148 / RTX 2080 Ti CUDA EP y EM en Read / Hard):

| Archivo | Tamano | Entorno / latencia | Read EM / Hard EM |
|---|---|---|---|
| `model_fp32.onnx` | 44,0 MB | 24,7 / 21,9 / 10,7 ms | 92,37 / 75,17 % |
| `model_fast.onnx` | 44,1 MB | — / 18,3 / — ms | 92,76 / 76,21 % |
| `model_q8.onnx` | 13,0 MB | 19,8 (4 hilos) / 36,1 / — ms | 92,30 / 75,00 % |
| `model_q8_fast.onnx` | 13,1 MB | 14,1 / 30,2 / — ms | 92,76 / 76,14 % |
| `model.onnx` | 44,0 MB | 26,5 / 20,8 / 32,9 ms | 92,37 / 75,17 % |

## Requisitos de hardware

- Inferencia en CPU: 11,0 M de parametros, 44 MB en FP32 ONNX y 13 MB en cuantizacion int8; cabe en cualquier CPU moderna como M1 Pro, ARM64 o Xeon.
- GPU: `model.safetensors` con PyTorch CUDA es la combinacion mas rapida en NVIDIA (7,2 ms por imagen en RTX 2080 Ti); con ONNX Runtime CUDA EP, `model_fp32.onnx` tarda 10,7 ms. Las variantes `*_fast` son mas lentas en GPU.
- Consumer: cualquier GPU consumer NVIDIA es suficiente. No se han publicado pruebas con las series RTX 40/50; las mediciones publicadas son sobre RTX 2080 Ti.
- Cuantizacion int8 (`q8`): requiere `onnxruntime>=1.18` y rinde peor en x86 sin VNNI; el repositorio recomienda no usar `q8` en x86 no VNNI. En ARM64, `model_q8_fast.onnx` es la opcion de menor latencia (14,1 ms).
- Despliegue: paquete Python `manga-ocr-charspot` (`pip install "git+https://github.com/muscgab/manga-ocr-charspot[cpu]"`) con interfaz de linea de comandos (`manga-ocr-charspot --model small crop.png`) y API Python (`MangaOcrCharspot("small")`). Tambien via `hf download`. No se indica soporte propio para vLLM, TGI, Ollama o llama.cpp, al no ser un modelo de lenguaje.
- Latencia y throughput: 21,9 ms por recorte en Xeon 6148 (8 hilos) y 24,7 ms en M1 Pro con FP32; 14,1 ms en M1 Pro con `model_q8_fast.onnx`. El throughput en lote no esta publicado.

## Comparativa con modelos similares

| Aspecto | manga-ocr-charspot-small | manga-ocr-charspot-base | manga-ocr-charspot-nano |
|---|---|---|---|
| Parametros | 11,0 M | 44,2 M | 1,7 M |
| ONNX FP32 | 44,0 MB | 176,9 MB | 6,9 MB |
| Read Composite ↑ | 97,17 | 98,42 | 95,75 |
| Read EM % ↑ | 92,37 | 94,84 | 89,40 |
| JMB-Hard EM % ↑ | 75,17 | 89,56 | 66,04 |
| CPU M1 Pro (8 hilos) | 24,7 ms | 75,4 ms | 6,96 ms |
| Licencia | Apache-2.0 | Apache-2.0 (segun la familia CharSpot) | Apache-2.0 (segun la familia CharSpot) |

La familia CharSpot es la unica comparativa publicada en la informacion disponible. No se han aportado datos de otros sistemas OCR japoneses de manga para comparar sobre los mismos conjuntos de evaluacion (JMangaBench_Read v1.3.3 y JMangaBench_Hard v1.1), por lo que la comparativa externa queda como "no disponible".

## Limitaciones y advertencias

- Operacion en dos etapas: requiere que los bocadillos esten ya segmentados; el modelo opera sobre un recorte (`crop.png`), no sobre una pagina completa.
- Error mayor en texto no impreso (EM 79,71 %) y en texto horizontal (EM 75,40 % sobre 439 cajas), donde es mucho menos fiable que `base` (88,28 % y 87,70 %).
- En JMangaBench_Hard la tasa de error de caracter es del 11,01 % y el EM del 75,17 %, con degradacion notable frente a `base` (4,36 % CER y 89,56 % EM); en entradas dificiles o con ruido/estilizacion puede requerir revision humana.
- Vocabulario cerrado de 6.817 caracteres: simbolos, furigana o caracteres fuera de `vocab.json` no pueden reconocerse; la politica de normalizacion altera la transcripcion literal.
- Idiomas: solo japones; no soporta otros idiomas en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero la procedencia de los datos de entrenamiento (`JustANormalTinkerer/animetext-ocr`) debe consultarse en `NOTICE.md` antes de un despliegue comercial en gran escala.
- El repositorio conserva `model.onnx` (exportacion original 1.0.0) y el paquete `manga_ocr_charspot_small/` por compatibilidad; conviene no mezclar variantes (`*_fast` en GPU son mas lentas).
- Requisito de dependencias: `q8` necesita `onnxruntime>=1.18` y presenta regresiones de rendimiento en x86 sin VNNI.
- Fechas de creacion (2026-10-21) y actualizacion (2026-12-25); el numero de descargas en el Hub es de 2.306 y los likes, 5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muscgab/manga-ocr-charspot-small
- Repositorio y documentacion del proyecto: https://github.com/muscgab/manga-ocr-charspot
- Informe tecnico (nano / v1): https://github.com/muscgab/manga-ocr-charspot/blob/main/nano/TECHNICAL_REPORT.md
- README de la variante small: https://github.com/muscgab/manga-ocr-charspot/blob/main/small/README.md
- Benchmark JMangaBench_Read: https://github.com/muscgab/JMangaBench_Read
- Variante base: https://huggingface.co/muscgab/manga-ocr-charspot-base
- Variante nano: https://huggingface.co/muscgab/manga-ocr-charspot-nano
- Coleccion de la familia CharSpot: https://huggingface.co/collections/muscgab/manga-ocr-charspot-6b2db961fcb7fc2add6020ba
- Dataset de entrenamiento: https://huggingface.co/datasets/JustANormalTinkerer/animetext-ocr
