# kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-Q3_K_M-13.68GB-GGUF

## Resumen

Particle Muse Glimmer 1.5 30B Q3_K_M es una cuantizacion GGUF de 13,68 GB del modelo base Muse-Glimmer-1.5-30B de meta-models, preparada por kineticforge para su uso con llama.cpp. El modelo original cuenta con 27.854.794.240 parametros en precision completa (BF16), y esta build aplica una mezcla de cuantizaciones de 3, 4, 5 y 6 bits sobre los tensores, manteniendo 156 matrices en cuatro o cinco bits que la variante Q3_K_S almacena a tres bits.

La ficha se centra en una build lista para inferencia local en GPU de consumo: el autor reporta un pico de 15,05 GiB de VRAM y 89,6 tokens/s de decodificacion en una RTX 5090 con una asignacion de contexto de 65.536 tokens, atencion flash y caches K/V en FP16. El modelo soporta modo de razonamiento configurable (reasoning_effort), plantillas de chat con Jinja y se distribuye bajo licencia Apache 2.0, con una politica de uso adicional de Meta.

Es relevante porque permite ejecutar un modelo de ~28B parametros en una unica GPU consumer con cuantizacion agresiva, a costa de una perdida de precision no cuantificada por el autor. La build esta pensada para texto; el proyector de vision y el asistente DFlash son componentes separados que no se han probado con esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, sin detalle en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en la configuracion de prueba reportada por el autor; el ejemplo de servidor usa 8.192 |
| Tipos de cuantizacion | GGUF Q3_K_M (261 tensores Q3_K, 151 Q4_K, 5 Q5_K, 1 Q6_K y 313 tensores F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta adicional) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la informacion proporcionada: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o tipo de atencion. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si consta es el proceso de cuantizacion: kineticforge partio de la conversion BF16 fijada en el repositorio de ggml-org y cuantizo directamente con llama.cpp build b12977, sin fine-tuning. La distribucion de tipos de tensor (Q3_K, Q4_K, Q5_K, Q6_K y F32) indica una cuantizacion mixta que preserva mayor precision en determinadas matrices. El autor menciona que la build Q3_K_M mantiene 156 matrices en cuatro o cinco bits frente a las tres bits de Q3_K_S, pero no ha establecido una diferencia de calidad medible entre ambas.

## Capacidades

- Generacion de texto conversacional con plantilla de chat Jinja y soporte de `--chat-template-kwargs`.
- Modo de razonamiento configurable mediante el parametro `reasoning_effort` (el ejemplo usa `high`); las etiquetas think y la respuesta comparten la ventana de contexto con el prompt.
- Razonamiento multi-paso dentro del contexto disponible (hasta 65.536 tokens en la configuracion probada).
- Capacidad de codigo y JSON: el autor reporta que las tres builds pasaron las mismas comprobaciones de probabilidad, Python y JSON.
- Compatibilidad con endpoints estilo OpenAI (`/v1`) a traves de llama-server.
- Soporte de vision y asistente DFlash: existen como componentes separados del modelo base, pero no se han probado con esta build cuantizada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Asistente conversacional local en una sola GPU: con 13,68 GB de pesos y un pico de 15,05 GiB en RTX 5090, el modelo cabe en una GPU consumer de 16 GB o superior y puede servir conversaciones multi-turno mediante llama-server con contexto ampliable hasta 65.536 tokens.
- Razonamiento con esfuerzo configurable: el parametro `reasoning_effort` permite ajustar el presupuesto de tokens de pensamiento segun la tarea, util para pipelines donde se necesita equilibrar latencia y profundidad de analisis.
- Generacion y validacion de JSON estructurado: el autor verifico comprobaciones JSON en las tres builds, lo que lo hace adecuado para extraccion de datos y respuestas estructuradas en integraciones de API.
- Tareas de programacion asistida: las comprobaciones de Python pasaron en las tres builds; puede integrarse en flujos de generacion de codigo con llama.cpp como backend local.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local con llama-server y exponer una API compatible con OpenAI en `127.0.0.1:8080`, es apto para procesar datos sensibles sin salida a la nube.
- Prototipado y evaluacion de modelos de ~28B en hardware de consumo: la build Q3_K_M permite comparar comportamiento frente a Q3_K_S y Meta INT4 en una misma maquina, con datos de throughput y VRAM publicados por el autor.
- Servicio de inferencia con un solo slot: la configuracion probada (`-np 1`) sirve para cargas secuenciales donde la latencia por peticion importa mas que el throughput agregado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que la ejecucion de prueba es demasiado corta para clasificar precision o predecir velocidad cotidiana.

Datos de rendimiento medidos por el autor en una RTX 5090 (asignacion de 65.536 tokens, prompts cortos, reasoning_effort alto, caches K/V en FP16, flash attention, un slot, sin herramientas ni drafting, limite de salida de 10.000 tokens incluyendo pensamiento):

