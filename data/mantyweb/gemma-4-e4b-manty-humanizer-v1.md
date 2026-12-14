# Mantyweb/gemma-4-e4b-manty-humanizer-v1

## Resumen

Gemma 4 E4B Manty Humanizer v1 es un adaptador LoRA experimental desarrollado por Mantyweb (George Manty) sobre el modelo base google/gemma-4-E4B-it. Su objetivo es reescribir correos profesionales breves y mensajes casuales en inglés para que suenen más naturales y humanos, alejándose del estilo característico de un modelo de lenguaje sin ajustar. Se entrenó con el conjunto de datos Writing 320, compuesto por 320 peticiones y borradores, y se distribuye tanto como adaptador PEFT como en formato GGUF fusionado y cuantizado.

El modelo no pretende ser un asistente general: es una herramienta de nicho orientada a la asistencia de escritura de mensajes cortos. El propio autor reconoce que no completó la evaluación formal con revisores independientes y que los resultados en escritura general no alcanzaron los criterios automáticos establecidos, con posibles errores graves señalados por jueces automáticos en 11 de 24 tareas.

A pesar de sus limitaciones, resulta relevante como ejemplo de ajuste fino ligero y reproducible sobre hardware de consumo (RTX 3070 con 8 GiB de VRAM), y por la transparencia poco habitual con la que el autor documenta fallos, metodología y resultados negativos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base google/gemma-4-E4B-it) |
| Parámetros totales | No disponible (alcance del recuento sin verificar) |
| Parámetros activos | No disponible |
| Longitud de contexto | 8.192 tokens (configuración de inferencia recomendada por el autor) |
| Tipos de cuantización | Q4_K_M (GGUF fusionado); NF4 con doble cuantización para el adaptador original |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT), GGUF (modelo fusionado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante PEFT sobre el modelo base google/gemma-4-E4B-it, un transformer de la familia Gemma 4. No se modifica la arquitectura del modelo base; el adaptador introduce matrices de bajo rango en determinadas capas para especializar el comportamiento de generación hacia un estilo de escritura más natural en mensajes cortos.

El entrenamiento utilizó el conjunto de datos Writing 320, con 320 peticiones y borradores de correos profesionales y mensajes casuales en inglés. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La evaluación formal se realizó con el adaptador original sobre una base cuantizada a NF4 con doble cuantización y cómputo en BF16, usando decodificación greedy. El autor indica que no completó la evaluación con dos lectores independientes ni la revisión posterior de problemas factuales.

## Capacidades

- Generación de texto en inglés orientada a la escritura de correos profesionales breves y mensajes casuales.
- Reescritura y humanización de borradores: transforma un texto dado en una versión con tono más natural.
- Mantenimiento de hechos e instrucciones en mensajes cortos (con limitaciones, según el propio autor).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documenta modo thinking, visión ni audio; el autor recomienda desactivar el modo thinking durante la inferencia.

## Casos de uso

- Redacción de correos profesionales breves: el modelo está entrenado específicamente para generar correos de trabajo con un tono natural, partiendo de un briefing que incluya destinatario, hechos a conservar y tono deseado.
- Mensajes casuales a compañeros o contactos: adecuado para notas rápidas y conversaciones informales en inglés donde se busca un registro menos artificial.
- Humanización de borradores existentes: permite reescribir un texto generado previamente por otro modelo para reducir el estilo característico de los LLM.
- Prototipado de asistentes de escritura en local: al caber en una RTX 3070 con 8 GiB de VRAM en formato Q4_K_M, sirve para experimentar con pipelines de asistencia de escritura sin infraestructura en la nube.
- Evaluación de técnicas de ajuste fino ligero: útil para investigadores que quieran reproducir el flujo LoRA + GGUF fusionado documentado por el autor.
- Generación de variantes de un mismo mensaje: el modelo puede producir distintas versiones de un correo corto para que el usuario elija el tono más adecuado.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Short-Form 1.1 (12 mensajes cortos, dos jueces automáticos calibrados) | 7 victorias estables, 2 derrotas, 3 empates frente a Gemma sin ajustar |
| Writing 1.1 (evaluación de escritura general, 24 tareas, límite de 416 tokens) | No alcanzó los criterios automáticos; jueces señalaron posibles errores graves en 11 de 24 tareas |
| Prueba ciega del propietario en LM Studio (3 prompts, 4 respuestas anónimas) | Posición media 2,00 frente a 3,00 del Gemma sin ajustar (1 = primero); primero en el correo al cliente, segundo en el mensaje a un amigo, tercero en la explicación técnica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador original: 14,92 GiB para el modelo base más 8,67 MiB para el adaptador, con espacio adicional para el software.
- VRAM estimada para el GGUF Q4_K_M: aproximadamente 5,3 GB de tamaño de repositorio; el autor lo ejecutó en una RTX 3070 con 8 GiB de VRAM.
- GPU recomendadas: RTX 3070 (probada por el autor); previsiblemente cualquier GPU consumer con 8 GiB o más de VRAM para el GGUF Q4_K_M.
- Cabe en GPU consumer: sí, en el formato GGUF Q4_K_M con 8 GiB de VRAM.
- Opciones de despliegue: LM Studio (probado con la versión 0.4.21 y runtime llama.cpp CUDA 12 2.84.0), Transformers + PEFT + bitsandbytes para el adaptador original. No se ha probado con Ollama.
- Configuración de inferencia recomendada: contexto 8.192, máximo 1.024 tokens nuevos, temperatura 0,65, top-p 0,90, top-k 40, sin thinking, sin min-p, sin penalización por repetición, semilla 1729.
- Entorno probado: Python 3.12.3, torch 2.14.1+cu130, transformers 5.18.0, peft 0.21.2, bitsandbytes 0.50, driver NVIDIA 621.24, Ubuntu 24.04 bajo WSL2, Intel i7-12700F, 64 GiB de RAM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B Manty Humanizer v1 | No disponible (base E4B) | 8.192 | Humanización de mensajes cortos en inglés | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| Gemma 4 E4B (sin ajustar) | No disponible (base E4B) | No disponible | Modelo base de propósito general | Apache 2.0 | Hugging Face |
| Gemma 4 12B Humanizer (Writing 320) | No disponible (base 12B) | No disponible | Humanización de escritura general, recomendado por el autor para uso general | Apache 2.0 | Hugging Face |

El autor recomienda su modelo mayor, Gemma 4 12B Humanizer, para escritura general, y reserva este modelo más pequeño para experimentar con borradores cortos en hardware limitado.

## Limitaciones y advertencias

- El modelo puede inventar detalles, omitir instrucciones o dejar un pasaje sin cambios cuando se le pide editarlo.
- En la evaluación de escritura general, los jueces automáticos señalaron posibles errores graves en 11 de 24 tareas; no hay recuento independiente confirmado de errores factuales.
- Los modelos sin ajustar superaron a los Humanizer en la explicación técnica, y las cuatro explicaciones contenían afirmaciones engañosas.
- El autor no completó la evaluación con dos lectores independientes ni la revisión posterior de problemas factuales.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Requiere revisión humana de nombres, fechas, excepciones y compromisos antes de enviar cualquier borrador.
- Los resultados del GGUF Q4_K_M pueden diferir de los del adaptador original sobre base NF4.
- No se ha probado la instalación en una máquina limpia ni el despliegue con Ollama.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y los avisos del modelo base (UPSTREAM-NOTICES.md).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mantyweb/gemma-4-e4b-manty-humanizer-v1
- Dataset Writing 320: https://huggingface.co/datasets/Mantyweb/manty-humanizer-v1-writing
- Notas de la versión y resultados de los cuatro modelos: https://huggingface.co/datasets/Mantyweb/manty-humanizer-v1-writing/blob/main/RELEASE-NOTES.md
- Sumas de verificación del paquete: https://huggingface.co/Mantyweb/gemma-4-e4b-manty-humanizer-v1/blob/main/SHA256SUMS
- Modelo mayor recomendado: https://huggingface.co/Mantyweb/gemma-4-12b-manty-humanizer-writing320
- Guía de importación de LM Studio: https://lmstudio.ai/docs/cli/local-models/import
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
