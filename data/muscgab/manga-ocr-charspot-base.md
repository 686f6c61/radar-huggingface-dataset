# muscgab/manga-ocr-charspot-base

## Resumen

manga-ocr-charspot-base es un modelo de OCR especializado en globos de texto de manga japones, desarrollado por muscgab. Con 44,2 millones de parametros, es la variante mas grande y precisa de la familia CharSpot, que se completa con `small` (11,0 M) y `nano` (1,7 M). El modelo recibe un recorte de un globo de texto y detecta cada caracter, lo clasifica, predice el orden de lectura y devuelve, ademas del texto, una caja delimitadora y una puntuacion por caracter.

La particularidad principal es que no emplea un decodificador de texto: la salida depende de una presupuesto de 256 celdas y de umbrales de decodificacion (`heat > 0,15`). Se distribuye en formato ONNX y safetensors, con licencia Apache-2.0, y esta orientado a un idioma unico (japones) y a la tarea `image-to-text`. Es relevante para pipelines de traduccion automatica de manga porque ofrece alta precision en un modelo de tamano reducido que cabe en CPU y GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion y clasificacion de caracteres por celdas sin decodificador de texto (presupuesto de 256 celdas) |
| Parametros totales | 44.153.428 (44,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen; presupuesto de 256 celdas) |
| Tipos de cuantizacion | FP32 (model.onnx, model_fast.onnx) y 8 bits `MatMulNBits` (model_q8.onnx, model_q8_fast.onnx) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32 y Q8) y safetensors (PyTorch FP32, con reparam-folding); vocabulario en vocab.json (6.817 caracteres) |

## Arquitectura y entrenamiento

El modelo es un detector-clasificador de caracteres por celdas con un presupuesto fijo de 256 celdas: para cada celda predice una clase de caracter, su caja y una puntuacion, y post-procesa la salida con umbrales de decodificacion (`heat > 0,15`) para construir el orden de lectura. No hay decodificador autorregresivo de texto, lo que reduce la huella de memoria y elimina errores de secuencia tipicos de los modelos encoder-decoder de OCR. La arquitectura concreta (backbone, numero de capas, atencion) no esta detallada en la informacion disponible.

El entrenamiento se apoya en el dataset `JustANormalTinkerer/animetext-ocr`. La informacion proporcionada no incluye el numero de tokens, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. Como innovacion practica destaca la variante `*_fast.onnx`, que incrusta una cascada `If` 2x2 en primera pasada para reducir la latencia en CPU x86 (45,3 ms frente a 68,1 ms en Xeon 6148) a costa de unos 0,5 puntos de Exact Match en JMangaBench_Hard.

## Capacidades

- OCR de japones en recortes de globos de texto de manga, con deteccion, clasificacion, caja y puntuacion por caracter.
- Prediccion del orden de lectura, incluido texto horizontal (87,70 % de Exact Match horizontal en 439 cajas) y vertical.
- Diferenciacion entre texto impreso y no impreso (96,97 % y 88,28 % de Exact Match en JMangaBench_Read v1.3.3).
- Salida estructurada: la API `read()` devuelve `{"text": str, "chars": [{"char", "box", "score"}, ...]}`.
- Vocabulario de 6.817 caracteres con politica de normalizacion incluida en `vocab.json`.
- Ejecucion en CPU (x86 y ARM64) y GPU, con backends PyTorch CUDA y ONNX Runtime (CPU EP y CUDA EP).
- No dispone de tool calling, agentes, modo thinking, vision general, audio ni capacidades multilingues fuera del japones.

## Casos de uso

