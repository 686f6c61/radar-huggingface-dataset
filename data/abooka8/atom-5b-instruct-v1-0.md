# abooka8/ATOM-5B-Instruct-v1.0

## Resumen

ATOM-5B-Instruct-v1.0 es un ajuste fino (finetune) del modelo Qwen3.5-4B publicado por el autor abooka8, orientado a generacion de texto conversacional, programacion y razonamiento en ingles y ruso. Aunque la denominacion comercial es "5B", el checkpoint completo en Transformers contiene 4.539.265.536 parametros unicos; la nomenclatura hace referencia a la clase de tamano. Los pesos ya vienen fusionados (merged), por lo que no requiere un adaptador LoRA separado para cargarse con Transformers.

El modelo se entreno con GRPO (Group Relative Policy Optimization) sobre el modelo base, segun los tags y la model card, y se distribuye tambien en versiones GGUF para llama.cpp (Q8_0, Q6_K y Q4_K_M). La relevancia actual radica en su enfoque bilingue ru/en, su formato de pesos ligero (9,08 GB en BF16 y hasta 2,74 GB en Q4_K_M) y la documentacion detallada sobre configuracion, limites de generacion y perdida de calidad por cuantizacion.

El autor reporta una evaluacion propia de 1.056 tareas en la que la variante Control resolvio 880 (83,33%), con 383/500 en el subconjunto Public-500 y 130/144 en el conjunto Russian-144.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformers, `Qwen3_5ForConditionalGeneration`); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

ATOM-5B-Instruct-v1.0 es un finetune de Qwen/Qwen3.5-4B, con relacion base_model_relation declarada como "finetune". La model card indica que se ha entrenado mediante GRPO y menciona una iteracion de control "GRPO-v5" en sus diagnosticos comparativos (frente al checkpoint GRPO-v3). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas adicionales como RLHF o DPO.

