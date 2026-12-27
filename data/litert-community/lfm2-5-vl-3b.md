# litert-community/LFM2.5-VL-3B

## Resumen

LFM2.5-VL-3B en formato LiteRT-LM es la conversión de `LiquidAI/LFM2.5-VL-3B`, un modelo de visión-lenguaje (image-text-to-text) de 3.000 millones de parámetros con arquitectura híbrida de tipo Liquid, publicado por la comunidad `litert-community` para su ejecución en dispositivos (móviles, CPUs y GPU de ordenador de sobremesa) mediante el runtime LiteRT-LM de Google, el nuevo nombre de TensorFlow Lite (`com.google.ai.edge.litert:litert`). El repositorio empaqueta el modelo en archivos `.litertlm` cuantizados a int4 e int8, con el codificador visual, el adaptador de visión y los metadatos de *image placeholder* de LFM2 ya integrados, de modo que una única llamada a `litert-lm run --attachment foto.png` resuelve texto e imagen de extremo a extremo.

Es relevante porque demuestra que un VLM de 3B con decodificación de imagen puede correr íntegramente en un smartphone moderno con velocidades interactivas: en un Galaxy S26 con LiteRT-LM 0.16.0 y el archivo int8, la decodificación alcanza 20,15-20,23 tok/s sobre GPU (prefill 670-744 tok/s, TTFT 0,33-0,36 s) y 18,77-19,87 tok/s sobre CPU (prefill 228-277 tok/s, TTFT 0,79-0,95 s). Además, el repositorio documenta de forma exhaustiva problemas conocidos y rutas de archivo recomendadas, algo poco habitual y muy útil para quien despliega en producción.

