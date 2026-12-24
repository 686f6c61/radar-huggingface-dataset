# litert-community/3DDFA-V2-LiteRT

## Resumen

3DDFA-V2-LiteRT es la reimplementación para LiteRT del modelo 3DDFA_V2 (Guo et al., ECCV 2020), desarrollada por la comunidad litert-community a partir del repositorio original cleardusk/3DDFA_V2. Su tarea es el ajuste de un modelo de cara morfable 3D (3DMM) sobre una imagen: predice 62 parámetros (pose, 40 de forma, 10 de expresión) y, mediante las bases BFM en el host, reconstruye 68 landmarks faciales en 3D y una malla densa.

La pieza distribuida es un único grafo `tddfa_mb1_fp16.tflite` con un backbone MobileNetV1 que recibe un recorte de cara de 120×120 píxeles en BGR y devuelve los 62 parámetros normalizados. El repo acompaña el grafo con ficheros binarios de bases y estadísticas de desnormalización. Es relevante porque demuestra inferencia sub-milisegundo a 2 cifras de milisegundo en dispositivos móviles y Raspberry Pi, con salida verificada frente a PyTorch (correlación 0,999999 en los 62 parámetros y 0,02 px de error en los landmarks reconstruidos).

No es un modelo de lenguaje: no genera texto, no tiene contexto conversacional y no soporta tool calling. Es un modelo de visión para detección de puntos clave faciales en 3D orientado a ejecución on-device.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV1 como regresor de parámetros 3DMM; reconstrucción de 68 landmarks y malla densa mediante bases BFM en host |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija [1, 3, 120, 120]) |
| Tipos de cuantizacion | fp16 |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | TFLite (`tddfa_mb1_fp16.tflite`) más ficheros binarios `.bin` con bases y estadísticas float32 |

## Arquitectura y entrenamiento

El modelo sigue el diseño de 3DDFA_V2: un backbone MobileNetV1 regresa 62 parámetros del 3DMM a partir de un recorte facial de 120×120 en BGR con normalización `(x − 127.5) / 128`. Los parámetros cubren 12 valores de pose (matriz de rotación y traslación), 40 coeficientes de forma y 10 coeficientes de expresión. En el host se aplica la desnormalización (`·std + mean`) y se reconstruyen los vértices como combinación lineal de las bases `u_base`, `w_shp_base` (204×40) y `w_exp_base` (204×10), aplicando después la transformación de similitud del ROI para obtener los 68 landmarks en coordenadas de imagen.

El grafo se exporta en fp16 para LiteRT/TFLite y se ejecuta principalmente en la GPU mediante `CompiledModel` (backend `LITERT_CL`). No se detallan en la model card el número de tokens (no aplica), la composición del dataset de entrenamiento, ni si hubo etapas de refinamiento con RLHF/DPO. El entrenamiento original corresponde al paper de ECCV 2020 sobre 3DDFA_V2 y no se documenta en esta ficha.

## Capacidades

- Predicción de 62 parámetros 3DMM: pose (matriz 3×4), 40 coeficientes de forma y 10 de expresión.
- Reconstrucción de 68 landmarks faciales en 3D a partir de las bases BFM.
- Generación de malla facial densa (vértices en orden intercalado x,y,z).
- Ejecución on-device en formato LiteRT/TFLite con soporte de GPU (OpenCL/WebGPU) y CPU (XNNPACK).
- Verificación numérica frente a la implementación de referencia en PyTorch: correlación 0,999999 en los 62 parámetros y concordancia de 0,02 px en los landmarks reconstruidos.
- No soporta tool calling, function calling, generación de texto, razonamiento, visión general, ni capacidades multilingües o de agentes.

## Casos de uso

