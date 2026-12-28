# muscgab/manga-ocr-charspot-base

## Resumen

manga-ocr-charspot-base es un modelo de reconocimiento optico de caracteres (OCR) especializado en bocadillos de texto de manga japones, desarrollado por muscgab. Con 44,2 millones de parametros, es la variante mas grande de la familia CharSpot, por delante de `small` (11,0M) y `nano` (1,7M). El modelo no utiliza un decodificador de texto: detecta cada caracter dentro del recorte, lo clasifica y predice el orden de lectura, devolviendo ademas la caja delimitadora y una puntuacion por caracter.

El modelo resuelve un problema muy concreto del procesado de manga: la transcripcion fiable de texto en columnas verticales, horizontal, impreso y no impreso (como las onomatopeyas dibujadas a mano), donde los OCR genericos suelen fallar. Su enfoque por puntos de caracter, sin secuencia autoregresiva, permite obtener un `score` por glifo, algo util para filtrado por confianza y control de calidad.

La relevancia actual radica en su relacion precision/eficiencia: alcanza un 98,62 de Composite en JMangaBench_Read v1.3.4 con solo 176,9 MB en FP32 ONNX y 3,70 ms por imagen en GPU (RTX 2080 Ti, PyTorch). El modelo se publico el 25 de diciembre de 2026 y esta disponible bajo licencia Apache-2.0 en formatos ONNX y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector-clasificador de caracteres sin decodificador de texto (imagen a texto por puntos de caracter) |
| Parametros totales | 44.153.428 (44,2M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no basado en contexto de texto) |
| Tipos de cuantizacion | ONNX FP32 (por defecto y con cascada 2x2); ONNX Q8 (8-bit `MatMulNBits`); PyTorch FP32 (safetensors) |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, `model_fast.onnx`, `model_q8.onnx`, `model_q8_fast.onnx`) y safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura rastrea cada caracter candidato en el recorte de texto: en lugar de una salida secuencial de un modelo encoder-decoder, el modelo genera detecciones con caja (`box`), etiqueta de caracter y puntuacion (`score`), y determina el orden de lectura de las detecciones. Las opciones de configuracion muestran un presupuesto de entrada de 256 celdas y un umbral de decodificacion `heat > 0.15`. El vocabulario (vocab.json, 62,2 KB) contiene 6.817 caracteres junto con una politica de normalizacion. No se proporcionan detalles del backbone convolucional o de vision, ni del numero de tokens o composicion del dataset de entrenamiento.

El entrenamiento se apoya en el dataset `JustANormalTinkerer/animetext-ocr`. La model card no detalla si hubo RLHF, DPO ni otros ajustes posteriores. Una innovacion tecnica destacable son las variantes con cascada `If` 2x2 en una primera pasada (`model_fast.onnx`, `model_q8_fast.onnx`), que aceleran la inferencia en CPU a costa de unas 0,5 puntos de EM en JMangaBench_Hard. El uso de `MatMulNBits` para la cuantizacion 8-bit es el mecanismo que habilita el despliegue en CPU ARM64 (Apple Silicon).

## Capacidades

- Reconocimiento de texto japones en bocadillos de manga, con cajas delimitadoras y puntuacion de confianza por caracter.
- Clasificacion de tipografia: texto impreso y texto no impreso (onomatopeyas, texto dibujado a mano), con metricas especificas para cada tipo.
- Prediccion del orden de lectura, incluyendo texto vertical (predominante en manga) y horizontal.
- Salida estructurada: texto plano o diccionario con `text` y lista de `chars` con `char`, `box` y `score`.
- Ejecucion en CPU (x86 y ARM64) y GPU (PyTorch CUDA y ONNX Runtime CUDA EP).
- No dispone de tool calling, razonamiento multi-paso, agentes ni capacidades multimodales mas alla del OCR de imagenes recortadas.

## Casos de uso

