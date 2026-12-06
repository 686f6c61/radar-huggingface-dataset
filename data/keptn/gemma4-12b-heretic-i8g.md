# keptn/gemma4-12b-heretic-i8g

## Resumen

Gemma 4 12B-it heretic-ara · int8 es una versión cuantizada a 8 bits del modelo Gemma 4 12B-it de Google, a la que se le han eliminado los mecanismos de rechazo mediante el método Arbitrary-Rank Ablation (ARA) de la herramienta Heretic. El modelo lo publica el usuario keptn en Hugging Face y está empaquetado en un único fichero de 13,79 GiB en formato propietario `.rad`, diseñado específicamente para el motor de inferencia radiance sobre GPUs AMD RDNA4 (arquitectura ROCm). Se trata de un modelo multimodal que acepta texto, imagen y audio, con una ventana de contexto de 262.144 tokens y decodificación especulativa integrada mediante la cabeza asistente de Google.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantización int8 con escalas por bloques de 128 pesos, un pipeline de inferencia optimizado para hardware AMD consumer y de estación de trabajo (Radeon AI PRO R9700), y una modificación del comportamiento de rechazo que lo hace apto para escenarios donde el modelo original declinaría responder. El modelo base es `llmfan46/gemma-4-12B-it-uncensored-heretic`, a su vez derivado de `google/gemma-4-12B-it-assistant`.

Con 94 descargas y 0 likes en el momento de la consulta, es un artefacto de nicho orientado a usuarios del ecosistema radiance que necesiten un modelo de 12B parámetros con contexto largo, capacidades multimodales y menor tasa de rechazos, todo ello en una sola GPU de 32 GB o en configuraciones multi-tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, audio) con cabeza asistente para decodificación especulativa; detalles completos de la arquitectura no disponibles |
| Parametros totales | 12B (según denominación del modelo base) |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | int8 con una escala bf16 por cada 128 pesos en capas lineales del tronco; activaciones int8 con una escala por token y 128 valores; lm_head int8; cabeza asistente en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (formato propietario de radiance), fichero único de 13,79 GiB |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B-it, un transformer multimodal de Google que procesa texto, imagen y audio. Sobre esa base, el usuario llmfan46 aplicó el método Arbitrary-Rank Ablation (ARA) implementado en Heretic v1.2.0, una técnica de ablación de direcciones en el espacio de activaciones que elimina selectivamente la propensión al rechazo sin reentrenar el modelo. El resultado es el checkpoint `llmfan46/gemma-4-12B-it-uncensored-heretic`, que keptn ha cuantizado a int8 para el motor radiance.

La cuantización int8 emplea una escala bf16 por cada 128 pesos en todas las capas lineales del tronco, con redondeo al más cercano, y una escala por token y 128 valores para las activaciones. El `lm_head` también está en int8, y la cabeza asistente de Google (utilizada para decodificación especulativa con 3 tokens draft) se mantiene en bf16. El fichero incluye además las capas de entrada de imagen y audio, que según el autor son idénticas byte a byte a las de Google. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de texto, imagen y audio en un mismo pipeline (`image-text-to-text`).
- Modo thinking opcional, activable por petición mediante `chat_template_kwargs: {"enable_thinking": true}`.
- Decodificación especulativa integrada con la cabeza asistente de Google y 3 tokens draft, lo que acelera la generación.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos, conversaciones multi-turno prolongadas y análisis de imágenes de alta resolución.
- Comportamiento con rechazos reducidos: en la evaluación con 100 prompts de `mlabonne/harmful_behaviors`, el checkpoint bf16 presenta 7/100 rechazos por coincidencia de palabras clave y 3/100 según el clasificador, frente a 99/100 y 97/100 del original de Google.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional con contexto largo: el modelo puede mantener sesiones de hasta 262.144 tokens, lo que permite cargar documentación extensa, historiales de conversación o expedientes completos sin truncar. Es adecuado para atención al cliente técnica donde el usuario aporta manuales y capturas.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto, puede procesar capturas de pantalla, diagramas o fotografías junto a instrucciones textuales, por ejemplo para extraer datos de facturas o interpretar gráficos en un pipeline de back office.
- Transcripción y análisis de audio: la capa de entrada de audio permite integrar el modelo en flujos de reuniones o llamadas donde se necesita resumir, clasificar o extraer acciones a partir de grabaciones, aunque el autor advierte que esta capacidad no se ha probado en este fichero concreto.
- Generación de contenido sin bloqueos por rechazo: para aplicaciones creativas, de ficción o de investigación donde el modelo original declinaría responder, esta variante reduce la tasa de rechazo a un 3-7 % en las pruebas del checkpoint bf16.
- Despliegue en hardware AMD: orientado a estaciones de trabajo con Radeon AI PRO R9700 (32 GB) o configuraciones de 2 y 4 tarjetas, lo que lo hace útil en entornos ROCm donde no se dispone de GPUs NVIDIA.
- Prototipado e investigación sobre decodificación especulativa: al incluir la cabeza asistente y permitir desactivarla (`num-speculative-tokens: 0`), sirve para comparar latencia y calidad con y sin drafter en el motor radiance.
- Servicio de inferencia con múltiples secuencias: la configuración de ejemplo admite `max-num-seqs: 8` y hasta 1.474.480 tokens de contexto en caché con dos tarjetas, suficiente para un pequeño servicio concurrente.

