# litert-community/LFM2.5-VL-3B

## Resumen

LFM2.5-VL-3B es un modelo de visión-lenguaje (VLM) de LiquidAI, de 3.000 millones de parámetros y arquitectura híbrida con capas convolucionales líquidas, publicado también en este repositorio como conversión cuantizada al formato LiteRT-LM (`.litertlm`) a cargo de la comunidad `litert-community`. El objetivo de esta conversión es permitir la inferencia completamente en dispositivo (móvil, portátil, embebido) con el runtime LiteRT-LM de Google, heredero de TensorFlow Lite, sin necesidad de GPU de servidor.

La relevancia de esta ficha radica en dos aspectos: por un lado, demuestra que un VLM de 3B puede ejecutarse en un smartphone con velocidades de decodificación de 18 a 20 tokens por segundo; por otro, documenta con inusual detalle un fallo conocido en los grafos de visión estándar que afecta a las respuestas posicionales sobre imágenes, con ficheros alternativos (`fixB`) que lo corrigen.

El repositorio ocupa 44,6 GB porque agrupa múltiples variantes (int4, int8, `fixB`, `_v0200`) y sus adaptadores de visión, no un único fichero de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM híbrida «liquid» (attention + capas convolucionales líquidas); encoder de visión más adaptador de visión y decodificador de lenguaje |
| Parametros totales | 3.000 millones (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 e int8 (ficheros `.litertlm`) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (`other`) |
| Formato de pesos | LiteRT-LM (`.litertlm`), cuantizado desde pesos del modelo base |

## Arquitectura y entrenamiento

El modelo base `LiquidAI/LFM2.5-VL-3B` es un VLM de arquitectura híbrida con capas de atención y capas convolucionales líquidas, que combinan atención explícita con operadores lineales de estado para reducir coste de memoria y cómputo en secuencias largas. Sobre ese modelo, la conversión añade el encoder de visión, el adaptador que proyecta los embeddings visuales al espacio del decodificador y los metadatos del marcador de posición de imagen de LFM2, de modo que el runtime LiteRT-LM pueda procesar texto e imagen en una única sesión.

La arquitectura de este repositorio no es entrenada desde cero: se trata de una cuantización y conversión del modelo base mediante `litert-torch` (antes `ai-edge-torch`), orientada al formato `.litertlm` de LiteRT-LM. No se ha publicado en la información disponible el detalle de los datos de entrenamiento del modelo original (número de tokens, composición del dataset ni si hubo RLHF o DPO). Como detalle técnico destacable de la familia, la implementación del modelo realiza un *pixel-unshuffle* 2×2 dentro del adaptador de visión y no en el encoder, lo que provoca el fallo crítico descrito en la sección de limitaciones.

## Capacidades

- Generación de texto en inglés con respuestas descriptivas y vocabulario natural (se ha verificado en un Mac M4 Max una respuesta coherente describiendo una imagen).
- Preguntas y respuestas sobre imágenes (pipeline `image-text-to-text`): descripción de imágenes, preguntas de color, OCR de sujetos dominantes.
- Respuestas con coordenadas o cajas delimitadoras («find something in a photo, each with one box» en un Pixel 11 Pro), lo cual habilita detección/localización básica, aunque con las salvedades del fallo conocido.
- Ejecución 100 % local en dispositivo mediante LiteRT-LM, con backend CPU, GPU (incluido WebGPU en macOS) o reparto encoder en CPU y decodificador en GPU.
- Conversación multi-turno en el demo web del chat de LiteRT-LM, con adjuntado de imágenes mediante el botón `+`.
- No hay información disponible sobre soporte de *tool calling*, agentes, razonamiento multi-paso ni vision/audio distintos de la imagen.

## Casos de uso

- **Descripción y etiquetado de imágenes en aplicaciones móviles**: la conversión está pensada para ejecutarse en CPU o GPU de smartphones (Galaxy S26, Pixel 11 Pro) con 18–20 tokens/s de decodificación, suficiente para generar descripciones de producto o alt-text sin enviar datos a la nube.
- **Accesibilidad asistida en dispositivos Android**: captura de pantalla, lectura de etiquetas y descripción de objetos mediante OCR de sujetos dominantes; el modelo conserva buena capacidad en preguntas de color y texto principal.
- **Búsqueda visual básica con retorno de caja**: en el caso validado (Pixel 11 Pro, LiteRT-LM 0.20.1, decodificador en GPU y encoder de visión en CPU), el modelo devuelve una caja por petición con `LFM2.5-VL-3B_int4_fixB_v0200.litertlm`, utilizable en apps de recorte automático o selección de objetos.
- **Procesamiento de documentos escaneados (parcial)**: funciona para OCR de sujetos grandes y dominantes, por lo que es apto para lectura de encabezados, títulos o etiquetas principales, no para enumeraciones exhaustivas.
- **Prototipado de aplicaciones VLM *offline***: el demo web de LiteRT-LM (`web` branch, 2,35 GB int4) permite probar el modelo en navegador con WebGPU sin infraestructura, útil para validar flujos antes de embeber el runtime.
- **Automatización en dispositivos de borde con Linux ARM64**: el fichero int4 `fixB_v0200` se comporta coherentemente en Linux arm64 al generar textos largos, a diferencia de los int8 `_v0200`, lo que lo hace adecuado para cajas de borde con CPU ARM.

## Benchmarks y rendimiento

Mediciones en dispositivo publicadas por el repositorio (Galaxy S26, LiteRT-LM 0.16.0, prompt solo-texto, `LFM2.5-VL-3B_int8.litertlm`, edge-compat):

| Configuración | Decode (tok/s) | Prefill (tok/s) | TTFT (s) |
|---|---|---|---|
| Galaxy S26, GPU | 20,15 – 20,23 | 670 – 744 | 0,33 – 0,36 |
| Galaxy S26, CPU | 18,77 – 19,87 | 228 – 277 | 0,79 – 0,95 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM/RAM**: no se ofrece cifra de VRAM; el fichero int4 de la rama `web` ocupa 2,35 GB, lo que orienta el presupuesto de memoria en torno a 2–3 GB para int4 y el doble para int8.
- **GPU recomendadas**: no aplica en el sentido clásico; el destino son GPUs integradas de móvil y portátil. Se ha validado en Galaxy S26 (GPU), Pixel 11 Pro (decodificador en GPU, encoder de visión en CPU) y Mac M4 Max (WebGPU en macOS con litert-lm 0.20.0).
- **Compatibilidad consumer**: no cabe en GPU discretas en el sentido de inferencia con vLLM o llama.cpp; el despliegue es exclusivamente con LiteRT-LM.
- **Opciones de despliegue**: LiteRT-LM (`uvx --from litert-lm==0.20.0 litert-lm run --from-huggingface-repo=litert-community/LFM2.5-VL-3B <fichero> --backend gpu --prompt ... --attachment ...`), librería Android `com.google.ai.edge.litert:litert`, y demo web en navegador. Requiere Python 3.10 o superior en PyPI.
- **Latencia y throughput**: 0,33–0,36 s de TTFT en GPU móvil y 0,79–0,95 s en CPU; decodificación de 18–20 tok/s (por encima de la velocidad de lectura humana), suficiente para chat interactivo en móvil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato de despliegue | Observación |
|---|---|---|---|---|---|
| litert-community/LFM2.5-VL-3B (esta ficha) | 3B | no disponible | lfm-open-license-v1.0 | LiteRT-LM (`.litertlm`), int4/int8 | Conversión on-device de un VLM híbrido; fallo posicional en grafos de visión estándar |
| LiquidAI/LFM2.5-VL-3B | 3B | no disponible | lfm-open-license-v1.0 | safetensors (formato original, no confirmado en la información de esta ficha) | Modelo base sin cuantizar para servidor; normalmente requiere framework tipo Transformers |
| Modelos VLM on-device de 3B de otros proveedores | 3B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparativa cuantitativa con MMLU o similares no es posible con la información disponible.

## Limitaciones y advertencias

- **Fallo conocido en respuestas posicionales**: con los grafos de visión estándar (`LFM2.5-VL-3B_int8.litertlm`, `_int8_v0200`, `_int4`, `_int4_v0200`), solo la cuarta parte superior de la imagen llega al modelo en las versiones 0.16.0, 0.17.0, 0.21.0 y 0.22.0.dev20261221. Las preguntas de localizar, contar, enumerar o «cuál está abajo» pueden devolver respuestas incorrectas sin error Y con salida bien formada. Causa raíz reportada en LiteRT-LM#3246 (hipótesis de factor de reducción en la ruta de visión).
- **Ficheros con reparación**: para int4 usar `LFM2.5-VL-3B_int4_fixB_v0200.litertlm` (CPU, o GPU con LiteRT-LM 0.20.0). Para int8 en CPU, `LFM2.5-VL-3B_int8_fixB.litertlm` (sin `_v0200`).
- **Frases rotas en int8 con LiteRT-LM 0.21.0 en CPU**: `_int8_fixB_v0200` y `_int8_v0200` pueden producir oraciones cortadas en respuestas largas («She froze ran froze to the small door, hoping for a friend.»). El fichero int4 no mostró ese problema en la misma prueba (Linux arm64, 2026-12-24).
- **GPU en versiones antiguas**: con litert-lm 0.19.2 en PyPI (Mac M4 Max, GPU), `_int4_fixB_v0200`, `_int4_v0200` y `_int8_v0200` imprimieron texto corrupto sin error y con estado de salida 0. Usar LiteRT-LM 0.20.0 en GPU.
- **Descargas incompletas**: el CLI puede dejar un fichero truncado en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-3B/` y reutilizarlo sin comprobar el tamaño, causando un bus error (código 138 en macOS) o errores `too large for file size`. Borrar el fichero y reintentar.
- **Demo web**: si falla con «Failed to modify graph with delegate», fijar **Vision** en **CPU** en Experimental del panel lateral y reenviar un mensaje de texto; el demo descarga la rama `web` del fichero int4 (2,35 GB), no la de `main`.
- **Licencia**: `lfm-open-license-v1.0` (etiquetada como `other`), no Apache-2.0 ni MIT. Antes de uso comercial es obligatorio revisar los términos del fichero LICENSE incluido en el repositorio.
- **Idiomas**: no se han declarado en la model card; las pruebas documentadas se han realizado en inglés.
- **Sesgos y alucinaciones**: no disponibles en la información proporcionada; como cualquier VLM, hay riesgo de describir contenido no visible o inventar posición cuando la imagen no cabe completa en el presupuesto del encoder (efecto directo del fallo anterior).
- **Tamaño del repositorio**: 44,6 GB totales; descargar solo el fichero necesario, no el repo completo.

## Enlaces

- Repositorio principal: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Issue del fallo de visión: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Demo web: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-3B
- Ficha de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-vl-3b-int8/CARD.md