- Traduccion automatica de manga: el pipeline segmenta globos, llama al modelo sobre cada recorte y obtiene texto y cajas para reconstruir la lectura antes de pasar a un traductor japonés-castellano; la precision del 94,84 % de Exact Match en JMangaBench_Read v1.3.3 reduce el trabajo de correccion posterior.
- Digitalizacion de archivos de manga para bibliotecas o catalogos: el modelo detecta y transcribe globos en escaneos de baja calidad (JMangaBench_Hard, 89,56 % de Exact Match) manteniendo la posicion de cada caracter.
- Edicion y retoque de tipografias: las cajas y puntuaciones por caracter permiten localizar exactamente cada glifo para reemplazarlo por texto traducido conservando la composicion.
- Procesamiento por lotes en servidores sin GPU: con `model_q8_fast.onnx` (49,8 MB) el modelo corre a 31,5 ms por imagen en CPU ARM64 (M1 Pro) y permite procesar miles de globos por hora en un portatil.
- Herramientas de accesibilidad para lectores con discapacidad visual: la extraccion de texto con orden de lectura correcto facilita la sintetizacion de voz o subtitulado de paginas escaneadas.
- Construccion de datasets de OCR japones: la salida estructurada (caracter, caja, score) sirve para autoetiquetar recortes y entrenar modelos de OCR mas generales o de otros generos.
- Integracion en aplicaciones de lectura de manga en el dispositivo: el modelo de 44,2 M cabe en moviles o navegadores via ONNX Runtime y ofrece lectura de globos local sin dependencia de la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor en JMangaBench_Read v1.3.3 (7.789 cajas) y JMangaBench_Hard v1.1 (2.980 cajas), con el ONNX FP32 por defecto de cada modelo y el evaluador oficial `eval/score.py` (RIN v1.2):

| Metrica | base | small | nano |
|---|---|---|---|
| Parametros | 44,2 M | 11,0 M | 1,7 M |
| ONNX FP32 por defecto | 176,9 MB | 44,0 MB | 6,9 MB |
| Read v1.3.3 Composite (mayor es mejor) | 98,42 | 97,17 | 95,75 |
| Read v1.3.3 CER % (menor es mejor) | 0,95 | 1,37 | 2,14 |
| Read v1.3.3 EM % | 94,84 | 92,37 | 89,40 |
| EM impreso / no impreso % | 96,97 / 88,28 | 96,49 / 79,71 | 95,59 / 70,35 |
| EM horizontal % (439 cajas) | 87,70 | 75,40 | 65,83 |
| JMB-Hard v1.1 Score | 96,23 | 90,30 | 85,33 |
| JMB-Hard v1.1 CER % | 4,36 | 11,01 | 17,47 |
| JMB-Hard v1.1 EM % | 89,56 | 75,17 | 66,04 |
| CPU M1 Pro (FP32, 8T / 4T) | 75,4 / — ms | 24,7 / 26,4 ms | 6,96 / 6,54 ms |
| CPU Xeon 6148 (FP32, 8T) | 68,1 ms | 21,9 ms | 6,29 ms |
| GPU RTX 2080 Ti, PyTorch | 3,70 ms | 7,2 ms | 5,2 ms |
| GPU RTX 2080 Ti, ONNX CUDA EP | 15,2 ms | 10,7 ms | 9,3 ms |

Rendimiento por variante de archivo de `base`:

