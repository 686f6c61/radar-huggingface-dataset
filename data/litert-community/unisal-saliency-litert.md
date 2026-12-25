# litert-community/UniSal-Saliency-LiteRT

## Resumen

UniSal-Saliency-LiteRT es una conversión a LiteRT del modelo UniSal de predicción de saliencia visual, publicado por la comunidad litert-community. El modelo genera un mapa de calor que indica qué zonas de una imagen atraen la mirada humana, resolviendo la tarea de image-segmentation de atención visual en dispositivos locales sin depender de la nube. Está construido sobre el modelo base rdroste/unisal y mantiene su arquitectura original de codificador MobileNetV2 con decodificador bilineal.

La relevancia de esta versión está en su despliegue completamente en GPU mediante el acelerador CompiledModel (ML Drift) de LiteRT, con los 158 nodos del grafo en residencia GPU. Con 3,71 millones de parámetros y 6,5 MB en fp16, el modelo está pensado para inferencia en el borde (Android, Raspberry Pi, navegador con WebGPU) con latencias de milisegundos y una correlación de 0,9998 respecto a la implementación original en PyTorch.

El pipeline toma una imagen RGB normalizada (1x3x256x256, NCHW, media y desviación de ImageNet) y devuelve un mapa de saliencia (1x1x256x256) donde los valores más altos indican mayor atención visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (codificador) + decodificador bilineal (saliency prediction) |
| Parametros totales | 3,71 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión de imagen fija, entrada 256x256) |
| Tipos de cuantizacion | fp16 |
| Idiomas soportados | no disponible (tarea visual, sin procesamiento de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (.tflite, LiteRT) |
| Tamano | 6,5 MB (fp16) |
| Modelo base | rdroste/unisal (relación: quantized) |
| Pipeline | image-segmentation |
| Backend de ejecucion | LiteRT CompiledModel (GPU / ML Drift, NPU, CPU XNNPACK, WebGPU) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de UniSal: un codificador MobileNetV2 que extrae representaciones visuales seguido de un decodificador bilineal que produce el mapa de saliencia a resolución 256x256. El modelo base se entrenó con datos de saliencia (dataset SALICON según la model card, con el dominio fijado en la ruta Bypass-RNN) y se distribuye como pesos cuantizados a fp16 para LiteRT.

La conversión a LiteRT aplicó tres correcciones numéricamente exactas para evitar operadores no soportados en el grafo: el submuestreo con stride `x[..., ::2, ::2]` se sustituyó por `F.avg_pool2d(x, 1, 2)` para evitar `GATHER_ND`; se hornearon los 16 mapas de prior gaussiano como constantes del grafo para eliminar `GATHER_ND` y `BROADCAST_TO`; y el relleno replicado de la convolución gaussiana 41x41 se cambió por padding a cero. El resultado es un grafo sin operadores prohibidos, con dimensionalidad máxima ≤4D y correlación 1,0 entre TFLite y PyTorch (0,9998 en dispositivo).

El suavizado gaussiano 41x41 se mantiene porque suprime artefactos en bordes, no es cosmético. La ruta de imagen estática usa Bypass-RNN con el dominio SALICON fijado; el log-softmax espacial y la normalización se ejecutan en la aplicación.

## Capacidades

- Predicción de saliencia visual: genera un mapa de calor que indica las regiones de mayor atención humana en una imagen.
- Segmentación por atención: aunque la saliencia no es una máscara binaria, la salida se interpreta como segmentation map (pipeline image-segmentation).
- Inferencia completamente en GPU en Android mediante CompiledModel (ML Drift), con los 158 nodos del grafo en GPU.
- Despliegue en NPU (Hexagon v81) y en CPU (XNNPACK en Raspberry Pi 5) además de WebGPU en navegador.
- Ejecución on-device sin conexión a la nube ni envío de imágenes fuera del dispositivo.
- Capacidades multilingües: no disponible (modelo puramente visual).
- Tool calling / function calling / agentes: no disponible; no es un modelo generativo de texto.

## Casos de uso

- Recorte automático inteligente en galerías y aplicaciones de fotografía: el modelo genera el mapa de calor de atención en 3,66 ms en GPU de móvil, lo que permite calcular el centro de interés y recortar la imagen en tiempo real durante la edición.
- Diseño de interfaces y publicidad: los equipos de UX pueden predecir qué zonas de un banner o pantalla atraen la mirada antes de desarrollo, usando la salida 256x256 como guía de jerarquía visual.
- Compresión de imágenes basada en interés: priorizar calidad de codificación en las regiones de alta saliencia y reducirla en las de baja atención, aprovechando la inferencia en 6,5 MB y milisegundos en el dispositivo.
- Accesibilidad y control por mirada: integración en aplicaciones Android que necesitan datos de atención visual para dirigir foco o simplificar interfaces para usuarios con dificultades motoras.
- Análisis de contenido en dispositivos de borde: procesamiento batch en Raspberry Pi 5 (102 ms por imagen en CPU con 4 hilos) para etiquetar o priorizar grandes archivos fotográficos sin subir datos a servidores.
- Aplicaciones de navegador con WebGPU: análisis de imágenes en cliente dentro de aplicaciones web (Chromium 151 con LiteRT.js 2.5.3, 3,40 ms p50 en M4 Max), útil en herramientas de edición colaborativa sin backend de visión.
- Verificación de pipelines de visión en móvil: usar la correlación 0,9998 frente a PyTorch para validar conversiones de modelos y controlar regresiones numéricas en CI.

## Benchmarks y rendimiento

Sección basada en mediciones en dispositivo del autor. No hay datos de benchmarks académicos (MMLU, HumanEval, etc.); el modelo no es un LLM.

Latencia por plataforma (mediana p50):

| Plataforma | Runtime / Backend | Tiempo p50 | Notas |
|---|---|---|---|
| Galaxy S26 (Snapdragon 8 Elite Gen 5) | LiteRT 2.2.0 · GPU (ML Drift) | 3,66 ms | 158/158 nodos en GPU |
| Galaxy S26 | LiteRT 2.2.0 · NPU (QNN/HTP) | 21,1 ms | 5,77x más lento que GPU; carga 103 ms |
| Raspberry Pi 5 (8 GB) | LiteRT 2.2.0.dev20260804 · CPU/XNNPACK, 4 hilos | 102 ms | — |
| Navegador, Chromium 151 en M4 Max | LiteRT.js 2.5.3 · WebGPU | 3,40 ms | Salida coincide con CPU |
| Pixel 8a (Tensor G3, Android 16) | LiteRT CompiledModel (LITERT_CL) · GPU | no disponible (runs verificados) | 158/158 nodos en GPU |
| Pixel 8a | TfLiteGpuDelegateV2 (OpenCL) | no disponible (runs verificados) | Delegate clásico más lento que LITERT_CL |

Comparativa GPU vs NPU (Galaxy S26, Hexagon v81, LiteRT CompiledModel 2.2.0, 5 warm-ups + 50 ejecuciones, estado térmico NONE, headroom 0,76):

| Backend | Inferencia mediana / mínima | Carga |
|---|---|---|
| NPU (Hexagon v81) | 21,12 ms / 20,65 ms | 103 ms |
| GPU (Adreno) | 3,66 ms / 3,46 ms | 2136 ms |

La compilación JIT inicial en NPU tardó 937 ms. En Pixel 8a con CPU XNNPACK el grafo fp16 no se delega (`failed to delegate DEPTHWISE_CONV_2D`), por lo que no hay número de CPU utilizable en ese dispositivo. La correlación dispositivo-vs-PyTorch es 0,9998.

## Requisitos de hardware

- VRAM/tamaño en memoria: 6,5 MB de pesos fp16; cabe en cualquier GPU moderna, incluida la de un móvil y la memoria compartida de Raspberry Pi 5.
- GPU de móvil: Adreno (Galaxy S26, Snapdragon 8 Elite Gen 5) y Tensor G3 (Pixel 8a) verificadas con 158/158 nodos en GPU.
- Aceleradores especializados: NPU Hexagon v81 soportada mediante compilación JIT en dispositivo; alternativa de mayor latencia (21,1 ms) que la GPU.
- GPU de escritorio: no se han publicado mediciones específicas; el modelo es lo bastante pequeño para cualquier GPU consumer. La única referencia de escritorio es WebGPU en M4 Max (3,40 ms).
- CPU: Raspberry Pi 5 con XNNPACK a 4 hilos funciona a 102 ms por imagen.
- Cabe en GPU consumer: sí, con amplio margen; no se requiere GPU de datacenter.
- Opciones de despliegue: LiteRT CompiledModel (Android, GPU ML Drift), LiteRT.js con WebGPU (navegador), TFLite benchmark_model (CPU XNNPACK o TfLiteGpuDelegateV2), intérprete ai_edge_litert en Python para verificación de escritorio.
- Latencia y throughput: 3,40–3,66 ms p50 en GPU de móvil y navegador; 102 ms p50 en Raspberry Pi 5; no se dispone de throughput medido en imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| UniSal-Saliency-LiteRT | 3,71 M | Imagen 256x256 | TFLite / LiteRT (fp16) | Apache 2.0 | Disponible en Hugging Face; 741 descargas |
| UniSal (rdroste/unisal, original) | 3,71 M | Imagen 256x256 | PyTorch | no disponible | Modelo base de esta conversión |
| Otros predictores de saliencia on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la información proporcionada datos de otros modelos de saliencia comparables con specs detalladas. La ventaja diferencial documentada de esta versión frente al original es el despliegue nativo en dispositivo (GPU/NPU/navegador) con correlación 0,9998 y latencias de milisegundos.

## Limitaciones y advertencias

- Es un modelo de saliencia visual, no un generador de texto ni un segmentador semántico; el pipeline image-segmentation no debe interpretarse como segmentación por clases.
- La ruta estática está fijada al dominio SALICON con Bypass-RNN; el comportamiento fuera de ese dominio no está documentado.
- La salida es un mapa 256x256 sin normalización integrada: la model card indica que el log-softmax espacial y la normalización se ejecutan en la aplicación cliente, por lo que es responsabilidad del integrador implementarlos.
- El preprocesado es estricto: center-crop, redimensionado a 256x256, división por 255 con media/desviación de ImageNet y layout NCHW. Desviaciones alteran la salida.
- En CPU XNNPACK sobre Pixel 8a el grafo fp16 no se delega y falla la asignación de tensores; no hay ruta CPU utilizable en ese dispositivo.
- La carga en GPU es lenta en comparación con la inferencia (2136 ms frente a 3,66 ms) y la carga en NPU incluye compilación JIT en el primer uso (937 ms).
- Sesgos: no disponible; no se documentan sesgos conocidos del modelo de saliencia. En producción, la saliencia refleja patrones de atención del conjunto de entrenamiento y puede no representar a todos los usuarios o culturas.
- Riesgo de alucinación: no aplicable en el sentido habitual; el riesgo es que la predicción de atención sea imprecisa en imágenes fuera de distribución.
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución; mantener el aviso de licencia y los cambios realizados.
- No se ofrecen garantías de rendimiento en dispositivos distintos de los medidos; cada plataforma debería verificar la residencia de nodos en el acelerador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/UniSal-Saliency-LiteRT
- Modelo base UniSal: https://github.com/rdroste/unisal
- Repositorio de la ficha de rendimiento (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/unisal-saliency/CARD.md
- Guía de despliegue en NPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Guía de despliegue en GPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Herramienta de medición LiteRT benchmark_model: https://ai.google.dev/edge/litert/models/measurement
