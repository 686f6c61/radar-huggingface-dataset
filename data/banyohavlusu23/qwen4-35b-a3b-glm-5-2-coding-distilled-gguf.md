# banyohavlusu23/Qwen4-35B-A3B-GLM-5.2-Coding-Distilled-GGUF

## Resumen

Qwen4-35B-A3B-GLM-5.2-Coding-Distilled-GGUF es un ajuste fino por destilación del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario de Hugging Face banyohavlusu23. El modelo parte de la arquitectura MoE de Qwen4 con 35.896.231.808 parámetros totales y 3B activos (según el sufijo A3B del nombre), y ha sido especializado en tareas de programación y depuración mediante un LoRA de rango 32 entrenado sobre 400 trayectorias del dataset greghavens/glm-5.2-coding-and-debugging-traces, generadas a partir de GLM-5.2 como modelo profesor.

La relevancia de esta ficha es doble. Por un lado, muestra el patrón habitual de destilación comunitaria: un modelo base grande se especializa con un conjunto pequeño de trazas de alta calidad y se distribuye en GGUF para inferencia local. Por otro, introduce una particularidad técnica interesante: la tabla de embeddings por capa (PLE/Engram) de Qwen4, de unos 20.5B parámetros, no se modifica durante el ajuste y se exporta como shard independiente, de modo que el backbone GGUF queda limpio y reutilizable entre modelos derivados.