| Archivo | Tamano | M1 Pro / Xeon 6148 / 2080 Ti CUDA EP | Read EM / Hard EM |
|---|---:|---|---|
| `model.onnx` | 176,9 MB | 75,4 / 68,1 / 15,2 ms | 94,84 % / 89,56 % |
| `model_fast.onnx` | 177,2 MB | 41,7 / 45,3 / 22,1 ms | 94,88 % / 89,06 % |
| `model_q8.onnx` | 49,5 MB | 56,2 / 107,4 / — ms | 94,84 % / 89,60 % |
| `model_q8_fast.onnx` | 49,8 MB | 31,5 / 61,5 / — ms | 94,84 % / 89,06 % |
| `model.safetensors` | 176,6 MB | PyTorch GPU: 3,70 ms | 94,85 % / 89,60 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso FP32 ocupa 176,9 MB en ONNX y 176,6 MB en safetensors, y la variante Q8 ocupa 49,5-49,8 MB, por lo que la huella en memoria es minima para un modelo de OCR.
- GPU recomendadas: el autor mide sobre RTX 2080 Ti; no se han publicado resultados con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, con 176,9 MB de pesos FP32 cualquier GPU con mas de 1 GB de VRAM es suficiente; en CPU corre sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU EP y CUDA EP, `onnxruntime>=1.18` para Q8) y PyTorch CUDA; segun el autor, `model.safetensors` con backend PyTorch CUDA es la opcion mas rapida en NVIDIA (3,70 ms por imagen).
- Latencia conocida: 75,4 ms en M1 Pro (8 hilos) y 68,1 ms en Xeon 6148 con FP32; 31,5 ms en M1 Pro con `model_q8_fast.onnx`; 3,70 ms en RTX 2080 Ti con PyTorch.
- Advertencias de backend: `q8` es mas lento en CPU x86 sin VNNI; `*_fast.onnx` es mas lento en GPU y empeora ~0,5 puntos de Hard EM.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Read v1.3.3 EM | Hard v1.1 EM | Licencia |
|---|---|---|---|---|---|
| manga-ocr-charspot-base | 44,2 M | ONNX / safetensors | 94,84 % | 89,56 % | Apache-2.0 |
| manga-ocr-charspot-small | 11,0 M | ONNX / safetensors | 92,37 % | 75,17 % | no disponible en la informacion |
| manga-ocr-charspot-nano | 1,7 M | ONNX / safetensors | 89,40 % | 66,04 % | no disponible en la informacion |

No se dispone de datos comparativos con otros modelos de OCR de japones evaluados en JMangaBench; la comparativa mas directa es dentro de la propia familia CharSpot, donde `base` supera a `small` y `nano` en precision a costa de mayor tamano y latencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se ha documentado el equilibrio de generos, autores o estilos de manga del dataset `JustANormalTinkerer/animetext-ocr`.
- Riesgo de alucinacion: el modelo produce una clasificacion por celda; en imagenes degradadas puede emitir caracteres plausibles con baja `score`, por lo que conviene filtrar por puntuacion.
- Precisión en texto horizontal notablemente inferior al vertical (87,70 % de EM frente al 94,84 % global), lo que afecta a rotulos y onomatopeyas horizontales.
- Limitado al idioma japones; no reconoce otros alfabetos ni caracteres fuera del vocabulario de 6.817 caracteres.
- Entrada pensada para recortes de globos; requiere un paso previo de deteccion de globos de texto que no viene incluido.
- Restricciones de licencia: codigo y pesos bajo Apache-2.0, apto para uso comercial; deben respetarse los avisos de procedencia de datos en `NOTICE.md`.
- Caveat de rendimiento: no usar `q8` en CPU x86 sin VNNI ni `*_fast` en GPU, ya que degradan la latencia o la precision segun el caso.
- Resultados de latencia medidos solo en M1 Pro, Xeon 6148 y RTX 2080 Ti; no hay datos de throughput en servidores de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/muscgab/manga-ocr-charspot-base
- Coleccion de la familia CharSpot: https://huggingface.co/collections/muscgab/manga-ocr-charspot-6b2db961fcb7fc2add6020ba
- Modelo `small`: https://huggingface.co/muscgab/manga-ocr-charspot-small
- Modelo `nano`: https://huggingface.co/muscgab/manga-ocr-charspot-nano
- Repositorio GitHub (codigo y documentacion): https://github.com/muscgab/manga-ocr-charspot
- Informe tecnico (`nano` / v1): https://github.com/muscgab/manga-ocr-charspot/blob/main/nano/TECHNICAL_REPORT.md
- Benchmark JMangaBench_Read: https://github.com/muscgab/JMangaBench_Read
- Dataset de entrenamiento: dataset:JustANormalTinkerer/animetext-ocr (referenciado en los metadatos del modelo)
