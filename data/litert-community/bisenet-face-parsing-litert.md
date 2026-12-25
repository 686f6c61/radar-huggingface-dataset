# litert-community/BiSeNet-Face-Parsing-LiteRT

## Resumen

BiSeNet Face Parsing — LiteRT es una versión convertida a LiteRT/TFLite del modelo BiSeNet para segmentación semántica de rostros, publicada por la comunidad litert-community. Segmenta una imagen de rostro en las 19 clases de CelebAMask-HQ (piel, cejas, ojos, nariz, labios, orejas, pelo, gafas, sombrero, cuello, ropa, etc.), lo que lo hace útil para realidad aumentada, maquillaje virtual y efectos de belleza.

El modelo es una CNN pura (BiSeNet con backbone ResNet18, rama de contexto y fusión de características) de aproximadamente 13,3 millones de parámetros y 53 MB de tamaño. La conversión aplica tres parches de re-autoría para que todo el grafo (74 de 74 nodos) se ejecute en el delegado GPU de LiteRT sin caídas a CPU, con correlación de 0,99999 y coincidencia de argmax del 99,96 % frente a PyTorch.

Su relevancia actual radica en que funciona íntegramente en dispositivos móviles a tiempo real, incluso en la NPU Hexagon de Qualcomm sin cuantización int8 (el archivo es fp16): 7,88 ms de inferencia en un Snapdragon 8 Elite Gen 5 frente a 26,02 ms en GPU Adreno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiSeNet (backbone ResNet18 + rama de contexto + fusión de características), CNN pura |
| Parametros totales | ~13,3 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión por imagen; entrada fija [1, 3, 512, 512]) |
| Tipos de cuantizacion | fp16 (archivo publicado); no requiere int8 para NPU; el grafo también ejecuta en CPU con XNNPACK |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | TFLite / LiteRT (.tflite) |

## Arquitectura y entrenamiento

BiSeNet combina un backbone ResNet18 con una rama de contexto espacial y un módulo de fusión de características que une rasgos de alta resolución (detalle de bordes) y de baja resolución (contexto semántico). Es una CNN pura, sin mecanismos de atención tipo transformer. Los pesos provienen del proyecto zllrunning/face-parsing.PyTorch (MIT) y el modelo se entrenó sobre CelebAMask-HQ, con 19 clases de segmentación facial.

Para la conversión a LiteRT se aplicaron tres parches que permiten que los 74 nodos del grafo queden en el delegado GPU: cambio de `align_corners=True` a `False` en los upsamples (1,6 % de cambio de argmax frente al original), sustitución del `avg_pool2d` de ventana completa por una reducción `mean` sobre [2,3] en los módulos de contexto/atención, y maxpool con zero-padding explícito en lugar de padding con -inf. El resultado en CPU es exacto frente a PyTorch (correlación 0,99999999999).

Entrada: tensor [1, 3, 512, 512] NCHW, RGB, normalizado con media [0,485, 0,456, 0,406] y desviación [0,229, 0,224, 0,225]. Salida: logits [1, 19, 512, 512] a los que se aplica argmax por píxel.

## Capacidades

- Segmentación semántica facial por píxel en 19 clases: background, skin, l_brow, r_brow, l_eye, r_eye, eyeglass, l_ear, r_ear, earring, nose, mouth, u_lip, l_lip, neck, necklace, cloth, hair, hat.
- Inferencia en tiempo real en dispositivo (móvil, Raspberry Pi, navegador).
- Ejecución completa en GPU (LiteRT CompiledModel con acelerador GPU y delegado OpenCL clásico) sin fallback a CPU.
- Ejecución en NPU Hexagon de Qualcomm sin conversión ni cuantización adicional.
- Ejecución en navegador vía LiteRT.js con WebGPU.
- Soporte en Android mediante Kotlin (LiteRT CompiledModel) y en Python mediante `ai-edge-litert`.
- No dispone de tool calling, generación de texto, visión general ni capacidades de agente: es un modelo especializado de segmentación.

## Casos de uso

- Maquillaje virtual y filtros de belleza: la salida por clase permite enmascarar labios, ojos, cejas y piel para aplicar color y texturas en tiempo real con 7,9 ms por fotograma en NPU de gama alta.
- Realidad aumentada facial: las máscaras de pelo, gafas, sombrero y orejas permiten colocar accesorios y efectos AR con precisión por píxel, incluso a 30-60 fps en móviles.
- Eliminación o sustitución de fondo en retratos: la clase background y las máscaras de pelo, cuello y ropa permiten recortes limpios que se pueden refinar con la información por clase.
- Edición de retoque automático: la clase skin aislada sirve para suavizado de piel, corrección de tono y eliminación de imperfecciones restringida a la región facial.
- Cambio de color de pelo o de ropa: las clases hair y cloth permiten recolorear o sustituir texturas con máscaras precisas generadas en el propio dispositivo.
- Procesado en Raspberry Pi o dispositivos edge sin GPU: 249 ms p50 en Raspberry Pi 5 con CPU/XNNPACK a 4 hilos lo hace viable para aplicaciones de mostrador o kioscos.
- Aplicaciones web en navegador: con LiteRT.js y WebGPU se consigue 79,6 ms p50 en un M4 Max (Chromium 151), suficiente para previsualización interactiva sin servidor.
- Segmentación previa para pipelines de visión artificial: las máscaras por clase pueden alimentar modelos de reconocimiento de emociones, medición biométrica o análisis de expresión.

