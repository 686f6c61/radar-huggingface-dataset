# litert-community/LFM2.5-VL-1.6B

## Resumen

LFM2.5-VL-1.6B en formato LiteRT-LM es la conversión del modelo visión-lenguaje LFM2.5-VL-1.6B de LiquidAI a la librería `litertlm` de Google, pensada para inferencia en dispositivo (on-device) sobre Android, iOS y escritorio mediante el runtime LiteRT (el nuevo nombre de TensorFlow Lite). El modelo combina un backbone de texto híbrido LFM2 de 1.600 millones de parámetros con un tower de visión SigLIP2 de 27 capas, y procesa cada imagen a 512×512 en 256 tokens suaves.

La relevancia de esta versión radica en que empaqueta el codificador de visión, el adaptador de visión y los metadatos de marcador de imagen en un único archivo `.litertlm`, de modo que la inferencia multimodal texto+imagen funciona de extremo a extremo con el CLI de `litert-lm` sin pasos adicionales. El repositorio publica variantes cuantizadas en int4 (aproximadamente 1,30 GB) y builds reparados para corregir un fallo conocido del grafo de visión estándar.

Es un modelo de la gama media de la familia LFM2.5-VL, situado entre LFM2.5-VL-450M y LFM2.5-VL-3B, orientado a escenarios de borde donde la huella de memoria y la latencia importan más que el rendimiento máximo en benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone de texto LFM2 (16 capas, convoluciones cortas con compuerta + atención con query agrupada) + tower de visión SigLIP2 (27 capas) + adaptador de visión |
| Parámetros totales | 1,6 mil millones (1.6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int4 (archivo `LFM2.5-VL-1.6B_int4.litertlm`, ~1,30 GB); variantes `_v0200` para GPU en LiteRT-LM 0.20.0 |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como `other`) |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors en LiquidAI/LFM2.5-VL-1.6B |

Detalles adicionales de arquitectura: hidden size de 2048 en el backbone de texto, vocabulario de 64k tokens, tower de visión con hidden size de 1152. Cada imagen se procesa a 512×512 y se convierte en 256 tokens suaves; se admite una sola imagen por prompt y el runtime realiza el redimensionado.

## Arquitectura y entrenamiento

El backbone de texto es un transformer híbrido LFM2 de 16 capas que alterna convoluciones cortas con compuerta (gated short-convolutions) y capas de atención con query agrupada (GQA), con un tamaño oculto de 2048 y un vocabulario de 64.000 tokens. La parte de visión emplea el mismo tower SigLIP2 de 27 capas y tamaño oculto 1152 que la variante de 3B de la familia, seguido de un adaptador que realiza un pixel-unshuffle 2×2 antes de proyectar las características visuales al espacio del modelo de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a LiteRT-LM se realizó con `litert_torch` (el antiguo `ai-edge-torch`), y según la model card una conversión sin modificar de un modelo PyTorch con `litert_torch.convert` coincidió con el original con un error de 4e-7 en un Galaxy S26. El repositorio incluye además un build reparado (`LFM2.5-VL-1.6B_int4_fixB.litertlm`) en el que los dos grafos de visión se reexportaron para que el pixel-unshuffle 2×2 ocurra dentro del codificador en lugar del adaptador, corrigiendo el fallo de posicionamiento descrito en la sección de limitaciones.

## Capacidades

