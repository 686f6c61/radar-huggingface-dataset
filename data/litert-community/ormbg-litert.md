# litert-community/ormbg-LiteRT

## Resumen

ormbg-LiteRT es la conversión a LiteRT (formato TFLite) del modelo ormbg de schirrmacher, un modelo de eliminación de fondo y generación de máscaras alfa (matting) pensado para ejecutarse íntegramente en dispositivo mediante el delegado GPU de LiteRT `CompiledModel`, sin caída a CPU. El modelo base es una red ISNet (bloques residuales anidados al estilo RSU/U²-Net), una CNN pura de 176 MB entrenada para recortes de sujeto fotorrealistas, y se distribuye bajo licencia Apache-2.0, lo que lo convierte en la alternativa permisiva al conocido RMBG-1.4, de uso no comercial.

La relevancia de esta ficha radica en el empaquetado: el repositorio de litert-community publica un artefacto listo para Android, navegador y placas embebidas, con todas las operaciones mapeadas al delegado GPU (246 de 246 nodos en una única partición) y con soporte verificado también en la NPU Hexagon de Qualcomm sin recompilación previa. Las mediciones publicadas por el autor muestran latencias de decenas de milisegundos en móvil de gama alta (24 ms en NPU Hexagon, 74 ms en GPU Adreno) y 65,2 ms en WebGPU sobre un Apple M4 Max.