| Build | Tamano de fichero | Pico de GPU | Decode tok/s | Tokens de salida | Tiempo para tres peticiones |
|---|---:|---:|---:|---:|---:|
| Q3_K_S | 12,51 GB | 13,96 GiB | 96,6 | 3.017 | 31,5 s |
| Q3_K_M | 13,68 GB | 15,05 GiB | 89,6 | 2.685 | 30,3 s |
| Meta INT4 | 15,69 GB | 16,75 GiB | 80,4 | 2.800 | 35,1 s |

El pico de GPU incluye el escritorio y otro uso en segundo plano; el tiempo por peticion incluye procesamiento del prompt y generacion, excluyendo la carga del modelo. Las tres builds pasaron las mismas comprobaciones de probabilidad, Python y JSON.

## Requisitos de hardware

- VRAM estimada: 15,05 GiB de pico en la prueba del autor con contexto de 65.536 tokens, caches FP16 y uso de escritorio incluido; en la practica se recomienda una GPU de 16 GB o mas para este contexto.
- GPU recomendadas: RTX 5090 (medida por el autor); cualquier GPU consumer con 16 GB o mas de VRAM deberia poder cargar la build, aunque el throughput no esta medido en otras tarjetas.
- Cabe en GPU consumer: si, segun la medicion en RTX 5090 con 15,05 GiB de pico.
- Opciones de despliegue: llama.cpp (build b12977 probada por el autor) mediante `llama-server`, con soporte de `-hf`, `-ngl 999`, `-fa on`, `-np 1` y `-c` para ajustar el contexto. No se documentan otras opciones como vLLM, Ollama o TGI para esta build.
- Latencia y throughput: 89,6 tokens/s de decodificacion en RTX 5090 con la configuracion descrita; 30,3 s para tres peticiones con 2.685 tokens de salida totales.
- Parametros de muestreo recomendados por el autor: temperature 1,0, top-p 0,95, top-k 64, min-p 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|
| Particle Muse Glimmer 1.5 30B Q3_K_M (esta build) | 27,85B | 65.536 (config. probada) | Apache 2.0 | GGUF | 15,05 GiB pico, 89,6 tok/s en RTX 5090 |
| Particle Muse Glimmer 1.5 30B Q3_K_S | 27,85B | 65.536 (config. probada) | Apache 2.0 | GGUF | 13,96 GiB pico, 96,6 tok/s en RTX 5090 |
| Muse-Glimmer-1.5-30B Meta INT4 | 27,85B | 65.536 (config. probada) | Apache 2.0 (politica de uso de Meta) | GGUF | 16,75 GiB pico, 80,4 tok/s en RTX 5090 |
| Muse-Glimmer-1.5-30B BF16 (base) | 27,85B | no disponible | Apache 2.0 | safetensors / BF16 | no disponible |

Las tres builds comparadas son cuantizaciones del mismo modelo base, por lo que la comparativa relevante es de tamano, VRAM y velocidad, no de calidad; el autor no ha establecido diferencias de calidad entre ellas. No se dispone de datos de benchmarks frente a modelos de otras familias.

## Limitaciones y advertencias

- La cuantizacion Q3_K_M reduce la precision de forma agresiva (mayoria de tensores a 3 bits); no hay evaluacion de calidad publicada que cuantifique la degradacion frente al BF16.
- El autor no ha establecido diferencia de calidad entre Q3_K_S y Q3_K_M, por lo que la eleccion entre ambas se basa en VRAM y velocidad, no en precision demostrada.
- La prueba de rendimiento es una ejecucion corta con tres peticiones; el propio autor advierte que es insuficiente para predecir velocidad cotidiana o clasificar precision.
- El modo de razonamiento consume tokens de la misma ventana de contexto que el prompt y la respuesta; con `reasoning_effort` alto y contexto de 8.192 puede quedarse sin espacio rapidamente.
- La build es solo de texto: el proyector de vision y el asistente DFlash son componentes separados y no se han probado con esta cuantizacion.
- No se documentan idiomas soportados ni sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0, pero el modelo base incluye una politica de uso de Meta que debe revisarse antes de uso comercial.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Requiere una build de llama.cpp con soporte de Muse Glimmer (probada b12977); versiones anteriores pueden no cargar el modelo correctamente.

## Enlaces

- Repositorio Hugging Face (esta build): https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-Q3_K_M-13.68GB-GGUF
- Descarga directa Q3_K_M: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_M-13.68GB-GGUF/resolve/main/Particle-Muse-Glimmer-1.5-30B-Q3_K_M.gguf?download=true
- Build Q3_K_S: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Conversion BF16 de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF/tree/4d7120d7c9272fb8b6a99856c30d1a551dcbc2aa
- Build Meta INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Prompts y comprobaciones: Q3_K_M-checks.json (en el repositorio)
- Sumas SHA-256: SHA256SUMS (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Politica de uso de Meta: USAGE_POLICY.md (en el repositorio)
