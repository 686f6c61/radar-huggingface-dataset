# CoreEpoch/rfdetr-base-int8-onnx

## Resumen

RF-DETR Base Kenosis es una versión cuantizada a INT8 en formato ONNX del modelo de detección de objetos RF-DETR Base de Roboflow, publicada por CoreEpoch bajo su pipeline de cuantización propietario Kenosis. El modelo original es un detector de objetos basado en transformer DETR de tiempo real, que opera a una resolución de 560x560 píxeles y está entrenado sobre el conjunto de datos COCO.

La relevancia de esta variante reside en la drástica reducción de huella: pasa de 115,1 MB en el original a 36,3 MB, manteniendo una precisión prácticamente idéntica (53,12 AP frente a 53,32 AP en COCO val2017) y mejorando la velocidad de inferencia en CPU, con reducciones de hasta un 46 % en latencia frente al original usando ONNX Runtime y OpenVINO. Un único fichero `.onnx` es compatible tanto con ONNX Runtime como con OpenVINO, lo que facilita el despliegue en entornos de borde y CPU sin GPU.

La cuantización se realizó sobre 128 imágenes de COCO sin reentrenamiento posterior, y la evaluación se llevó a cabo sobre 4.800 imágenes de val2017 (excluyendo el pool de calibración). Es una opción especialmente atractiva para aplicaciones de visión por computador en producción sobre hardware modesto o sin acelerador gráfico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de detección de objetos (DETR/DETR-like), RF-DETR Base |
| Parametros totales | no disponible (peso del fichero ONNX INT8: 36.320.485 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1x3x560x560) |
| Tipos de cuantizacion | INT8 (cuantizado con Kenosis, calibrado sobre 128 imágenes COCO) |
| Idiomas soportados | no aplica (modelo de detección de objetos) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), compatible con ONNX Runtime y OpenVINO |

## Arquitectura y entrenamiento

RF-DETR Base es un detector de objetos basado en transformer DETR desarrollado por Roboflow, descrito en el artículo "RF-DETR: Neural Architecture Search for Real-Time Detection Transformers" (arXiv:2511.09554, ICLR 2026). El modelo original se exporta en FP32 con la librería `rfdetr` 1.8.3 a una resolución de 560x560 píxeles, con entrada RGB normalizada con media y desviación estándar de ImageNet, y produce como salidas `dets` (1x300x4, cajas normalizadas en formato cxcywh) y `labels` (1x300x91 logits indexados por id de categoría COCO).

Sobre esa base, CoreEpoch aplicó su cuantizador Kenosis para generar una versión INT8 sin reentrenamiento. La calibración se realizó sobre 128 imágenes del conjunto COCO, y la evaluación posterior empleó 4.800 imágenes de val2017 (val2017 menos el pool de calibración de 200 imágenes, listado en `eval_images.json`). No se dispone de información sobre los datos de entrenamiento del modelo base original ni sobre técnicas de RLHF/DPO (no aplicables a un detector de objetos). El modelo resultante es un único fichero ONNX que puede cargarse directamente en ONNX Runtime (`CPUExecutionProvider`) o en OpenVINO (`compile_model(..., "CPU")`).

## Capacidades

- Detección de objetos en imágenes RGB a 560x560 píxeles, con salida de hasta 300 detecciones por imagen.
- Clasificación sobre las 91 categorías de COCO (80 clases efectivas más índices especiales de la taxonomía COCO).
- Ejecución en CPU sin GPU, optimizada para entornos de borde.
- Compatible con dos motores de ejecución diferentes a partir de un mismo fichero ONNX: ONNX Runtime y OpenVINO.
- Inferencia con cuantización INT8, reduciendo el tamaño del modelo a un tercio del original.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües (es un detector puro, no un modelo de lenguaje).
- No dispone de modo de razonamiento ni visión generativa.

## Casos de uso

