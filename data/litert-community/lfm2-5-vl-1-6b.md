# litert-community/LFM2.5-VL-1.6B

## Resumen

LFM2.5-VL-1.6B en formato LiteRT-LM es una conversión del modelo visión-lenguaje de LiquidAI (`LiquidAI/LFM2.5-VL-1.6B`) realizada por la comunidad `litert-community`, empaquetada en archivos `.litertlm` para inferencia en dispositivo con el runtime LiteRT-LM de Google (el antiguo TensorFlow Lite). El modelo ocupa el tramo intermedio de la familia LFM2.5-VL, entre las variantes de 450M y 3B, y procesa entradas de texto e imagen para tareas de image-text-to-text.

La relevancia de este repositorio no está en el modelo base, sino en su empaquetado: los archivos `.litertlm` incluyen el codificador de visión, el adaptador de visión y los metadatos de los marcadores de imagen, de modo que la inferencia multimodal completa funciona en Mac, móviles Android (CPU y NPU de Snapdragon SM8850 o Google Tensor G6) y navegador mediante WebGPU. El archivo principal `LFM2.5-VL-1.6B_int4_fixB_v0200.litertlm` ocupa 1,31 GB, lo que lo hace viable en hardware de consumo.

La ficha debe leerse con una advertencia importante: los archivos con los grafos de visión originales presentan un fallo conocido (issue LiteRT-LM#3246) por el que solo llega al modelo el cuarto superior de la imagen, algo que no afecta a los archivos `fixB`. El repositorio completo pesa 18,3 GB porque agrupa múltiples variantes de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida (etiquetas del repo: `hybrid`, `liquid`), modelo visión-lenguaje |
| Parametros totales | 1,6B (según el nombre del modelo; no se detalla el desglose en la información disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 e int8; variantes `fixB` y `_v0200` |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-license-v1.0 (etiqueta `license: other`) |
| Formato de pesos | `.litertlm` (formato LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida de la familia Liquid (LFM2.5) con capacidades de visión, etiquetada como `hybrid` y `liquid` en el repositorio. El pipeline es `image-text-to-text` y el formato de despliegue es `.litertlm`, el contenedor de LiteRT-LM que empaqueta pesos cuantizados, codificador de visión, adaptador de visión y metadatos de marcadores de imagen en un único archivo.

Un detalle técnico relevante para el diagnóstico de fallos: la familia LFM2.5-VL realiza su operación de *pixel-unshuffle* 2×2 en el **adaptador** de visión, no en el codificador, mientras que el runtime asume lo contrario. Esa discrepancia es la causa raíz del fallo conocido por el que solo la cuarta parte superior de la imagen llega al modelo en los archivos con los grafos de visión originales. Los archivos `fixB` incorporan la corrección. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto a partir de imagen y texto (image-text-to-text): subtitulado (*captioning*), preguntas y respuestas visuales, OCR de sujetos dominantes y preguntas sobre color.
- Preguntas posicionales (localizar, contar, enumerar, "cuál está abajo") solo son fiables en los archivos `fixB`; en los archivos con los grafos originales pueden devolver respuestas incorrectas sin error.
- Ejecución en dispositivo (*on-device*) con LiteRT-LM en GPU (Mac, WebGPU), CPU y NPU de móviles compatibles (Snapdragon SM8850, Google Tensor G6).
- Soporte de adjuntos de imagen en la CLI de `litert-lm` mediante `--attachment`.
- Capacidades de *tool calling*, agentes, modo de razonamiento y multimodalidad adicional (audio): no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- OCR en dispositivo: extraer texto de fotos y documentos directamente en un Mac o en un móvil Android sin enviar imágenes a la nube, usando `LFM2.5-VL-1.6B_int4_fixB_v0200.litertlm` (1,31 GB) con `litert-lm run --attachment`. Adecuado por el tamaño reducido y el soporte de adjuntos de imagen.
- Demos interactivas en navegador: la demo web de LiteRT-LM descarga automáticamente `LFM2.5-VL-1.6B_int4.litertlm` (1,30 GB) y permite conversar sobre imágenes con WebGPU, útil para validación rápida sin instalación.
- Subtitulado automático de fotos en aplicaciones móviles: el modelo puede describir imágenes y responder preguntas sobre color y sujetos dominantes, tareas que, según la model card, siguen funcionando incluso en los archivos con los grafos de visión originales.
- Asistentes de accesibilidad en dispositivo: descripción de escenas y lectura de texto para usuarios con discapacidad visual, ejecutando el modelo localmente para preservar la privacidad de las imágenes.
- Clasificación y anotación visual por lotes en portátiles: procesar carpetas de imágenes con la CLI de `litert-lm` en un Mac M4 Max con backend GPU, sin necesidad de GPU dedicada.
- Integración en pipelines Android mediante el runtime `com.google.ai.edge.litert:litert`, usando los paquetes precompilados AOT para NPU de Snapdragon SM8850 o Tensor G6 cuando el despliegue requiera aceleración dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye dos mediciones de verificación funcional, no de benchmarks:

| Prueba | Resultado |
|---|---|
| Conversión con `litert_torch.convert` frente al original (Galaxy S26, LiteRT 2.2.0, Android 16, 2026-09-05) | Diferencia de 4e-7 |
| OCR con `LFM2.5-VL-1.6B_int4_fixB_v0200.litertlm` y litert-lm 0.20.0 en Mac M4 Max (backend GPU/WebGPU) | Salida correcta: `The text in this image says "HELLO".` |
| Imagen 512×512 con 16 bandas numeradas, pedir todos los números de arriba abajo (archivos con grafos originales) | Esperado: 1…16; real: conteo desbocado que no se detiene en 16 (el modelo degenera en lugar de cortar limpiamente) |

## Requisitos de hardware

- VRAM/almacenamiento: el archivo int4 `fixB_v0200` ocupa 1,31 GB en disco; el archivo int4 estándar, 1,30 GB. Los requisitos de memoria en ejecución no se detallan.
- GPU y backends: probado en Mac M4 Max con backend GPU (WebGPU) y con backend CPU; los paquetes AOT precompilados cubren NPU de Snapdragon SM8850 y Google Tensor G6.
- GPU de consumo: cabe con holgura en cualquier Mac con Apple Silicon (probado en M4 Max) y en móviles Android; no hay datos de ejecución en GPU NVIDIA/AMD de escritorio ni en iOS.
- Opciones de despliegue: LiteRT-LM (`uvx --from litert-lm==0.20.0 litert-lm run --from-huggingface-repo=litert-community/LFM2.5-VL-1.6B …`), demo web de LiteRT-LM, runtime Android `com.google.ai.edge.litert:litert`. `litert-lm` de PyPI requiere Python 3.10 o superior.
- Latencia y throughput: no disponibles. La model card señala que, en GPU, los archivos `_v0200` deben usarse con LiteRT-LM 0.20.0; con 0.19.2 imprimían texto corrupto sin error y con código de salida 0.
- Detalle operativo: el CLI puede conservar una descarga incompleta en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-1.6B/` y reutilizarla sin comprobar su tamaño, provocando un fallo (bus error, código 138 en Mac) o un error `too large for file size`; debe borrarse el archivo y repetir la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/LFM2.5-VL-1.6B | 1,6B | No disponible | Sin benchmarks; 4e-7 de diferencia frente al original tras conversión | lfm-open-license-v1.0 | Hugging Face, LiteRT-LM, demo web |
| litert-community/LFM2.5-VL-450M | 450M | No disponible | No disponible | No disponible | Hugging Face, LiteRT-LM |
| litert-community/LFM2.5-VL-3B | 3B | No disponible | No disponible | No disponible | Hugging Face, LiteRT-LM |
| LiquidAI/LFM2.5-VL-1.6B (original) | 1,6B | No disponible | No disponible | lfm-open-license-v1.0 | Hugging Face, formato original |

Las tres variantes de `litert-community` forman la familia LFM2.5-VL convertida a `.litertlm`; la 1.6B es la intermedia. No se dispone de modelos de otros fabricantes comparables en la información proporcionada.

## Limitaciones y advertencias

- Fallo conocido (LiteRT-LM#3246): en los archivos `LFM2.5-VL-1.6B_int8.litertlm`, `LFM2.5-VL-1.6B_int4.litertlm` y `LFM2.5-VL-1.6B_int4_v0200.litertlm`, solo el cuarto superior de la imagen llega al modelo; las preguntas posicionales pueden responderse mal sin error. Para preguntas sobre imagen hay que usar archivos `fixB`: `int8_fixB` en CPU (verificado con LiteRT-LM 0.21.0 y 0.22.0.dev20261221) e `int4_fixB_v0200` en GPU con LiteRT-LM 0.20.0.
- El fallo afecta a toda la familia LFM2.5-VL con grafos de visión originales, no solo a este repositorio.
- En la prueba de las 16 bandas, el modelo de 1.6B degenera con un conteo que no se detiene, en lugar de truncar limpiamente.
- En GPU con litert-lm 0.19.2, los archivos `_v0200` generan texto corrupto sin aviso y con código de salida 0.
- Los archivos `_v0200` no se han probado en móvil con LiteRT-LM 0.20.0 ni en iOS.
- Las descargas incompletas pueden quedar en caché y reutilizarse sin verificación de tamaño.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia `lfm-open-license-v1.0` (etiqueta `license: other`): deben revisarse los términos del archivo `LICENSE` antes de cualquier uso comercial; no se detallan las restricciones en la información proporcionada.
- Token de repositorio de 18,3 GB: conviene descargar solo el archivo necesario, no el repositorio completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-1.6B
- Archivo recomendado: https://huggingface.co/litert-community/LFM2.5-VL-1.6B/blob/main/LFM2.5-VL-1.6B_int4_fixB_v0200.litertlm
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Variantes de la familia: https://huggingface.co/litert-community/LFM2.5-VL-450M y https://huggingface.co/litert-community/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-1.6B
- Issue del fallo de visión: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Medición de conversión en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
