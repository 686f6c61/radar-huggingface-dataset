# albralemam/akkah-bonsai-9b

## Resumen

AKKAH Baloot assistant es un modelo de chat orientado a dispositivos (on-device) publicado por el usuario albralemam para la aplicación de Baloot «إكة» (AKKAH). No se trata de un modelo entrenado desde cero, sino de un adaptador LoRA (rango 64, cuantizado en q8_0) aplicado sobre Ternary-Bonsai-2-9B, un build ternario de Qwen3.5-9B desarrollado por PrismML a partir del modelo Qwen de Alibaba Cloud. El adaptador se distribuye junto al modelo base en formato GGUF para su ejecución con llama.cpp.

El propósito del modelo es acotado y específico: responder preguntas sobre las reglas del juego de cartas saudí Baloot y sobre la propia aplicación AKKAH, en árabe saudí e inglés. No es un asistente de propósito general; el autor indica explícitamente que solo responde sobre esos dos dominios.

La relevancia técnica reside en su estrategia de despliegue: combina un modelo base ternario de 9B (pensado para inferencia eficiente en local) con un adaptador LoRA cuantizado, lo que permite ejecutar el conjunto en hardware modesto mediante llama.cpp. La licencia es Apache 2.0 tanto para el modelo base como para el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Qwen3.5-9B, build ternario Ternary-Bonsai-2-9B de PrismML); adaptador LoRA r64 |
| Parametros totales | 116.391.936 (dato del repo, correspondiente al adaptador LoRA; el modelo base es de 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Modelo base: Q2_0 (ternario); adaptador LoRA: q8_0 |
| Idiomas soportados | Arabe (saudí) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Ternary-Bonsai-2-9B, un build ternario de Qwen3.5-9B de PrismML, cuantizado en Q2_0 y distribuido en GGUF. Sobre él se aplica un adaptador LoRA de rango 64, cuantizado en q8_0, entrenado por el autor sobre las reglas del Baloot saudí y la documentación de ayuda de la aplicación AKKAH. El entrenamiento del adaptador se realizó en árabe saudí e inglés, según la model card.

El adaptador se ejecuta junto al modelo base mediante `llama-server` con la opción `--lora` y `--jinja`. La model card especifica que el modo de razonamiento debe desactivarse: se usa el formato ChatML de Qwen con un bloque think vacío en el turno de respuesta. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en el adaptador.

## Capacidades

- Respuesta a preguntas sobre las reglas del juego de Baloot saudí.
- Respuesta a preguntas sobre el funcionamiento y la ayuda de la aplicación AKKAH.
- Conversación multi-turno en árabe saudí e inglés.
- Ejecución on-device mediante llama.cpp con soporte de adaptadores LoRA.
- Modo de razonamiento desactivable mediante bloque think vacío (formato ChatML de Qwen).
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Asistente integrado en la app AKKAH: el modelo resuelve dudas de los usuarios sobre reglas del Baloot dentro de la propia aplicación, gracias a que el adaptador está entrenado específicamente sobre esas reglas y la ayuda de la app.
- Soporte en árabe saudí: atención a usuarios que consultan en dialecto saudí, idioma para el que el adaptador fue entrenado junto al inglés.
- Despliegue on-device sin conexión: al ejecutarse con llama.cpp y pesos GGUF cuantizados, puede integrarse en entornos locales o móviles sin depender de servicios en la nube.
- Chat de ayuda contextual: conversaciones multi-turno para resolver dudas paso a paso sobre el uso de la aplicación.
- Base para adaptaciones de nicho: el esquema modelo ternario + LoRA q8_0 sirve como plantilla para crear asistentes de dominio específico con bajo coste de inferencia.
- Pruebas de concepto en investigación: permite evaluar el comportamiento de un modelo ternario de 9B con adaptadores de bajo rango en tareas cerradas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo base está cuantizado en Q2_0 (ternario), lo que reduce significativamente el peso en memoria frente a una cuantización de 4 o 8 bits; el repo ocupa 2,7 GB en total.
- El adaptador LoRA se distribuye en q8_0, con un tamaño reducido respecto al modelo base.
- Al ser un modelo de 9B en cuantización ternaria, es apto para ejecución en CPU y en GPUs de consumo, aunque no se dispone de cifras concretas de VRAM ni de modelos de GPU recomendados en la información proporcionada.
- Despliegue mediante llama.cpp (`llama-server` con `--lora` y `--jinja`).
- No se dispone de datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AKKAH Baloot assistant (este) | Base 9B + LoRA r64 | no disponible | Apache 2.0 | GGUF | Especializado en Baloot y app AKKAH; árabe saudí e inglés |
| Ternary-Bonsai-2-9B (PrismML) | 9B | no disponible | Apache 2.0 | GGUF | Modelo base sin el adaptador; propósito general |
| Qwen3.5-9B (Alibaba Cloud) | 9B | no disponible | no disponible en la información | no disponible | Modelo original del que deriva el build ternario |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador responde únicamente sobre Baloot y la aplicación AKKAH; no es un asistente de propósito general.
- El modo de razonamiento debe desactivarse explícitamente (bloque think vacío en el turno de respuesta); un uso incorrecto puede degradar las respuestas.
- Solo cubre árabe saudí e inglés; no se documenta soporte para otros idiomas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni evaluación de calidad del adaptador.
- El dato de parámetros totales del repo (116 millones) corresponde al adaptador LoRA, no al modelo completo; debe interpretarse con cautela.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud de las respuestas en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/albralemam/akkah-bonsai-9b
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
