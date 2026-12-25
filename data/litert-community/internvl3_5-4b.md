# litert-community/InternVL3_5-4B

## Resumen

InternVL3_5-4B en formato LiteRT-LM es una conversión del modelo visión-lenguaje OpenGVLab/InternVL3_5-4B al formato `.litertlm`, diseñado para inferencia multimodal (imagen + texto) completamente en dispositivo mediante el runtime LiteRT-LM de Google. El modelo combina un codificador visual InternViT con un decodificador de lenguaje Qwen3-4B, lo que lo sitúa como una alternativa compacta para aplicaciones de visión por computador en el borde (edge).

La conversión, publicada por la comunidad litert-community el 5 de julio de 2026 y actualizada el 24 de diciembre de 2026, pesa aproximadamente 3,00 GB y cuantiza el codificador visual a int8 y el decodificador a int4 con cuantización blockwise-32 + OCTAV. La ventana de contexto se limita a 2048 tokens (KV cache) y la entrada de imagen se redimensiona a 448×448, generando 256 tokens visuales por imagen.

Su relevancia actual radica en que permite ejecutar un VLM de 4B parámetros en dispositivos móviles (Galaxy S26, Pixel 11 Pro) y portátiles Mac sin conexión a la nube, con velocidades reportadas de 18,7 tokens/s en decodificación y 195 tokens/s en prefill sobre GPU de Galaxy S26 con LiteRT-LM v0.19.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM: InternViT (vision encoder) + pixel-shuffle + MLP projector + Qwen3-4B (language decoder) |
| Parámetros totales | 4B (decodificador Qwen3-4B; parámetros del codificador visual no disponibles) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (KV cache) |
| Tipos de cuantización | Decodificador int4 (simétrico, blockwise-32 + OCTAV); codificador visual int8; embedding de entrada INT8 externalizado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (~3,00 GB; embedding externalizado para mantener secciones bajo el límite de mmap de iOS) |
| Entrada de imagen | 448×448 (normalización ImageNet integrada en el codificador visual) |
| Tokens por imagen | 256 |
| Runtime | LiteRT-LM v0.19.0 a v0.19.2 (versiones anteriores no probadas) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura InternVL3.5 de OpenGVLab: un codificador visual InternViT seguido de una capa de pixel-shuffle y un proyector MLP que alimenta a un decodificador de lenguaje Qwen3-4B. La diferencia clave respecto al build InternVL3-2B es el uso del backbone Qwen3 en lugar de Qwen2.5-1.5B. La conversión a LiteRT-LM utiliza la ruta multimodal `fast_vlm` del runtime, con el grafo de prefill/decode reescrito para GPU el 15 de noviembre de 2026 sin modificar los pesos.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni si el modelo base utilizó RLHF o DPO en la información proporcionada. La cuantización aplicada en la conversión es int8 para el codificador visual y int4 simétrico con blockwise-32 y clipping óptimo OCTAV para el decodificador, con el embedding de entrada externalizado en INT8.

## Capacidades