El pipeline declarado es `text-generation` y los tags incluyen `image-text-to-text`, lo que sugiere que el modelo base subyacente de Qwen3.5 tiene capacidades multimodales; sin embargo, la model card de ATOM describe su uso como modelo de texto conversacional, con ejemplos de chat y generacion de codigo. El modelo incorpora un modo de razonamiento (thinking) activado por defecto en la plantilla de chat, que debe desactivarse explicitamente con `enable_thinking=False` en Transformers o `--reasoning off --reasoning-budget 0` en llama.cpp para reproducir las puntuaciones publicadas. Tambien se documenta el uso de una importance matrix para generar la cuantizacion Q6_K.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Respuesta a preguntas generales y resolucion de tareas de razonamiento.
- Generacion y resolucion de codigo, especialmente Python (conjunto Python-52 y Python development set en la evaluacion del autor).
- Matematicas y tareas logicas, con recomendacion de al menos 1.536 tokens nuevos de salida.
- Modo de razonamiento opcional ("thinking") controlable mediante parametros de la plantilla de chat.
- Formato de chat con soporte de un mensaje de sistema (maximo uno, situado en primer lugar).
- Distribucion en GGUF para ejecucion local con llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible`) segun los tags.
- Capacidades de vision/audio: no disponible en la documentacion.

## Casos de uso

- Atencion al cliente bilingue ru/en: el modelo puede gestionar conversaciones de chat con mensaje de sistema inicial, utiles para soporte en mercados de habla rusa e inglesa.
- Generacion de codigo Python en entornos de desarrollo: el autor reporta 107/120 en el conjunto de desarrollo de Python y recomienda verificar el codigo generado en un entorno aislado.
- Asistencia en tareas de logica y matematicas: con un limite de 1.536 tokens nuevos o superior se evita el truncamiento de respuestas largas, segun los diagnosticos del autor.
- Ejecucion local en equipos con poca VRAM: la version Q4_K_M (2,74 GB) permite desplegar el modelo en GPU de consumo, con una perdida documentada de calidad (842/1.056 frente a 880 en FP16).
- Evaluacion comparativa de tecnicas de ajuste (GRPO): el modelo y sus diagnosticos sirven como caso de estudio para investigar el impacto de GRPO en tareas de codigo y multilingues.
- Procesamiento de texto en entornos sin GPU dedicada: el autor documento una comprobacion en CPU con BF16, Q8_0 y Q4_K_M que devuelve resultados correctos en prompts cortos.
- Traduccion y ayuda en tareas de documentacion tecnica ru-en: dentro de las limitaciones de sus dos idiomas declarados.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion propia del autor, no de benchmarks estandar publicos.

| Conjunto de evaluacion | Resultado |
|---|---|
| Evaluacion completa del proyecto (1.056 tareas), Control | 880/1.056 (83,33%) |
| Evaluacion completa del proyecto, GRPO-v3 | 859/1.056 |
| Conjunto de desarrollo Python (120 tareas) | 107/120 (frente a 96 en v3) |
| Public-500 (EXT y HARD-EXT) | 383/500 (2 menos que v3) |
| Python-52 | 22/52 |
| Russian-144 | 130/144 |
| GGUF Q8_0 (1.056 tareas) | 868/1.056 |
| GGUF Q6_K (1.056 tareas) | 867/1.056 |
| GGUF Q4_K_M (1.056 tareas) | 842/1.056 |
| FP16 de referencia (1.056 tareas) | 880/1.056 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Pesos BF16 (safetensors): 9,08 GB; se requiere memoria adicional para inferencia.
- GGUF Q8_0: 4,48 GB; opcion recomendada por el autor para llama.cpp.
- GGUF Q6_K: 3,46 GB (aprox. 1 GB menos que Q8_0, generada con importance matrix).
- GGUF Q4_K_M: 2,74 GB; opcion minima cuando Q8_0 no cabe en memoria.
- Preferencia del autor: BF16 en Transformers; FP16 en GPU sin soporte de BF16.
- Compatibilidad con GPU de consumo: Q4_K_M (2,74 GB) y Q6_K (3,46 GB) caben en GPU de consumo de 8 GB o menos, segun los pesos publicados; no se especifican modelos concretos.
- No se proporcionan estimaciones de VRAM para inferencia, latencia ni throughput.
- Opciones de despliegue: Transformers (recomendado Transformers 5.27.1 y PyTorch 2.14.1, con `attn_implementation="eager"` y `use_kernels=False`), llama.cpp con build reciente compatible con Qwen3.5, y endpoints compatibles segun los tags.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Idiomas | Formato | Estado |
|---|---|---|---|---|---|
| ATOM-5B-Instruct-v1.0 | 4,54B | Apache 2.0 | ru, en | safetensors, GGUF | Publicado (diciembre 2026) |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | Modelo base |
| GRPO-v3 (mencionado en la model card) | no disponible | no disponible | no disponible | no disponible | Checkpoint anterior del mismo proyecto |

No se dispone de informacion suficiente para comparar con otros modelos de la misma categoria distintos del modelo base y la iteracion anterior del proyecto.

## Limitaciones y advertencias

- Modo de razonamiento activado por defecto: si no se desactiva explicitamente, las respuestas y el comportamiento pueden diferir de las puntuaciones publicadas.
- Truncamiento de respuestas: con un limite de 768 tokens nuevos, 62 de 977 respuestas de la comprobacion mas reciente del autor se cortaron; se recomienda un minimo de 1.536 tokens nuevos para razonamiento, matematicas y codigo.
- El parametro `max_length` se sobrescribe en `generate`; debe usarse `max_new_tokens`.
- La plantilla de chat solo admite un mensaje de sistema, siempre en primera posicion.
- Calidad degradada en cuantizacion Q4_K_M: 842/1.056 frente a 880 en FP16.
- Debilidad documentada en el conjunto Python-52, con solo 22 tareas resueltas.
- El codigo generado debe verificarse en un entorno aislado, segun el propio autor.
- Solo soporta ingles y ruso; no se documentan otros idiomas.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinaciones.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial con las condiciones estandar de dicha licencia.
- Los resultados de evaluacion son del autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos safetensors: ./model.safetensors
- GGUF Q8_0: ./gguf/ATOM-5B-Instruct-v1.0-Q8_0.gguf
- GGUF Q6_K: ./gguf/ATOM-5B-Instruct-v1.0-Q6_K.gguf
- GGUF Q4_K_M: ./gguf/ATOM-5B-Instruct-v1.0-Q4_K_M.gguf
- Hashes: ./SHA256SUMS
- Comprobaciones en CPU: ./validation.json