El modelo no es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y su única tarea es la segmentación de imagen y el cálculo de la máscara alfa del sujeto. La entrada es un tensor fijo `[1, 3, 1024, 1024]` en RGB normalizado por 255 y la salida es una máscara alfa `[1, 1, 1024, 1024]` en el rango `[0, 1]`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ISNet (bloques residuales anidados RSU / estilo U²-Net), CNN pura |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija `[1, 3, 1024, 1024]`) |
| Tipos de cuantizacion | fp16 (el artefacto publicado es fp16; no requiere cuantizacion int8) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`), repo de 0,2 GB |

## Arquitectura y entrenamiento

El modelo base es una ISNet: una CNN con bloques residuales anidados del estilo RSU/U²-Net, diseñada para separar el sujeto del fondo y producir un matiz alfa con bordes suaves. Al ser una CNN puramente convolucional, la conversión a LiteRT es completa: según la model card, 246 de 246 nodos quedan en el delegado GPU en una única partición, con una correlación de 0,999881 frente a la ejecución en dispositivo y 0,9999999999 frente a PyTorch en CPU. La conversión aplicó un único parche defensivo: cambiar `align_corners=True` a `False` en los upsamples bilineales, ya que el delegado GPU rechaza `align_corners=True`.

Los detalles de entrenamiento del modelo original (número de imágenes, composición del dataset, función de pérdida o si hubo etapas de refinamiento supervisado) no se detallan en la información disponible; la model card solo indica que se trata de una ISNet entrenada para recortes de sujeto fotorrealistas. La conversión se realizó con litert-torch 0.9.4 mediante el script `build_ormbg.py`, cuyo resultado se verificó como byte-idéntico el 5 de septiembre de 2026.

## Capacidades

- Eliminación de fondo y generación de máscara alfa (matting) de un sujeto a partir de una imagen RGB.
- Salida de un mapa alfa de 1024×1024 en el rango `[0, 1]`, con normalización min-max y reescalado posterior al tamaño original para composición con transparencia.
- Ejecución íntegra en dispositivo: delegado GPU de LiteRT `CompiledModel` (OpenCL/WebGPU), CPU con XNNPACK y NPU Qualcomm Hexagon.
- Compatibilidad con Android (Kotlin, `CompiledModel`), Python (`ai_edge_litert`) y navegador (LiteRT.js con WebGPU).
- Ejecución en NPU Hexagon sin conversión ni artefacto precompilado: LiteRT compila en el dispositivo y cachea el resultado.
- Tamaño de entrada fijo de 1024×1024 en formato NCHW; no soporta resoluciones arbitrarias de forma nativa.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de segmentación de imagen.

## Casos de uso

- Aplicaciones Android de recorte de fondos: integrar `BgRemover.kt` con la dependencia `com.google.ai.edge.litert:litert:2.2.0` permite obtener un `Bitmap` con fondo transparente en una llamada, con 24 ms de inferencia en NPU Hexagon en un Galaxy S26, adecuado para edición fotográfica interactiva.
- Generación de miniaturas y fotos de producto para comercio electrónico: ejecutando el modelo en GPU Adreno (74 ms) se procesan lotes de fotos localmente en el dispositivo, sin enviar imágenes a servidores externos por razones de privacidad.
- Videollamadas con sustitución de fondo en tiempo real: los 65,2 ms en WebGPU (Chromium sobre M4 Max) permiten procesar fotogramas a velocidad suficiente para fondos virtuales en aplicaciones de navegador.
- Pipelines de publicación editorial automatizada: como alternativa Apache-2.0 a RMBG-1.4, se puede integrar en flujos comerciales de pretratamiento de imágenes sin restricciones de licencia, ejecutando en Python con `ai_edge_litert`.
- Procesamiento en dispositivos embebidos: en una Raspberry Pi 5 con CPU/XNNPACK y 4 hilos el modelo tarda 2989 ms p50, suficiente para aplicaciones de kiosco o foto fija donde no se requiere tiempo real.
- Recorte de sujetos en sistemas de visión por computador: la máscara alfa generada puede alimentar etapas posteriores de clasificación, reidentificación o segmentación compuesta en aplicaciones de vigilancia y análisis de imagen.
- Aplicaciones de accesibilidad: generación local de recortes de personas u objetos para superponerlos en interfaces aumentadas en móviles sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de rendimiento en dispositivo, que se recogen a continuación:

| Plataforma | Runtime / backend | Inferencia (mediana) | Notas |
|---|---|---|---|
| Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81) | LiteRT `CompiledModel` 2.2.0, NPU (Hexagon), primera ejecución | 24,45 ms (min 23,76 ms) | Carga 11606 ms por compilación en dispositivo |
| Samsung Galaxy S26 | LiteRT `CompiledModel` 2.2.0, NPU (Hexagon), cacheada | 23,95 ms (min 23,85 ms) | Carga 363 ms; 3,1x más rápida que GPU |
| Samsung Galaxy S26 | LiteRT `CompiledModel` 2.2.0, GPU (Adreno) | 74,42 ms (min 73,44 ms) | Carga 1178 ms |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU/XNNPACK, 4 hilos | 2989 ms p50 | Medición del 31 de agosto de 2026 |
| Navegador (Chromium 151, Apple M4 Max) | LiteRT.js 2.5.3, WebGPU | 65,2 ms p50 | Salida coincide con CPU (11 de agosto de 2026) |
| Pixel 8a (Tensor G3, Android 16) | LiteRT 2.2.0, GPU | no disponible | 246/246 nodos en GPU; correlación 1,000000 frente a CPU fp32, max |diff| 0,00905 |

## Requisitos de hardware

- Inferencia en móvil de gama alta: 24 ms en NPU Hexagon (Samsung Galaxy S26) y 74 ms en GPU Adreno, con cargas de 363 ms (NPU cacheada) y 1178 ms (GPU).
- VRAM estimada: no disponible en la información proporcionada; el artefacto publicado ocupa 0,2 GB en el repositorio y el peso indicado es de 176 MB en fp16.
- GPU de escritorio: no se especifican requisitos para GPU dedicadas (A100, H100, RTX 4090); la ejecución verificada en escritorio es mediante WebGPU en un Apple M4 Max con 65,2 ms p50.
- Dispositivos embebidos: Raspberry Pi 5 funciona en CPU con XNNPACK y 4 hilos a 2989 ms p50, sin necesidad de GPU.
- Despliegue: LiteRT `CompiledModel` (Android, con `Accelerator.GPU`), `ai_edge_litert` (Python), LiteRT.js con WebGPU (navegador), y el artefacto es compatible con las herramientas TFLite estándar (`benchmark_model` con delegado GPU v2/OpenCL) y con la NPU Hexagon de Qualcomm sin conversión.
- Latencia y throughput: los datos disponibles son latencias por inferencia; no se publica throughput agregado ni mediciones de consumo energético.
- Requisito de entrada: tensor fijo `[1, 3, 1024, 1024]` en NCHW, RGB, dividido por 255, sin media ni desviación estándar.

## Comparativa con modelos similares

| Modelo | Arquitectura / tamaño | Contexto / entrada | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| ormbg-LiteRT | ISNet (CNN pura), 176 MB en fp16 | Entrada fija 1024×1024 | Apache-2.0 | Hugging Face (litert-community), Android/WebGPU/Python | 24 ms en NPU Hexagon, 74 ms en GPU Adreno, 65,2 ms en WebGPU M4 Max |
| ormbg (original, schirrmacher) | ISNet (CNN pura), mismo peso base | Entrada 1024×1024 | Apache-2.0 | Hugging Face (schirrmacher/ormbg) | No disponible en la información proporcionada |
| RMBG-1.4 | no disponible | no disponible | No comercial | Uso restringido | no disponible |

La información proporcionada no incluye otros modelos comparables con datos de rendimiento o licencia verificables, por lo que la comparativa se limita a los tres anteriores.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier expectativa en ese sentido es errónea.
- La entrada está fijada a 1024×1024 en NCHW; hay que redimensionar las imágenes antes y reescalar la máscara al tamaño original después. Resoluciones muy altas o muy bajas pueden degradar la calidad del borde.
- La salida es una máscara alfa sin normalización incorporada: es obligatorio aplicar normalización min-max antes de componer.
- La primera ejecución en NPU Hexagon incurre en una compilación en dispositivo de aproximadamente 11,6 segundos; debe realizarse fuera del hilo principal.
- En Raspberry Pi 5 la latencia de unos 3 segundos por imagen descarta el uso en tiempo real.
- El parche `align_corners=True` a `False` en los upsamples bilineales difiere del comportamiento exacto de PyTorch en esos nodos; la correlación frente a PyTorch es de 0,9999999999 en CPU y 0,999881 en el delegado GPU.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni tasas de error por tipo de imagen; no hay datos publicados de benchmarks estándar de segmentación.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar el aviso de licencia y la atribución al modelo base schirrmacher/ormbg.
- La información disponible no especifica restricciones de uso adicionales ni términos de la licencia del dataset original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/ormbg-LiteRT
- Modelo base: https://huggingface.co/schirrmacher/ormbg
- Repositorio LiteRT-Models (receta y mediciones): https://github.com/john-rocky/LiteRT-Models/tree/main/ormbg
- Guía de integración Android: https://github.com/john-rocky/LiteRT-Models/blob/main/ormbg/INTEGRATION.md
- Receta machine-readable: https://github.com/john-rocky/LiteRT-Models/blob/main/ormbg/recipe.json
- Código de integración Kotlin: https://github.com/john-rocky/LiteRT-Models/blob/main/ormbg/app/src/main/java/com/ormbg/BgRemover.kt
- Script de conversión: https://github.com/john-rocky/LiteRT-Models/blob/main/ormbg/scripts/build_ormbg.py
- Registro de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/ormbg/CARD.md
- Documentación de medición con `benchmark_model`: https://ai.google.dev/edge/litert/models/measurement
