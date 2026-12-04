# litert-community/LFM2.5-VL-1.6B

## Resumen

LFM2.5-VL-1.6B es un modelo de lenguaje y visión (VLM) desarrollado originalmente por LiquidAI y distribuido en este repositorio por la comunidad litert-community en formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo. Se sitúa en el centro de la familia LFM2.5-VL, entre las variantes de 450M y 3B, y combina un backbone de texto híbrido LFM2 con una torre de visión SigLIP2 de 27 capas y dimensión oculta 1152. El modelo resuelve el problema de ejecutar comprensión imagen-texto en hardware de borde (móviles, portátiles, SoCs ARM) sin depender de la nube.

La relevancia actual radica en su empaquetado: LiteRT-LM es el runtime on-device de Google (el nuevo nombre de TensorFlow Lite) y esta conversión permite ejecutar el modelo con el CLI `litert-lm`, en el navegador mediante WebGPU o en Android a través de `com.google.ai.edge.litert:litert`. El repositorio incluye builds int4 de aproximadamente 1,30 GB, lo que lo hace viable en dispositivos con memoria limitada.

Arquitectónicamente es un transformer híbrido: 16 capas que alternan convoluciones cortas con compuertas y atención con query agrupada (GQA), con dimensión oculta 2048 y vocabulario de 64k tokens. Procesa cada imagen a 512×512 píxeles, generando 256 tokens suaves, con una única imagen por prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (convoluciones cortas con compuertas + atención GQA) con torre de visión SigLIP2 |
| Parametros totales | 1,6B (aproximado, según denominación del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (builds `_int4`, `_int4_fixB`, `_int4_fixB_v0200`); precisión original no especificada |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como `other`) |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors en LiquidAI/LFM2.5-VL-1.6B |

## Arquitectura y entrenamiento

El backbone de texto consta de 16 capas que combinan convoluciones cortas con compuertas (gated short-convolutions) y atención con query agrupada, con dimensión oculta 2048 y un vocabulario de 64k tokens. La torre de visión es la misma SigLIP2 de 27 capas y dimensión oculta 1152 que emplea la variante de 3B, lo que implica que el encoder visual no se ha reducido respecto al modelo mayor. Cada imagen se procesa a 512×512 píxeles y se proyecta en 256 tokens suaves mediante un adaptador de visión que realiza un pixel-unshuffle 2×2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card se centra en el proceso de conversión a LiteRT-LM y en los problemas conocidos del runtime, no en los detalles del preentrenamiento. La innovación técnica destacable es el pipeline de conversión `litert_torch.convert`, que según la documentación reproduce el modelo original con un error de 4e-7 en un Galaxy S26 con LiteRT 2.2.0.

## Capacidades

- Generación de texto y respuesta a preguntas sobre imágenes (image-text-to-text).
- Descripción de imágenes (captioning) y respuesta a preguntas sobre colores y contenido dominante.
- OCR de sujetos grandes y dominantes en la imagen.
- Comprensión de texto en imágenes (verificado: el modelo leyó «HELLO» en una foto de prueba).
- Inferencia en dispositivo con el runtime LiteRT-LM, incluyendo backend GPU vía WebGPU en macOS.
- Ejecución en navegador mediante el chat web de LiteRT-LM.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- OCR en dispositivo para aplicaciones móviles: el modelo puede leer texto de imágenes capturadas por la cámara y procesarlas localmente sin enviar datos a la nube, gracias al build int4 de 1,30 GB que cabe en la memoria de un teléfono de gama media-alta.
- Descripción de imágenes para accesibilidad: integrado en apps Android mediante `com.google.ai.edge.litert:litert`, puede generar descripciones de fotos para usuarios con discapacidad visual, con latencia baja al ejecutarse en el propio dispositivo.
- Asistente de chat multimodal en navegador: el demo web de LiteRT-LM permite adjuntar una imagen y formular preguntas, útil para prototipado rápido sin infraestructura de servidor.
- Verificación de documentos en campo: aplicaciones de inspección que necesitan confirmar la presencia de texto o elementos visuales concretos en una foto, ejecutándose en portátiles o dispositivos ARM sin conectividad.
- Clasificación y etiquetado de imágenes en pipelines de borde: el modelo puede generar etiquetas descriptivas para catalogar imágenes localmente en dispositivos con recursos limitados, usando el backend GPU de LiteRT-LM.
- Demostraciones educativas de IA en dispositivo: sirve para mostrar en entornos académicos cómo un VLM de 1,6B se ejecuta en hardware de consumo mediante un runtime optimizado, con comandos reproducibles desde PyPI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta verificaciones funcionales: en un Pixel 8a (Android 16, LiteRT-LM 0.16.1) el build int4 respondió correctamente a un turno de texto y a una pregunta sobre imagen; en un Mac M4 Max con litert-lm 0.20.0 el comando de ejemplo imprimió `The text in this image says "HELLO".`.