- **Detección de objetos en dispositivos de borde sin GPU**: con 36,3 MB y 210 ms por imagen en 4 hilos con ONNX Runtime sobre un Intel Core i5-13420H, el modelo es viable en portátiles, mini-PCs o sistemas embebidos con CPU x86 y AVX-VNNI, sin necesidad de acelerador gráfico.
- **Pipelines de videovigilancia o análisis de imagen en tiempo casi real**: con OpenVINO y 4 hilos se alcanzan 112 ms por imagen (aproximadamente 8-9 FPS), suficiente para escenarios de análisis por muestreo o procesamiento por lotes en servidores sin GPU.
- **Procesamiento por lotes de imágenes en servidores CPU**: el modelo permite clasificar y localizar objetos en grandes volúmenes de imágenes sin incurrir en el coste energético o de alquiler de GPUs, gracias a la reducción de latencia frente al original.
- **Prototipado rápido con ONNX Runtime**: un desarrollador puede cargar un único fichero `.onnx` con `onnxruntime` y unos pocos pasos de preprocesamiento (redimensionado a 560x560, normalización ImageNet, transposición a NCHW) y obtener detecciones en cuestión de minutos.
- **Integración en aplicaciones de escritorio o móviles de escritorio**: el tamaño reducido y la compatibilidad con ONNX Runtime permiten empaquetar el detector dentro de aplicaciones locales sin depender de servicios en la nube.
- **Evaluación y benchmarking en entornos de investigación**: los scripts `run_detect.py` y `eval_coco.py` incluidos en el repositorio permiten reproducir las métricas de precisión (53,12 AP en ONNX Runtime, 53,05 AP en OpenVINO) y comparar el comportamiento de la versión cuantizada frente al modelo original.
- **Detección en escenarios con restricciones de memoria**: en entornos donde 115 MB de pesos FP32 son problemáticos (contenedores pequeños, dispositivos con RAM limitada), la versión INT8 de 36,3 MB permite desplegar el modelo dentro de presupuestos de memoria muy ajustados.

## Benchmarks y rendimiento

La model card proporciona resultados de precisión evaluados sobre COCO val2017 (AP50:95 con `pycocotools` sobre 4.800 imágenes) y de latencia sobre un Intel Core i5-13420H con AVX-VNNI (mediana de 60 ejecuciones alternas por imagen de 560x560).

**Precisión (COCO val2017, AP50:95):**

| Modelo | ONNX Runtime | OpenVINO | Tamaño |
|---|---:|---:|---:|
| Original | 53,32 AP | 53,32 AP | 115,1 MB |
| Kenosis (INT8) | 53,12 AP | 53,05 AP | 36,3 MB |

**Latencia por imagen (ms, menor es mejor):**

| Runtime | Modelo | 1 hilo | 4 hilos |
|---|---|---:|---:|
| ONNX Runtime | Original | 877 ms | 304 ms |
| ONNX Runtime | Kenosis | 520 ms | 210 ms |
| OpenVINO | Original | 746 ms | 215 ms |
| OpenVINO | Kenosis | 386 ms | 112 ms |

No se han publicado resultados de otros benchmarks (mAP por clase, latencia en GPU, comparativas con otros detectores) en la información disponible.

## Requisitos de hardware

