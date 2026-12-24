# arbo-team/plat-id-ppocrv6-small

## Resumen

`plat-id-ppocrv6-small` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en matrículas de vehículos indonesias (ANPR), desarrollado por `arbo-team` y publicado en Hugging Face el 21 de diciembre de 2026. Se obtiene mediante ajuste fino de la rama de reconocimiento (`rec`) de PP-OCRv6 Small y se distribuye como un único grafo ONNX en FP32 de unos 12,11 MB, pensado para inferencia offline en CPU, Raspberry Pi, Jetson y navegadores mediante WASM.

El problema que resuelve es concreto: en Indonesia conviven matrículas blancas (particulares nuevos), negras (particulares antiguos), amarillas (transporte público), rojas (vehículos oficiales) y placas con franja azul para vehículos eléctricos, y muchas incluyen una fecha de caducidad inferior (`MM · YY`) que no debe formar parte del texto leído. El modelo está entrenado para descartar automáticamente esa fecha y devolver solo la cadena limpia de la matrícula, además de incluir un post-procesador posicional (`postprocess_plat.py`) que corrige confusiones típicas como `0/O`, `1/I`, `5/S` y `8/B`.

Su relevancia radica en el equilibrio entre tamaño y precisión: evita la cuantización a INT8 (que degrada la precisión del decodificador CTC) y mantiene un coste de inferencia de 4,71 ms por placa en CPU con ONNX Runtime, lo que lo hace apto para dispositivos de borde sin GPU. El repositorio no tiene descargas ni likes y su tamaño declarado es de 0,0 GB, aunque la model card especifica un archivo ONNX de 12,11 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-OCRv6 Small (`PPLCNetV4` + `lightsvtr` + `CTC`) |
| Parametros totales | No disponible (tamaño de pesos ONNX FP32: 12,11 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: entrada de imagen fija `[1, 3, 48, 256]`, secuencia de salida CTC de hasta 36 símbolos del diccionario |
| Tipos de cuantizacion | FP32 ONNX únicamente; el autor indica que no se usa INT8 para evitar la degradación de precisión CTC |
| Idiomas soportados | `id` (indonesio) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32); archivos auxiliares `plat_id_dict.txt` y `postprocess_plat.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de PP-OCRv6 en su variante Small para reconocimiento de texto: un extractor de características `PPLCNetV4`, un cuello de integración `lightsvtr` (lightweight single-stage transformer) y una cabeza de decodificación CTC. La entrada es una imagen RGB/BGR redimensionada directamente a 48×256 píxeles y normalizada al rango `[-1, 1]`; la salida es una secuencia de probabilidades sobre un diccionario de 36 caracteres (`0-9`, `A-Z`) más el espacio y la clase blank. El modelo se ajustó a partir de los pesos de PP-OCRv6 Small (`rec`) y se exportó a ONNX en FP32.

El entrenamiento se realizó sobre el dataset `arbo-team/plat-id-ocr-synth-30k` (≈30.000 imágenes sintéticas), con un currículo de dos fases y una versión 3 con aleatorización de dominio que incluye relieve metálico, marcos, desalineación de recortes tipo YOLO, brillos, iluminación nocturna, desenfoque de movimiento y reducción de resolución simulando CCTV. El entrenamiento es supervisado, con pérdida CTC; la model card no menciona RLHF, DPO ni ingreso de datos reales en el conjunto de entrenamiento. La innovación principal es el post-procesador basado en gramática de matrícula indonesia que desambigua caracteres visualmente similares.

## Capacidades

- Reconocimiento de matrículas indonesias en las variantes blanca, negra, amarilla, roja y placas EV con franja azul.
- Eliminación automática de la fecha de caducidad inferior (`MM · YY`), devolviendo solo la cadena de la matrícula.
- Decodificación CTC integrada en el grafo ONNX, sin dependencias de frameworks de deep learning en tiempo de inferencia.
- Post-procesado posicional con `normalize_plate` para corregir `0/O`, `1/I`, `5/S` y `8/B`.
- Robusta frente a condiciones degradadas: relieve, marcos, desenfoque, iluminación nocturna, recortes imprecisos y CCTV de baja resolución.
- Ejecución offline en CPU, Raspberry Pi, Jetson y navegador (WASM) mediante ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo.
- No es un modelo de instrucciones: no gestiona prompts de texto ni conversaciones.

## Casos de uso

- **Control de acceso en parkings privados:** el modelo reconoce la matrícula en CPU a 4,71 ms por imagen, integrado en un sistema de barrera que valida la matrícula frente a una lista blanca en tiempo real.
- **Peajes y tarificación vial sin conectividad:** al ser un ONNX de 12,11 MB, cabe en un Jetson Nano o Raspberry Pi en un puesto de peaje con conectividad intermitente y opera completamente offline.
- **Vigilancia de tráfico con CCTV:** las pruebas del autor sobre 200 placas de CCTV nocturno con recortes imprecisos reportan 88,5 % de coincidencia exacta, suficiente para búsqueda de vehículos frente a listas de interés.
- **Gestión de flotas de transporte público:** las matrículas amarillas alcanzan 100 % en validación sintética (46/46), por lo que el modelo es aceptable para clasificar autobuses y camiones en accesos restringidos.
- **Control de vehículos oficiales:** las placas rojas (17/17) y las placas EV con franja azul (10/10 blancas, 6/7 negras) se recogen con alta precisión, lo que sirve para accesos a instalaciones gubernamentales.
- **Aplicaciones móviles o web de verificación de matrículas:** al distribuirse como ONNX de un solo archivo, se puede empaquetar en una app Android o en una web gracias al soporte WASM, sin necesidad de servidor.
- **Pipelines de gestión de siniestros o seguros:** clasificación de fotografías de incidencias con matrícula visible para extraer la placa y correlacionarla con el vehículo asegurado.

## Benchmarks y rendimiento

Los únicos datos publicados son las validaciones del autor sobre 500 placas sintéticas con aleatorización de dominio v3:

| Categoría de placa | Muestras | Coincidencia exacta |
|---|---:|---:|
| Blanca (particular nueva) | 151 | 98,7 % (149/151) |
| Negra (particular antigua) | 269 | 98,5 % (265/269) |
| Amarilla (transporte público) | 46 | 100,0 % (46/46) |
| Roja (oficial) | 17 | 100,0 % (17/17) |
| Blanca con franja azul (EV) | 10 | 100,0 % (10/10) |
| Negra con franja azul (EV) | 7 | 85,7 % (6/7) |
| **Total** | **500** | **98,6 % (493/500)** |

Otros resultados reportados:

| Prueba | Resultado |
|---|---|
| Fotos reales de Wikimedia Commons (cero-shot) | 6/7 coincidencia exacta |
| Benchmark estresado de 200 placas CCTV/nocturno | 88,5 % coincidencia exacta (90,0 % blancas, 90,0 % amarillas, 92,5 % EV franja azul) |
| Latencia en CPU (ONNX Runtime) | 4,71 ms/placa de media |

No se han publicado resultados en benchmarks generales de OCR (MMLU, HumanEval, etc.), ya que el modelo está restringido exclusivamente al reconocimiento de matrículas indonesias.

## Requisitos de hardware

- **VRAM/CPU para inferencia:** no requiere GPU; el grafo ONNX en FP32 de 12,11 MB cabe holgadamente en memoria de dispositivo. El cuello de botella es la memoria de la imagen de entrada (1×3×48×256 en FP32).
- **GPU recomendadas:** no aplicables; el autor lo orienta a CPU.
- **Dispositivos de consumo:** funciona en Raspberry Pi, Jetson y navegador (WASM). Con GPUs de escritorio solo se obtendría una latencia inferior a la reportada en CPU, pero no se han publicado cifras.
- **Opciones de despliegue:** ONNX Runtime (CPU o cualquier ExecutionProvider), exportación a WASM para navegador. No hay verificación de soporte en vLLM, llama.cpp, Ollama o TGI, porque el modelo es un decodificador OCR en ONNX y no un LLM con pesos en safetensors.
- **Latencia y throughput:** 4,71 ms/placa en CPU con ONNX Runtime según el autor; no se han publicado tasas de rendimiento con lotes mayores.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos de ANPR. La model card solo referencia PP-OCRv6 Small (`rec`) como base del ajuste fino. Alternativas del ecosistema como PaddleOCR general, EasyOCR o modelos ANPR de terceros no aparecen en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros / tamaño | Contexto | Rendimiento (placa sintética v3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arbo-team/plat-id-ppocrv6-small` | 12,11 MB ONNX FP32 | Imagen 48×256 | 98,6 % (493/500) | Apache-2.0 | Hugging Face |
| PP-OCRv6 Small (`rec`) base | No disponible en la información | No disponible | No disponible | No disponible | No disponible |
| Otros modelos ANPR | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Restricción de dominio:** el modelo solo reconoce el formato de matrícula indonesio; no está diseñado para placas de otros países ni para OCR genérico de documentos.
- **Categoría con menor rendimiento:** las placas negras con franja azul para vehículos eléctricos son la clase más débil (85,7 %, 6/7), por lo que conviene validarlas en producción.
- **Riesgo de alucinación:** al ser un modelo de OCR CTC con diccionario cerrado de 36 caracteres, puede emitir cadenas que parezcan válidas pero no correspondan al texto real en imágenes muy degradadas; se recomienda una validación con expresiones regulares por formato de placa.
- **Dependencia del post-procesado:** las correcciones de `0/O`, `1/I`, `5/S` y `8/B` se aplican en `postprocess_plat.py`; no incluirlas empeora la precisión de coincidencia exacta.
- **Entrenamiento sintético predominante:** el modelo se entrenó sobre 30.000 imágenes sintéticas; la validación cero-shot en fotos reales fue de solo 6/7, lo que indica una muestra pequeña y no permite afirmar un rendimiento general sobre tráfico real.
- **Rendimiento en CCTV real:** la coincidencia exacta baja a 88,5 % en el benchmark estresado de 200 placas nocturnas con recortes imprecisos; en esos casos el modelo necesita un detector previo fiable.
- **Licencia:** Apache-2.0 permite uso comercial y redistribución, pero no se especifican condiciones de atribución adicionales en la model card más allá de las de la propia licencia.
- **Carencias del repositorio:** el repositorio declara un tamaño de 0,0 GB y no tiene ni descargas ni likes; conviene verificar la integridad del archivo ONNX de 12,11 MB antes de integrarlo.
- **Caveat de producción:** no se han publicado pruebas con lotes de imágenes ni con proveedor GPU, por lo que las cifras de latencia deben revalidarse en el hardware real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbo-team/plat-id-ppocrv6-small
- Dataset de entrenamiento: https://huggingface.co/datasets/arbo-team/plat-id-ocr-synth-30k
- Fotos reales empleadas en la evaluación cero-shot: Wikimedia Commons (enlaces concretos no publicados en la model card)
