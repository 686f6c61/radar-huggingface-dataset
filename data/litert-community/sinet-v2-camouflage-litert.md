# litert-community/SINet-V2-Camouflage-LiteRT

## Resumen

SINet-V2-Camouflage-LiteRT es una conversión a LiteRT (TFLite) de SINet-V2, un modelo de segmentación de objetos camuflados publicado originalmente por GewelsJI (TPAMI 2022). El modelo detecta y segmenta objetos que se funden con su fondo —animales ocultos, objetos camuflados, defectos o pólipos en imagen médica— donde la segmentación convencional falla. El paquete lo distribuye la organización comunitaria `litert-community` y está pensado para inferencia totalmente en dispositivo (Android, Raspberry Pi, navegador).

La arquitectura es una CNN pura: backbone Res2Net-50 con decodificador de conexiones vecinas y atención group-reversal. El repo pesa unos 100 MB y el fichero de pesos es fp16, sin cuantización int8 necesaria para ejecutar en NPU Hexagon. La entrada es NCHW `[1, 3, 352, 352]` en RGB con normalización ImageNet y la salida es un mapa sigmoide `[1, 1, 352, 352]` donde los valores altos indican objeto camuflado.

Su relevancia reside en el despliegue: es una de las pocas conversiones de SINet-V2 que corre íntegramente en el delegado GPU de LiteRT `CompiledModel` (2447/2447 nodos, una sola partición) y también en NPU Qualcomm Hexagon con compilación en dispositivo, alcanzando 3,11 ms medianos en un Snapdragon 8 Elite Gen 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pura: Res2Net-50 + decodificador de conexiones vecinas + group-reversal attention |
| Parametros totales | no disponible (el repo ocupa 100 MB, pesos fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija `[1, 3, 352, 352]` NCHW) |
| Tipos de cuantizacion | fp16 (fichero publicado); no requiere int8 para NPU Hexagon |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`), exportado con litert-torch (`build_sinet.py`) |
| Entrada | Tensor `[1, 3, 352, 352]` NCHW, RGB, normalización ImageNet (mean `[0.485, 0.456, 0.406]`, std `[0.229, 0.224, 0.225]`) |
| Salida | Tensor `[1, 1, 352, 352]`, mapa sigmoide; valor alto = objeto camuflado |
| Librería | litert |
| Tarea (pipeline) | image-segmentation |

## Arquitectura y entrenamiento

SINet-V2 es una red convolucional pura. El backbone Res2Net-50 extrae características multiescala con conexiones residuales jerárquicas; el decodificador de conexiones vecinas agrega información entre niveles y la atención group-reversal invierte grupos de canales para forzar al modelo a mirar el fondo además del objeto, algo clave cuando primer plano y fondo comparten textura y color. Los pesos proceden del entrenamiento original sobre COD10K, con licencia Apache-2.0.

La conversión a LiteRT exigió dos parches para que todo el grafo quedase en el delegado GPU: ZeroPadMaxPool para el stem de Res2Net (PADV2 con `-inf`) y cambio de `align_corners=True` a `False` en los upsampling bilineales. El resultado son 2447 de 2447 nodos en GPU en una única partición, con correlación 0,994 en dispositivo y 0,997 frente a PyTorch en CPU. No hay datos publicados sobre número de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF/DPO (no aplica al ser un modelo de segmentación).

## Capacidades

- Segmentación de objetos camuflados o enmascarados por el fondo (camouflaged object detection).
- Detección de objetos ocultos u ocultados (concealed object detection).
- Segmentación médica de tipo pólipo o defecto, heredada del dominio COD10K.
- Salida como mapa de probabilidad por píxel (sigmoide 0..1), apto para umbralizado y overlay.
- Ejecución completamente en dispositivo: GPU de LiteRT `CompiledModel` sin fallback a CPU.
- Ejecución en NPU Qualcomm Hexagon (v73/v75/v79/v81 según SoC) con compilación en dispositivo y caché.
- Ejecución en navegador con LiteRT.js y WebGPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Inspección visual agrícola: detectar plagas o frutos camuflados entre el follaje en capturas de dron o móvil; el modelo responde en milisegundos en GPU/NPU, lo que permite procesar frames en tiempo real a bordo.
- Búsqueda y rescate: localizar personas o animales ocultos tras vegetación o escombros usando un móvil Android con la API LiteRT, con 13,1 ms p50 en WebGPU de un portátil M4 Max o 3,11 ms en NPU de un Galaxy S26.
- Seguridad y control de accesos: detección de objetos ocultos o introducidos en prendas y equipaje en un dispositivo empotrado (Raspberry Pi 5 con CPU/XNNPACK, 275 ms p50 por inferencia).
- Diagnóstico asistido en imagen médica: segmentación de pólipos o lesiones poco contrastadas con el tejido circundante, como primer filtro en quirófano o en revisión offline.
- Control de calidad industrial: detección de defectos superficiales camuflados con la textura del material en líneas de producción, ejecutando el `.tflite` sobre GPU Adreno o NPU Hexagon.
- Aplicaciones de realidad aumentada: superponer el mapa de segmentación sobre el feed de cámara en Android con `CompiledModel` GPU, dada la baja latencia (12,53 ms en Adreno) y la carga rápida en NPU cacheada (135 ms).
- Automatización de visión en navegador: demos o herramientas web sin backend usando LiteRT.js y WebGPU, aceptando la diferencia numérica frente a CPU (diff relativo máximo 1,2).

## Benchmarks y rendimiento

Mediciones publicadas en la model card (no hay benchmarks de precisión tipo mAP, IoU o F-measure):

| Plataforma | Runtime / backend | Inferencia | Carga | Notas |
|---|---|---|---|---|
| Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81) | LiteRT `CompiledModel` NPU, primera ejecución | 3,13 ms mediana / 3,04 ms min | 7358 ms | Compilación en dispositivo |
| Galaxy S26 | LiteRT `CompiledModel` NPU, cacheada | 3,11 ms mediana / 3,05 ms min | 135 ms | 4,0x más rápida que GPU |
| Galaxy S26 | LiteRT `CompiledModel` GPU (Adreno) | 12,53 ms mediana / 12,28 ms min | 1268 ms | Recompila shaders cada carga |
| Pixel 8a (Tensor G3, Android 16) | TFLite `benchmark_model` GPU (OpenCL, `TfLiteGpuDelegateV2`) | no disponible | no disponible | 471/471 nodos en GPU |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU/XNNPACK, 4 hilos | 275 ms p50 | no disponible | Fecha: 2026-08-31 |
| Navegador Chromium 151 sobre M4 Max | LiteRT.js 2.5.3, WebGPU | 13,1 ms p50 | no disponible | Salida difiere de CPU (max rel diff 1,2) |

Correlación de la conversión: 0,994 en dispositivo y 0,997 frente a PyTorch en CPU.

## Requisitos de hardware

- Memoria: el fichero de pesos ocupa unos 100 MB en fp16; el presupuesto de memoria en inferencia es del orden de cientos de MB, no disponible como cifra exacta.
- GPU de consumo: cualquier Android con OpenCL/Adreno, o GPU de escritorio vía LiteRT.js WebGPU (medido en Apple M4 Max a 13,1 ms p50).
- NPU: Qualcomm Hexagon v73 (SM8550), v75 (SM8650), v79 (SM8750) y v81 (SM8850). Requiere copiar `libLiteRtDispatch_Qualcomm.so`, `libLiteRtCompilerPlugin_Qualcomm.so` (release `litert_npu_runtime_libraries_jit.zip` de google-ai-edge/LiteRT) y las librerías QAIRT de Qualcomm (`libQnnHtp.so`, `libQnnSystem.so`, `libQnnHtpV81Stub.so`, `libQnnHtpV81Skel.so`, `libQnnHtpPrepare.so`, `libQnnIr.so`, `libQnnSaver.so`, más stub/skel según la versión Hexagon). Ninguna de estas librerías se distribuye en el repo.
- Dispositivos sin acelerador: Raspberry Pi 5 funciona en CPU/XNNPACK a 275 ms p50, suficiente para uso no interactivo.
- Opciones de despliegue: LiteRT `CompiledModel` (Kotlin, Android, aceleradores GPU o NPU), `ai-edge-litert` en Python con `Interpreter`, LiteRT.js en navegador, y TFLite `benchmark_model` para medición con `TfLiteGpuDelegateV2` (OpenCL).
- Latencia y throughput: 3,11 ms por inferencia en NPU Hexagon cacheada, 12,53 ms en Adreno, 13,1 ms en WebGPU y 275 ms en CPU de Raspberry Pi 5. El throughput no se publica de forma explícita; a partir de las latencias, en NPU rondaría 300 inferencias por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SINet-V2-Camouflage-LiteRT (este) | no disponible (~100 MB, fp16) | Entrada fija 352x352; mapa sigmoide | 3,11 ms NPU Hexagon; 12,53 ms Adreno; 275 ms CPU RPi 5 | Apache-2.0 | Hugging Face (litert-community) |
| SINet-V2 original (GewelsJI, PyTorch) | no disponible | Entrada a 352x352 en PyTorch | Correlación 0,997 frente a esta conversión en CPU; velocidad de referencia no disponible | Apache-2.0 | GitHub (GewelsJI/SINet-V2) |
| Otros detectores de objetos camuflados (p. ej. variantes de segmentación COD10K) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación exhaustiva con modelos de la misma tarea no está disponible en la información proporcionada; no se han incluido cifras de precisión (mAP, IoU, F-measure) para ninguno de los modelos.

## Limitaciones y advertencias

- No se publican métricas de fidelidad de segmentación (IoU, F-measure, mAP) en la información disponible; la validación se limita a correlaciones de conversión (0,994 dispositivo, 0,997 PyTorch) y latencias.
- La entrada está fijada a 352x352 NCHW con normalización ImageNet; recortes y reescalados manuales degradan la precisión si no se siguen esas convenciones.
- La salida en WebGPU difiere de la de CPU (max rel diff 1,2), por lo que el umbral de binarización debe calibrarse por backend.
- Para ejecutar en NPU son imprescindibles las librerías de dispatcher y plugin de Google y las librerías QAIRT de Qualcomm, que no están incluidas en el repo; sin `CompilerPluginLibraryDir` configurado, el modelo cae silenciosamente a CPU.
- La versión de Hexagon debe coincidir con el SoC (v73/v75/v79/v81); un runtime incorrecto puede fallar la compilación en dispositivo.
- La primera ejecución en NPU paga una compilación de 7358 ms; la caché debe persistir para aprovechar los 135 ms de carga.
- Entrenado sobre COD10K y aplicado a detección de camuflaje o defectos; el dominio es estrecho y no está garantizado su comportamiento en escenas de otro tipo.
- No es un modelo de lenguaje: no responde a instrucciones, no tiene capacidades multilingües, tool calling ni razonamiento multi-paso.
- Licencia Apache-2.0 en el repo y en los pesos originales: permite uso comercial; los pesos originales de SINet-V2 mantienen su propia licencia Apache-2.0.
- No se indican sesgos conocidos ni observaciones de sesgo del modelo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/SINet-V2-Camouflage-LiteRT
- Ficha de `edge-compat` con la medición: https://github.com/john-rocky/edge-compat/blob/main/cards/sinet-v2-camouflage/CARD.md
- SINet-V2 original (PyTorch, GewelsJI): https://github.com/GewelsJI/SINet-V2
- LiteRT (google-ai-edge/LiteRT), assets `litert_npu_runtime_libraries_jit.zip`: https://github.com/google-ai-edge/LiteRT/releases
- Herramienta TFLite `benchmark_model`: https://ai.google.dev/edge/litert/models/measurement
