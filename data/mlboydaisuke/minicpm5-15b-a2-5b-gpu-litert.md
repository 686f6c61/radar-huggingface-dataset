# mlboydaisuke/MiniCPM5-15B-A2.5B-GPU-LiteRT

## Resumen

MiniCPM5-15B-A2.5B-GPU-LiteRT es una conversión del modelo MoE MiniCPM5-15B-A2.5B de OpenBMB a formato `.litertlm`, preparada por el usuario mlboydaisuke para ejecutarse en el backend GPU de Google LiteRT-LM sobre macOS con Apple Silicon. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 15.000 millones de parámetros totales y 2.500 millones activos por token, lo que permite una inferencia mucho más ligera que un denso equivalente.

El repositorio no modifica los pesos respecto al archivo original de OpenBMB: reescribe los grafos de prefill y decode para el backend GPU de LiteRT-LM y declara un contexto máximo de 2.048 tokens (prompt y respuesta combinados). Incluye un segundo archivo opcional con los pesos fully connected de cuatro grupos cuantizados a int4, que decodifica aproximadamente 1,11 veces más rápido a costa de menor precisión en GSM8K.

Su relevancia es práctica: permite ejecutar un modelo MoE de 15B en un Mac con Apple Silicon sin depender de CUDA ni de llama.cpp, usando el runtime nativo de Google para edge. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 15B (aproximado, segun nombre del modelo) |
| Parametros activos | 2,5B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 2.048 tokens (prompt + respuesta) |
| Tipos de cuantizacion | Predeterminado con pesos FC en int8; segundo archivo con FC en int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base es MiniCPM5-15B-A2.5B de OpenBMB, un transformer MoE con 15B parámetros totales y 2,5B activos. Esta conversión mantiene los pesos sin cambios y sustituye los grafos de prefill y decode por versiones optimizadas para el backend GPU de LiteRT-LM. El archivo declara `max_num_tokens: 2048` en sus metadatos.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en la información proporcionada. El segundo archivo (`MiniCPM5-15B-A2.5B_gpu_int4-fc.litertlm`) cuantiza a int4 los pesos fully connected de cuatro grupos, lo que acelera la decodificación pero reduce la precisión en tareas matemáticas.

## Capacidades

- Generación de texto en inglés y posiblemente otros idiomas (no confirmado en la información disponible).
- Razonamiento y resolución de problemas matemáticos de nivel escolar (evaluado en GSM8K).
- Generación de código (el ejemplo de la model card solicita una función Python para detectar años bisiestos).
- Conversaciones multi-turno mediante `create_conversation()` de LiteRT-LM.
- No se menciona soporte de tool calling, function calling, agentes ni visión en la información disponible.
- No se menciona modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistente de código en local para macOS: el modelo puede generar funciones y scripts Python directamente en un Mac con Apple Silicon usando LiteRT-LM, sin necesidad de GPU NVIDIA ni de conexión a la nube.
- Prototipado de aplicaciones de texto en edge: desarrolladores que quieran integrar un LLM en una app de escritorio para macOS pueden usar el runtime LiteRT-LM con backend GPU y un archivo único de 16,6 GB.
- Evaluación de modelos MoE en hardware Apple: investigadores que necesiten comparar el rendimiento de un MoE de 15B/2,5B activos en un Mac Studio M4 Max pueden usar este archivo como referencia reproducible.
- Tareas cortas de razonamiento matemático: con contexto de 2.048 tokens, el modelo responde preguntas de GSM8K; es adecuado para consultas puntuales de aritmética o lógica sencilla.
- Generación de texto con restricciones de privacidad: al ejecutarse completamente en local, es apto para procesar texto sensible que no debe salir del dispositivo.
- Benchmarking de cuantización int4 vs int8: el segundo archivo permite medir el compromiso entre velocidad de decodificación (1,11x) y precisión en GSM8K en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card menciona pruebas cualitativas con las preguntas 0–2 del conjunto de test de GSM8K: el archivo predeterminado las respondió correctamente en litert-lm-nightly 0.21.0.dev20261203 y 0.21.0.dev20261213; el archivo int4 respondió correctamente las preguntas 0 y 1 pero falló la 2. También se indica que, en 300 preguntas de GSM8K, el archivo int4 respondió menos correctamente que el predeterminado, con respuestas más largas (282,7 tokens nuevos de media frente a 241,2).

## Requisitos de hardware

- VRAM/GPU: el archivo está diseñado para el backend GPU de LiteRT-LM en Apple Silicon (probado en Mac Studio M4 Max con 128 GB y macOS 27.0). No se especifica VRAM mínima.
- GPU recomendadas: Apple Silicon (M4 Max probado); no se han probado otras Mac ni teléfonos.
- Cabe en GPU consumer: sí, en Apple Silicon con memoria unificada suficiente; el archivo pesa 16,6 GB y los cachés GPU ocupan unos 8 GB adicionales (se recomiendan ~17 GB de disco libre).
- Opciones de despliegue: LiteRT-LM (versiones 0.20.0, 0.20.1, 0.21.0 y nightlies 0.21.0.dev20261203 / dev20261213). En CPU, este archivo falla; para CPU se recomienda el archivo `sparse_mixed/minicpm5-sparse_mixed.litertlm` de OpenBMB con litert-lm 0.21.0.
- Latencia y throughput: no se proporcionan cifras absolutas de tokens por segundo; solo la comparación relativa de que el archivo int4 decodifica 1,11 veces más rápido que el predeterminado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-GPU-LiteRT (este) | 15B totales / 2,5B activos | 2.048 | Apache 2.0 | `.litertlm` | Hugging Face |
| MiniCPM5-15B-A2.5B-LiteRT (OpenBMB) | 15B / 2,5B | 4.096 | Apache 2.0 | `.litertlm` | Hugging Face |
| MiniCPM5-15B-A2.5B-16k-LiteRT | 15B / 2,5B | 16.384 | Apache 2.0 | `.litertlm` | Hugging Face |

Los tres comparten el mismo modelo base; las diferencias están en el contexto declarado (2.048, 4.096 y 16.384 tokens) y en la optimización del grafo para el backend GPU. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado (2.048 tokens): al superarlo, LiteRT-LM devuelve `RESOURCE_EXHAUSTED` y la conversación debe reiniciarse; en las pruebas, los mensajes posteriores en la misma conversación también fallaban.
- En CPU este archivo no funciona (el proceso termina antes de la primera respuesta); usar el archivo de OpenBMB para CPU.
- La versión litert-lm 0.19.2 no arranca en GPU con este archivo (`moe only supports activation='gelu_tanh'`).
- Las versiones 0.20.0 y 0.20.1 registran `Invalid decode and sample result` y generan marcas `<s>` sueltas en las respuestas; usar 0.21.0 o nightly.
- El archivo int4 tiene menor precisión en GSM8K y respuestas más largas, con mayor riesgo de agotar el contexto.
- No se han probado otros Mac, teléfonos ni versiones de LiteRT-LM distintas de las indicadas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución; no se indican restricciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM5-15B-A2.5B-GPU-LiteRT
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio LiteRT de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-LiteRT
- Versión de 16k de contexto: https://huggingface.co/mlboydaisuke/MiniCPM5-15B-A2.5B-16k-LiteRT
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