- **Filtros de RA y superposición de mallas faciales**: dado un fotograma, se obtiene la pose de la cara y los 68 landmarks para alinear gafas, maquillaje virtual o máscaras 3D en tiempo real gracias a latencias de ~0,5–3,5 ms por inferencia.
- **Autenticación y control de acceso con liveness 3D**: la pose recuperada permite detectar orientación de la cabeza y verificar que el usuario no está presentando una foto plana.
- **Análisis de expresiones faciales en investigación de UX**: los 10 coeficientes de expresión permiten medir cambios de sonrisa o ceño en estudios con usuarios, sin salir del dispositivo.
- **Retoque fotográfico y edición por landmarks**: aplicaciones de belleza usan los 68 puntos para aplicar suavizado de piel, cambio de forma facial o recolocación de ojos y boca con precisión de píxel.
- **Animación de avatares 3D en tiempo real**: la descomposición pose + expresión se mapea a un rig facial en clientes móviles o navegadores (Chromium 151 con WebGPU midió 1,25 ms p50).
- **Pruebas de accesorios en comercio electrónico**: la estimación de la malla densa permite renderizar gafas o sombreros sobre la cara capturada con la cámara del usuario.
- **Detección de landmarks en dispositivos de borde**: en Raspberry Pi 5 con XNNPACK a 4 hilos, 3,54 ms p50 y 138 MB de memoria pico por inferencia, apto para cámaras IP o sistemas embebidos.

## Benchmarks y rendimiento

Las mediciones publicadas corresponden a inferencia y carga, no a benchmarks de accuracy. Las métricas de accuracy reportadas son comparativas frente a PyTorch (correlación 0,999999 en los 62 parámetros y error de 0,02 px en los landmarks en Pixel 8a).

| Plataforma | Backend | Resultado | Notas |
|---|---|---|---|
| Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81, Android 16) | NPU (Hexagon v81) | 0,515 ms mediana / 0,497 ms mínimo; carga 102 ms | Compilado AOT para SM8850 con QAIRT 2.47.0 |
| Galaxy S26 (Adreno) | GPU | 0,619 ms mediana / 0,506 ms mínimo; carga 422 ms | LiteRT `CompiledModel` 2.2.0, N=50, sin throttling (headroom 0,67) |
| Raspberry Pi 5 Modelo B Rev 1.1 (8 GB, Raspberry Pi OS 64-bit) | CPU (XNNPACK, 4 hilos) | 3,54 ms mediana; spread 3,44–4,45 ms; 849 ejecuciones; memoria pico 138 MB | `benchmark_model` de litert-cli-nightly 0.2.0.dev20260805 |
| Navegador (Chromium 151 sobre M4 Max) | LiteRT.js 2.5.3 + WebGPU | 1,25 ms p50 | Salida coincide con CPU |
| Pixel 8a (Tensor G3, Android 16) | TFLite GPU delegate (OpenCL) | Ejecuta los 62/62 nodos en GPU | XNNPACK rechazó el grafo fp16 |

Relativo entre backends en el mismo Galaxy S26: el NPU es 1,20× más rápido que la GPU (0,515 vs 0,619 ms) y carga 4,15× más rápido (102 vs 422 ms).

No se han publicado resultados de benchmarks de accuracy (p. ej. NME sobre 300W-LP o AFLW2000-3D) en la información disponible.

## Requisitos de hardware

- **VRAM / memoria**: memoria pico medida de 138 MB en CPU (Raspberry Pi 5). No hay cifra de VRAM para GPU móvil publicada; por el tamaño del backbone MobileNetV1 con entrada 120×120, cabe holgadamente en cualquier acelerador móvil actual.
- **GPU recomendadas**: Adreno en Snapdragon (Galaxy S26 midió 0,619 ms), Mali/GPU integradas con soporte LiteRT, y WebGPU en navegadores.
- **Aceleradores dedicados**: Hexagon v81 (Snapdragon 8 Elite Gen 5) es el backend medido, con 0,515 ms de mediana.
- **CPU**: cualquier CPU moderna; en Raspberry Pi 5 con XNNPACK a 4 hilos rinde 3,54 ms por inferencia.
- **Consumer GPU**: no aplica como objetivo; el modelo está pensado para borde. No hay números de inferencia en GPU de escritorio en la información disponible.
- **Opciones de despliegue**: LiteRT (`CompiledModel`, runtime `LITERT_CL`), TFLite con delegado GPU OpenCL, LiteRT.js + WebGPU en navegador, y `benchmark_model` para medición.
- **Latencia y throughput**: 0,515–0,619 ms en móvil de gama alta (NPU/GPU), 1,25 ms p50 en navegador con WebGPU, 3,54 ms en Raspberry Pi 5 CPU. No se publica throughput agregado ni FPS efectivo.
- **Tamaño del repositorio**: 0,0 GB según Hugging Face (el paquete tflite más los binarios de bases ocupa menos de un megabyte lógico; las métricas de modelo pesan pocos cientos de KB).