## Requisitos de hardware

- VRAM/memoria estimada: el build int4 ocupa 1,30 GB en disco y requiere memoria equivalente para cargarse; el repositorio completo pesa 10,1 GB por incluir múltiples variantes.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; el runtime está orientado a GPUs integradas y móviles. Verificado en Mac M4 Max con backend GPU vía WebGPU.
- Cabe en GPU de consumo: sí, por tamaño (1,30 GB int4), aunque la compatibilidad depende del soporte de LiteRT-LM en el backend gráfico del dispositivo.
- Dispositivos verificados: Pixel 8a (Android 16) y Mac M4 Max.
- Opciones de despliegue: CLI `litert-lm` (PyPI, requiere Python 3.10 o superior), chat web de LiteRT-LM, Android mediante `com.google.ai.edge.litert:litert`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B (este) | 1,6B | No disponible | SigLIP2 27 capas, 512×512, 256 tokens | lfm-open-license-v1.0 | `.litertlm` |
| LFM2.5-VL-450M | 450M (aprox.) | No disponible | No disponible | lfm-open-license-v1.0 | `.litertlm` |
| LFM2.5-VL-3B | 3B (aprox.) | No disponible | SigLIP2 27 capas (misma torre) | lfm-open-license-v1.0 | `.litertlm` |

Las tres variantes pertenecen a la misma familia y comparten licencia y formato de despliegue. La diferencia principal documentada es que el grounding por coordenadas se mantiene como capacidad exclusiva del 3B; el 1.6B no lo soporta de forma fiable.

## Limitaciones y advertencias

- Problema conocido de posicionamiento: en los ficheros con grafos de visión estándar, solo el cuarto superior de la imagen llega al modelo (medido con litert-lm 0.16.0, 0.16.1 y 0.17.0). Las respuestas posicionales (localizar, contar, enumerar, «cuál está abajo») pueden ser incorrectas sin emitir error. Afecta a toda la familia LFM2.5-VL por una suposición de factor de reducción en el runtime (issue LiteRT-LM#3246).
- El build `LFM2.5-VL-1.6B_int4_fixB.litertlm` repara el problema reexportando los grafos de visión, pero restaura el área visible, no el grounding por coordenadas.
- Los ficheros `_v0200` solo funcionan correctamente con LiteRT-LM 0.20.0 en GPU; con 0.19.2 producen texto corrupto sin error y con código de salida 0. No se han probado en teléfono con 0.20.0 ni en iOS.
- Descargas incompletas: el CLI puede conservar un fichero parcial en `~/.litert-lm/cache/huggingface/` y reutilizarlo sin verificar el tamaño, provocando fallos (bus error, código 138) o errores `too large for file size`.
- En el demo web, si falla la carga con «Failed to modify graph with delegate», hay que configurar Vision en CPU en la sección Experimental.
- Licencia `lfm-open-license-v1.0`: es necesario revisar sus términos para uso comercial, ya que no es una licencia OSI estándar.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier VLM de este tamaño.
- Una sola imagen por prompt y resolución fija de 512×512, lo que limita el análisis de imágenes de alta resolución o múltiples imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-1.6B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Variante 450M: https://huggingface.co/litert-community/LFM2.5-VL-450M
- Variante 3B: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-1.6B
- Issue del runtime sobre visión: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Script de reexportación de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/reexport_vision_unshuffle.py
- Script de reempaquetado: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/repack_vision.py
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
