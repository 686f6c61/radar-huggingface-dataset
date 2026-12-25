# litert-community/TIPSv2-B14-DPT-LiteRT

## Resumen

TIPSv2-B14-DPT-LiteRT es una exportación en formato LiteRT/TFLite del modelo `google/tipsv2-b14-dpt`, preparada por la comunidad `litert-community` para ejecución en dispositivo (on-device) sobre Android, GPU y NPU. El modelo base es una combinación de la columna vertebral de visión-lenguaje TIPSv2-B/14 (Google DeepMind, CVPR 2026) con tres cabezas DPT que, a partir de una única imagen de entrada de 448 × 448, producen simultáneamente profundidad métrica en metros, vectores de normales de superficie y logits de segmentación semántica ADE20K (150 clases).

La relevancia de esta versión radica en su empaquetado para inferencia local: ofrece ficheros TFLite con pesos FP16 y con cuantización A16W8, con variantes adaptadas a compilación para NPU de Qualcomm y MediaTek, y con un ejemplo medido de ejecución en navegador mediante LiteRT.js 2.5.3 y WebGPU. El espacio de trabajo completo del repositorio es de 2,3 GB, aunque los ficheros individuales de pesos abarcan entre 159,6 MiB (A16W8) y 303,6 MiB (FP16).