## Comparativa con modelos similares

| Modelo | Tamaño | Tarea | Licencia | Disponibilidad | Comentario |
|---|---|---|---|---|---|
| 3DDFA-V2-LiteRT (este) | no disponible (MobileNetV1 fp16) | 68 landmarks 3D + malla densa | MIT | Hugging Face (litert-community) | Sub-ms en NPU/GPU móvil; CPU en Raspberry Pi 3,54 ms p50 |
| cleardusk/3DDFA_V2 (upstream) | MobileNetV1 / RegNet opcional, pesos PyTorch | 68 landmarks 3D + malla densa | MIT | GitHub + PyTorch Hub | Versión de referencia; no optimizada para LiteRT |
| MediaPipe Face Mesh | no disponible en la información | 468 landmarks faciales 2D/3D | Apache 2.0 | Google AI Edge | Más puntos (468) pero sin parámetros 3DMM explícitos; ecosistema TFLite |
| 3DDFA (versión v1) | no disponible | 68 landmarks 3D | MIT | GitHub original | Predecesora de V2, sin reescritura LiteRT |

La diferencia clave respecto al resto es la reescritura específica para LiteRT con fp16 y verificación numérica frente a PyTorch (0,02 px de concordancia). Frente a MediaPipe Face Mesh, este modelo ofrece parámetros 3DMM interpretables (pose, forma, expresión) en lugar de una nube de 468 puntos sin descomposición.

## Limitaciones y advertencias

- **Sesgos**: no se documenta evaluación de sesgo por género, tono de piel o edad. Los 3DMM y las bases BFM tienden a ajustarse peor a ciertos rangos étnicos y a expresiones extremas; sin evaluación por subgrupos no es posible cuantificar el impacto.
- **Alucinación**: no aplica en el sentido de texto, pero el regresor puede predecir una pose plausible cuando la cara está ocluida, girada más de ~90° o iluminada de forma adversa.
- **Precisión**: las correlaciones publicadas (0,999999 en parámetros, 0,02 px en landmarks) comparan la salida del tflite fp16 con la de PyTorch sobre el mismo caso; no validan precisión frente a ground truth en datasets como 300W-LP o AFLW2000-3D.
- **Entrada restringida**: crop fijo 120×120 en BGR con normalización `(x − 127.5) / 128`; cualquier cambio en el pipeline de ROI (detección previa, parse_roi, transformación de similitud) degrada la salida.
- **Backend**: XNNPACK rechaza el grafo fp16 ("failed to delegate DEPTHWISE_CONV_2D"), por lo que en algunos frameworks de CPU el modelo no es ejecutable sin desactivar XNNPACK, lo que cae a kernels de referencia más lentos.
- **Licencia**: MIT, permisiva para uso comercial. Mantener el aviso de copyright de litert-community y del proyecto 3DDFA_V2 original.
- **Idiomas**: no aplica; el modelo no procesa texto.
- **Repositorio**: 0,0 GB reportados por Hugging Face; esta cifra no refleja con precisión el tamaño de los artefactos en disco.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/3DDFA-V2-LiteRT
- Repositorio original 3DDFA_V2: https://github.com/cleardusk/3DDFA_V2
- Paper (ECCV 2020): *Towards Fast, Accurate and Stable 3D Dense Face Alignment*
- Tarjeta pública de edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/3ddfa-v2/CARD.md
- Receta NPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Receta GPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Ejemplo Android (google-ai-edge): https://github.com/google-ai-edge/litert-samples
- Guía de medición LiteRT: https://ai.google.dev/edge/litert/models/measurement
