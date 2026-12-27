# litert-community/LFM2.5-VL-450M

## Resumen

LFM2.5-VL-450M es un modelo de lenguaje y visión (VLM) de 450 millones de parámetros desarrollado por LiquidAI, aquí distribuido por la comunidad litert-community en formato LiteRT-LM para inferencia en dispositivo (on-device). Resuelve el problema de ejecutar un modelo multimodal en hardware muy limitado: móviles, edge, CPUs y GPUs integradas, mediante cuantización a int4 e int8 y un runtime de Google derivado de TensorFlow Lite (LiteRT, antes conocido como TensorFlow Lite; el conversor de PyTorch es `litert-torch`, antes `ai-edge-torch`).

El modelo original es un VLM híbrido de la familia LFM2.5 con variante de 450M parámetros, pipeline `image-text-to-text`, que acepta texto e imágenes como entrada. El archivo int4 recomendado ocupa 0,42 GB, lo que lo convierte en una opción viable incluso en un Mac con CPU o en un móvil. La versión publicada en este repositorio tiene una advertencia importante: los archivos con los grafos de visión "stock" solo procesan el cuarto superior de la imagen, por lo que en preguntas posicionales se recomienda usar los archivos `fixB`.

Es relevante ahora porque demuestra que un VLM usable (OCR, descripción de imágenes, preguntas de imagen) cabe en menos de medio gigabyte y se ejecuta en navegador mediante WebGPU o en NPUs de teléfonos (Snapdragon SM8850, Google Tensor G6 con paquetes AOT precompilados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Portable/híbrida (Liquid); el repo usa runtime LiteRT-LM, base de la familia LFM2.5 |
| Parametros totales | 450M (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 e int8 (archivos `.litertlm`) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (etiqueta `license: other`) |
| Formato de pesos | LiteRT-LM (`.litertlm`); también exportable a GGUF? no disponible |

## Arquitectura y entrenamiento

El modelo base es `LiquidAI/LFM2.5-VL-450M`, de arquitectura híbrida Liquid (etiquetas `hybrid` y `liquid` en el repo). La distribución de litert-community es una conversión cuantizada del original a LiteRT-LM, un formato empaquetado que incluye el encoder de visión, el adaptador de visión y la metadata de placeholders de imagen de LFM2, de modo que `litert-lm run … --attachment photo.png` funciona de extremo a extremo tanto en texto como en imagen.

El repo ofrece varios ficheros: `_int4`, `_int8`, `_int4_fixB`, `_int4_fixB_v0200`, `_int8_fixB`, `_int8_fixB_v0200`, además de paquetes NPU AOT precompilados con caché dividida para Snapdragon SM8850 y Google Tensor G6. Los ficheros con sufijo `v0200` están pensados para LiteRT-LM 0.20.0 o superior. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO en la documentación proporcionada. Como referencia de fidelidad de la conversión, la model card menciona una medición de `litert-torch.convert` con error de 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05), aunque esa medición corresponde al conversor general, no a este modelo.

## Capacidades

- Generación de texto e imagen-a-texto (`image-text-to-text`): permite preguntar por el contenido de una imagen adjunta.
- OCR de texto presente en imágenes: funciona correctamente en sujetos dominantes grandes (ejemplo verificable en Mac M4 Max: respuesta `The text in this image says "HELLO".` con `photo.png`).
- Descripción y captioning de imágenes.
- Preguntas de color y atributos globales de la imagen.
- Preguntas posicionales (localizar, contar, enumerar, "qué hay abajo"): solo con los archivos `fixB`; en los archivos "stock" pueden devolver respuestas incorrectas sin error.
- Multilingüe: no disponible como dato explícito; el modelo responde en el idioma de la pregunta (ejemplo en inglés).
- Tool calling / function calling: no disponible.
- Capacidades de agente / razonamiento multi-paso: no disponible.
- Ejecución en navegador (WebGPU) mediante la demo web de LiteRT-LM.
- Ejecución en NPU de móvil (Snapdragon SM8850, Tensor G6) con paquetes AOT precompilados.

## Casos de uso

- OCR en dispositivo para aplicaciones Android: con el paquete `int4_fixB_v0200.litertlm` (0,42 GB) y el runtime LiteRT se puede leer texto de fotos en tiempo real sin conexión ni envío a servidor; útil para escaneo de documentos o recibos en apps offline.
- Descripción de imágenes para accesibilidad: en un navegador con WebGPU (demo LiteRT-LM), el modelo puede generar descripciones de fotos para usuarios invidentes sin subir la imagen a la nube, lo que preserva la privacidad.
- Clasificación visual de bajo coste en edge: por ejemplo, verificar que una foto muestra la cámara, el producto o el documento esperado en un pipeline IoT con CPU, aprovechando que cabe en 0,42 GB.
- Asistente multimodal embebido en móvil: como modelo de primera línea en un flujo de "chat con imágenes", delegando a un modelo mayor solo las consultas que no resuelva; el archivo int4 explicó correctamente por qué el cielo es azul en una frase, en x86 y arm64 Linux.
- Demo y prototipado en web: la demo `chat/index.html` de LiteRT-LM carga `web/LFM2.5-VL-450M_int4_fixB.litertlm` (407 MB) desde la rama `web`, útil para validar un caso de uso sin instalar nada.
- Investigación sobre cuantización y runtimes: este repo incluye comparativas de `int4` frente a `int8` con errores documentados (repetición en int8 con LiteRT-LM 0.21.0, salida garbled con GPU de 0.19.2), lo que lo convierte en un banco de pruebas útil para estudiar comportamiento de cuantización en modelos pequeños.
- Verificación de documentos en campo (agricultura, logística, inspección): el modelo puede ejecutarse en un móvil con NPU AOT y responder preguntas sobre la imagen; conviene evitar preguntas posicionales con archivos stock.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 0,42 GB para `int4_fixB_v0200` (archivo en disco de 0,42 GB; 0,41 GB en la descripción); existe variante `int8_fixB` de mayor tamaño (tamaño exacto no disponible). El repo completo pesa 8,5 GB porque incluye todos los ficheros.
- GPU recomendadas: no se enumeran A100/H100/RTX 4090; el foco es on-device. Compatible con GPU de Mac M4 Max mediante WebGPU (litert-lm 0.20.0) y con CPU de Mac/Linux.
- ¿Cabe en consumer GPU? Es un modelo orientado a CPU, GPU integrada y NPU de móvil; cualquier GPU consumer lo ejecutaría, aunque no hay datos de rendimiento específicos.
- Opciones de despliegue: LiteRT-LM (`uvx --from litert-lm==0.20.0 litert-lm run --from-huggingface-repo=litert-community/LFM2.5-VL-450M …`), LiteRT (antes TensorFlow Lite), navegador con WebGPU, NPU móvil con paquetes AOT precompilados, y conversión desde PyTorch con `litert-torch`. vLLM, llama.cpp, Ollama o TGI no están mencionados como soportados.
- Latencia y throughput: no disponibles de forma sistemática. Como anécdota, se menciona que el archivo int4 explicó por qué el cielo es azul "en una frase" en x86 y arm64 Linux, y que `_int4_fixB_v0200` imprime correctamente el resultado de OCR en un Mac M4 Max con LiteRT-LM 0.20.0.
- Requisito de versión: `litert-lm 0.20.0` desde PyPI requiere Python 3.10 o superior. En GPU, usar `_int4_fixB_v0200`, `_int4_v0200` o `_int8_v0200` con LiteRT-LM 0.20.0; con 0.19.2 en GPU se obtiene texto garbled sin error.
- En NPU móvil: los archivos `_v0200` no se probaron en teléfono; para NPU se recomienda usar los paquetes AOT precompilados con caché dividida (Snapdragon SM8850 o Tensor G6).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-450M (LiteRT-LM, este repo) | 450M | no disponible | sin benchmarks publicados | lfm-open-license-v1.0 | Hugging Face (litert-community) |
| Litert-community / LFM2.5-VL-3B | 3B | no disponible | sin datos en esta ficha | no disponible | Hugging Face (litert-community), misma familia y formato |
| LiquidAI / LFM2.5-VL-450M (modelo original) | 450M | no disponible | sin datos en esta ficha | lfm-open-license-v1.0 | Hugging Face (LiquidAI), formato PyTorch |

La comparación con modelos de partículas (p. ej. PaliGemma o Qwen-VL pequeños) no está soportada por los datos proporcionados; no disponible.

## Limitaciones y advertencias

- Problema conocido en `_int4_v0200`, `_int8_v0200`, `_int4` e `_int8` (grafos de visión "stock"): solo llega al modelo el cuarto superior de la imagen. Las respuestas posicionales (localizar, contar, enumerar) pueden ser incorrectas sin error; los archivos `fixB` reparan este problema. Para preguntas de imagen usar `LFM2.5-VL-450M_int4_fixB_v0200.litertlm` (CPU o GPU con LiteRT-LM 0.20.0) o `LFM2.5-VL-450M_int8_fixB.litertlm` en CPU.
- Con LiteRT-LM 0.21.0 en CPU, los archivos `LFM2.5-VL-450M_int8_fixB_v0200.litertlm` y `LFM2.5-VL-450M_int8_v0200.litertlm` pueden repetir texto minutos sin terminar ("The sky is blue because of the light that is blue is blue is blue …"). Usar `int4_fixB_v0200` o `int8_fixB` (sin `_v0200`).
- En GPU con litert-lm 0.19.2 se obtuvo salida garbled con error 0; usar LiteRT-LM 0.20.0 y archivos `_v0200`.
- Descargas incompletas: el CLI de litert-lm puede conservar un fichero incompleto en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-450M/` y reutilizarlo sin comprobar tamaño, causando boot error (bus error, código 138) o `too large for file size`. Borrar el archivo y reintentar.
- Las etiquetas de razonamiento no están documentadas para este modelo.
- Restricciones de licencia: `lfm-open-license-v1.0` (etiqueta `license: other`); no se detallan las condiciones en la información disponible, por lo que conviene revisar el fichero LICENSE antes de uso comercial.
- Alucinación y sesgos: no se dispone de evaluación; con 450M parámetros y cuantización int4, la fiabilidad en tareas complejas o preguntas encadenadas es limitada.
- Sesgo de idioma: los idiomas soportados no están declarados; la única evidencia de uso es en inglés.
- La demostración web descarga el modelo desde la rama `web` y puede mostrar "Failed to load model"; en ese caso hay que seleccionar Vision = CPU en "Experimental".

## Enlaces

- Hugging Face (este repo): https://huggingface.co/litert-community/LFM2.5-VL-450M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Modelo hermano mayor: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=hf://litert-community/LFM2.5-VL-450M@web/LFM2.5-VL-450M_int4_fixB.litertlm
- Medición de fidelidad de litert-torch (benchmark Android): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Fichero recomendado int4 fixB: https://huggingface.co/litert-community/LFM2.5-VL-450M/blob/main/LFM2.5-VL-450M_int4_fixB_v0200.litertlm
