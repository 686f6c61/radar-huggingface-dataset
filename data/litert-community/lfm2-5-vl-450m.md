# litert-community/LFM2.5-VL-450M

## Resumen

LFM2.5-VL-450M es un modelo vision-lenguaje (VLM) de 450 millones de parámetros desarrollado por Liquid AI y convertido por la comunidad litert-community al formato LiteRT-LM (`.litertlm`) para inferencia on-device con el runtime LiteRT-LM de Google. Resuelve el problema de llevar comprensión de imagen y texto a dispositivos de borde —móviles Android, portátiles y equipos sin GPU dedicada— con un fichero cuantizado int4 de apenas 0,41 GB.

El modelo emplea una arquitectura híbrida de la familia LFM2 con capas "liquid" y un codificador de visión más un adaptador de visión, y hereda su base del checkpoint `LiquidAI/LFM2.5-VL-450M`. Los pesos se ofrecen en cuantización int4 e int8 en formato `.litertlm`, y el repositorio incluye variantes de parcheo (`fixB`) que corrigen un problema conocido de las vision graphs estándar en el runtime.

Su relevancia actual radica en que demuestra que un VLM funcional cabe en menos de medio gigabyte y ejecuta extremo a extremo (texto e imagen) en LiteRT-LM 0.20.0 tanto en CPU como en GPU (WebGPU en Mac), aunque la model card documenta varias advertencias importantes de fiabilidad en las versiones actuales del runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida "liquid" (LFM2) con codificador de visión y adaptador de visión |
| Parámetros totales | 450M (según el nombre del modelo y el base model) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 e int8 (ficheros `.litertlm`) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamaño int4 aprox. 0,41 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia LFM2 de Liquid AI, descrita en sus etiquetas como arquitectura híbrida "liquid", con un codificador de visión propio y un adaptador de visión que transforma los tokens de imagen antes de pasarlos al modelo de lenguaje. La model card indica que el adaptador de visión realiza un pixel-unshuffle 2×2, un detalle relevante porque el runtime LiteRT-LM asume una cierta factoría de reducción en su ruta de visión.

Los detalles de entrenamiento —número de tokens, composición del dataset, uso de RLHF o DPO— no están disponibles en la información proporcionada. Tampoco se documentan innovaciones específicas de decodificación (como decodificación especulativa) más allá de la propia arquitectura híbrida. El modelo base es el checkpoint oficial `LiquidAI/LFM2.5-VL-450M`, y esta versión de litert-community es una conversión cuantizada (relación `quantized`) para LiteRT-LM.

## Capacidades

- Generación de texto a partir de imagen y texto (pipeline `image-text-to-text`): descripción de imágenes, preguntas y respuestas visuales y OCR de sujetos dominantes.
- Preguntas sobre contenido de imágenes: la model card advierte de que las respuestas posicionales (localizar, contar, enumerar, "qué hay abajo") pueden ser incorrectas en los ficheros con vision graphs estándar.
- Uso de etiquetas think: no mencionadas en la información disponible.
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: orientado a inferencia on-device en CPU y GPU (WebGPU) mediante LiteRT-LM; incluye vision encoder, vision adapter y metadatos de placeholder de imagen.
- Entrada por adjunto de imagen (`--attachment photo.png`) en la CLI de `litert-lm`.

## Casos de uso

