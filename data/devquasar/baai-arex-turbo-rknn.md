# DevQuasar/BAAI.AREX-Turbo-RKNN

## Resumen

DevQuasar/BAAI.AREX-Turbo-RKNN es una conversión del modelo multimodal BAAI/AREX-Turbo al formato RKNN3 de Rockchip, pensada para ejecutarse en coprocesadores NPU RK182x (familia RK1828). No es un checkpoint genérico: solo funciona con el runtime RKNN3 (`rkllm3-server` o los demos del model-zoo de RKNN3) y no puede cargarse en vLLM, llama.cpp u Ollama.

El modelo base, BAAI/AREX-Turbo, combina un LLM híbrido de atención lineal y atención completa tipo Qwen3.5-4B (32 capas, dimensión oculta 2560) con un codificador visual Qwen3.5-VL, lo que le permite procesar texto e imágenes en tareas de image-text-to-text. La conversión aplica cuantización W4A16 (normal, grupo 32) y mantiene una longitud de contexto de 16384 tokens con caché KV en FP16.

Su relevancia radica en que permite desplegar un VLM conversacional sobre hardware Rockchip de bajo consumo, con una API compatible con OpenAI servida por `rkllm3-server`. El repositorio ocupa 4,2 GB e incluye los binarios `.rknn`, los pesos cuantizados, la tabla de embeddings en FP16, el tokenizador en GGUF y un `config.json` con metadatos de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM híbrido de atención lineal y atención completa (Qwen3.5-4B) + codificador visual Qwen3.5-VL; 32 capas, dimensión oculta 2560 |
| Parametros totales | no disponible (el repo ocupa 4,2 GB con cuantización W4A16) |
| Parametros activos | no disponible |
| Longitud de contexto | 16384 tokens |
| Tipos de cuantizacion | W4A16, normal, grupo 32; caché KV en FP16; embeddings en FP16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | RKNN3 (`.rknn` + `.weight`), embeddings `.embed.bin` y tokenizador `.tokenizer.gguf` |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-Turbo emplea un LLM híbrido que alterna capas de atención lineal con capas de atención completa, según la model card del repositorio de conversión. La dimensión oculta es de 2560 y la profundidad de 32 capas. El componente visual es un codificador Qwen3.5-VL con parches de 16 píxeles y un factor de fusión espacial de 2, que recibe imágenes de 384x384 píxeles y utiliza los marcadores `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`.

La conversión se realizó con RKNN3 Toolkit 1.1.0 para el objetivo RK1828 (familia RK182x), con una única tarjeta que aloja tanto el LLM como el codificador visual, 8 núcleos NPU por tarjeta y cuantización W4A16 con grupo 32. La cuantización es con pérdida: la propia model card advierte que las salidas pueden diferir ligeramente del modelo original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat Qwen3.5 (`<|im_start|>` / `<|im_end|>`).
- Comprensión de imágenes en tareas image-text-to-text mediante el codificador visual Qwen3.5-VL.
- Procesamiento de imágenes de 384x384 píxeles con los marcadores de visión del tokenizador.
- Contexto de hasta 16384 tokens para conversaciones multi-turno.
- Servicio mediante API compatible con OpenAI a través de `rkllm3-server`.
- Ejecución local sobre NPU Rockchip RK1828 con una sola tarjeta para LLM y visión.
- Soporte de tool calling, agentes, modo de razonamiento o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en dispositivos embebidos: el modelo puede responder preguntas sobre imágenes capturadas por una cámara conectada a un RK1828, con 16384 tokens de contexto para mantener el historial de la conversación en una API compatible con OpenAI.
- Transcripción y descripción de documentos en kioscos o terminales: el codificador visual procesa imágenes de 384x384 y el LLM genera descripciones o extrae información textual, todo sobre una NPU de bajo consumo.
- Control de calidad visual en línea de producción: el VLM puede clasificar o describir piezas a partir de capturas, y la API de `rkllm3-server` permite integrarlo en un pipeline local sin depender de la nube.
- Asistencia a personas con discapacidad visual: un dispositivo con RK1828 puede describir escenas brevemente mediante el endpoint `/v1/chat/completions` con entrada de imagen y texto.
- Automatización de atención al cliente con soporte de imágenes: el modelo gestiona conversaciones multi-turno con contexto de 16384 tokens y puede recibir capturas o fotos del usuario en formato base64.
- Prototipado de aplicaciones multimodales en borde: los demos del model-zoo de RKNN3 permiten validar rápidamente casos de uso de visión y lenguaje antes de portar a hardware final.
- Indexación y etiquetado de imágenes en archivos locales: el modelo puede generar descripciones textuales de imágenes para construir metadatos de búsqueda sin salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Un módulo NPU Rockchip RK1828 (familia RK182x); el LLM y el codificador visual se ejecutan en la misma tarjeta.
- Runtime RKNN3 1.2.0 (paquete `rknn3-rk182x-m2`, que incluye `librknn3_api`, `rkllm3_server` y `rknn3_llm_cli`), verificado contra el toolkit 1.1.0.
- 8 núcleos NPU por tarjeta; no se indica VRAM ni memoria del módulo en la información disponible.
- No es compatible con GPU convencionales (A100, H100, RTX 4090) ni con runtimes como vLLM, llama.cpp, Ollama o TGI: solo funciona con RKNN3.
- Despliegue mediante `rkllm3-server` con los ficheros `AREX-Turbo-llm.rknn`, `AREX-Turbo-llm.weight`, `AREX-Turbo-llm.embed.bin` y `AREX-Turbo-llm.tokenizer.gguf`; para visión se añaden `AREX-Turbo-vision.rknn` y `AREX-Turbo-vision.weight`.
- Todos los ficheros deben permanecer en el mismo directorio, ya que las herramientas derivan los nombres complementarios a partir de los nombres base `.rknn`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de rendimiento ni de otros modelos comparables en formato RKNN3 para RK182x.

## Limitaciones y advertencias

- La cuantización W4A16 es con pérdida; la model card advierte de que las salidas pueden diferir ligeramente del modelo original BAAI/AREX-Turbo.
- Solo se ejecuta con el runtime RKNN3 sobre NPU Rockchip RK182x; no es un GGUF ni un safetensors genérico y no funciona en GPU ni en runtimes estándar.
- La entrada de imagen está fijada a 384x384 píxeles con parches de 16 y fusión espacial 2, lo que limita el detalle visual disponible.
- La longitud de contexto está limitada a 16384 tokens.
- La licencia no está indicada en la información disponible, por lo que debe verificarse en el repositorio del modelo base antes de un uso comercial.
- Los idiomas soportados no están indicados en la información disponible.
- No se han publicado benchmarks que permitan estimar la calidad del modelo tras la conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación registrada es 2026-12-18, por lo que conviene confirmar la vigencia y el soporte del runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DevQuasar/BAAI.AREX-Turbo-RKNN
- Modelo base: https://huggingface.co/BAAI/AREX-Turbo
- Sitio del autor de la conversión: https://devquasar.com
- Repositorio del autor en GitHub: https://github.com/csabakecskemeti/devquasar
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
