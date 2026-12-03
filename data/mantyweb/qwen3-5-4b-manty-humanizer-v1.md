# Mantyweb/qwen3.5-4b-manty-humanizer-v1

## Resumen

Qwen3.5 4B Manty Humanizer v1 es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario Mantyweb (George Manty) y publicado el 1 de diciembre de 2026. El modelo esta especializado en la redaccion de correos electronicos profesionales breves y mensajes informales en ingles, y se entrena sobre el dataset Writing 320, compuesto por 320 pares de peticion y borrador. No es un modelo de proposito general: es un adaptador experimental orientado a asistencia de escritura.

El modelo se distribuye en dos formatos: el adaptador LoRA original para su uso con Transformers y PEFT, y una version fusionada cuantizada en GGUF (Q4_K_M) pensada para LM Studio. El repositorio ocupa 2,8 GB y el adaptador contiene 4.326.350.848 parametros, heredados del modelo base.

Su relevancia es limitada y experimental: el propio autor reconoce que el adaptador no supero los criterios automatizados de escritura amplia ni de mensajes cortos, y que no obtuvo cualificacion humana formal. Los resultados publicados muestran mejoras modestas en naturalidad y precision factual frente al modelo base en una muestra reducida de 44 peticiones, pero tambien carencias en el cumplimiento de longitudes solicitadas y en la verificacion de hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuracion recomendada por el autor) |
| Tipos de cuantizacion | Q4_K_M (GGUF fusionado); adaptador LoRA en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (version fusionada Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA (Low-Rank Adaptation) sobre el modelo base Qwen/Qwen3.5-4B, que emplea una arquitectura transformer. El adaptador se entrena exclusivamente sobre el dataset Writing 320, formado por 320 pares de peticion y borrador centrados en correos profesionales y mensajes casuales. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

El autor conservo el checkpoint tras la primera pasada por el conjunto de entrenamiento, ya que presentaba cinco carencias factuales materiales en las 44 peticiones de evaluacion, frente a diez tras la segunda pasada. La version GGUF fusiona los pesos del adaptador en el modelo base y los cuantiza a Q4_K_M para inferencia local. La evaluacion formal se realizo con el adaptador original sobre una base NF4 con doble cuantizacion y computo en BF16, con decodificacion greedy, por lo que los resultados pueden diferir de los de la version GGUF.

## Capacidades

- Generacion de texto en ingles orientada a escritura profesional breve: correos electronicos y mensajes informales.
- Asistencia de redaccion con instrucciones sobre destinatario, hechos a conservar y tono deseado.
- Mejora de naturalidad percibida frente al modelo base en una parte de las peticiones evaluadas (25 de 44 segun el lector ciego).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta enfocado a tareas de escritura de un solo paso.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo thinking desactivado en la configuracion recomendada; no se documentan capacidades de vision ni audio.

## Casos de uso

- Redaccion de correos profesionales breves: el modelo puede generar borradores de correos a clientes o colegas a partir de una peticion con destinatario, hechos y tono, gracias a su entrenamiento especifico sobre pares de peticion y borrador.
- Mensajes informales para companeros o contactos cercanos: el ajuste sobre mensajes casuales permite obtener un registro mas natural que el modelo base en este tipo de texto.
- Asistencia de escritura en local con LM Studio: la version GGUF Q4_K_M cabe en una GPU de 8 GiB y permite generar borradores sin conexion, con contexto de 8.192 tokens y hasta 1.024 tokens nuevos.
- Prototipado rapido de herramientas de humanizacion de texto: el adaptador LoRA puede cargarse con PEFT sobre el modelo base para experimentar con variaciones de tono y estilo en entornos de investigacion.
- Generacion de respuestas cortas en flujos de correo electronico: con temperatura 0,65 y top-p 0,90, el modelo produce borradores de longitud breve adecuados para respuestas rapidas, aunque requieren revision humana de nombres, fechas y compromisos.
- Comparacion controlada frente al modelo base: el autor documenta un protocolo con semilla fija (1729) y ajustes de muestreo concretos que permite reproducir la comparacion entre el adaptador y Qwen3.5-4B en tareas de escritura.

## Benchmarks y rendimiento

Los datos disponibles provienen de evaluaciones internas del autor, no de benchmarks estandarizados como MMLU o HumanEval.

| Medida (44 peticiones, lector ciego) | Mejor | Peor | Igual |
|---|---:|---:|---:|
| Naturalidad | 25 | 5 | 14 |
| Precision factual | 24 | 5 | 15 |
| Seguimiento de instrucciones | 20 | 8 | 16 |

| Panel de 12 mensajes (dos jueces calibrados) | Resultado |
|---|---|
| Victorias estables del adaptador | 4 |
| Derrotas | 3 |
| Empates | 5 |

| Prueba del propietario en LM Studio (3 peticiones, ranking 1-4) | Puntuacion media |
|---|---|
| Qwen Humanizer | 2,33 |
| Qwen base | 2,67 |

El adaptador no cumplio ninguno de los diez rangos de longitud solicitados en briefs largos, mientras que el modelo base cumplio ocho. En la explicacion tecnica sobre LoRA, ambos modelos base quedaron por delante de ambos Humanizers y las cuatro respuestas contenian afirmaciones enganosas.

## Requisitos de hardware

- VRAM estimada: la version GGUF Q4_K_M se ejecuto en una RTX 3070 de 8 GiB de VRAM con contexto de 8.192 tokens y 1.024 tokens nuevos maximos.
- GPU recomendadas: RTX 3070 (8 GiB) validada por el autor; GPUs consumer con al menos 8 GiB de VRAM son suficientes para la cuantizacion Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas con 8 GiB o mas, segun la prueba documentada.
- Opciones de despliegue: LM Studio 0.4.21 con runtime llama.cpp CUDA 12 (version 2.84.0) para la version GGUF; Transformers 5.18.0, PEFT 0.21.2, bitsandbytes 0.50.2 y Accelerate para el adaptador LoRA.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Configuracion de inferencia recomendada: contexto 8.192, maximo 1.024 tokens nuevos, temperatura 0,65, top-p 0,90, top-k 40, sin thinking, sin min-p, sin penalizacion de repeticion, semilla 1729 y MTP desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5 4B Manty Humanizer v1 | 4.326.350.848 | 8.192 tokens | Escritura profesional breve en ingles (LoRA) | apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen3.5-4B (base) | 4.326.350.848 | no disponible | Proposito general | no disponible | Hugging Face |
| Adaptador mixto previo del mismo autor | no disponible | no disponible | Datos mixtos | no disponible | no disponible |

No se dispone de datos de benchmarks estandarizados que permitan comparar con otras alternativas de la misma categoria. La unica comparacion documentada es frente al modelo base Qwen3.5-4B mediante evaluaciones internas del autor.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte que el modelo puede inventar detalles; en la prueba del propietario afirmo incorrectamente que LoRA mantiene los datos en local y que el modelo base nunca los ve.
- Precision factual limitada: cinco carencias factuales materiales en 44 peticiones con el checkpoint publicado.
- Incumplimiento de longitudes: no cumplio ninguno de los diez rangos de longitud solicitados en briefs largos, frente a ocho del modelo base.
- Edicion incompleta: puede dejar un pasaje sin cambios cuando se le pide editarlo.
- Solo ingles: no soporta otros idiomas.
- Evaluacion incompleta: el autor renuncio al requisito interno de dos lectores y no completo la evaluacion formal original; el adaptador no obtuvo cualificacion humana.
- Diferencias entre formatos: la version GGUF fusionada y cuantizada puede producir salidas distintas del adaptador original sobre base NF4.
- Uso comercial: la licencia apache-2.0 lo permite, pero se recomienda revision humana de nombres, fechas, excepciones y compromisos antes de usar cualquier borrador en produccion.
- Estado experimental: modelo con 94 descargas y sin likes en el momento de la consulta; instalacion en maquina limpia pendiente de prueba segun el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mantyweb/qwen3.5-4b-manty-humanizer-v1
- Dataset Writing 320: https://huggingface.co/datasets/Mantyweb/manty-humanizer-v1-writing
- Notas de version y revision factual: https://huggingface.co/datasets/Mantyweb/manty-humanizer-v1-writing/blob/main/RELEASE-NOTES.md
- Sumas de verificacion del paquete: https://huggingface.co/Mantyweb/qwen3.5-4b-manty-humanizer-v1/blob/main/SHA256SUMS
- Guia de importacion en LM Studio: https://lmstudio.ai/docs/cli/local-models/import
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
