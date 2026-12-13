# litert-community/LFM2.5-VL-450M

## Resumen

LFM2.5-VL-450M es un modelo de visión y lenguaje (VLM) de 450 millones de parámetros desarrollado por LiquidAI y distribuido en formato LiteRT-LM por la comunidad litert-community. Combina un backbone de texto híbrido de la familia LFM2 con una torre de visión SigLIP2 compacta, y está diseñado específicamente para inferencia en dispositivo (on-device) en móviles, navegadores y equipos de consumo. El modelo base original es LiquidAI/LFM2.5-VL-450M.

La relevancia de esta ficha radica en su formato de despliegue: los pesos se publican como archivos `.litertlm` (LiteRT-LM), el runtime on-device de Google que sustituye a TensorFlow Lite. El archivo int4 ocupa solo 0.41 GB y el int8 0.56 GB, lo que permite ejecutar un VLM multimodal completo en un teléfono Android o en un navegador mediante WebGPU, sin servidor ni GPU dedicada.

La arquitectura del backbone de texto es híbrida: 16 capas que alternan convoluciones cortas con compuertas (gated short-convolutions) y atención con query agrupada (GQA), con un vocabulario de 64k tokens. La torre de visión tiene 12 capas con dimensión oculta 768 y procesa cada imagen a 512×512 píxeles, generando 256 tokens suaves por imagen. Solo admite una imagen por prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone de texto LFM2 (16 capas, convoluciones cortas con compuertas + GQA) y torre de visión SigLIP2 (12 capas, hidden 768) |
| Parametros totales | 450M (aproximado, según denominación del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4, int8 (archivos `.litertlm`); int8 dinámico en lineales de texto, convoluciones, embedding y torre de visión |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (licencia "other", enlace en LICENSE del repo) |
| Formato de pesos | `.litertlm` (LiteRT-LM); variantes `_v0200` para GPU en LiteRT-LM 0.20.0; build reparado `int4_fixB` |
| Resolucion de imagen | 512×512, 256 tokens suaves por imagen, una imagen por prompt |
| Vocabulario | 64k tokens |
| Tamano de archivos | int4: 0.41 GB; int8: 0.56 GB; repo completo: 7.4 GB |

## Arquitectura y entrenamiento

El modelo combina dos componentes. El backbone de texto LFM2 es una arquitectura híbrida de 16 capas que intercala convoluciones cortas con compuertas y capas de atención con query agrupada (GQA), un diseño orientado a reducir coste computacional y memoria frente a un transformer puro de atención completa, lo que resulta adecuado para hardware de borde. La torre de visión es un SigLIP2 compacto de 12 capas y dimensión oculta 768, que transforma cada imagen de 512×512 en 256 tokens suaves inyectados en el flujo de texto.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO para el modelo base. El repositorio de litert-community es una conversión cuantizada del modelo original de LiquidAI mediante `litert_torch.convert`, sin modificar la arquitectura; según la model card, una conversión de este tipo mantuvo una coincidencia numérica de 4e-7 respecto al original en un Galaxy S26 con LiteRT 2.2.0. La innovación técnica destacable es el empaquetado `.litertlm`, que integra el codificador de visión, el adaptador de visión y los metadatos de marcadores de imagen LFM2 en un único archivo ejecutable por el runtime on-device.

## Capacidades

- Generación de texto e imagen-texto: responde preguntas sobre imágenes adjuntas en el mismo prompt.
- Descripción de imágenes (captioning) y respuesta a preguntas visuales (VQA) sobre color, contenido y sujetos dominantes.
- OCR de texto grande y dominante en la imagen: el ejemplo de la model card reconoce el texto "HELLO" en una foto.
- Comprensión de una única imagen por prompt, redimensionada automáticamente por el runtime.
- Ejecución on-device en Android (LiteRT), navegador (WebGPU) y equipos de sobremesa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- OCR en dispositivo para documentos y carteles: el modelo lee texto dominante en imágenes de 512×512 sin enviar la foto a un servidor, útil en apps de digitalización de recibos o tarjetas en Android.
- Accesibilidad para personas con discapacidad visual: descripción de escenas y objetos dominantes en tiempo real desde la cámara del móvil, con un archivo int4 de 0.41 GB que cabe en el almacenamiento de cualquier terminal.
- Asistente de chat multimodal en navegador: el demo web de LiteRT-LM carga el modelo int4 y permite adjuntar imágenes con el botón "+", adecuado para demos y prototipos sin infraestructura de servidor.
- Moderación y clasificación de imágenes en el borde: preguntas de sí/no sobre contenido visual (color, presencia de objetos) que se resuelven localmente, reduciendo latencia y coste de ancho de banda.
- Etiquetado automático de fotos en aplicaciones de galería: generación de descripciones breves de cada imagen para indexación y búsqueda local, aprovechando que el runtime gestiona el redimensionado.
- Prototipado de agentes de pantalla (screen agents): la model card vincula scripts de reparación de visión a un proyecto de agente de pantalla, lo que sugiere su uso en automatización de interfaz basada en capturas, aunque con las limitaciones posicionales descritas abajo.
- Educación y demos técnicas: ejecución de un VLM completo desde PyPI con `uvx --from litert-lm==0.20.0`, útil para talleres y pruebas de concepto en portátiles Mac con WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta una prueba cualitativa de OCR ("The text in this image says \"HELLO\".") en un Mac M4 Max con litert-lm 0.20.0, y una prueba de conteo posicional con 16 bandas numeradas en la que la salida correcta es `1 … 16` frente a la obtenida con los grafos de visión estándar (`1 2 3 4 4 4 1 2 3 3 1 2 2 1 1 2 2 1 1`). No se proporcionan cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: el archivo int4 ocupa 0.41 GB y el int8 0.56 GB; el consumo en ejecución será algo superior al tamaño del archivo, pero la model card no publica cifras de memoria en runtime.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; la model card menciona ejecución en la GPU de un Mac M4 Max mediante WebGPU con litert-lm 0.20.0.
- GPU de consumo: el tamaño reducido hace viable su ejecución en hardware integrado y móvil; no se detallan modelos concretos de RTX.
- Despliegue: runtime LiteRT-LM (CLI `litert-lm`, versión 0.20.0 desde PyPI, requiere Python 3.10 o superior), demo web con WebGPU, integración Android mediante `com.google.ai.edge.litert:litert`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de compatibilidad: en GPU, usar los archivos `_v0200` con LiteRT-LM 0.20.0; los archivos `_v0200` no se probaron en teléfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-450M (esta ficha) | 450M | no disponible | Sí, 512×512, 256 tokens, 1 imagen | lfm-open-license-v1.0 | `.litertlm` on-device, int4 0.41 GB |
| litert-community/LFM2.5-VL-3B | 3B (aproximado) | no disponible | Sí, misma familia | lfm-open-license-v1.0 | `.litertlm`, mayor tamaño |
| LiquidAI/LFM2.5-VL-450M | 450M | no disponible | Sí | lfm-open-license-v1.0 | Pesos originales del modelo base |

El modelo de 3B de la misma familia conserva la capacidad de grounding por coordenadas, que la model card describe como una capacidad que "sigue siendo de la familia 3B", lo que marca la principal diferencia funcional entre ambas variantes además del tamaño.

## Limitaciones y advertencias

- Solo procesa una imagen por prompt y a resolución fija de 512×512; el runtime redimensiona automáticamente.
- Problema conocido en los grafos de visión estándar (medido con litert-lm 0.16.0, 0.17.0 y 0.19.1): solo la cuarta parte superior de la imagen llega al modelo, por lo que las respuestas posicionales (localizar, contar, enumerar, "cuál está abajo") pueden ser erróneas sin producir error. Afecta a todos los archivos LFM2.5-VL con grafos estándar; el problema está reportado como LiteRT-LM#3246.
- El build reparado `LFM2.5-VL-450M_int4_fixB.litertlm` restaura el área visible, pero no el grounding por coordenadas, que sigue siendo capacidad del 3B.
- En GPU, los archivos `_v0200` con LiteRT-LM 0.19.2 produjeron texto corrupto sin error y con código de salida 0; se debe usar LiteRT-LM 0.20.0.
- El CLI de litert-lm puede conservar descargas incompletas en `~/.litert-lm/cache/huggingface/` y reutilizarlas sin comprobar el tamaño, provocando fallos (bus error, código 138 en Mac) o errores "too large for file size"; hay que borrar el archivo y repetir.
- En el demo web, si falla la carga con "Failed to modify graph with delegate", hay que poner Vision en CPU en Experimental y enviar un mensaje de texto para recargar.
- Los archivos `_v0200` no se probaron en teléfono.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es un modelo de 450M con capacidad limitada de razonamiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la model card no detalla cobertura multilingüe.
- Licencia lfm-open-license-v1.0: es una licencia "other" con nombre propio; deben revisarse sus términos en el archivo LICENSE del repositorio antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-450M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Modelo hermano de 3B en LiteRT: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-450M
- Issue del runtime sobre el shrinf-factor de visión: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Script de reexportación de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/reexport_vision_unshuffle.py
- Script de reempaquetado de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/repack_vision.py
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