No es un modelo generativo de texto: es un modelo discriminativo de visión por computador orientado a tareas de reconstrucción geométrica y segmentación densa. Su licencia Apache 2.0 y la disponibilidad de variantes cuantizadas lo hacen apropiado para despliegues móviles y embebidos con restricciones de memoria y de consumo energético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/14 como backbone + 3 cabezas DPT; 12 bloques transformer, ancho 768, 12 cabezas de atención, 1 token de registro |
| Parametros totales | Aproximadamente 158 millones (86 M de backbone + 72 M de cabezas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen fija de 448 × 448 RGB (1 × 3 × 448 × 448) |
| Tipos de cuantizacion | FP16 (pesos) y A16W8 (pesos INT8 con regiones de activación calibradas a 16 bits); variantes con distintas implementaciones de GELU (tanh GELU y GELU exacta) |
| Idiomas soportados | No disponible (modelo sin componentes de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`); el modelo base original está en PyTorch |
| Tamano de ficheros | 303,6 MiB (FP16 tanh GELU), 303,5 MiB (FP16 GELU exacta), 159,6 MiB (A16W8 y A16W8_qc) |
| Libreria | LiteRT |
| Pipeline | depth-estimation |
| Modelo base | google/tipsv2-b14-dpt |
| Repo | 2,3 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder de visión densa. El backbone es un Vision Transformer B/14 (ViT-B/14) con 12 bloques transformer, dimensión de ocultación de 768 y 12 cabezas de atención, al que se añade un token de registro; procede de la familia TIPSv2 de Google DeepMind, presentada en CVPR 2026 como backbone de visión-lenguaje. Las tres cabezas DPT toman activaciones (taps) de los bloques 3, 6, 9 y 12 y las combinan de forma multi-escala para predecir, respectivamente, profundidad métrica en metros (1 × 1 × 448 × 448), normales de superficie (1 × 3 × 448 × 448) y logits de segmentación ADE20K (1 × 150 × 256 × 256).

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; estos modelos de visión densa normalmente no emplean RLHF. La innovación técnica destacable de esta publicación es la propia conversión a LiteRT: dos variantes FP16 que se diferencian por la implementación de la activación (tanh GELU, compatible con aceleradores Mali y Adreno, o GELU exacta como operación incorporada, probada en Adreno y NPU de Qualcomm) y dos variantes A16W8 con cuantización estática de activaciones, una de ellas (`_qc`) con almacenamiento de activaciones sin signo adaptado a la firma requerida por la NPU de Qualcomm. La conversión menciona el uso de torchao para la cuantización.

El contrato de entrada y salida es fijo: firma `serving_default`, tensores públicos FLOAT32, entrada `args_0` con forma `[1, 3, 448, 448]` en NCHW con valores en `[0, 1]` (conversión a RGB, redimensionado bilineal directo con PIL a 448 × 448 y división por 255, sin recorte central ni normalización ImageNet). Los logits de segmentación `output_2` se generan en la rejilla nativa de 256 × 256; el `argmax` debe hacerse en el host por píxel y después escalar, con una coincidencia del 99,96 % frente a la ruta oficial que primero redimensiona los logits a 448.

## Capacidades

- Estimación de profundidad métrica monocular: salida en metros con resolución de 448 × 448 píxeles.
- Estimación de normales de superficie: vectores de tres componentes por píxel, renormalizables tras cualquier redimensionado.
- Segmentación semántica densa con 150 clases del dataset ADE20K, a partir de la misma imagen de entrada en una sola pasada.
- Predicción conjunta multi-tarea con un único backbone compartido: las tres salidas se calculan en una sola inferencia.
- Ejecución acelerada en dispositivo: soporte de GPU (Mali, Adreno), NPU (Qualcomm, MediaTek) y WebGPU mediante LiteRT.js.
- Compatibilidad con cuantización A16W8 para reducir el espacio de almacenamiento a aproximadamente la mitad (159,6 MiB frente a 303,6 MiB).
- No dispone de capacidades de generación de texto, razonamiento simbólico, matemáticas, tool calling, agentes, audio ni procesamiento multilingüe.
- No dispone de modo de razonamiento ni de etiquetas think: es un modelo puramente de percepción visual.

## Casos de uso

- Reconstrucción 3D en aplicaciones móviles de realidad aumentada: el modelo proporciona en una única pasada profundidad métrica y normales de superficie, que son exactamente las dos entradas que requieren los pipelines de texturizado, mallado y colocación de objetos virtuales sobre superficies reales. La salida en metros evita calibraciones adicionales de escala.
- Segmentación de escenas en aplicaciones de fotografía computacional: los logits de 150 clases de ADE20K permiten separar cielo, suelo, vegetación, mobiliario urbano, personas o vehículos directamente en el dispositivo, sin enviar imágenes a la nube, lo que resulta útil para modos de retoque selectivo, sustitución de fondos o mejora local de exposición.
- Navegación asistida para personas con discapacidad visual: la profundidad métrica en metros a 448 × 448 y las normales de superficie permiten construir una representación de obstáculos y de orientación del plano de suelo con latencia de cientos de milisegundos en hardware móvil, sin depender de conectividad.
- Escaneo de documentos y superficies planas: la predicción de normales permite detectar planos y estimar su orientación, lo que se usa para enderezar documentos fotografiados o para reconstruir superficies en aplicaciones de medición y de inventario de interiores.
- Robótica de bajo coste y drones embebidos: la combinación de profundidad y segmentación en un único modelo de 159,6 MiB cuantizado permite dotar de percepción geométrica a plataformas con NPU integrada (Qualcomm o MediaTek), donde no cabe una pila de varios modelos independientes.
- Control de calidad industrial en el borde: la segmentación por clases y las normales permiten detectar piezas mal orientadas o superficies con deformaciones en cadenas de inspección, ejecutando la inferencia en la propia cámara o en un módulo Android sin infraestructura de servidores.
- Aplicaciones web del lado del cliente con WebGPU: la medición publicada en LiteRT.js con WebGPU (285 ms de mediana p50 en un M4 Max con Chromium 151) permite demos y herramientas de análisis de imagen que no envían datos a un servidor, con una precisión numérica que puede diferir de la ruta CPU (diferencia relativa máxima reportada de 2,3e+10, lo que obliga a validar las salidas si se requiere exactitud).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento medidos que aparecen en la model card son de latencia en dispositivo: 285 ms de mediana (p50) en navegador, Chromium 151 sobre M4 Max, LiteRT.js 2.5.3 y WebGPU, con una nota explícita de que la salida difiere de la ruta CPU (diferencia relativa máxima 2,3e+10). No se proporcionan métricas de calidad de profundidad (por ejemplo, RMSE o AbsRel), de normales (error angular) ni de segmentación (mIoU) para esta exportación.

## Requisitos de hardware

- VRAM/almacenamiento estimado para inferencia: 303,6 MiB por fichero en las variantes FP16 y 159,6 MiB en las variantes A16W8. El tamaño de fichero describe almacenamiento, no el pico de memoria en tiempo de ejecución ni la velocidad. La entrada es siempre `[1, 3, 448, 448]` en FLOAT32 y las salidas incluyen logits de 150 × 256 × 256, por lo que hay que prever también la memoria de los buffers de entrada y salida y de la imagen de trabajo.
- GPUs recomendadas: la documentación cita pruebas en GPU Mali y Adreno para las variantes de navegador móvil, así como en aceleradores de NPU de Qualcomm y MediaTek. No se especifican modelos concretos de GPU como A100, H100 o RTX 4090, ya que el objetivo de la exportación es el borde y el dispositivo Android.
- Capacidad en GPU de consumo: no disponible como dato explícito; el diseño está orientado a hardware móvil, no a tarjetas de escritorio.
- NPU: las variantes A16W8 requieren compilación con el plugin de compilación de proveedor de LiteRT (QAIRT 2.50 para Qualcomm; NeuroPilot 8 y una compilación parcheada de LiteRT para MediaTek). Los ficheros del repositorio son entradas del compilador, no binarios de proveedor empaquetados. La ruta A16W8 de Qualcomm se probó con LiteRT público 2.3.0 y QAIRT 2.50; las mediciones de MediaTek y de FP16 en Qualcomm usan una compilación local parcheada del código de LiteRT y no garantizan compatibilidad con paquetes publicados sin modificar.
- Limitación relevante en NPU: el fichero `_qc` no soporta el fallback a CPU de LiteRT; requiere compilación y ejecución en NPU.
- Opciones de despliegue: LiteRT CompiledModel en Android (Kotlin, con `Accelerator.GPU` o `Accelerator.NPU`), la API de Python `ai_edge_litert.compiled_model`, LiteRT.js 2.5.3 en navegador con WebGPU, y la herramienta en C++ `run_model` con `--accelerator=npu` y `--dispatch_library_dir`.
- Latencia y throughput: 285 ms p50 en WebGPU con Chromium 151 sobre M4 Max (2026-08-20). No se publican cifras de latencia en Mali, Adreno, NPU de Qualcomm ni NPU de MediaTek, ni valores de throughput.
- Integración en APK: la model card advierte que el fichero de 318 MB (sin comprimir) debe copiarse a `filesDir` (por ejemplo con `adb push` y `run-as cp`) en lugar de empaquetarse como asset del APK.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/TIPSv2-B14-DPT-LiteRT | ~158 M (86 M backbone + 72 M cabezas) | Imagen 448 × 448 | Profundidad métrica, normales, segmentación ADE20K (150 clases) | Apache 2.0 | TFLite/LiteRT, 630 descargas, 3 likes |
| google/tipsv2-b14-dpt (modelo base) | ~158 M | Imagen 448 × 448 | Profundidad métrica, normales, segmentación ADE20K | No disponible en la informacion proporcionada (el derivado es Apache 2.0) | PyTorch, publicado por Google |
| litert-community/TIPSv2-B14-LiteRT | Solo backbone (sin cabezas DPT) | Imagen 448 × 448 | Embeddings de imagen | Apache 2.0 | TFLite/LiteRT |
| google/tipsv2-b14 | Backbone ViT-B/14 (~86 M) | Imagen 448 × 448 | Embeddings de imagen | No disponible en la informacion proporcionada | PyTorch, Google DeepMind |

No se han proporcionado datos de benchmarks que permitan comparar el rendimiento técnico frente a alternativas como Depth Anything, MiDaS o ZoeDepth; la comparativa anterior se limita a los modelos de la misma familia presentes en la información disponible.

## Limitaciones y advertencias

- Alcance modal: es un modelo exclusivamente de visión. No genera texto, no responde instrucciones y no debe emplearse en tareas de lenguaje, razonamiento o diálogo.
- Riesgo de resultados erróneos en la estimación de profundidad: la profundidad es monocular y métrica; en escenas con superficies reflectantes, transparentes, con poca textura o en condiciones de iluminación adversas, la predicción puede ser inexacta o directamente errónea. La model card no reporta métricas de error que permitan acotar este riesgo.
- Advertencia numérica explícita en WebGPU: la medición publicada indica que la salida difiere de la ruta CPU con una diferencia relativa máxima de 2,3e+10. Cualquier uso que dependa de valores exactos (mediciones en metros, normales unitarias) debe validarse en el acelerador concreto o realizarse en CPU.
- Restricción de formato de entrada: no se permite recorte central ni normalización ImageNet; hay que convertir a RGB, redimensionar con bilineal de PIL a 448 × 448 exactos y dividir por 255. Cualquier desviación de este preprocesado deteriora las salidas.
- Rejilla de segmentación nativa de 256 × 256: si se cambia la resolución de salida, hay que reescalar los logits antes del `argmax` y renormalizar los vectores de normales tras el redimensionado. La coincidencia con el pipeline oficial bilineal a 448 es del 99,96 %, no del 100 %.
- Compatibilidad de NPU no garantizada: las variantes A16W8 y `_qc` dependen de compiladores de proveedor (QAIRT 2.50, NeuroPilot 8) y de versiones concretas de LiteRT; parte de las mediciones se obtuvieron con una compilación parcheada del código fuente. Cambiar el SDK o el runtime exige volver a comprobar la compatibilidad.
- El fichero `_qc` no tiene fallback a CPU: si la compilación para NPU falla o el dispositivo no tiene NPU compatible, el modelo no se puede ejecutar en esa ruta.
- Limitación en NPU de MediaTek y Qualcomm FP16: la model card advierte que los resultados con compilación local no establecen compatibilidad con paquetes de compilador publicados sin modificar.
- Presión de memoria en el dispositivo: los logits de salida son `[1, 150, 256, 256]` en FLOAT32, lo que implica buffers de aproximadamente 39 MB solo para esa salida, además de la entrada y las dos salidas densas de 448 × 448. En dispositivos con memoria limitada hay que dimensionar los buffers con cuidado y evitar copias innecesarias.
- Limitaciones idiomáticas: no aplican en el sentido habitual, pero la segmentación se limita a las 150 clases de ADE20K; no es un modelo de segmentación abierta ni universal.
- Licencia: Apache 2.0 en el derivado LiteRT, lo que permite uso comercial; sin embargo, la licencia del modelo base `google/tipsv2-b14-dpt` no aparece en la información proporcionada y conviene verificarla antes de un despliegue comercial.
- Ausencia de benchmarks: no hay datos publicados de calidad (mIoU, error de profundidad, error angular de normales) para esta exportación, por lo que no se debe asumir que iguala en precisión al modelo base en PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/TIPSv2-B14-DPT-LiteRT
- Modelo base: https://huggingface.co/google/tipsv2-b14-dpt
- Backbone TIPSv2-B14: https://huggingface.co/google/tipsv2-b14
- Encoder de imagen TIPSv2-B14 en LiteRT (sin cabezas DPT): https://huggingface.co/litert-community/TIPSv2-B14-LiteRT
- Registro de medición edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/tipsv2-b14-dpt/CARD.md
- Receta para NPU en Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Receta para GPU en Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
