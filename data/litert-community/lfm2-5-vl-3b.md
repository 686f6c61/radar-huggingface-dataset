# litert-community/LFM2.5-VL-3B

## Resumen

LFM2.5-VL-3B es un modelo de visión-lenguaje (VLM) de 3.000 millones de parámetros desarrollado por Liquid AI, distribuido en formato LiteRT-LM por la comunidad `litert-community` para su ejecución en dispositivos (on-device). El modelo combina un backbone de texto híbrido de Liquid AI (22 bloques de convolución corta con compuerta y 8 capas de atención con consulta agrupada) con una torre de visión SigLIP2 de 27 capas y un proyector con pixel-unshuffle. Está pensado para inferencia local en móviles, portátiles y hardware de borde, sin depender de la nube.

La relevancia de esta publicación radica en que traduce el modelo original de Liquid AI a `.litertlm`, el formato del runtime LiteRT-LM de Google (el nuevo nombre de TensorFlow Lite), con cuantizaciones int8 e int4 que reducen el peso a 3,55 GB y 2,35 GB respectivamente. Esto permite procesar imágenes y texto en un dispositivo móvil con latencias de fracciones de segundo y velocidades de decodificación cercanas a 20 tokens por segundo en un Galaxy S26.

El modelo procesa imágenes a 512×512 que se convierten en 256 tokens suaves, con un vocabulario de 128.000 tokens, y está orientado a tareas de image-text-to-text como descripción de imágenes, OCR y respuesta visual a preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone de texto con 22 bloques de convolución corta con compuerta + 8 capas de atención con consulta agrupada (GQA); torre de visión SigLIP2 de 27 capas (hidden 1152) con proyector pixel-unshuffle |
| Parametros totales | 3B (aproximadamente 3.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinámico (lineales de texto, convoluciones, embedding y torre de visión); int4 blockwise-32 OCTAV en lineales de texto |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM); repo de 37,5 GB con múltiples variantes |
| Vocabulario | 128.000 tokens |
| Resolución de imagen | 512×512 → 256 tokens suaves (una imagen por prompt) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un VLM híbrido. El backbone de texto emplea una arquitectura de Liquid AI que alterna 22 bloques de convolución corta con compuerta (gated short-convolution) con 8 capas de atención con consulta agrupada (grouped-query attention), lo que reduce el coste computacional frente a un transformer denso clásico manteniendo capacidad de modelado de secuencias. El vocabulario es de 128.000 tokens. La torre de visión es SigLIP2 con 27 capas y dimensión oculta 1152.

La particularidad técnica de esta conversión es que el modelo realiza su operación de pixel-unshuffle 2×2 en el *adaptador* de visión y no en el codificador, mientras que el runtime LiteRT-LM asume lo contrario. Esto provoca un fallo conocido en las gráficas de visión estándar: solo el cuarto superior de la imagen llega al modelo, lo que afecta a respuestas posicionales (localizar, contar, enumerar) sin producir errores. La comunidad ha publicado una build reparada (`LFM2.5-VL-3B_int4_fixB.litertlm`) que reexporta las gráficas de visión para que el pixel-unshuffle ocurra dentro del codificador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): descripción de imágenes, respuesta visual a preguntas y OCR.
- Localización y detección básica de objetos mediante cajas (se reporta que responde a peticiones de "encontrar algo en una foto" con una caja por petición).
- Comprensión de color, texto en imagen y sujetos dominantes.
- Procesamiento de una imagen por prompt, redimensionada automáticamente por el runtime a 512×512.
- Ejecución on-device en Android (LiteRT-LM 0.20.1) y en Mac (WebGPU vía `litert-lm` 0.20.0).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **OCR y extracción de texto en móvil**: el modelo puede leer texto en imágenes (se cita el ejemplo de una imagen con la palabra "CAT" en mayúsculas negras sobre fondo blanco) y ejecutarse en el propio dispositivo con el runtime LiteRT-LM, lo que evita enviar documentos o capturas a la nube.
- **Descripción de imágenes para accesibilidad**: integrado en una app Android con LiteRT-LM 0.20.1, el modelo genera descripciones de fotos en local con latencias de TTFT de 0,33–0,36 s en GPU y 0,79–0,95 s en CPU, adecuado para lectores de pantalla.
- **Respuesta visual a preguntas en asistentes de borde**: un asistente que responde preguntas sobre una foto adjunta (una imagen por prompt) usando el backend GPU o CPU según el dispositivo, con decodificación cercana a 20 tok/s en un Galaxy S26.
- **Detección y localización de objetos en capturas**: el modelo devuelve cajas delimitadoras para peticiones de localización (reportado en Pixel 11 Pro con LiteRT-LM 0.20.1), útil para automatizar tareas de inspección visual sencilla.
- **Clasificación y verificación visual en pipelines de borde**: preguntas de color, presencia de sujetos dominantes u OCR de texto grande, con la ventaja de que el modelo cabe en 2,35 GB (int4) o 3,55 GB (int8) y puede desplegarse sin conexión.
- **Prototipado en navegador**: la demo web de LiteRT-LM carga la variante int4 (2,35 GB) directamente en el navegador, lo que permite evaluar el modelo sin infraestructura propia antes de integrarlo en una app.
- **Automatización de capturas de pantalla en escritorio**: con `litert-lm run --attachment photo.png` en un Mac M4 Max se ejecuta localmente la inferencia sobre una imagen, útil para flujos de análisis de capturas sin salida a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se reportan métricas de rendimiento en dispositivo (edge-compat) para el archivo `LFM2.5-VL-3B_int8.litertlm` con prompt solo de texto:

| Dispositivo / Backend | Decode (tok/s) | Prefill (tok/s) | TTFT (s) |
|---|---|---|---|
| Galaxy S26 · LiteRT-LM 0.16.0 · GPU | 20,15–20,23 | 670–744 | 0,33–0,36 |
| Galaxy S26 · LiteRT-LM 0.16.0 · CPU | 18,77–19,87 | 228–277 | 0,79–0,95 |

## Requisitos de hardware

- **VRAM / almacenamiento**: int8 dinámico ocupa 3,55 GB; int4 blockwise-32 ocupa 2,35 GB. El repo completo pesa 37,5 GB por incluir múltiples variantes y builds reparadas.
- **GPU recomendadas**: no se especifican GPU de servidor (A100, H100); el modelo está orientado a hardware de borde. Se ha verificado en Galaxy S26 (GPU y CPU), Pixel 11 Pro (decodificador de texto en GPU, codificador de visión en CPU) y Mac M4 Max (WebGPU con `litert-lm` 0.20.0 desde PyPI).
- **Consumer GPU**: no hay datos de ejecución en RTX 4090 u otras GPU de escritorio; el runtime objetivo es LiteRT-LM, no vLLM ni llama.cpp.
- **Opciones de despliegue**: LiteRT-LM (`litert-lm` CLI, 0.20.0 desde PyPI, requiere Python 3.10+), SDK de Android (`com.google.ai.edge.litert:litert`), demo web de LiteRT-LM en navegador. No se documenta soporte de vLLM, TGI, Ollama ni llama.cpp.
- **Latencia y throughput**: ver tabla de benchmarks; en Mac M4 Max con `litert-lm` 0.20.0 el backend GPU usa WebGPU.
- **Requisito de versión**: los archivos `_v0200` requieren LiteRT-LM 0.20.0 en GPU; con 0.19.2 producen texto corrupto sin error. En GPU conviene usar los archivos `_v0200` con 0.20.0.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo base es `LiquidAI/LFM2.5-VL-3B`, del que esta publicación es una conversión cuantizada a LiteRT-LM; no se han encontrado en la información proporcionada otros VLM de 3B en formato `.litertlm` con los que comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- **Fallo conocido de visión posicional**: en archivos con las gráficas de visión estándar (medido con `litert-lm` 0.16.0 y 0.17.0), solo el cuarto superior de la imagen llega al modelo. La descripción, preguntas de color y OCR de un sujeto dominante funcionan, pero localizar, contar, enumerar o preguntar "cuál está abajo" puede devolver respuestas incorrectas sin error y con salida bien formada. Causa: suposición de factor de reducción en el runtime (issue LiteRT-LM#3246). Afecta a toda la familia LFM2.5-VL con gráficas estándar. Existe una build reparada `LFM2.5-VL-3B_int4_fixB.litertlm`.
- **Incompatibilidad de versión en GPU**: los archivos `_v0200` con `litert-lm` 0.19.2 en GPU imprimen texto corrupto sin error y con código de salida 0; deben usarse con 0.20.0.
- **Descargas incompletas**: el CLI puede conservar una descarga incompleta en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-3B/` y reutilizarla sin comprobar el tamaño, provocando bus error (código 138 en Mac) o el error `too large for file size`. Hay que borrar el archivo y reintentar.
- **Una imagen por prompt**: el runtime procesa una sola imagen por prompt a 512×512; no se documenta soporte multi-imagen.
- **Licencia**: `lfm-open-license-v1.0` (etiquetada como "other"); deben revisarse las restricciones de uso comercial en el archivo LICENSE antes de producción.
- **Idiomas**: no disponibles en la información proporcionada; no se puede confirmar cobertura multilingüe.
- **Contexto**: longitud de contexto no disponible; no se debe asumir una ventana larga.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad; en tareas posicionales el fallo de visión puede producir respuestas plausibles pero incorrectas.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-3B
- Ficha de rendimiento edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-vl-3b-int8/CARD.md
- Issue LiteRT-LM#3246 (fallo de visión posicional): https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Script de reexportación de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/reexport_vision_unshuffle.py
- Script de repack de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/repack_vision.py