- **VRAM**: el modelo está diseñado para ejecutarse en CPU; no requiere VRAM. Si se ejecutase sobre GPU mediante ONNX Runtime con CUDA/ROCm, la memoria necesaria sería pequeña dada la huella de 36,3 MB de pesos, pero no se proporcionan datos al respecto.
- **CPU**: el benchmark de referencia se realizó sobre un Intel Core i5-13420H con AVX-VNNI; se recomienda un procesador x86 con soporte AVX-VNNI o AVX2 para un rendimiento óptimo.
- **Hilos**: el rendimiento escala de 1 a 4 hilos aproximadamente entre 1,7x y 3,4x según el runtime (ONNX Runtime: 520 ms a 210 ms; OpenVINO: 386 ms a 112 ms).
- **GPU recomendadas**: no aplica; el modelo está optimizado para CPU. No hay datos de rendimiento en A100, H100 ni RTX 4090.
- **Consumer GPU**: no relevante; el modelo está pensado para CPU y no se han publicado benchmarks en GPU de consumo.
- **Opciones de despliegue**: ONNX Runtime (`CPUExecutionProvider`) y OpenVINO (`openvino.Core().compile_model(..., "CPU")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- **Latencia y throughput**: entre 112 ms (OpenVINO, 4 hilos) y 520 ms (ONNX Runtime, 1 hilo) por imagen de 560x560 en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Tamaño | Precisión COCO | Runtime CPU (4 hilos) | Licencia | Formato |
|---|---|---:|---:|---|---|
| RF-DETR Base original | 115,1 MB | 53,32 AP | 304 ms (ORT) / 215 ms (OV) | Apache-2.0 | ONNX (FP32) |
| RF-DETR Base Kenosis | 36,3 MB | 53,12 AP (ORT) / 53,05 AP (OV) | 210 ms (ORT) / 112 ms (OV) | Apache-2.0 | ONNX (INT8) |
| Otros detectores comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible en la información proporcionada es la del modelo frente al RF-DETR Base original, con el que comparte arquitectura y datos de evaluación. No se han publicado comparativas con otros detectores (YOLO, DETR, RT-DETR, etc.) en la información disponible.

## Limitaciones y advertencias

- **Precisión**: la cuantización INT8 introduce una pérdida pequeña pero medible de precisión (0,20 AP en ONNX Runtime y 0,27 AP en OpenVINO frente al original en COCO val2017). En subconjuntos o dominios alejados de COCO, la degradación podría ser mayor y no está cuantificada.
- **Dominio**: el modelo está entrenado y evaluado sobre COCO; no se ha evaluado su rendimiento en otros dominios (médico, satelital, industrial, etc.) aunque es aplicable el comportamiento esperado del modelo base.
- **Alucinación y falsos positivos**: como cualquier detector DETR, puede producir detecciones espurias en imágenes con objetos atípicos, oclusiones severas o baja resolución; siempre produce hasta 300 predicciones por imagen con sus logits, por lo que es responsabilidad del usuario aplicar umbrales de confianza adecuados.
- **Sesgos**: el conjunto COCO tiene sesgos conocidos en cuanto a distribución de clases, contextos culturales y balance demográfico; no se han publicado análisis específicos de sesgo para esta variante.
- **Idiomas**: no aplica; es un detector de objetos y no procesa texto.
- **Restricciones de licencia**: la licencia Apache-2.0 cubre el derivado de modelos de Core Epoch LLC, los scripts, el gráfico y la documentación. No otorga derechos sobre Kenosis, el cuantizador de Core Epoch LLC, que sigue siendo propietario. El modelo base RF-DETR de Roboflow es también Apache-2.0.
- **Integridad del fichero**: el fichero `rfdetr_base_560_int8_kenosis.onnx` tiene 36.320.485 bytes y SHA-256 `CBD0830B1083FA30D6FBE48359665E59849C8933B92F0B949FE73C38053E2A37`; se recomienda verificar este hash al descargar.
- **Caveats de producción**: no se han publicado benchmarks en GPU, en ARM ni en otros aceleradores (NPU, DSP, etc.); el soporte de AVX-VNNI es relevante para el rendimiento anunciado. La preprocesamiento (redimensionado a 560x560 con interpolación bilineal y normalización ImageNet) debe replicarse exactamente para obtener los resultados anunciados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CoreEpoch/rfdetr-base-int8-onnx
- Perfil de CoreEpoch en Hugging Face: https://huggingface.co/CoreEpoch
- Página del proyecto Kenosis: https://coreepoch.dev/kenosis/
- Repositorio de benchmarks de runtime: https://github.com/CoreEpoch/kenosis-runtime-benchmarks
- Repositorio RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
- Artículo RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Modelo base en Hugging Face: https://huggingface.co/Roboflow/rf-detr-base
- Contacto: contact@coreepoch.dev