- OCR y lectura de etiquetas en móvil: el modelo puede procesar una foto y devolver el texto dominante (la model card muestra el ejemplo de leer "HELLO" en una imagen) en un fichero int4 de 0,41 GB, adecuado para integrarse en una app Android con LiteRT.
- Asistencia visual en aplicaciones de accesibilidad: descripción de escenas o colores de objetos, tareas que la model card confirma que funcionan con las vision graphs estándar.
- Clasificación y etiquetado en el borde: asignar categorías o descripciones a imágenes en lotes en equipos sin GPU, aprovechando la ejecución en CPU con LiteRT-LM.
- Prototipado rápido de VLM en portátil: probar el modelo en un Mac con `--backend gpu` (WebGPU) mediante `uvx --from litert-lm==0.20.0` sin instalar el stack completo de PyTorch.
- Chat multimodal en navegador: usar la demo web de LiteRT-LM para interactuar con el modelo (adjuntando imagen con el botón +) y validar prompts antes de integrarlo.
- Filtrado previo de imágenes en pipelines de datos: cribar y describir imágenes en servidores x86/arm64 usando la variante int4 con corrección `fixB`, que la model card señala como la fiable en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU dedicada; el fichero int4 ocupa 0,41 GB y el repositorio completo 8,5 GB (incluye múltiples variantes).
- Ejecución en CPU: confirmada en Mac M4 Max, así como en máquinas x86 Linux y arm64 con LiteRT-LM 0.20.0/0.21.0.
- GPU: el backend GPU de `litert-lm` 0.20.0 en Mac utiliza WebGPU. En LiteRT-LM 0.19.2 el modelo puede producir texto corrupto en GPU sin error.
- Cabe en GPU de consumo y en dispositivos móviles: el tamaño int4 (0,41 GB) está pensado para "casi cualquier sitio", aunque las variantes `_v0200` no se han probado en teléfono según la model card.
- Opciones de despliegue: LiteRT-LM CLI (`litert-lm run --from-huggingface-repo=litert-community/LFM2.5-VL-450M ...`), demo web oficial de LiteRT-LM y el runtime LiteRT para Android (`com.google.ai.edge.litert:litert`).
- Latencia y throughput: no disponibles de forma numérica.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Notas |
|---|---|---|---|---|
| LFM2.5-VL-450M (esta versión, litert-community) | 450M | `.litertlm` int4/int8 | lfm-open-license-v1.0 | On-device, ejecución CPU/GPU con LiteRT-LM |
| LiquidAI/LFM2.5-VL-450M | 450M | pesos originales (no disponible el detalle) | lfm-open-license-v1.0 | Modelo base oficial sin conversión |
| litert-community/LFM2.5-VL-3B | no disponible en la información | `.litertlm` | no disponible | Mismo formato, versión de 3B de la familia |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Problema conocido en `LFM2.5-VL-450M_int8.litertlm`, `LFM2.5-VL-450M_int8_v0200.litertlm`, `LFM2.5-VL-450M_int4.litertlm` y `LFM2.5-VL-450M_int4_v0200.litertlm`: solo llega al modelo el cuarto superior de la imagen, por lo que las preguntas posicionales pueden fallar sin error (issue LiteRT-LM#3246). Usar las variantes `fixB`.
- En CPU con LiteRT-LM 0.21.0, los ficheros `_int8_fixB_v0200` y `_int8_v0200` pueden entrar en bucle repitiendo palabras durante minutos sin terminar; la model card recomienda `LFM2.5-VL-450M_int4_fixB_v0200.litertlm` o `LFM2.5-VL-450M_int8_fixB.litertlm` (sin `_v0200`).
- En GPU con LiteRT-LM 0.19.2, el modelo puede imprimir texto corrupto que no es una respuesta, con código de salida 0 y sin error.
- Descargas incompletas: la CLI puede conservar un fichero incompleto en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-450M/` y reutilizarlo sin comprobar el tamaño, lo que se manifestó como bus error (código 138) o `too large for file size`.
- La demo web descargaba en diciembre de 2026 un int4 de una rama `web` anterior a la versión de `main`; si falla al cargar, ajustar Vision a CPU en Experimental.
- En CPU con LiteRT-LM 0.20.0, las variantes `fixB` corrigen el problema posicional; las estándar no.
- Licencia `lfm-open-license-v1.0`: no se documentan en la información disponible las restricciones concretas de uso comercial; consultar el fichero LICENSE del repositorio.
- Sesgos, riesgo de alucinación e idiomas soportados: no disponibles en la documentación; el tamaño reducido (450M) y el horizonte corto de pruebas sugieren validación exhaustiva antes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-450M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- LiteRT-LM (runtime): https://github.com/google-ai-edge/litert-lm
- Cliente Python `litert-lm` en PyPI (paquete `litert-lm`)
- Issue del problema de visión: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Demo web de chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-450M
- Benchmark de referencia en Apple Silicon (LiteRT vs otros runtimes): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Versión 3B del mismo formato: https://huggingface.co/litert-community/LFM2.5-VL-3B
