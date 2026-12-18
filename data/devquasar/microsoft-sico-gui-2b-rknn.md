# DevQuasar/microsoft.Sico-GUI-2B-RKNN

## Resumen

Sico-GUI-2B-RKNN es una conversión del modelo multimodal microsoft/Sico-GUI-2B al formato propietario RKNN3, realizada por DevQuasar, para su ejecución sobre aceleradores NPU de Rockchip de la familia RK182x (en concreto, RK1828). No se trata de un checkpoint genérico en GGUF ni en safetensors: los pesos están compilados y cuantizados específicamente para el runtime RKNN3 de Rockchip, por lo que solo funciona con herramientas como `rkllm3-server` o los demos del model-zoo de RKNN3.

El modelo base combina un LLM híbrido de atención lineal y atención completa de la familia Qwen3.5 (2.000 millones de parámetros, 24 capas, dimensión oculta 2048) con un codificador visual Qwen3.5-VL, lo que le permite procesar entradas de imagen y texto en tareas conversacionales y de comprensión de interfaces gráficas. La conversión emplea cuantización W4A16 (grupo 32) y mantiene una ventana de contexto de 16.384 tokens con caché KV en FP16.

Su relevancia radica en que habilita la inferencia de un VLM de 2B en hardware de borde (edge) basado en NPU Rockchip, un escenario donde no hay soporte práctico para checkpoints estándar de Hugging Face. Es un artefacto de despliegue para placas con RK1828, no un modelo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM híbrido atención lineal/atención completa (Qwen3.5) + codificador visual Qwen3.5-VL |
| Parametros totales | 2B (modelo base); no se detalla el desglose LLM/visión |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | W4A16, normal, group32; embeddings en FP16; KV cache en FP16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | RKNN3 (`.rknn` + `.weight`), más `.embed.bin` (FP16) y tokenizer en GGUF |
| Modelo base | microsoft/Sico-GUI-2B |
| Toolkit de conversion | RKNN3 Toolkit 1.1.0 |
| Plataforma objetivo | Rockchip RK1828 (familia RK182x), 8 núcleos NPU por tarjeta |
| Entrada de vision | 384x384 (patch 16, spatial merge 2) |
| Runtime probado | RKNN3 runtime 1.2.0 |
| Tamano del repo | 2,5 GB |

## Arquitectura y entrenamiento

El modelo base es un VLM de 2.000 millones de parámetros con 24 capas y dimensión oculta 2048. El componente de lenguaje es un transformer híbrido de Qwen3.5 que alterna capas de atención lineal y atención completa, una combinación pensada para reducir el coste de memoria y cómputo del contexto largo. El componente visual es un codificador Qwen3.5-VL que procesa imágenes de 384x384 píxeles con parches de 16 y un factor de fusión espacial de 2, e inserta los tokens visuales mediante los marcadores `vision_start`, `image_pad` y `vision_end`.

Esta ficha corresponde a una conversión, no a un entrenamiento. La información disponible no detalla el dataset, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO en el modelo base. La conversión a RKNN3 se realizó con el toolkit 1.1.0 para la plataforma RK1828, con una sola tarjeta NPU que aloja tanto el LLM como el codificador visual, y cuantización W4A16 en grupos de 32. El autor advierte explícitamente de que la cuantización W4A16 es con pérdida y que las salidas pueden diferir ligeramente del modelo original.

## Capacidades

- Generación de texto conversacional con plantilla de chat Qwen3.5 (marcadores `im_start` / `im_end`).
- Comprensión de imagen y texto (pipeline image-text-to-text) con resolución fija de 384x384.
- Razonamiento multimodal orientado a interfaces gráficas (GUI), según el nombre del modelo base.
- Servidor con API compatible con OpenAI mediante `rkllm3-server`, con soporte de entrada de imagen en base64 vía `image_url`.
- Contexto de hasta 16.384 tokens, adecuado para conversaciones multi-turno y prompts con varias imágenes.
- No hay información sobre soporte de tool calling, modo thinking, audio u otras capacidades especiales más allá de las mencionadas.
- Idiomas soportados no documentados en la información disponible.