- Escaneo y digitalizacion de bibliotecas de manga: procesar recortes de bocadillos para generar transcripciones en texto plano que alimenten bases de datos de lectura o busqueda, gracias al orden de lectura predicho y a la salida con cajas.
- Traduccion automatica de manga en pipeline: usar el texto y las cajas devueltos para reconstruir una capa traducible con posiciones precisas, tarea donde un OCR generico fallaria en columnas verticales.
- Control de calidad con umbral de confianza: utilizar el `score` por caracter y el umbral `heat > 0.15` para marcar automaticamente recortes dudosos y enviarlos a revision humana sin procesar todo manualmente.
- Procesado en servidores sin GPU: el archivo `model_q8_fast.onnx` ejecuta OCR en Apple Silicon en 31,5 ms por imagen (M1 Pro, 8 hilos), viable para lotes en portatiles y equipos ARM.
- Clasificacion de contenido no impreso: separar onomatopeyas y texto dibujado a mano del texto impreso (97,37% EM en impreso frente a 89,41% en no impreso) para tratarlos con pipelines distintos.
- Investigacion sobre OCR de manga: usar el modelo como linea base reproducible con JMangaBench_Read v1.3.4 y JMangaBench_Hard v1.2, con pesos y codigo de evaluacion publicos.

## Benchmarks y rendimiento

Resultados publicados por el autor con FP32 ONNX por defecto:

| Metrica | base | small | nano |
|---|---|---|---|
| Parametros | 44,2M | 11,0M | 1,7M |
| ONNX FP32 (tamano) | 176,9 MB | 44,0 MB | 6,9 MB |
| Read v1.3.4 Composite (sube) | 98,62 | 97,37 | 96,03 |
| Read v1.3.4 CER % (baja) | 0,84 | 1,28 | 2,01 |
| Read v1.3.4 EM % (sube) | 95,44 | 93,01 | 90,10 |
| EM impreso / no impreso % | 97,37 / 89,41 | 96,88 / 80,95 | 96,10 / 71,37 |
| EM horizontal % (435 cajas) | 88,05 | 76,09 | 66,21 |
| JMB-Hard v1.2 Score | 96,56 | 90,63 | 85,66 |
| JMB-Hard v1.2 CER % | 4,05 | 10,68 | 17,15 |
| JMB-Hard v1.2 EM % | 90,23 | 75,77 | 66,59 |
| CPU M1 Pro FP32 (8T / 4T) | 75,4 ms / — | 24,7 / 26,4 ms | 6,96 / 6,54 ms |
| CPU Xeon 6148 FP32 (8T) | 68,1 ms | 21,9 ms | 6,29 ms |
| GPU RTX 2080 Ti PyTorch | 3,70 ms | 7,2 ms | 5,2 ms |
| GPU RTX 2080 Ti ONNX CUDA EP | 15,2 ms | 10,7 ms | 9,3 ms |

Desglose por archivo del modelo base (M1 Pro / Xeon 6148 / 2080 Ti CUDA EP; Read EM / Hard EM):

| Archivo | Tamano | Latencia | Read EM / Hard EM |
|---|---|---|---|
| `model.onnx` | 176,9 MB | 75,4 / 68,1 / 15,2 ms | 95,44% / 90,23% |
| `model_fast.onnx` | 177,2 MB | 41,7 / 45,3 / 22,1 ms | 95,47% / 89,79% |
| `model_q8.onnx` | 49,5 MB | 56,2 / 107,4 / — ms | 95,44% / 90,27% |
| `model_q8_fast.onnx` | 49,8 MB | 31,5 / 61,5 / — ms | 95,43% / 89,76% |
| `model.safetensors` | 176,6 MB | PyTorch GPU: 3,70 ms | 95,46% / 90,27% |

Las evaluaciones se realizan sobre JMangaBench_Read v1.3.4 (7.745 cajas) y JMangaBench_Hard v1.2 (2.939 cajas) con la herramienta oficial `eval/score.py` (RIN v1.2).

## Requisitos de hardware

