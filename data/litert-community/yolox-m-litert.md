# litert-community/yolox-m-litert

## Resumen

YOLOX-M LiteRT es la conversión a LiteRT (el runtime on-device de Google, antes TensorFlow Lite) del detector de objetos YOLOX-M original de Megvii, entrenado sobre COCO 2017. El paquete lo mantiene la comunidad `litert-community` y redistribuye los pesos oficiales de Megvii sin cambios, reescribiendo únicamente el grafo de operaciones para que sea "GPU-clean" en el compilador de LiteRT.

El modelo es una CNN pura con talla de entrada fija de 640×640 y salida cruda de 8400×85 (4 coordenadas de caja, 1 score de objeto y 80 clases COCO), cuantizada en FP16 con un tamaño de 51 MB. Su relevancia radica en que permite ejecutar detección en tiempo real en dispositivos Android con aceleración GPU (y NPU Hexagon en Snapdragon) sin fallback a CPU, algo que el stem Focus original de YOLOX impedía por su lowering a `GATHER_ND`.

La ficha se publica a 25 de diciembre de 2026; el repositorio tiene 344 descargas y 1 like, y la última actualización de la model card es del 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (YOLOX-M, Megvii) con stem Focus plegado en una conv 6×6 stride-2; sin operadores GATHER/GATHER_ND/TopK/Cast |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 (pesos); no se listan variantes INT8 |
| Idiomas soportados | no disponible (modelo de deteccion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT `.tflite` (ejecutable via `CompiledModel` en Android y `ai_edge_litert.interpreter` en Python) |

## Arquitectura y entrenamiento

YOLOX-M es un detector anchor-free de una sola etapa. El repositorio mantiene la arquitectura original de Megvii, pero reescribe el grafo de operaciones para eliminar las operaciones no soportadas por el GPU delegate de LiteRT: el stem Focus (slicing space-to-depth con stride 2) se sustituye por una convolución 6×6 con stride 2 numéricamente exacta, y las activaciones SiLU se expresan como LOGISTIC+MUL. El resultado es un grafo sin tensores de más de 4 dimensiones y con residencia completa en `LITERT_CL` (verificada en un Pixel 8a, sin fallback a CPU), con correlación ≥ 0,999 frente a la referencia CPU/PyTorch.

El entrenamiento es el oficial de Megvii sobre COCO 2017 (train2017), un dataset académico público de detección con 80 categorías. Los pesos no se modificaron durante la conversión; solo cambió la representación del grafo. No se indica el número de tokens (no aplica) ni procesos de RLHF/DPO (no aplica a un detector). La decodificación de cajas (grid + exp) y el NMS se mantienen en el host para preservar la compatibilidad con la GPU.

## Capacidades

- Detección de objetos en imágenes: 80 clases COCO, con salida de clases, scores y cajas en unidades de grid.
- Ejecución on-device en Android mediante `CompiledModel` con acelerador GPU (`Accelerator.GPU`) y, según las mediciones del autor, también en NPU Hexagon v81.
- Inferencia en escritorio vía `ai_edge_litert.interpreter` (Python) para validación.
- Entrada fija de 640×640 en NHWC, con letterbox a gris 114 como preprocesado.
- Operaciones puras de CNN, sin atención ni mecanismos de contexto; no dispone de tool calling, agentes, capacidades multilingües ni modo de razonamiento.
- Capacidad técnica destacable: gráfico GPU-clean con cero operaciones prohibidas por el delegate.

## Casos de uso

- Detección en tiempo real en apps Android: integrar el `.tflite` en una app Kotlin con `CompiledModel` y `Accelerator.GPU`; el modelo está verificado para ejecutarse íntegramente en GPU en un Pixel 8a, lo que evita el coste de sincronización CPU-GPU.
- Fotografía y visión por computador en móvil: usar YOLOX-M para etiquetado previo en aplicaciones de cámara o galería, con el pipeline de letterbox y NMS del ejemplo Python adaptado al host.
- Sistemas de conteo y seguimiento en dispositivos de borde: al ser una CNN ligera de 51 MB en FP16 y ejecutarse en NPU Hexagon a 5,25 ms por inferencia, encaja en flujos de conteo de personas u objetos en videovigilancia de bajo consumo.
- Prototipado de detección en Android sin servidor: usar la app de ejemplo de `litert-samples` (compiled_model_api/object_detection) como base para validar detecciones antes de integrar el modelo en una aplicación real.
- Validación y benchmarking de delegates de LiteRT: emplear el modelo como caso de prueba de residencia completa en GPU (`LITERT_CL`) y de rendimiento comparado GPU frente a NPU en distintos SoCs.
- Aplicaciones de accesibilidad o robótica educativa: detección de objetos COCO (sillas, personas, vehículos) en dispositivos de bajo coste, usando la salida cruda combinada con el decodificador de referencia incluido en la model card.

## Benchmarks y rendimiento

El autor reporta un AP de 46,9 en COCO val2017 (referencia FP32). No se han publicado tablas de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo). En el apartado de rendimiento se reportan las siguientes mediciones en Pixel 8a (Tensor G3, Android 16):