## Casos de uso

- Automatización de agentes GUI en dispositivos de borde: el modelo puede analizar capturas de pantalla a 384x384 e interpretar elementos de interfaz para generar acciones o descripciones, ejecutándose localmente en una NPU RK1828 sin depender de la nube.
- Asistencia visual embebida en placas Rockchip: integración en dispositivos con RK1828 para responder preguntas sobre imágenes capturadas por cámara, usando el servidor local en el puerto 8100 con API compatible con OpenAI.
- Atención al cliente con entrada de imagen: el endpoint `/v1/chat/completions` acepta `image_url` en base64, lo que permite construir asistentes que reciben capturas o fotos del usuario y responden en contexto de hasta 16.384 tokens.
- Prototipado de VLM en hardware de bajo consumo: útil para validar flujos de visión-lenguaje en placas de borde antes de invertir en GPUs, gracias a la cuantización W4A16 y al uso de un solo módulo NPU.
- Análisis de documentos o formularios escaneados: el modelo puede describir o responder preguntas sobre imágenes de documentos en un entorno local, con los datos sin salir del dispositivo.
- Evaluación comparativa de cuantización: el artefacto permite medir la degradación de calidad introducida por W4A16 group32 frente al modelo base microsoft/Sico-GUI-2B en tareas de comprensión visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Un módulo NPU Rockchip RK1828 (familia RK182x); el LLM y el codificador visual se ejecutan en la misma tarjeta.
- 8 núcleos NPU por tarjeta, con 1 tarjeta configurada en la conversión.
- Runtime RKNN3 1.2.0 (paquete `rknn3-rk182x-m2`: `librknn3_api`, `rkllm3_server`, `rknn3_llm_cli`), compilado con el toolkit 1.1.0.
- No es ejecutable en GPU consumer (RTX 4090, etc.) ni en CPU mediante llama.cpp, Ollama, vLLM o TGI: el formato `.rknn` solo lo entiende el runtime de Rockchip.
- Tamaño del repositorio: 2,5 GB, que incluye pesos cuantizados W4A16, embeddings FP16 y tokenizer.
- Latencia y throughput: no disponibles en la información proporcionada.
- La configuración de ejemplo usa `--n-session 1` y contexto de 16.384 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevQuasar/microsoft.Sico-GUI-2B-RKNN | 2B | 16.384 | RKNN3 (W4A16) | no disponible | Hugging Face, solo NPU RK182x |
| microsoft/Sico-GUI-2B | 2B | no disponible | safetensors (presumible) | no disponible | Hugging Face, modelo base |
| Qwen3.5-VL 2B (familia) | ~2B | no disponible | safetensors / GGUF | no disponible | Hugging Face |

La comparación directa con alternativas de la misma categoría (VLM de 2B para borde) no está documentada en la información disponible; los datos de licencia, contexto y rendimiento de los modelos de referencia no se han proporcionado.

## Limitaciones y advertencias

- La cuantización W4A16 es con pérdida: las salidas pueden diferir del modelo original microsoft/Sico-GUI-2B.
- El artefacto solo funciona con el runtime RKNN3 de Rockchip sobre RK182x; no es portable a GPU, CPU ni a otros formatos.
- La resolución de entrada visual está fija en 384x384, lo que limita la lectura de detalles finos en imágenes grandes.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no están documentados.
- Riesgo de alucinación inherente a los VLM de 2B; no hay evaluación publicada de fidelidad.
- Los archivos deben mantenerse en el mismo directorio, ya que las herramientas derivan los nombres de los ficheros auxiliares a partir del nombre base `.rknn`.
- Requiere `--device-id` concreto (por ejemplo, `0000:01:00.0`) y una versión específica del runtime (1.2.0) verificada con el toolkit 1.1.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DevQuasar/microsoft.Sico-GUI-2B-RKNN
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Sitio del autor: https://devquasar.com
- Logo del autor (GitHub): https://raw.githubusercontent.com/csabakecskemeti/devquasar/main/dq_logo_black-transparent.png
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
