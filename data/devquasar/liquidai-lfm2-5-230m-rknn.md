# DevQuasar/LiquidAI.LFM2.5-230M-RKNN

## Resumen

DevQuasar/LiquidAI.LFM2.5-230M-RKNN es una conversión del modelo base LiquidAI/LFM2.5-230M al formato RKNN3 de Rockchip, pensada exclusivamente para ejecutarse en coprocesadores NPU de la familia RK182x (concretamente RK1828). No se trata de un checkpoint genérico en safetensors ni GGUF estándar: los pesos están compilados y cuantizados en W4A16 para el runtime propietario `rkllm3-server` / `rknn3_llm_cli`, por lo que solo funciona sobre hardware Rockchip compatible.

El modelo subyacente, LFM2.5-230M de LiquidAI, es un modelo de texto ultraligero de 230 millones de parámetros con arquitectura híbrida de 14 capas (8 capas de atención completa y 6 capas de convolución corta con compuerta). Esta conversión mantiene una ventana de contexto de 4096 tokens con caché KV en FP16 y, según la model card, alcanza más de 200 tokens por segundo en generación sobre una única tarjeta RK1828.

Su relevancia radica en que permite desplegar un LLM conversacional en placas embebidas con NPU Rockchip sin GPU dedicada, algo útil para dispositivos de borde, prototipado en hardware de bajo consumo y entornos donde el consumo energético o el espacio son críticos. El repositorio ocupa unos 0,3 GB e incluye el modelo compilado, los pesos cuantizados, la tabla de embeddings en FP16 y el tokenizador en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida tipo transformer: 8 capas de atención completa y 6 capas de convolución corta con compuerta (14 capas en total) |
| Parametros totales | 230M |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | W4A16, normal, group32 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | RKNN3 (`.rknn`, `.weight`, `.embed.bin`, `.tokenizer.gguf`) |
| Toolkit de conversion | RKNN3 Toolkit 1.1.0 |
| Plataforma objetivo | Rockchip RK1828 (familia RK182x), 1 tarjeta, 8 nucleos NPU |
| Cache KV | Float16 |
| Runtime probado | RKNN3 runtime 1.2.0 |
| Plantilla de chat | LFM2.5 (`<|im_start|>` / `<|im_end|>`) |

## Arquitectura y entrenamiento

El modelo original LFM2.5-230M emplea una arquitectura híbrida que combina capas de atención completa con capas de convolución corta con compuerta, un diseño orientado a reducir el coste computacional manteniendo capacidad expresiva. En esta conversión a RKNN3, las capas de convolución corta se transforman mediante `cvt_conv_streaming`, de modo que el estado de convolución lo gestiona el propio runtime. La cuantización aplicada es W4A16 con tamaño de grupo 32, lo que reduce el peso del modelo a nivel de tarjeta embebida.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card de esta conversión tampoco documenta innovaciones de entrenamiento; se limita a describir el proceso de conversión y los requisitos de ejecución. Sí se advierte explícitamente de que la cuantización W4A16 es con pérdida, por lo que las salidas pueden diferir ligeramente del modelo original.

## Capacidades

- Generación de texto conversacional con plantilla de chat LFM2.5.
- Procesamiento de contexto de hasta 4096 tokens.
- Ejecución íntegra en NPU Rockchip RK1828 sin GPU dedicada.
- Compatible con API estilo OpenAI a través de `rkllm3-server`.
- Inferencia de una única sesión (`--n-session 1`) en la configuración documentada.
- Generación rápida: más de 200 tokens por segundo según la model card.
- No se documentan capacidades de tool calling, visión, audio, razonamiento multi-paso ni agentes.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo puede gestionar diálogos de hasta 4096 tokens en placas con NPU RK1828, lo que permite integrar un chatbot local en dispositivos sin GPU dedicada.
- Prototipado en hardware Rockchip: útil para validar pipelines de IA en placas RK182x antes de portar modelos mayores o de pasar a producción con un modelo más grande.
- Clasificación y resumen de textos cortos en embebidos: con 230M de parámetros y generación rápida, encaja en tareas de resumen, extracción de entidades o respuesta a preguntas sobre documentos breves.
- Servicio local compatible con OpenAI: mediante `rkllm3-server` se expone un endpoint `/v1/chat/completions` que permite integrar el modelo en aplicaciones existentes que ya hablan el protocolo OpenAI.
- Automatización en entornos con restricciones energéticas: al ejecutarse sobre NPU de bajo consumo, es adecuado para dispositivos alimentados por batería o con disipación limitada.
- Evaluación de la cadena de herramientas RKNN3: sirve como caso de referencia para medir latencia, throughput y fidelidad de cuantización W4A16 en la plataforma RK1828.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta un dato de rendimiento: más de 200 tokens por segundo en generación sobre una RK1828 con una única tarjeta.

## Requisitos de hardware

- NPU: un módulo Rockchip RK1828 (familia RK182x), con 8 núcleos NPU por tarjeta.
- Runtime: RKNN3 runtime 1.2.0 (`rknn3-rk182x-m2`, que incluye `librknn3_api`, `rkllm3_server` y `rknn3_llm_cli`).
- Toolkit de compilación: RKNN3 Toolkit 1.1.0 (combinación verificada frente al runtime 1.2.0).
- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en la NPU del RK1828 y la model card no especifica requisitos de memoria del sistema.
- GPU: no se requiere GPU; el modelo no está pensado para CUDA ni para GPUs de consumo.
- Despliegue: `rkllm3-server` (API compatible con OpenAI) o `rknn3_llm_cli` (línea de comandos). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: más de 200 tokens por segundo en RK1828 según la model card.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|
| DevQuasar/LiquidAI.LFM2.5-230M-RKNN | 230M | 4096 | No disponible | NPU Rockchip RK1828 | Hugging Face (repo de 0,3 GB) |
| LiquidAI/LFM2.5-230M (base) | 230M | No disponible en esta ficha | No disponible | GPU/CPU genérica | Hugging Face |
| Otros modelos de ~200-300M | No disponible | No disponible | No disponible | GPU/CPU | No disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría. La diferencia clave frente al modelo base es el formato y la plataforma: esta conversión solo se ejecuta en NPU Rockchip RK182x, mientras que el modelo original está pensado para hardware genérico.

## Limitaciones y advertencias

- La cuantización W4A16 es con pérdida: las salidas pueden diferir del modelo original, según advierte la propia model card.
- El modelo solo funciona con el runtime RKNN3 sobre hardware Rockchip RK182x; no es portable a GPU, CPU ni a otros formatos sin reconversión.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si permite uso comercial.
- Los idiomas soportados no están documentados.
- El contexto está limitado a 4096 tokens.
- La configuración documentada usa una única sesión (`--n-session 1`), lo que limita el despliegue concurrente.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Al ser una conversión de un modelo de 230M, es previsible una capacidad de razonamiento limitada frente a modelos mayores, aunque no hay benchmarks que lo confirmen.
- Los archivos deben mantenerse en el mismo directorio, ya que las herramientas derivan los nombres de los ficheros auxiliares a partir del nombre base `.rknn`.

## Enlaces

- Hugging Face: https://huggingface.co/DevQuasar/LiquidAI.LFM2.5-230M-RKNN
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Sitio del autor: https://devquasar.com
- Repositorio del autor en GitHub: https://github.com/csabakecskemeti/devquasar
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