- Generación de texto condicionada a imagen (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales.
- Razonamiento multimodal en un solo paso (una imagen de 448×448 → 256 tokens visuales).
- Soporte de múltiples imágenes por invocación mediante `--attachment` repetido (con limitaciones conocidas, según la model card).
- Ejecución completamente en dispositivo (on-device) sin conexión a la nube.
- Modo interactivo de chat mediante `litert-lm` (omitiendo `--prompt`).
- Exposición como servidor local mediante `litert-lm serve`.
- Backend configurable: CPU (por defecto en este archivo) o GPU (decodificador) mediante flags `--backend` y `--vision-backend`.

## Casos de uso

- Descripción automática de imágenes en dispositivos móviles: el modelo puede generar descripciones en una frase de fotos capturadas por la cámara del dispositivo, ejecutándose íntegramente en local con el runtime LiteRT-LM y sin enviar datos a la nube.
- Asistencia a personas con discapacidad visual: integrado en una app móvil, el modelo responde preguntas sobre el entorno a partir de la cámara del teléfono, aprovechando los 18,7 tokens/s de decodificación en GPU de Galaxy S26 para respuestas casi en tiempo real.
- Clasificación y moderación de contenido visual en el borde: el modelo puede analizar imágenes antes de subirlas a un servidor, filtrando contenido inapropiado en el propio dispositivo mediante el servidor local `litert-lm serve`.
- Digitalización de documentos y lectura de recibos: con una única imagen de 448×448 y 256 tokens visuales, el modelo puede extraer información básica de facturas o etiquetas en un flujo offline.
- Prototipado de aplicaciones VLM offline en Mac: el archivo funciona en CPU por defecto en macOS, lo que permite a desarrolladores probar pipelines multimodales sin GPU dedicada ni conexión.
- Automatización de tareas de inventario o inspección visual en campo: en dispositivos sin conectividad (almacenes, zonas rurales), el modelo puede procesar fotos de productos o equipos y generar informes textuales con 2048 tokens de contexto.
- Evaluación comparativa de runtimes on-device: el archivo sirve como referencia para medir rendimiento de LiteRT-LM frente a otros runtimes (llama.cpp, etc.) en tareas VLM, con métricas reproducibles de prefill (195 tokens/s) y decode (18,7 tokens/s) en Galaxy S26.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de rendimiento del runtime en Galaxy S26 GPU con LiteRT-LM v0.19.0: 18,7 tokens/s en decodificación y 195 tokens/s en prefill para 1024 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `.litertlm` pesa ~3,00 GB; la cuantización int4 del decodificador y int8 del codificador visual hacen que el modelo quepa en dispositivos con 4 GB de memoria o más.
- GPU recomendadas: Galaxy S26 (GPU móvil) reportada con 18,7 tokens/s decode y 195 tokens/s prefill; Pixel 11 Pro (probado con limitaciones: el codificador visual en GPU falla con `litert_lm_advanced_main`).
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 4 GB de VRAM efectiva; también ejecuta en Mac en CPU por defecto.
- Opciones de despliegue: LiteRT-LM CLI (`litert-lm run`, `litert-lm serve`), pip install litert-lm, versión avanzada `litert_lm_advanced_main`.
- Latencia y throughput: 18,7 tokens/s decode y 195 tokens/s prefill (1024 tokens) en Galaxy S26 GPU con LiteRT-LM v0.19.0.
- Limitación de backend: con el codificador visual en GPU, el modelo no responde a imágenes en Mac, Galaxy S26 ni Pixel 11 Pro; el error log nombra los ops BROADCAST_TO y GATHER_ND no soportados por el GPU delegate. Con el codificador visual en CPU (valor por defecto del CLI) sí funciona en Mac y Galaxy S26.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/InternVL3_5-4B | 4B (Qwen3-4B + InternViT) | 2048 tokens | 18,7 tok/s decode, 195 tok/s prefill (Galaxy S26 GPU) | Apache-2.0 | LiteRT-LM (.litertlm) |
| OpenGVLab/InternVL3_5-4B | 4B | no disponible | no disponible | Apache-2.0 | Safetensors (formato original) |
| litert-community/FastVLM-0.5B | 0.5B | no disponible | no disponible | no disponible | LiteRT-LM |
| InternVL3-2B | ~2B (Qwen2.5-1.5B) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El codificador visual en GPU falla en Mac, Galaxy S26 y Pixel 11 Pro (ops BROADCAST_TO y GATHER_ND no soportados por el GPU delegate); debe usarse `--vision-backend cpu` o dejar el valor por defecto.
- El archivo no responde a imágenes con `--backend gpu --vision-backend gpu`; devuelve `An error occurred`.
- La ventana de contexto está limitada a 2048 tokens (KV cache), insuficiente para conversaciones largas o documentos extensos.
- La entrada de imagen se redimensiona a 448×448, lo que limita el detalle de imágenes de alta resolución (texto pequeño, documentos densos).
- Solo se probó con LiteRT-LM v0.19.0 a v0.19.2; versiones anteriores no han sido validadas.
- Descargas incompletas pueden quedar en `~/.litert-lm/cache/huggingface/` sin verificación de tamaño, provocando errores (bus error, exit 138) en ejecuciones posteriores.
- Si se descargó el archivo antes del 15 de noviembre de 2026 (07:38 UTC), la caché conserva la versión anterior sin compararla con el repo; es necesario borrarla.
- Idiomas soportados no disponibles en la información proporcionada.
- Sesgos conocidos no disponibles; el modelo base no documenta sesgos en la información disponible.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos derivados pueden tener restricciones adicionales no documentadas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/InternVL3_5-4B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-4B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- FastVLM-0.5B (mencionado como referencia del runtime): https://huggingface.co/litert-community/FastVLM-0.5B
- Imagen de ejemplo COCO: http://images.cocodataset.org/val2017/000000039769.jpg
