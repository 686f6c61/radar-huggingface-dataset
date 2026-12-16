# litert-community/LFM2.5-VL-3B

## Resumen

LFM2.5-VL-3B es un modelo de visión-lenguaje (VLM) de 3.000 millones de parámetros desarrollado originalmente por LiquidAI y convertido por la comunidad litert-community al formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo (on-device) con el runtime LiteRT-LM de Google, el nuevo nombre de TensorFlow Lite. El modelo base es de arquitectura híbrida "liquid" (no un transformer denso convencional) y está especializado en tareas image-text-to-text, es decir, comprender imágenes junto con instrucciones en texto.

La relevancia de esta conversión es que permite ejecutar un VLM de 3B en hardware de borde (móviles Android, Mac con WebGPU) sin depender de la nube. Según las mediciones publicadas en la model card, la variante int8 alcanza entre 18,77 y 20,23 tokens/s de decodificación en un Galaxy S26, con un time-to-first-token de 0,33 a 0,95 s según el backend (GPU o CPU). El repositorio incluye varias cuantizaciones (int8, int4, int4 con visión corregida y builds `_v0200` para LiteRT-LM 0.20.0).

La licencia es la LFM Open License v1.0, una licencia abierta propia de LiquidAI con condiciones específicas, no equivalente a Apache 2.0 ni MIT. El repo ocupa 37,5 GB e incluye múltiples variantes del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida "liquid" (familia LFM2, no transformer denso estándar); incluye encoder de visión, adaptador de visión y decoder de texto |
| Parametros totales | 3.000 millones (3B, según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (`LFM2.5-VL-3B_int8.litertlm`), int4 (`LFM2.5-VL-3B_int4.litertlm`, 2,35 GB), int4 con visión corregida (`LFM2.5-VL-3B_int4_fixB.litertlm`), builds `_v0200` (`LFM2.5-VL-3B_int4_fixB_v0200.litertlm`) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm-open-license-v1.0`) |
| Formato de pesos | LiteRT-LM (`.litertlm`); modelo base en formato original de LiquidAI (no especificado en la información disponible) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia LFM2 de LiquidAI, descrita en los tags como arquitectura híbrida "liquid". La model card indica que el modelo realiza un pixel-unshuffle 2×2 dentro del adaptador de visión en lugar de dentro del encoder, un detalle relevante para la compatibilidad con el runtime LiteRT-LM (ver la sección de limitaciones). El pipeline es image-text-to-text: el modelo recibe una imagen adjunta y una instrucción de texto y genera una respuesta textual.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La conversión a LiteRT-LM se realizó con `litert_torch` (antiguo `ai-edge-torch`), el conversor de PyTorch de LiteRT; la model card cita una medición en la que un modelo PyTorch convertido sin modificar con `litert_torch.convert` coincidió con el original con un error de 4e-7 en un Galaxy S26.

## Capacidades

- Comprensión de imágenes y texto (image-text-to-text): descripción de imágenes, preguntas sobre el contenido visual, OCR de sujetos dominantes.
- Generación de texto condicionada por imagen adjunta mediante `--attachment` en la CLI de `litert-lm`.
- Detección y localización de objetos en imágenes: la model card reporta que la variante `int4_fixB_v0200` respondió a dos peticiones de búsqueda en una foto con una caja (bounding box) cada una en un Pixel 11 Pro.
- Ejecución en dispositivo (edge/on-device) con LiteRT-LM en Android (GPU o CPU) y en Mac (WebGPU).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo de pensamiento: no disponible.

## Casos de uso

- **Asistente visual en móvil Android**: integrar el modelo en una app Android con LiteRT-LM para responder preguntas sobre fotos del usuario sin enviar datos a la nube. El throughput medido (18,77–20,23 tok/s de decodificación en un Galaxy S26) es suficiente para una interacción conversacional fluida.
- **OCR y descripción de documentos en dispositivo**: la model card confirma que el OCR de sujetos dominantes grandes funciona incluso con los grafos de visión estándar, por lo que es adecuado para leer titulares, carteles o capturas con texto grande en un dispositivo de borde.
- **Detección de objetos en capturas de pantalla**: la variante `int4_fixB_v0200` devolvió cajas de localización en un Pixel 11 Pro; sirve para localizar elementos de interfaz en capturas para automatización de tareas (screen agents).
- **Chat web local sin instalación**: el demo web de LiteRT-LM permite cargar `LFM2.5-VL-3B_int4.litertlm` (2,35 GB) directamente en el navegador para pruebas rápidas de visión-lenguaje.
- **Prototipado de VLM en Mac**: con `litert-lm` 0.20.0 desde PyPI y `--backend gpu` (WebGPU), se puede validar un pipeline de visión-lenguaje localmente en un Mac M4 Max antes de portarlo a móvil.
- **Clasificación y anotación de imágenes en campo**: en escenarios sin conectividad (inspección, inventario), el modelo int8 puede ejecutarse en CPU de móvil con TTFT de 0,79–0,95 s y prefill de 228–277 tok/s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de inferencia en dispositivo:

| Dispositivo / backend | Decode (tok/s) | Prefill (tok/s) | TTFT (s) | Versión |
|---|---|---|---|---|
| Galaxy S26, GPU | 20,15–20,23 | 670–744 | 0,33–0,36 | LiteRT-LM 0.16.0 |
| Galaxy S26, CPU | 18,77–19,87 | 228–277 | 0,79–0,95 | LiteRT-LM 0.16.0 |

Estas mediciones corresponden a `LFM2.5-VL-3B_int8.litertlm` con un prompt solo de texto.

## Requisitos de hardware

- **VRAM / memoria**: la variante int4 ocupa 2,35 GB en disco; la int8 es mayor (tamaño exacto no disponible). El repo completo ocupa 37,5 GB por incluir todas las variantes.
- **GPU recomendadas**: no hay requisitos de GPU de escritorio publicados. Las mediciones son en móvil (Galaxy S26, Pixel 11 Pro) y en Mac M4 Max con WebGPU.
- **Consumer GPU**: no se documenta soporte para RTX 4090 u otras GPUs de escritorio; el runtime objetivo es LiteRT-LM en dispositivos de borde.
- **Opciones de despliegue**: LiteRT-LM (`litert-lm` CLI desde PyPI, versión 0.20.0 o superior para los builds `_v0200`; requiere Python 3.10+), apps Android con `com.google.ai.edge.litert:litert`, y demo web en navegador. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: ver tabla de benchmarks (18,77–20,23 tok/s decode; TTFT 0,33–0,95 s en Galaxy S26).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (mismo tamaño o misma tarea) para establecer una comparativa con cifras. Como referencia estructural, el modelo base es `LiquidAI/LFM2.5-VL-3B`, del que esta conversión es una variante cuantizada en formato LiteRT-LM; la diferencia principal es el formato de pesos y el runtime objetivo (on-device frente a inferencia en servidor).

## Limitaciones y advertencias

- **Bug conocido en los grafos de visión estándar**: en LiteRT-LM 0.16.0 y 0.17.0, solo el cuarto superior de la imagen llega al modelo. La descripción, preguntas de color y OCR de sujetos grandes funcionan, pero las respuestas posicionales (localizar, contar, enumerar) pueden ser incorrectas sin error visible. Causa: el modelo hace el pixel-unshuffle 2×2 en el adaptador y el runtime asume que está en el encoder (issue LiteRT-LM#3246). Afecta a toda la familia LFM2.5-VL con grafos estándar.
- **Build corregido disponible**: `LFM2.5-VL-3B_int4_fixB.litertlm` reexporta los grafos de visión con el unshuffle dentro del encoder; en la prueba de 16 bandas devolvió las 16 (frente a `1 1 2 2 3 3 4 4 1` del archivo estándar) y 10/10 frente a 2/10 en una captura de móvil con 10 objetivos.
- **Compatibilidad de versiones**: los archivos `_v0200` requieren LiteRT-LM 0.20.0; con 0.19.2 en GPU producen texto corrupto sin error y con código de salida 0.
- **Descargas incompletas**: la CLI de `litert-lm` puede conservar un archivo incompleto en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-3B/` y reutilizarlo sin comprobar el tamaño, provocando bus errors (código 138 en Mac) o errores "too large for file size". Hay que borrar el archivo y reintentar.
- **Demo web**: si falla con "Failed to modify graph with delegate", hay que poner Vision en CPU en Experimental y enviar un mensaje de texto para recargar.
- **Licencia**: LFM Open License v1.0, con condiciones propias; revisar el archivo LICENSE antes de uso comercial.
- **Idiomas y contexto**: no disponibles; no se puede asumir soporte multilingüe ni una ventana de contexto concreta.
- **Riesgo de alucinación**: no documentado en la información disponible; como todo VLM, puede generar descripciones plausibles pero incorrectas, especialmente con el bug de visión estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-3B
- Issue LiteRT-LM#3246 (bug de visión): https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Scripts de corrección de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/reexport_vision_unshuffle.py y https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/repack_vision.py
- Ficha de medición edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-vl-3b-int8/CARD.md
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
