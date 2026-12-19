# DevQuasar/tencent.WePocketModel1.0-2B-RKNN

## Resumen

WePocketModel1.0-2B-RKNN es una conversión del modelo multimodal WePocketModel1.0-2B de Tencent, preparada por DevQuasar para ejecutarse sobre aceleradores NPU de Rockchip de la familia RK182x. No se trata de un checkpoint genérico en formato GGUF o safetensors, sino de un paquete compilado con el SDK RKNN3 (toolkit 1.1.0) que solo funciona con el runtime propietario de Rockchip (`rkllm3-server` / RKNN3 model-zoo).

El modelo base combina un LLM Qwen3.5-2B con atención híbrida (lineal y completa) de 24 capas y dimensión oculta 2048, junto con un codificador visual Qwen3.5-VL. La conversión cuantiza a W4A16 con agrupación group32, mantiene una longitud de contexto de 16384 tokens con KV cache en FP16 y acepta imágenes de 384x384 píxeles. Su relevancia radica en habilitar inferencia multimodal (image-text-to-text) en hardware de borde Rockchip sin GPU dedicada, con una API compatible con OpenAI expuesta por `rkllm3-server`.

El repositorio ocupa 2,5 GB e incluye los ficheros compilados para el LLM y para el codificador visual, además de la tabla de embeddings en FP16, el tokenizador y la configuración con los argumentos de visión necesarios para el servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM Qwen3.5-2B con atención híbrida lineal/completa (24 capas, hidden 2048) + codificador visual Qwen3.5-VL (patch 16, spatial merge 2); compilado para NPU Rockchip RK182x con RKNN3 |
| Parametros totales | 2B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16384 tokens |
| Tipos de cuantizacion | W4A16, normal, group32 (cuantización con pérdida); KV cache en FP16; embeddings en FP16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | RKNN compilado (`.rknn` + `.weight`), embeddings `.embed.bin` (FP16), tokenizador `.tokenizer.gguf`, `config.json` |

## Arquitectura y entrenamiento

El modelo base es un VLM que empareja un LLM Qwen3.5-2B de 24 capas y dimensión oculta 2048, con atención híbrida que alterna capas de atención lineal y atención completa, con un codificador visual Qwen3.5-VL que procesa parches de 16x16 con fusión espacial de factor 2. La entrada visual se fija en 384x384 píxeles y se inserta en la secuencia mediante los marcadores `vision_start`, `image_pad` y `vision_end`. El tokenizador emplea la plantilla de chat de Qwen3.5 con los marcadores `im_start` e `im_end`.

La conversión a RKNN3 se realizó con el toolkit 1.1.0 para la plataforma RK1828 (familia RK182x), con una sola tarjeta que aloja tanto el LLM como el codificador visual, 8 núcleos NPU por tarjeta y cuantización W4A16 group32. El codificador visual se compiló en modo prune. El paquete fue verificado contra el runtime RKNN3 1.2.0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat multi-turno con plantilla Qwen3.5.
- Comprensión de imágenes (image-text-to-text): descripción, respuesta a preguntas visuales y diálogo sobre imágenes de 384x384.
- Razonamiento y generación de código heredados del LLM Qwen3.5-2B subyacente (no se detallan capacidades específicas en la información disponible).
- Servicio mediante API compatible con OpenAI a través de `rkllm3-server`, con soporte de entrada de imagen en base64 vía `image_url`.
- Ejecución en NPU Rockchip RK1828 con 8 núcleos, LLM y visión en la misma tarjeta.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en dispositivos de borde: el modelo puede responder preguntas sobre imágenes capturadas por cámaras locales en un RK1828, con 16384 tokens de contexto para mantener conversaciones largas sobre la escena sin depender de la nube.
- Automatización de inspección visual en línea de producción: integrado en un pipeline que envía fotogramas de 384x384 al endpoint `/v1/chat/completions` de `rkllm3-server` y recibe descripciones o clasificaciones textuales de defectos.
- Atención al cliente multimodal en kioscos o terminales: el modelo gestiona diálogos multi-turno con imágenes adjuntas (capturas, fotos de productos) gracias a la ventana de 16384 tokens y a la API compatible con OpenAI.
- Asistente de accesibilidad para personas con discapacidad visual: descripción de imágenes en tiempo real en un dispositivo portátil con NPU Rockchip, con baja dependencia de conectividad.
- Procesamiento de documentos escaneados en entornos sin conexión: extracción de información textual a partir de imágenes de formularios o recibos mediante el codificador visual y el LLM.
- Prototipado de aplicaciones VLM en hardware Rockchip: el paquete RKNN3 permite validar flujos image-text-to-text sobre RK182x antes de portar a producción, usando los demos del model-zoo de RKNN3.
- Chat de texto puro en servidor local: `rkllm3-server` puede arrancarse solo con el LLM (sin el codificador visual) para servir un asistente conversacional de 2B en la NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU: un módulo Rockchip RK1828 (familia RK182x) obligatorio; LLM y codificador visual se ejecutan en la misma tarjeta con 8 núcleos NPU.
- Runtime: RKNN3 1.2.0 (`rknn3-rk182x-m2`: `librknn3_api`, `rkllm3_server`, `rknn3_llm_cli`), compilado con toolkit 1.1.0.
- No es ejecutable en GPU consumer (RTX 4090, etc.) ni en CPU genérica: el formato `.rknn` solo funciona con el runtime de Rockchip.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI; el despliegue se realiza con `rkllm3-server` o los demos del RKNN3 model-zoo.
- Memoria: el repositorio pesa 2,5 GB; el KV cache es FP16 para 16384 tokens y los embeddings están en FP16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WePocketModel1.0-2B-RKNN | 2B | 16384 | RKNN3 / NPU Rockchip RK182x | no disponible | Hugging Face (DevQuasar) |
| tencent/WePocketModel1.0-2B (base) | 2B | no disponible | safetensors (original) | no disponible | Hugging Face (Tencent) |
| Qwen3.5-VL 2B (referencia del LLM/encoder) | ~2B | no disponible | safetensors | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización W4A16 es con pérdida: las salidas pueden diferir ligeramente respecto al modelo original.
- El paquete solo funciona con el runtime RKNN3 de Rockchip y el hardware RK182x; no es portable a otras plataformas.
- La resolución de entrada visual está fijada en 384x384 píxeles, lo que limita el detalle en imágenes de alta resolución.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no están documentados.
- Todos los ficheros deben mantenerse en el mismo directorio: las herramientas derivan los nombres de los ficheros auxiliares a partir del nombre base `.rknn`.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a un VLM de 2B cuantizado.
- El modelo se probó con runtime 1.2.0 y toolkit 1.1.0; otras combinaciones de versiones no están verificadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DevQuasar/tencent.WePocketModel1.0-2B-RKNN
- Modelo base: https://huggingface.co/tencent/WePocketModel1.0-2B
- Sitio del autor de la conversión: https://devquasar.com
- Logo del autor: https://raw.githubusercontent.com/csabakecskemeti/devquasar/main/dq_logo_black-transparent.png