El resultado es un modelo de generación de texto orientado a agentes de código, con soporte de tool calling nativo en formato XML de Qwen4, licencia Apache 2.0 y cuantizaciones Q4_K_M, IQ4_XS y Q3_K_M listas para usar con llama.cpp. No se han publicado evaluaciones independientes en leaderboards públicos; el autor indica que la verificación se limita a pruebas de humo con llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención y capas GatedDeltaNet, más tabla PLE/Engram por capa |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 65.536 tokens en la configuración de ejemplo (limitada por el modelo base, no especificada en la model card) |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q3_K_M (backbone); PLE en Q8_0 o IQ4_NL; LoRA BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone y PLE) y safetensors (adaptador LoRA BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora capas de atención y capas GatedDeltaNet, además de una tabla de embeddings por capa (PLE, también llamada Engram) de aproximadamente 20.5B parámetros. Esta tabla no se ve afectada por el ajuste fino y se distribuye por separado como shard GGUF reutilizable, lo que permite descargarla una sola vez y compartirla entre distintos derivados del mismo backbone. El adaptador LoRA tiene rango 32, alpha 32 y se aplica sobre las capas de atención, GatedDeltaNet y el experto compartido, manteniendo congelados los routers del MoE.

El entrenamiento consistió en una época de LoRA en BF16 sobre 400 trayectorias curadas del dataset de trazas de codificación y depuración de GLM-5.2, con longitud máxima de secuencia de 4096 tokens, enmascaramiento de pérdida solo sobre tokens del asistente, tasa de aprendizaje 5e-5 con decaimiento coseno y batch efectivo de 8. La fusión se realizó shard a shard con acumulación en FP32 y volcado a safetensors BF16. La progresión de pérdida reportada va de 0.4617 a 0.4843 en 50 pasos de optimizador, un dato que conviene interpretar con cautela porque el valor final es superior al inicial y el conjunto es muy reducido.

## Capacidades

- Generación de texto conversacional y finalización de código en lenguajes habituales.
- Razonamiento multi-paso orientado a depuración: análisis de trazas, identificación de errores y propuesta de parches.
- Tool calling nativo en formato XML de Qwen4 (`<tool_call><function=...>`), activable con `--jinja` en llama.cpp.
- Integración con agentes de código como OpenCode, Cline o Roo.
- Modo de razonamiento configurable mediante `reasoning_effort` y etiquetas think, con opción de desactivarlo para reducir latencia.
- Capacidades multilingües: no disponibles de forma explícita en la documentación.

## Casos de uso

- Asistente de depuración en el IDE: el modelo puede recibir un stack trace y el fragmento de código relevante, razonar sobre la causa y proponer un parche, aprovechando el ajuste sobre trazas de depuración reales.
- Agente de refactorización multi-archivo: con 65.536 tokens de contexto puede mantener varios ficheros y el historial de cambios en la ventana, lo que facilita tareas de renombrado, extracción de funciones o migraciones de API.
- Generación de tests unitarios: a partir de una función y su documentación, el modelo produce casos de prueba y los ejecuta mediante tool calling contra un runner local.
- Revisión de pull requests automatizada: integrado en un pipeline de CI, analiza el diff y deja comentarios con posibles bugs o mejoras de estilo.
- Chat de soporte técnico para desarrolladores: responde preguntas sobre APIs y errores de compilación, manteniendo conversaciones multi-turno con contexto largo.
- Automatización de tareas de mantenimiento: scripts que leen issues, reproducen el fallo en un entorno controlado y adjuntan un parche candidato, usando el modo agente con herramientas de shell y edición de ficheros.
- Despliegue local en estaciones de trabajo: al ser un MoE de 3B activos con cuantización Q4_K_M, puede ejecutarse en una GPU de consumo con suficiente VRAM junto al shard PLE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el modelo no ha sido evaluado de forma independiente en leaderboards públicos y que la verificación se limita a pruebas de humo con llama-server.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 22.1 GB, pero hay que sumar el shard PLE (unos 20.8 GB en Q8_0 o unos 11.5 GB en IQ4_NL). En total, entre 30 y 45 GB según la combinación elegida.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue cómodo; en consumer, RTX 4090 (24 GB) o RTX 3090 quedan justas y probablemente requieran PLE en IQ4_NL y cuantización Q3_K_M del backbone, con posible offload a CPU.
- Despliegue: llama.cpp / llama-server con `--ple`, `-ngl 999`, `--jinja` y caché KV en q8_0; también es compatible con endpoints OpenAI a través de llama-server.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B activos, la velocidad por token debería ser notablemente superior a la de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GLM-5.2-Coding-Distilled (este) | 35.9B totales / 3B activos | Hasta 65.536 en la config de ejemplo | Apache 2.0 | GGUF + LoRA safetensors | Destilado de GLM-5.2 para código y depuración |
| Qwen/Qwen4-35B-A3B (base) | 35.9B totales / 3B activos | No disponible | Apache 2.0 | Safetensors, GGUF comunitarios | Modelo generalista sin especialización en código |
| GLM-5.2 (profesor) | No disponible | No disponible | No disponible | No disponible | Fuente de las trazas de destilación; no se distribuye con este repo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El ajuste se ha realizado sobre solo 400 trayectorias y 50 pasos de optimizador, por lo que el riesgo de sobreajuste y de degradación de capacidades generales es alto.
- La progresión de pérdida reportada empeora ligeramente (de 0.4617 a 0.4843), lo que sugiere que el ajuste puede no haber convergido de forma estable.
- No hay evaluaciones independientes ni benchmarks públicos; el rendimiento real en tareas de código es incierto.
- El modelo hereda los sesgos y limitaciones del modelo base Qwen4, no documentados en esta ficha.
- Riesgo de alucinación en APIs, funciones y librerías poco comunes, especialmente fuera del dominio de las trazas de entrenamiento.
- Idiomas soportados no documentados; se recomienda validar el comportamiento en castellano antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de destilación por si imponen restricciones adicionales.
- El despliegue requiere gestionar dos ficheros (backbone y shard PLE) y verificar la compatibilidad de versiones de llama.cpp con el soporte `--ple`.
- El uso de `--no-reasoning-preserve` o `reasoning_effort: low` puede degradar la calidad en tareas de depuración complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-GLM-5.2-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de destilación: https://huggingface.co/datasets/greghavens/glm-5.2-coding-and-debugging-traces
- Shard PLE Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