- Memoria: 176,9 MB de pesos FP32 ONNX (o 49,5 MB en Q8), por lo que cabe holgadamente en cualquier GPU de consumo; el safetensors FP32 ocupa 176,6 MB.
- GPU: el autor reporta mediciones en RTX 2080 Ti; con PyTorch CUDA se logran 3,70 ms por imagen. En GPU conviene usar `model.safetensors` con backend PyTorch, no las variantes `*_fast`.
- CPU: funciona en x86 (Xeon 6148, 68,1 ms en FP32) y en ARM64 (M1 Pro: 75,4 ms en FP32, 31,5 ms con `model_q8_fast.onnx`). Las variantes Q8 necesitan `onnxruntime>=1.18` y son mas lentas en x86 sin VNNI.
- Consumer GPU: cabe en cualquier GPU con al menos 1 GB de VRAM libre; no se han publicado mediciones especificas para RTX 4090 o similares.
- Despliegue: ONNX Runtime (CPU y CUDA EP), PyTorch (CUDA), y el paquete `manga-ocr-charspot` (instalable con extra `[cpu]`). No se mencionan integraciones nativas con vLLM, llama.cpp ni Ollama, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: de 3,70 ms (GPU PyTorch) a 75,4 ms (CPU M1 Pro FP32) por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manga-ocr-charspot-base | 44,2M | No aplica | Read EM 95,44%, Hard EM 90,23% | Apache-2.0 | Hugging Face, ONNX y safetensors |
| manga-ocr-charspot-small | 11,0M | No aplica | Read EM 93,01%, Hard EM 75,77% | Apache-2.0 | Hugging Face |
| manga-ocr-charspot-nano | 1,7M | No aplica | Read EM 90,10%, Hard EM 66,59% | Apache-2.0 | Hugging Face |
| manga-ocr-charspot-v2-base | No disponible | No aplica | No disponible en la informacion | No disponible | Hugging Face (version recomendada por el autor) |

No se dispone de datos de otros modelos OCR de manga ajenos a la familia CharSpot en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es especificamente para japones; no soporta otros idiomas.
- No dispone de decodificador de texto: la precision depende de la deteccion de caracteres, que cae en texto horizontal (88,05% EM frente a las columnas verticales) y en texto no impreso (89,41% EM frente a 97,37% impreso).
- Existe una version mas reciente recomendada por el autor (`manga-ocr-charspot-v2-base`); esta variante v1 es anterior.
- `model_q8.onnx` es mas lento en x86 sin VNNI y no se ha validado en CPUs x86 de consumo con VNNI.
- Las variantes `*_fast.onnx` empeoran unos 0,5 puntos el EM en JMangaBench_Hard y son mas lentas en GPU.
- La licencia Apache-2.0 permite uso comercial, pero la atribucion y procedencia de los datos deben consultarse en `NOTICE.md`.
- No se han publicado analisis de sesgos, tasas de alucinacion ni evaluaciones fuera del dominio de manga.
- El modelo solo procesa recortes de bocadillos; no realiza deteccion de paneles ni segmentacion de pagina.

## Enlaces

- Hugging Face: https://huggingface.co/muscgab/manga-ocr-charspot-base
- Version recomendada (v2): https://huggingface.co/muscgab/manga-ocr-charspot-v2-base
- Variante small: https://huggingface.co/muscgab/manga-ocr-charspot-small
- Variante nano: https://huggingface.co/muscgab/manga-ocr-charspot-nano
- Repositorio GitHub: https://github.com/muscgab/manga-ocr-charspot
- Documentacion de la primera serie (specs ONNX y arquitectura): https://github.com/muscgab/manga-ocr-charspot/blob/main/FIRST_SERIES.md
- Informe tecnico nano/v1: https://github.com/muscgab/manga-ocr-charspot/blob/main/nano/TECHNICAL_REPORT.md
- Coleccion en Hugging Face: https://huggingface.co/collections/muscgab/manga-ocr-charspot-6b2db961fcb7fc2add6020ba
- Benchmark JMangaBench_Read: https://github.com/muscgab/JMangaBench_Read
- Dataset: https://huggingface.co/datasets/JustANormalTinkerer/animetext-ocr
