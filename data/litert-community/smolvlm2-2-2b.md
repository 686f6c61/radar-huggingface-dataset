# litert-community/SmolVLM2-2.2B

## Resumen

SmolVLM2-2.2B en formato LiteRT-LM es una conversión del modelo vision-language SmolVLM2-2.2B-Instruct de Hugging Face al formato `.litertlm`, preparado por la comunidad litert-community para el runtime LiteRT-LM de Google (Google AI Edge). El objetivo es la inferencia multimodal (imagen y texto) completamente en dispositivo, sin conexión a red, orientada a móviles, portátiles y hardware edge.

El modelo combina un codificador visual SigLIP (entrada 384×384, parches de 14 píxeles, 729 parches sin token CLS) con un conector pixel-shuffle ×3 y una capa lineal, que alimenta un decodificador de lenguaje SmolLM2-1.7B de arquitectura Llama (2048 dimensiones, 24 capas). La conversión cuantiza el codificador visual a int8 y los pesos del decodificador a int4 (blockwise-32 con OCTAV), con embeddings ligados en int8 externalizados, lo que reduce el modelo a 81 tokens de imagen y una ventana de contexto de 2048 tokens.

Su relevancia actual radica en que demuestra que un VLM de 2.2B puede ejecutarse íntegramente en un smartphone con aceleración GPU: en un Galaxy S26 decodifica 36,1 tokens/s y prellena 1.024 tokens a 483 tokens/s con LiteRT-LM v0.19.0. Es la variante más grande y capaz de la familia SmolVLM2 de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador SigLIP + conector pixel-shuffle ×3 + lineal, decodificador SmolLM2-1.7B (Llama, 2048-dim, 24 capas) |
| Parametros totales | 2.2B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (KV cache) |
| Tipos de cuantizacion | Visión int8; decodificador int4 (blockwise-32 + OCTAV); embeddings ligados int8 externalizados; cómputo entero |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); repositorio de 7.6 GB |

## Arquitectura y entrenamiento

La arquitectura es un VLM estándar de dos torres: un codificador visual SigLIP que procesa imágenes redimensionadas a 384×384 (normalización (x−0.5)/0.5 integrada en el codificador), con parches de 14 píxeles que generan 729 parches sin token CLS. Un conector pixel-shuffle ×3 seguido de una capa lineal comprime la representación visual a 81 tokens de imagen. El decodificador es SmolLM2-1.7B, un transformer de arquitectura Llama con dimensión 2048 y 24 capas, cuyos pesos se cuantizan a int4 con esquema blockwise-32 y OCTAV.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esa información corresponde al modelo original HuggingFaceTB/SmolVLM2-2.2B-Instruct y no se detalla en la información proporcionada. La innovación destacable de esta conversión es la reescritura del grafo de prefill/decode para GPU (realizada el 2026-11-15, sin cambiar pesos), que mejora el rendimiento en dispositivos móviles, y la cuantización agresiva que permite ejecutar un VLM de 2.2B en hardware de consumo.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales (VQA) con respuestas fundamentadas en la imagen.
- Comprensión de imágenes individuales; el modelo admite múltiples adjuntos en la CLI, aunque la model card advierte de una nota sobre una sola imagen.
- Razonamiento visual básico: la model card indica que produce respuestas coherentes y ancladas a la imagen en VQA de imagen única.
- Conversación interactiva multi-turno mediante la CLI (omitiendo `--prompt`).
- Exposición como API local compatible con OpenAI mediante `litert-lm serve`.
- Inferencia completamente offline en dispositivo (edge/móvil).
- No se documenta soporte de tool calling, function calling, agentes, visión de vídeo, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Descripción de imágenes en móvil sin conexión: el modelo recibe una foto y genera una descripción en una frase; funciona íntegramente en el dispositivo con 81 tokens de imagen y contexto de 2048, adecuado para apps de accesibilidad que narran escenas a usuarios con discapacidad visual.
- Asistente visual para atención al cliente en tienda: un chatbot local que permite al usuario enviar una foto de un producto o defecto y recibir una respuesta basada en la imagen, sin enviar datos a la nube, lo que reduce costes y problemas de privacidad.
- Verificación de documentos en campo: aplicaciones de inspección o logística que fotografían etiquetas, albaranes o productos y extraen información descriptiva mediante VQA, ejecutándose en un smartphone o dispositivo edge.
- Clasificación y etiquetado asistido de imágenes en dispositivos de bajo consumo: integración en pipelines de captura donde el modelo genera descripciones que luego se indexan o categorizan, aprovechando la ventana de 2048 tokens para incluir contexto textual adicional.
- Prototipado de aplicaciones multimodales con API local: usar `litert-lm serve` para exponer el modelo como endpoint compatible con OpenAI y conectar clientes existentes durante el desarrollo, sin depender de servicios en la nube.
- Demostraciones de IA en dispositivo para investigación: evaluar el rendimiento de un VLM de 2.2B cuantizado en GPU móvil (36,1 tokens/s en Galaxy S26) y comparar con variantes como SmolVLM2-500M para estudiar el equilibrio capacidad/eficiencia.
- Educación y asistencia en el aula sin conectividad: tablets que responden preguntas sobre imágenes de libros o pizarras en entornos sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se proporcionan métricas de rendimiento de inferencia:

| Dispositivo | Backend | Prefill (256 tokens) | Decode | TTFT |
|---|---|---|---|---|
| Apple M4 Max (macOS) | CPU | 119 tok/s | 33,6 tok/s | 2,34 s |
| Apple M4 Max (macOS) | GPU (Metal) | 1608 tok/s | 134,7 tok/s | 0,18 s |
| Galaxy S26 | GPU | 483 tok/s (prefill 1.024 tokens) | 36,1 tok/s | no disponible |

Nota: las cifras de M4 Max corresponden a una versión anterior del archivo y cubren solo la ruta de texto (el codificador visual no está incluido). Las cifras de Galaxy S26 corresponden al archivo actual con grafo reescrito para GPU (LiteRT-LM v0.19.0).

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 7,6 GB, pero el archivo `.litertlm` cuantizado (visión int8, decodificador int4, embeddings int8) está diseñado para ejecutarse en memoria de dispositivo; no se especifica el tamaño exacto del archivo en la información disponible.
- GPU recomendadas: GPU de Galaxy S26 (móvil); Apple M4 Max con Metal (macOS). No se documentan GPUs de escritorio como A100, H100 o RTX 4090.
- Cabe en hardware de consumo: sí, está orientado a móviles y portátiles; se ha ejecutado en Galaxy S26 y en macOS con backend CPU y GPU (Metal).
- Opciones de despliegue: LiteRT-LM (`pip install litert-lm`), con `litert-lm run` para inferencia puntual, chat interactivo y `litert-lm serve` para API local compatible con OpenAI. Backends CPU y GPU (Metal en macOS).
- Latencia y throughput: en Apple M4 Max con GPU Metal, TTFT de 0,18 s y 134,7 tokens/s de decodificación; en Galaxy S26 GPU, 36,1 tokens/s de decodificación y 483 tokens/s de prefill. En CPU (M4 Max), TTFT de 2,34 s y 33,6 tokens/s.
- Advertencia operativa: si la descarga se interrumpe, la CLI puede conservar un archivo incompleto en `~/.litert-lm/cache/huggingface/litert-community/SmolVLM2-2.2B/` y reutilizarlo sin comprobar su tamaño; es necesario borrarlo y reintentar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| litert-community/SmolVLM2-2.2B | 2.2B | 2048 | `.litertlm` (int4/int8) | Apache 2.0 | Conversión on-device para LiteRT-LM; 81 tokens de imagen |
| litert-community/SmolVLM2-500M | ~500M | no disponible | `.litertlm` | no disponible | Variante menor de la misma familia; la model card indica que el 2.2B es notablemente más capaz |
| HuggingFaceTB/SmolVLM2-2.2B-Instruct | 2.2B | no disponible | safetensors (modelo base) | Apache 2.0 | Modelo original sin cuantizar; referencia para la conversión |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de SmolLM2/SigLIP, es previsible que herede sesgos de sus datos de entrenamiento, pero no se documenta.
- Riesgo de alucinación: no se cuantifica; la model card solo afirma que las respuestas en VQA de imagen única son coherentes y ancladas a la imagen, sin garantías formales.
- Limitaciones de contexto e idioma: ventana de contexto de 2048 tokens, relativamente corta; los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveats para producción: el modelo está orientado a inferencia en dispositivo y ha sido probado en macOS (CPU y GPU Metal) y Galaxy S26 GPU; no se documentan pruebas en Linux ni Windows. La CLI puede reutilizar descargas incompletas sin verificar tamaño, lo que puede provocar errores (bus error, exit status 138) o logs con `too large for file size`. La versión del archivo cambió el 2026-11-15 (grafo reescrito para GPU); si se descargó antes, hay que borrar la caché para no ejecutar la versión anterior. `litert-lm serve` y el chat interactivo no se probaron con este archivo según la model card.
- Capacidades limitadas: no se documenta soporte de tool calling, agentes, audio ni vídeo; el uso de múltiples imágenes tiene una nota de advertencia en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/SmolVLM2-2.2B
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Variante menor: https://huggingface.co/litert-community/SmolVLM2-500M
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Imagen de ejemplo COCO: http://images.cocodataset.org/val2017/000000039769.jpg
