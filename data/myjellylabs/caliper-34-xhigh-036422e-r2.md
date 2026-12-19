# myjellylabs/Caliper-34-XHigh-036422e-R2

## Resumen

Caliper 3.4 XHigh es un fine-tune experimental en FP16 derivado del modelo Nanbeige/Nanbeige4.3-3B, publicado por el usuario myjellylabs en Hugging Face. Se presenta como una exportación de investigación "privada" con pesos modificados y una identidad de asistente propia ("Caliper"), manteniendo la atribución a los autores del modelo padre. El checkpoint raíz es el modelo fusionado completo, y se ofrece además un adaptador en subcarpeta como alternativa para la revisión original del padre.

El modelo está orientado a generación de texto conversacional y añade un mecanismo de "presupuesto de inferencia" mediante sufijos de esfuerzo (entre ellos `[EFFORT: xhigh]`) y un flujo opcional de dos pasadas (`caliper_chat.py`) en el que el modelo revisa un borrador. La model card advierte explícitamente de que la muestra de evaluación es muy pequeña (3/11 en tareas cortas) y no permite establecer mejoras generales, por lo que debe tratarse como un artefacto de investigación y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Nanbeige4.3-3B; detalles internos no disponibles) |
| Parametros totales | No disponible (la model card no publica el recuento; el repo ocupa 8,6 GB en FP16) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en FP16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, con `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo padre Nanbeige/Nanbeige4.3-3B (revisión `2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12`), sobre el que se ha realizado un ajuste fino con modificación de pesos y de la identidad por defecto del asistente. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable es el esquema de "esfuerzo" en el prompt: el tokenizador incluye por defecto la identidad Caliper y se pueden solicitar cuatro sufijos de esfuerzo almacenados en `caliper_modes.json`, siendo `[EFFORT: xhigh]` el más exigente. Además, el flujo XHigh de dos pasadas (`answer(m, tok, question, mode="xhigh")` desde `caliper_chat.py`) pide al modelo que revise un borrador previo; la propia model card aclara que este mecanismo no certifica de forma independiente el resultado. Se recomienda usar Transformers 4.57.6, el tokenizador lento (`use_fast=False`) y `trust_remote_code=True` tras revisar los dos ficheros Python incluidos.

## Capacidades

- Generación de texto conversacional en formato chat mediante `apply_chat_template` con `add_generation_prompt=True`.
- Modo de razonamiento opcional: `enable_thinking=True` activa etiquetas think; `enable_thinking=False` produce respuestas rápidas de una sola pasada.
- Presupuestos de esfuerzo configurables mediante sufijos en el prompt (cuatro niveles en `caliper_modes.json`, incluido `[EFFORT: xhigh]`).
- Flujo de revisión en dos pasadas (borrador + revisión) a través del helper `caliper_chat.py`.
- Identidad de asistente personalizada ("Caliper") inyectada por defecto en el tokenizador, sustituible mediante instrucción de sistema.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas más allá del esquema de dos pasadas.
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles (pipeline `text-generation`).

## Casos de uso

- Evaluación de investigación sobre esquemas de "esfuerzo" en prompting: el modelo permite comparar respuestas con y sin sufijos `[EFFORT: ...]` y medir el efecto del flujo de dos pasadas frente a una generación simple, gracias a los cuatro niveles predefinidos en `caliper_modes.json`.
- Experimentos de auto-revisión de respuestas: el helper `caliper_chat.py` implementa un bucle borrador-revisión útil para estudiar si la segunda pasada corrige errores en tareas de razonamiento o explicación técnica.
- Prototipado de asistentes con identidad propia: al inyectar la identidad Caliper en el tokenizador y permitir sobrescribirla con una instrucción de sistema, sirve para probar flujos de personalización de asistente en entornos de laboratorio.
- Generación de explicaciones técnicas paso a paso: con `enable_thinking=True` y el sufijo `[EFFORT: xhigh]`, el modelo está entrenado para resolver dependencias y comprobar casos límite en preguntas como depuración de errores de interpolación de perspectiva.
- Banco de pruebas de integración con `trust_remote_code`: al requerir código personalizado y tokenizador lento, es útil para validar pipelines de despliegue con Transformers 4.57.6 antes de adoptar modelos con `custom_code` en producción.
- Estudio de regresiones entre snapshots: la model card menciona comparaciones con una instantánea previa (resultado "tie" en la tarea evaluada), por lo que el checkpoint sirve como caso de estudio de control de versiones de fine-tunes y de reporte de fallos en `report.json`.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Tareas cortas (conjunto propio) | 3/11 | Muestra muy pequeña; la model card indica que no permite establecer mejora general |
| Comprobación de identidad | True | Prueba separada de identidad del asistente |
| Comparación con snapshot previo | Tie | Sin diferencia en el resultado de la tarea evaluada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 8,6 GB y el ejemplo de la model card carga el modelo en `torch.float16` con `device_map={'':0}`, lo que implica que el checkpoint completo en FP16 necesita del orden de 8-9 GB de VRAM más overhead de activaciones y caché KV.
- GPU recomendadas: no disponibles en la documentación; por el tamaño del checkpoint en FP16, encaja en GPUs con al menos 12-16 GB de VRAM (por ejemplo, RTX 4080/4090 o A10/A100 para mayor margen).
- Cabe en GPU de consumo: sí, previsiblemente en GPUs consumer con 12 GB o más en FP16; no se documentan variantes cuantizadas para GPUs de 8 GB.
- Opciones de despliegue: Transformers 4.57.6 con `trust_remote_code=True`, tokenizador lento (`use_fast=False`) y `attn_implementation='sdpa'`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caliper 3.4 XHigh | No disponible | No disponible | 3/11 en tareas cortas propias; sin benchmarks estándar | Apache 2.0 | Hugging Face (2 descargas, 0 likes) |
| Nanbeige/Nanbeige4.3-3B (padre) | 3B (según nombre del modelo) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de ~3B: no disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental y "privado": la model card lo describe como exportación de investigación incondicional, no como un modelo validado para producción.
- Evaluación insuficiente: la única métrica publicada es 3/11 en tareas cortas y un "tie" frente al snapshot anterior; la propia card advierte de que la muestra es demasiado pequeña para establecer mejoras generales.
- Riesgo de alucinación: el flujo XHigh de dos pasadas pide al modelo revisar su propio borrador, pero la card aclara que no puede certificar el resultado de forma independiente; no hay verificación externa de las afirmaciones.
- Requisitos de integración poco habituales: exige Transformers 4.57.6, tokenizador lento y `trust_remote_code=True` con dos ficheros Python que deben revisarse antes de su ejecución; esto supone una superficie de riesgo en entornos de producción.
- Riesgo de apilamiento incorrecto: el adaptador de la subcarpeta solo es válido para la revisión fijada del modelo padre y nunca debe apilarse sobre el checkpoint fusionado.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe ni sobre calidad fuera del inglés.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero la condición de "exportación de investigación" y la falta de validación desaconsejan su uso en producción sin evaluación propia.
- Contexto máximo no documentado: no se puede planificar el uso en conversaciones largas sin verificar la ventana real del modelo padre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myjellylabs/Caliper-34-XHigh-036422e-R2
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión del modelo base citada: `2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12` (Nanbeige/Nanbeige4.3-3B)
- Ficheros auxiliares mencionados en la model card: `caliper_chat.py`, `caliper_modes.json`, `report.json` (en el repositorio del modelo)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