## Benchmarks y rendimiento

El repositorio no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc., que no aplican a este tipo de modelo). Los datos de rendimiento disponibles son mediciones de latencia y fidelidad:

| Plataforma | Runtime / backend | Latencia | Notas |
|---|---|---|---|
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU/XNNPACK, 4 hilos | 249 ms p50 | Medido el 2026-08-31 |
| Chromium 151 sobre M4 Max | LiteRT.js 2.5.3, WebGPU | 79,6 ms p50 | Medido el 2026-08-11; salida coincide con CPU |
| Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5) | LiteRT CompiledModel, NPU Hexagon (primera carga) | 7,89 ms mediana / 7,11 ms mínimo | Carga 1808 ms |
| Samsung Galaxy S26 | LiteRT CompiledModel, NPU Hexagon (caché) | 7,88 ms mediana / 7,41 ms mínimo | Carga 116 ms |
| Samsung Galaxy S26 | LiteRT CompiledModel, GPU Adreno | 26,02 ms mediana / 19,32 ms mínimo | Carga 816 ms |

Fidelidad frente a PyTorch: correlación en dispositivo 0,99999, coincidencia de argmax 99,96 % (en CPU, correlación 0,99999999999). Grafo en GPU: 74/74 nodos, 1 partición.

## Requisitos de hardware

- Tamaño del artefacto: 53 MB, repo de 0,1 GB. Cabe holgadamente en cualquier dispositivo móvil.
- NPU: Qualcomm Hexagon v81 (Snapdragon 8 Elite Gen 5) con LiteRT CompiledModel; requiere librerías `libLiteRtDispatch_Qualcomm.so`, `libLiteRtCompilerPlugin_Qualcomm.so` y `libQnnHtp.so` en `jniLibs/arm64-v8a/`. No se distribuyen en el repositorio.
- GPU móvil: Adreno; 26,02 ms por inferencia en Galaxy S26. Funciona también con el delegado clásico `TfLiteGpuDelegateV2` (OpenCL), que es más lento que `LITERT_CL`.
- CPU: XNNPACK con 4 hilos; 249 ms p50 en Raspberry Pi 5.
- Navegador: WebGPU; 79,6 ms p50 en M4 Max con Chromium 151 y LiteRT.js 2.5.3.
- GPU de escritorio o servidor: no se han publicado mediciones para A100, H100 o RTX 4090; dado el tamaño (13,3 M parámetros) cabe en cualquier GPU consumer, pero no hay cifras disponibles.
- Opciones de despliegue: LiteRT CompiledModel (Kotlin/Android), `ai-edge-litert` (Python), LiteRT.js (navegador), TFLite `benchmark_model`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de segmentación).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Por categoría (segmentación facial en 19 clases sobre CelebAMask-HQ), el propio proyecto original zllrunning/face-parsing.PyTorch es la referencia de pesos, pero no se ofrecen métricas comparativas de precisión (mIoU, F1) ni de latencia de otros modelos.

| Modelo | Parametros | Entrada | Licencia | Despliegue | Datos comparativos |
|---|---|---|---|---|---|
| BiSeNet Face Parsing — LiteRT | ~13,3 M | 512x512 | MIT | LiteRT / TFLite / NPU / WebGPU | 7,88 ms en Hexagon; 249 ms en RPi 5 |
| zllrunning/face-parsing.PyTorch (pesos originales) | ~13,3 M | 512x512 | MIT | PyTorch | No disponible |
| Otros modelos de segmentación facial | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo de segmentación pura: no genera texto, no razona y no soporta instrucciones; cualquier uso fuera de segmentación facial no es válido.
- Entrada fija de 512x512 píxeles: rostros muy pequeños, muy grandes o con oclusiones severas pueden degradar la máscara; no hay versión multiescala publicada.
- El cambio `align_corners=True` a `False` en los upsamples introduce un 1,6 % de cambio de argmax frente al modelo original de PyTorch; en aplicaciones sensibles a bordes finos conviene evaluar el impacto.
- El rendimiento en NPU Hexagon depende de librerías de Qualcomm no incluidas en el repositorio y de la compilación en dispositivo (primera carga de 1808 ms); la latencia y la disponibilidad varían según el chip.
- No se publican métricas de precisión (mIoU, F1) sobre CelebAMask-HQ, por lo que no es posible comparar su calidad segmentando frente a alternativas.
- Sesgos: el entrenamiento con CelebAMask-HQ puede sobrerrepresentar rostros de ciertos grupos demográficos, condiciones de iluminación y poses frontales; no hay análisis de sesgo publicado.
- Licencia MIT: permite uso comercial y modificación con atribución; debe conservarse el aviso de copyright.
- El tamaño del repo (0,1 GB) y las 261 descargas indican una adopción reducida; conviene validar el modelo en el hardware objetivo antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/BiSeNet-Face-Parsing-LiteRT
- Paper BiSeNet: https://arxiv.org/abs/1808.00897
- Pesos originales: https://github.com/zllrunning/face-parsing.PyTorch
- Registro de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/bisenet-face-parsing/CARD.md
- Herramienta de medición TFLite benchmark_model: https://ai.google.dev/edge/litert/models/measurement
- Repositorio LiteRT (librerías NPU Qualcomm): https://github.com/google-ai-edge/LiteRT/releases