- Generación de texto y respuesta a preguntas sobre imágenes (pipeline `image-text-to-text`).
- Descripción de imágenes (captioning) y preguntas sobre color.
- OCR de sujetos dominantes grandes en la imagen.
- Conversaciones de un turno de texto y de un turno con imagen verificadas en un Pixel 8a con LiteRT-LM 0.16.1.
- Soporte de adjuntos de imagen mediante `--attachment` en el CLI de `litert-lm` y mediante el botón `+` en la demo web.
- Inferencia en dispositivo con backend CPU y GPU (WebGPU en macOS con LiteRT-LM 0.20.0).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Asistente de accesibilidad en móvil: el modelo puede leer texto de una foto y responder preguntas habladas o escritas sobre ella en el propio dispositivo, sin enviar la imagen a la nube, gracias a que el archivo `.litertlm` incluye el codificador y el adaptador de visión y cabe en ~1,30 GB en int4.
- OCR de documentos y carteles en Android: con el build reparado `int4_fixB`, el modelo devuelve correctamente el texto de una imagen 512×512 con múltiples bandas numeradas, lo que lo hace adecuado para digitalizar recibos o etiquetas en un Pixel 8a.
- Clasificación y descripción de imágenes en aplicaciones de campo: un operario fotografía un equipo y pregunta por su estado o color; el modelo responde localmente con latencia de dispositivo y sin conexión.
- Demo web interactiva: la demo de LiteRT-LM en el navegador permite adjuntar una imagen y hacer preguntas sobre ella, útil para validar el modelo antes de integrarlo en una app.
- Filtrado previo de imágenes en pipelines de borde: el modelo puede generar una descripción corta de cada imagen capturada para decidir si merece la pena subirla a un servidor con un modelo mayor.
- Prototipado de asistentes visuales en escritorio macOS: con `litert-lm` 0.20.0 y `--backend gpu` (WebGPU) se puede ejecutar el modelo desde la línea de comandos sobre una foto local para pruebas de concepto.
- Verificación de calidad de conversión: el repositorio sirve como referencia para comprobar que una conversión LiteRT-LM de un VLM conserva la capacidad de texto e imagen de extremo a extremo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo int4 ocupa aproximadamente 1,30 GB, por lo que la inferencia cabe en dispositivos con 2-4 GB de memoria libre; el repositorio completo ocupa 16,5 GB por incluir múltiples variantes.
- GPU recomendadas: no se especifican GPU de servidor; el modelo está orientado a GPU integradas de móvil, GPU de escritorio vía WebGPU (probado en Mac M4 Max) y CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de escritorio con al menos 2 GB de VRAM mediante el backend GPU de LiteRT-LM; también en móviles como el Pixel 8a (Android 16, LiteRT-LM 0.16.1).
- Opciones de despliegue: LiteRT-LM (`litert-lm` CLI desde PyPI, versión 0.20.0 recomendada para GPU; requiere Python 3.10 o superior), demo web de LiteRT-LM, y el runtime LiteRT en Android (`com.google.ai.edge.litert:litert`).
- Latencia y throughput: no disponibles. Se documenta que en un Mac M4 Max con `litert-lm` 0.20.0 el comando de ejemplo imprimió `The text in this image says "HELLO".` sobre `photo.png`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B (LiteRT-LM) | 1,6B | No disponible | Sí (SigLIP2, 256 tokens por imagen) | lfm-open-license-v1.0 | `.litertlm` |
| LFM2.5-VL-450M (LiteRT-LM) | 450M | No disponible | Sí | lfm-open-license-v1.0 | `.litertlm` |
| LFM2.5-VL-3B (LiteRT-LM) | 3B | No disponible | Sí (mismo tower SigLIP2) | lfm-open-license-v1.0 | `.litertlm` |
| LiquidAI/LFM2.5-VL-1.6B (original) | 1,6B | No disponible | Sí | lfm-open-license-v1.0 | Safetensors (modelo base) |

La variante de 1,6B ocupa la posición intermedia de la familia: es más capaz que la de 450M y más ligera que la de 3B, que además conserva la capacidad de grounding por coordenadas que la de 1,6B no tiene.

## Limitaciones y advertencias

- Fallo conocido de posicionamiento: en los archivos con grafos de visión estándar y LiteRT-LM 0.16.0, 0.16.1 y 0.17.0, solo el cuarto superior de la imagen llega al modelo; las preguntas posicionales (localizar, contar, enumerar, "cuál está abajo") pueden devolver respuestas incorrectas sin error. El problema está reportado como LiteRT-LM#3246 y afecta a toda la familia LFM2.5-VL con grafos estándar.
- El build reparado `LFM2.5-VL-1.6B_int4_fixB.litertlm` restaura el área visible, pero no el grounding por coordenadas, que sigue siendo una capacidad exclusiva de la variante de 3B.
- En el test de bandas numeradas 512×512, la variante de 1,6B degenera en lugar de cortar limpiamente la respuesta.
- Los archivos `_v0200` para GPU solo se han probado con LiteRT-LM 0.20.0; con la GPU de `litert-lm` 0.19.2 imprimen texto corrupto sin error y con código de salida 0. No se han probado en teléfono con LiteRT-LM 0.20.0 ni en iOS.
- El CLI de `litert-lm` puede conservar descargas incompletas en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-1.6B/` y reutilizarlas sin comprobar el tamaño; si `run` se detiene con un bus error (código 138) o con un log que contenga `too large for file size`, hay que borrar el archivo y repetir la descarga.
- En la demo web, si el carga falla con "Failed to modify graph with delegate", hay que poner **Vision** en **CPU** en la sección **Experimental** de la barra lateral y enviar un mensaje de texto para recargar el modelo.
- Solo se admite una imagen por prompt y el runtime redimensiona a 512×512; no se documentan idiomas soportados.
- La licencia es `lfm-open-license-v1.0` (etiquetada como `other`); conviene revisar sus términos antes de un uso comercial.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-1.6B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Variante 450M: https://huggingface.co/litert-community/LFM2.5-VL-450M
- Variante 3B: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-1.6B
- Issue LiteRT-LM#3246: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Script de reexportación de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/reexport_vision_unshuffle.py
- Script de repack de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/repack_vision.py
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