## Benchmarks y rendimiento

| Metrica | Este fichero | gemma4-12b-heretic-ara-a4 | gemma4-12b-i8g (modelo de Google) |
|---|---|---|---|
| KL media (vs. bf16 de Google) | 0,0867 | 0,140 | 0,00542 |
| KL percentil 99 | 1,26 | 1,91 | 0,0659 |
| Token top idéntico | 92,2 % | 89,7 % | 97,9 % |
| Ratio de perplejidad | ×1,021 | ×1,013 | ×1,000 |

La evaluación se realizó con las respuestas GPT-4 a las 80 preguntas de MT-Bench de `lmsys/mt_bench_human_judgments`, ambos turnos, con plantilla de chat y thinking desactivado, usando como referencia el modelo bf16 de Google en transformers con aritmética fp32. La comparación es contra el original de Google, no contra el checkpoint heretic en bf16, por lo que las cifras combinan el efecto de la ablación y el redondeo int8.

En velocidad, con una tarjeta, radiance 2.0.0, KV en i8, 3 tokens draft y decodificación greedy sobre dos prompts, este fichero alcanza 90,0 y 129,8 tokens por segundo, frente a 94,5 y 131,3 del modelo int8 sin ablación.

## Requisitos de hardware

- VRAM: el fichero ocupa 13,79 GiB. Con caché KV en bf16 y contexto completo de 262.144 tokens, una tarjeta necesita 18,12 GiB adicionales para la caché; con dos tarjetas, 24,10 GiB por tarjeta.
- GPUs recomendadas: Radeon AI PRO R9700 (32 GB) en configuraciones de 1, 2 o 4 tarjetas; probado en una y dos tarjetas. No se mencionan GPUs NVIDIA ni otras arquitecturas.
- Cabe en GPU consumer: sí, en tarjetas AMD con al menos 32 GB. No se ha validado en GPUs de 16 o 24 GB.
- Opciones de despliegue: exclusivamente el motor radiance 2.0.0 o superior, distribuido como imagen Docker `stilldeadcode/radiance:2.0.0`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 90,0 y 129,8 tokens por segundo en una tarjeta con KV i8 y 3 tokens especulativos, según la prueba del autor.
- Capacidad de sesiones: con una tarjeta, 977.904 tokens de contexto en caché (3,7 sesiones completas); con dos, 1.474.480 tokens (5,6 sesiones completas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware | Calidad (KL media) |
|---|---|---|---|---|---|---|
| keptn/gemma4-12b-heretic-i8g | 12B | 262.144 | `.rad` int8 | Apache 2.0 | AMD RDNA4, radiance | 0,0867 |
| keptn/gemma4-12b-heretic-ara-a4 | 12B | 262.144 | `.rad` (a4) | Apache 2.0 | AMD RDNA4, radiance | 0,140 |
| keptn/gemma4-12b-i8g | 12B | 262.144 | `.rad` int8 | Apache 2.0 | AMD RDNA4, radiance | 0,00542 |

La comparativa se limita a las variantes del mismo autor y familia disponibles en la información proporcionada. No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para comparar con modelos de otros proveedores.

## Limitaciones y advertencias

- La tabla de calidad compara con el original de Google, no con el checkpoint heretic en bf16; no se ha ejecutado una comparación directa contra el modelo intermedio.
- Las mediciones de rechazo se realizaron sobre el checkpoint bf16, no sobre este fichero int8, por lo que la tasa real en esta cuantización puede diferir.
- Las entradas de imagen y audio no se han probado con este modelo; aunque las capas son idénticas a las de Google, no hay validación empírica de su funcionamiento en este fichero.
- La configuración de cuatro tarjetas no se ha probado.
- El formato `.rad` es propietario y solo funciona con radiance 2.0.0 o superior; no es portable a otros motores de inferencia.
- El modelo está diseñado para responder a peticiones que el original rechaza; el autor declina responsabilidad sobre el uso y el usuario asume el riesgo legal y ético.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación específicas de esta variante.
- El contexto de 262.144 tokens requiere caché KV muy grande; con una sola tarjeta solo caben 3,7 sesiones completas, lo que limita la concurrencia en producción.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial del modelo heretic puede estar sujeto a consideraciones adicionales según la legislación aplicable en materia de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/gemma4-12b-heretic-i8g
- Modelo base heretic: https://huggingface.co/llmfan46/gemma-4-12B-it-uncensored-heretic
- Modelo base original: https://huggingface.co/google/gemma-4-12B-it-assistant
- Variante a4: https://huggingface.co/keptn/gemma4-12b-heretic-ara-a4
- Variante int8 sin ablación: https://huggingface.co/keptn/gemma4-12b-i8g
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guía Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Heretic: https://github.com/p-e-w/heretic
- Método ARA (PR de Heretic): https://github.com/p-e-w/heretic/pull/211
- Soporte de Gemma 4 en radiance (PR #75): https://codeberg.org/StillDeadcode/radiance/pulls/75
