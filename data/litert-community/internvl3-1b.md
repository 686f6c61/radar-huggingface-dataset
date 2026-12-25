# litert-community/InternVL3-1B

## Resumen

InternVL3-1B es el modelo de vision-lenguaje más pequeño de la familia InternVL3, desarrollado por OpenGVLab. Combina un codificador visual InternViT-300M con un decodificador de lenguaje Qwen2.5-0.5B mediante un proyector MLP con pixel-shuffle. El repositorio `litert-community/InternVL3-1B` ofrece una conversión cuantizada del modelo al formato LiteRT-LM (`.litertlm`) para inferencia multimodal en dispositivos, ejecutable con el runtime LiteRT-LM de Google.

El archivo resultante ocupa aproximadamente 739 MB y está optimizado para ejecución totalmente offline en dispositivos como smartphones. Soporta entrada de una imagen de 448×448 (redimensionada a 256 tokens visuales) junto con texto, con una ventana de contexto de 2048 tokens.

Es relevante porque demuestra que es viable desplegar modelos de visión-lenguaje en dispositivos de consumo sin conexión a la nube, con velocidades de decodificación superiores a 80-110 tokens por segundo en GPU móvil, lo que abre escenarios de aplicaciones de borde con privacidad y latencia baja.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM: codificador visual InternViT-300M + pixel-shuffle + proyector MLP + decodificador Qwen2.5-0.5B |
| Parámetros totales | No disponible (base InternVL3-1B; descripción del autor: codificador visual 300M + decodificador 0.5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (KV cache) |
| Tipos de cuantización | Decodificador int4 (simétrico, blockwise-32 + OCTAV), embeddings INT8, codificador visual int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, ~739 MB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura típica de vision-language model: un codificador visual InternViT-300M que procesa imágenes de 448×448 con normalización ImageNet integrada, seguido de una operación de pixel-shuffle y un proyector MLP que traduce las características visuales al espacio de tokens del decoder. El decodificador es Qwen2.5-0.5B con dimensión 896 y 24 capas, cuantizado en int4 con cuantización simétrica blockwise-32 y OCTAV; los embeddings de entrada están en INT8 y externalizados.

La conversión a LiteRT-LM ha sido realizada por litert-community. El 15 de noviembre de 2026 el archivo `.litertlm` fue reemplazado por uno con el grafo de prefill/decode reescrito para GPU, manteniendo todos los pesos sin cambios. No se dispone de información sobre los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), al tratarse de una conversión cuantizada.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text).
- Descripción de imágenes y respuesta a preguntas visuales (VQA).
- Razonamiento sobre contenido visual en modo offline.
- Inferencia en dispositivo (on-device) sin conexión a la nube.
- Procesamiento de imágenes de 448×448 (redimensionadas automáticamente).
- Soporte de ejecución en CPU y GPU mediante LiteRT-LM.
- No se indica soporte de tool calling, agentes, capacidades multilingües específicas ni thinking mode en la información disponible.

## Casos de uso

- Descripción automática de imágenes en aplicaciones móviles: el modelo puede generar descripciones en una frase de una foto tomada por el usuario, funcionando completamente offline con latencia de 150 ms en TTFT en GPU móvil.
- Asistentes de accesibilidad en dispositivos: lectura y descripción de contenido visual para usuarios con discapacidad visual, con procesamiento local que preserva la privacidad de las imágenes.
- Clasificación y etiquetado visual en el borde: identificación de objetos o escenas en aplicaciones de inventario, campos o logística sin necesidad de enviar imágenes a un servidor.
- Verificación visual en aplicaciones de campo: técnicos que fotografían equipos y obtienen respuestas sobre su estado mediante una pregunta en texto, con contexto de 2048 tokens suficiente para instrucciones detalladas.
- Prototipado rápido de aplicaciones multimodales: gracias al tamaño reducido (~739 MB) y a la compatibilidad con LiteRT-LM, sirve para validar pipelines de visión-lenguaje en entornos de desarrollo con recursos limitados.
- Automatización de tareas de documentación visual: generación de pies de foto o metadatos descriptivos para bibliotecas de imágenes en dispositivos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Rendimiento medido en dispositivo por el autor (Galaxy S26, LiteRT-LM):