| Runtime | Backend | Grafo en GPU |
|---|---|---|
| TFLite `benchmark_model` (`TfLiteGpuDelegateV2`) | GPU (OpenCL) | 465 / 465 |
| TFLite `benchmark_model` | CPU (XNNPACK, 4 hilos) | no disponible |

Mediciones en Snapdragon (Hexagon v81, JIT on-device) frente a GPU Adreno:

| Backend | Compilado | Inferencia (mediana / mín.) | Carga |
|---|---|---:|---:|
| NPU (Hexagon v81) | JIT on-device | 5,25 ms / 5,20 ms | 122 ms |
| GPU (Adreno) | no disponible | 20,37 ms / 20,05 ms | 982 ms |

El autor indica que la NPU es 3,88× más rápida que la GPU en inferencia (5,25 ms frente a 20,37 ms) y carga 8,03× más rápido (122 ms frente a 982 ms). No se reportan cifras de throughput (FPS) ni latencias en hardware de escritorio.

## Requisitos de hardware

- Tamaño del modelo: 51 MB en FP16, lo que permite desplegarlo en dispositivos con poca memoria (repo de 0,1 GB).
- Android: `CompiledModel` con `Accelerator.GPU` (LiteRT) y NPU Hexagon en dispositivos Snapdragon con v81; verificado en Pixel 8a (Tensor G3).
- Escritorio: funciona con el intérprete de LiteRT en Python, sin requisitos de GPU específicos indicados.
- No se especifican GPUs concretas de escritorio (A100, H100, RTX 4090) porque el objetivo es on-device; el modelo cabe en cualquier smartphone moderno con delegate GPU.
- Opciones de despliegue: LiteRT (`CompiledModel` en Android, `ai_edge_litert.interpreter` en Python) y el TFLite `benchmark_model` para mediciones. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 5,25 ms en NPU Hexagon v81 y 20,37 ms en GPU Adreno; no hay datos de latencia en Pixel 8a GPU más allá de la residencia completa en `LITERT_CL`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOX-M LiteRT (este) | no disponible (51 MB FP16) | no aplica | AP 46,9 COCO val2017; 5,25 ms en NPU Hexagon | Apache-2.0 | Hugging Face, repo `litert-community/yolox-m-litert` |
| YOLOX-M original (Megvii, PyTorch) | misma arquitectura, no se detalla | no aplica | AP 46,9 COCO (referencia) | Apache-2.0 | Repositorio oficial de Megvii (no se incluye enlace en la información) |
| YOLOX-S / YOLOX-L | no disponible | no aplica | no disponible | Apache-2.0 | no disponible en la información |
| LiteRT-SSD / EfficientDet-Lite | no disponible | no aplica | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada comparativas con otros detectores convertidos a LiteRT (por ejemplo, variantes SSD o EfficientDet-Lite); los únicos datos comparables son con el YOLOX-M original de Megvii, de pesos idénticos salvo el reautorado del grafo.

## Limitaciones y advertencias

- Riesgo de alucinación en el sentido de detecciones espurias o falsos positivos: el umbral de confianza y el NMS se aplican en el host, por lo que un umbral mal ajustado degrada la precisión percibida.
- Entrada fija de 640×640 con letterbox; no admite tamaños dinámicos sin recompilar el grafo.
- Salida cruda sin decodificar: si el desarrollador no implementa la decodificación de cajas (grid + exp) y el NMS per-class, las detecciones no son utilizables.
- Dataset COCO 2017: las 80 clases están sesgadas hacia objetos comunes en fotografía natural; el modelo no está pensado para dominios específicos (médico, aéreo, documentos).
- COCO incluye personas como categoría; el modelo solo emite id de clase y caja, sin identidades ni atributos personales, según la model card. Aun así, conviene revisar el uso en contextos con datos personales.
- No se dispone de variantes cuantizadas a INT8 ni de documentación sobre rendimiento en CPU de escritorio; el foco es on-device con GPU/NPU.
- Licencia Apache-2.0: permite uso comercial con atribución; no se indican restricciones adicionales.
- Los resultados de rendimiento están medidos en un Pixel 8a y en un SoC Snapdragon (texto de la model card truncado antes de completar la medición); no extrapolar a otros dispositivos sin validar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/yolox-m-litert
- App de ejemplo y script de conversión (`litert-samples`, compiled_model_api/object_detection): https://github.com/google-ai-edge/litert-samples
- Medición de LiteRT 2.2.0 en Galaxy S26 (resultados de benchmark referenciados): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Herramienta de medición LiteRT (`benchmark_model`): https://ai.google.dev/edge/litert/models/measurement
- No se han proporcionado más enlaces (paper de YOLOX, repo de Megvii, blog de litert_torch) en la información disponible.