La conversión incluye paquetes AOT precompilados para NPU de teléfono (Snapdragon SM8850 y Google Tensor G6) y una demo de chat web que descarga el modelo directamente en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de tipo Liquid (tag `hybrid`, `liquid`), con codificador visual y adaptador de visión |
| Parametros totales | 3B (según nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (`int4`, `int4_fixB`, `int4_fixB_v0200`) e int8 (`int8`, `int8_v0200`, `int8_fixB`, `int8_fixB_v0200`); archivos int4 de 2,35-2,37 GB |
| Idiomas soportados | no disponible |
| Licencia | `lfm-open-license-v1.0` (etiqueta `license: other`, con enlace `LICENSE` en el repo) |
| Formato de pesos | `.litertlm` (LiteRT-LM), además de los pesos originales del modelo base `LiquidAI/LFM2.5-VL-3B` |

Datos adicionales del repositorio: tamaño total del repo 44,6 GB, 3.406 descargas y 3 likes en el momento de la consulta, biblioteca `litert-lm`, pipeline `image-text-to-text`. Existen paquetes AOT precompilados para NPU y paquetes con caché dividida (*split cache packages*), documentados en una sección propia del README.

## Arquitectura y entrenamiento

El modelo subyacente es `LiquidAI/LFM2.5-VL-3B`, un modelo de visión-lenguaje con arquitectura híbrida de tipo Liquid, es decir, una mezcla de bloques de atención y de capas recurrentes/convolucionales características de la familia LFM2 de Liquid AI. Sobre el decodificador de texto se añade un codificador visual y un adaptador (proyección) que traduce las características de imagen al espacio de tokens del modelo; el README confirma que cada archivo `.litertlm` lleva embebidos el codificador visual, el adaptador y los metadatos de *image placeholder* de LFM2. El modelo original está etiquetado en Hugging Face como `base_model_relation: quantized`, lo que indica que la conversión parte de los pesos cuantizados del modelo base.

La conversión a LiteRT-LM la realiza la comunidad `litert-community` usando `litert-torch` (el renombrado `ai-edge-torch`), el conversor de PyTorch de LiteRT. No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla en la model card ninguna innovación de inferencia (decodificación especulativa, atención lineal) más allá de la propia arquitectura híbrida y de la compilación AOT para NPU.

El repositorio incluye una variante `fixB` de los grafos de visión que corrige el problema conocido descrito en la model card: en los archivos con grafos de visión estándar, solo el cuarto superior de la imagen llega al modelo, de modo que las respuestas posicionales (localizar, contar, enumerar, "cuál está abajo") pueden ser incorrectas sin error visible, aunque el etiquetado, las preguntas de color y el OCR de un sujeto grande dominante siguen funcionando.

## Capacidades

- Generación de texto y descripción de imágenes (*captioning*) con preguntas sobre el contenido visual.
- OCR de sujetos grandes y dominantes, y preguntas sobre color.
- Respuestas posicionales fiables (localizar, contar, enumerar objetos) únicamente con los archivos `fixB`, según la model card.
- Detección/localización con cajas (*box*) verificada en un Pixel 11 Pro: en una prueba con LiteRT-LM 0.20.1 (decodificador de texto en GPU, codificador visual en CPU) el archivo `int4_fixB_v0200` respondió a dos peticiones de localización en una foto, cada una con una caja.
- Inferencia multimodal texto+imagen de extremo a extremo en LiteRT-LM 0.20.0 (verificado en Mac M4 Max con `int4`, `int8`, `int4_fixB` y sus variantes `_v0200`).
- Ejecución en CPU, GPU (WebGPU en Mac) y NPU de smartphone mediante AOT precompilado (Snapdragon SM8850, Google Tensor G6).
- Soporte de *tool calling*, agentes, modo *thinking*, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en smartphone: el modelo cabe en 2,35-2,37 GB en int4 y corre a ~20 tok/s en GPU de Galaxy S26, lo que permite un asistente de cámara que describa escenas y responda preguntas en tiempo real sin conexión al servidor.
- Lectura de documentos en el dispositivo: el pipeline image-text-to-text y el OCR de sujetos dominantes permiten extraer texto de capturas, etiquetas y carteles en una app Android, evitando enviar datos sensibles a la nube.
- Accesibilidad para personas con discapacidad visual: descripción de imágenes en directo con TTFT de 0,33-0,36 s en GPU, adecuada para un flujo conversacional de baja latencia.
- Clasificación y etiquetado de imágenes en el borde: procesamiento por lotes de fotos en CPU (18,77-19,87 tok/s de decodificación) para añadir metadatos descriptivos en galerías sin backend.
- Búsqueda visual localizada en fotos: con los archivos `fixB`, preguntas del tipo "encuentra el objeto X en la foto" devuelven cajas de localización, útil en apps de inventario o control de calidad en campo.
- Demo y prototipado en navegador: la LiteRT-LM Web chat demo carga el modelo desde el repo (rama `web`, 2,35 GB) y permite validar el comportamiento multimodal sin instalar nada, útil para evaluaciones rápidas antes de integrar.
- Automatización de escritorio en Mac: `uvx --from litert-lm==0.20.0 litert-lm run --backend gpu` sobre WebGPU permite scripts locales que describan imágenes generadas por otros procesos (por ejemplo, capturas de un pipeline de diseño).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Los únicos datos medidos disponibles son de rendimiento en dispositivo con LiteRT-LM 0.16.0 sobre un Galaxy S26 con `LFM2.5-VL-3B_int8.litertlm` y prompt de solo texto:

| Configuración | Decode (tok/s) | Prefill (tok/s) | TTFT (s) |
|---|---:|---:|---:|
| Galaxy S26 · LiteRT-LM 0.16.0 · GPU | 20,15-20,23 | 670-744 | 0,33-0,36 |
| Galaxy S26 · LiteRT-LM 0.16.0 · CPU | 18,77-19,87 | 228-277 | 0,79-0,95 |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los archivos int4 de 2,35-2,37 GB sugieren un consumo de memoria del orden de 2,5-3 GB para pesos más estados de la *kv cache* y del codificador visual; la cifra exacta no está publicada.
- GPU de escritorio: probado con éxito en un Mac M4 Max con litert-lm 0.20.0 desde PyPI usando `--backend gpu` (WebGPU). No hay datos de A100, H100 ni RTX 4090, que no son el objetivo de la conversión.
- Móviles: Galaxy S26 (GPU y CPU, con LiteRT-LM 0.16.0) y Pixel 11 Pro (Android, LiteRT-LM 0.20.1, texto en GPU y visión en CPU). Los paquetes AOT para NPU cubren Snapdragon SM8850 y Google Tensor G6.
- CPU genérica: `LFM2.5-VL-3B_int4_fixB_v0200.litertlm` es el archivo recomendado para CPU, tanto para Mac como para teléfono; en CPU con LiteRT-LM 0.21.0 debe usarse `int4_fixB_v0200` o, para int8, `int8_fixB` (sin sufijo `_v0200`).
- Despliegue: único runtime documentado LiteRT-LM (CLI `litert-lm` desde PyPI, requiere Python 3.10+; también desde Android con `com.google.ai.edge.litert:litert` ligado a litert-lm). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Matiz de compatibilidad GPU: con litert-lm 0.19.2 en el GPU de un Mac M4 Max, `int4_fixB_v0200`, `int4_v0200` e `int8_v0200` produjeron texto corrupto sin error y con código de salida 0; en GPU es necesario LiteRT-LM 0.20.0 o superior.
- Latencia y throughput: ver tabla de benchmarks (TTFT de 0,33-0,36 s en GPU de móvil; 0,79-0,95 s en CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `litert-community/LFM2.5-VL-3B` (esta ficha) | 3B | no disponible | `.litertlm` (int4/int8) | `lfm-open-license-v1.0` | Hugging Face, demo web LiteRT-LM |
| `LiquidAI/LFM2.5-VL-3B` (modelo base) | 3B | no disponible | pesos originales (no detallados en la información) | `lfm-open-license-v1.0` | Hugging Face |
| Otros VLM de 3B de borde | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar la conversión con su modelo base; no hay datos de benchmarks ni de otros detalles técnicos del base para establecer una comparativa de rendimiento. Para otras alternativas de la misma categoría (VLM de ~3B para dispositivo) los datos no están disponibles en esta búsqueda.

## Limitaciones y advertencias

- Problema conocido grave en los archivos con grafos de visión estándar (`int8`, `int8_v0200`, `int4`, `int4_v0200`): solo el cuarto superior de la imagen llega al modelo. Las respuestas posicionales (localizar, contar, enumerar, "cuál está abajo") pueden ser incorrectas, con salida bien formada y sin error. Medido con litert-lm 0.16.0, 0.17.0, 0.21.0 y 0.22.0.dev20261221. Para preguntas de imagen debe usarse `LFM2.5-VL-3B_int4_fixB_v0200.litertlm` en CPU o, con LiteRT-LM 0.20.0, en GPU; para int8 en CPU, `LFM2.5-VL-3B_int8_fixB.litertlm`.
- Frases rotas en int8 sobre CPU con LiteRT-LM 0.21.0: el archivo `int8_fixB_v0200` generó "She froze ran froze to the small door, hoping for a friend." en una petición de relato de cinco frases en Linux arm64 (2026-12-24); `int8_v0200` comparte decodificador de texto. El archivo int4 no mostró este fallo.
- Texto corrupto en GPU con litert-lm 0.19.2: `int4_fixB_v0200`, `int4_v0200` e `int8_v0200` generaron texto ilegible sin error y con código de salida 0. Requiere LiteRT-LM 0.20.0 en GPU.
- Descargas incompletas: el CLI de litert-lm (0.14.0 a 0.19.1 y 0.20.0; probado en 0.19.2 y nightly) puede conservar un archivo incompleto en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-3B/` y reutilizarlo sin comprobar el tamaño, provocando *bus error* (código 138 en Mac) o el error `too large for file size`. Hay que borrar el archivo en caché y repetir la descarga.
- Licencia `lfm-open-license-v1.0`: es una licencia propia ("other"), no una licencia permisiva estándar; deben revisarse las condiciones del archivo `LICENSE` antes de uso comercial o redistribución. La información disponible no detalla sus cláusulas.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; el README advierte explícitamente de respuestas incorrectas pero bien formadas en preguntas posicionales con los archivos no `fixB`, lo que indica que el fallo puede pasar desapercibido en producción.
- Idiomas y contexto: no se especifican idiomas soportados ni longitud de contexto; no debe asumirse cobertura multilingüe amplia ni ventanas largas.
- No se ha publicado información sobre sesgos, sobre el dataset de entrenamiento ni sobre filtrados de seguridad del modelo base.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/litert-community/LFM2.5-VL-3B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Archivo recomendado GPU/CPU/Mac: https://huggingface.co/litert-community/LFM2.5-VL-3B/blob/main/LFM2.5-VL-3B_int4_fixB_v0200.litertlm
- Runtime LiteRT-LM (repositorio): https://github.com/google-ai-edge/litert-lm
- Demo de chat web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=hf://litert-community/LFM2.5-VL-3B@web/LFM2.5-VL-3B_int4_fixB.litertlm
- Registro de mediciones edge-compat (int8, Galaxy S26): https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-vl-3b-int8/CARD.md