| Configuración | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|
| GPU (v0.16.0, archivo anterior) | 85.4 | 1456 | 150 ms |
| CPU (v0.16.0, archivo anterior) | 81.7 | 359 | 680 ms |
| GPU (v0.19.0, archivo actual) | 111.9 | 1941 | No disponible |

## Requisitos de hardware

- Tamaño del archivo: ~739 MB, apto para almacenamiento en dispositivos móviles y sistemas embebidos.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el archivo cuantizado (int4/int8) permite ejecución en memoria de dispositivo.
- GPU recomendadas: el autor reporta mediciones en Galaxy S26 (GPU móvil); no se especifican GPU de escritorio.
- Cabe en GPU de consumo: no se dispone de datos específicos; el tamaño reducido sugiere viabilidad en hardware de gama media.
- Opciones de despliegue: runtime LiteRT-LM (`pip install litert-lm`), ejecución vía CLI con `litert-lm run --from-huggingface-repo litert-community/InternVL3-1B InternVL3-1B.litertlm`.
- Latencia y throughput: TTFT de 150 ms en GPU móvil (v0.16.0), 680 ms en CPU; decode de 111.9 tok/s en GPU (v0.19.0) y 81.7 tok/s en CPU (v0.16.0).
- Limitación conocida: con `--backend gpu --vision-backend gpu` el codificador visual no se ejecuta en GPU (errores de delegación de opciones BROADCAST_TO y GATHER_ND); se recomienda mantener el vision encoder en CPU.
- Advertencia de vocabulario: el vocabulario tiene 151.674 tokens (no divisible por 4), lo que provoca un error impreso en ejecuciones GPU; en decodificación greedy puede devolver un token distinto al esperado cuando el top-1 cae en los IDs 151672/151673 (`<box>` y `</box>`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| InternVL3-1B (LiteRT-LM, este) | 1B aprox. (300M vision + 0.5B decoder) | 2048 | Apache 2.0 | Hugging Face (litert-community) |
| InternVL3-2B (LiteRT) | 2B aprox. | No disponible | No disponible en esta ficha | Hugging Face (litert-community/InternVL3-2B) |
| OpenGVLab/InternVL3-1B (base) | 1B aprox. | No disponible | No disponible en esta ficha | Hugging Face (OpenGVLab) |

No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 0.5B; la variabilidad en las respuestas observada por el autor con `--top-k 1` indica sensibilidad a la decodificación.
- Limitación de contexto: ventana de 2048 tokens, suficiente para una imagen (256 tokens visuales) y prompts breves, pero restrictiva para conversaciones multi-turno largas.
- Idioma: no se especifican idiomas soportados; el modelo base Qwen2.5-0.5B suele estar orientado a inglés y chino, pero no se confirma.
- Restricciones de licencia: Apache 2.0 permite uso comercial; verificar los términos del modelo base OpenGVLab/InternVL3-1B.
- Caveats de producción: el vision encoder no funciona en GPU con LiteRT-LM 0.19.0-0.19.2 (errores BROADCAST_TO y GATHER_ND); el vocabulario no divisible por 4 puede causar errores en GPU; la versión 0.20.0/0.20.1 de litert-lm requiere Python 3.10 o superior; posibles descargas incompletas si no hay error explícito del CLI.
- Resolución de imagen fija a 448×448, lo que limita el detalle para escenas complejas.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/InternVL3-1B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-1B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Registro de medición en dispositivo: https://github.com/john-rocky/edge-compat/blob/main/cards/internvl3-1b/CARD.md
- Modelo hermano: https://huggingface.co/litert-community/InternVL3-2B
- Imagen de ejemplo (COCO): http://images.cocodataset.org/val2017/000000039769.jpg
