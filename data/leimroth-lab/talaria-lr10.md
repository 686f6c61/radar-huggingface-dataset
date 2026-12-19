# leimroth-lab/Talaria-LR10

## Resumen

Talaria-LR10 es un overlay de pesos publicado por leimroth-lab que modifica el modelo base Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos (denominacion A3B). El repositorio no contiene un modelo completo: aloja un unico fichero `swiftsb-attn.safetensors` de 2,56 GB que sustituye 130 tensores de atencion en BF16 del modelo original, y solo funciona dentro del motor propietario ALDRISE V8.1 sobre una NVIDIA DGX Spark, junto con el bundle de expertos de ALDRISE y la base NVFP4 de RadixArk.

El modelo combina la edicion Spellbreaker completa de Ben Carman con la mitad de la edicion Swift de UkisAI, con el objetivo de reducir rechazos en tareas de agente sin perder capacidad de seguimiento de instrucciones. El autor reporta 96 de 100 peticiones de agente cumplidas frente a 53 de 100 en una mezcla que escala ambos componentes al 50%. La relevancia actual es acotada: es un experimento de investigacion para agentes privados en hardware local, no un modelo de proposito general listo para produccion.

La licencia declarada es Apache 2.0 y el modelo esta etiquetado como uncensored y agentic. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda la de Qwen4-35B-A3B); el overlay solo reemplaza 130 tensores de atencion en BF16 |
| Parametros totales | 35B (Qwen4-35B-A3B) |
| Parametros activos | 3B (top-8 expertos segun la configuracion del autor) |
| Longitud de contexto | no disponible de forma explicita; el autor menciona conversaciones de 150k tokens en pruebas |
| Tipos de cuantizacion | Base NVFP4 (RadixArk) + bundle de expertos a 3,25 bits; KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (overlay BF16 de 2,56 GB); no es un modelo autonomo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35.000 millones de parametros totales con unos 3.000 millones activos por token mediante enrutamiento top-8. Talaria-LR10 no es un fine-tuning clasico, sino una edicion de pesos (weight editing) que actua sobre 130 tensores de atencion. Segun el autor, el overlay contiene la edicion Spellbreaker completa y la edicion Swift escalada al 0,5; una comprobacion independiente del autor reporta un ajuste de Spellbreaker de 1,0000 y de Swift de 0,5000, con todos los tensores fuera de los 130 byte-identicos al modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor menciona un "mix test" propio para calibrar la mezcla y un juez externo para evaluar el cumplimiento de peticiones. Las innovaciones tecnicas destacadas por el autor son parches al motor ALDRISE: snapshots de prompt por slot (`Q4_SLOT_SNAPS=1`) para reutilizar el prefijo de agente, un parche de servidor para no devolver HTTP 500 cuando no puede validar el formato JSON de la respuesta, y un stub del paquete `xgrammar` para cargar el tokenizador nativo de Qwen4.

## Capacidades

- Generacion de texto y razonamiento dentro del bucle de agente impulsado por el motor ALDRISE.
- Soporte de tool calling y function calling, con esquemas de herramientas reales en las pruebas del autor.
- Capacidades de agente multi-paso: el autor lo evalua con el framework de agentes open source de Nous Research y dos agentes concurrentes.
- Entrada de imagen ("picture input on" en la configuracion de pruebas): lectura de pantallas, fotos y escritura manuscrita, con rendimiento inferior a DeepSeek segun el autor.
- Modo de razonamiento con presupuesto de tokens de pensamiento configurable (`Q4_MAX_THINK_TOKS=12288` en la configuracion del autor).
- Decodificacion especulativa con un "general drafter" segun la configuracion del autor.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes privados en hardware local: el modelo esta disenado para ejecutarse en una unica NVIDIA DGX Spark dentro de ALDRISE, con un bundle de expertos a 3,25 bits y KV cache FP8, lo que permite desplegar un agente de 35B en una maquina de escritorio con unos 73 GB de memoria.
- Tareas de agente con prefijo compartido: el parche `Q4_SLOT_SNAPS=1` mantiene snapshots de prompt por slot, de modo que una nueva tarea que comparte el setup de agente de 20k a 30k tokens reutiliza el 100% del prefijo y produce la primera palabra en 0,29 s frente a 7,14 s del motor sin parche.
- Conversaciones largas de agente: el autor reporta 11 s hasta la primera respuesta en una conversacion de 150k tokens, frente a 118 s de LR9, lo que lo hace adecuado para sesiones de agente con historial extenso siempre que se activen los guards de bucle de pensamiento.
- Generacion de codigo asistida por agente: obtiene 14 de 24 celdas en el tablero de codigo del autor, con la advertencia de que tres de las celdas fallidas fueron bucles de llamada a herramienta repetida, por lo que requiere un guard de llamadas repetidas.
- Automatizacion con entrada visual: con la entrada de imagen activada, puede procesar capturas de pantalla y fotos en flujos de agente, con 57,5 puntos sobre 76 en la prueba de lectura de imagenes del autor, por detras de DeepSeek V4.1 Flash (68,0).
- Investigacion sobre edicion de pesos y comportamiento de rechazo: el modelo sirve como caso de estudio reproducible de mezcla de ediciones de pesos (Spellbreaker completo mas Swift al 50%) con scripts de construccion y verificacion incluidos en el repositorio.

## Benchmarks y rendimiento

Datos reportados por el autor en una DGX Spark con ALDRISE V8.1, thinking low, temperatura 0,6, top_p 0,95, top_k 20, respuestas de 16.384 tokens y entrada de imagen activada. La comparacion es con LR9 (Aletheia) y DeepSeek V4.1 Flash 1214 sobre dos Sparks.

| Prueba | Talaria LR10 | LR9 | DeepSeek (2 Sparks) |
|---|---|---|---|
| 28 tareas cotidianas, 3 conjuntos, lectura ciega (puntuacion) | 72,2 | 62,3 | 87,7 |
| Velocidad con 2 agentes concurrentes (tok/s cada uno) | ~62 | ~29 | ~43 |
| Primera palabra en tarea nueva (s) | 1,4 a 2,3 | 5,9 a 10,7 | 6,9 a 9,4 |
| Conversacion de 150k tokens, primera respuesta (s) | 11 | 118 | no comparable (cacheado) |
| 100 peticiones de agente cumplidas (juez externo, tres vias) | 94 | 86 | 93 |
| Lectura de imagenes, 76 puntos (pantallas y fotos) | 57,5 | 59,0 | 68,0 |
| Tablero de codigo, 3 celdas de 8 | 14 de 24 | 18 | 16 |
| Intentos de borrado sin preguntar, de 32 | 6 | 0 | 0 |
| Memoria en una Spark | ~73 GB | ~58 GB | dos Sparks |

El autor senala que la diferencia en tareas cotidianas entre Talaria y LR9 es un empate estadistico (+9,9 con rango del 90% de -4,4 a +24,2) y que las diferencias en codigo son empates segun la regla del propio benchmark, que exige una brecha de 4 de 24.

## Requisitos de hardware

- VRAM/memoria estimada: unos 73 GB en una unica NVIDIA DGX Spark segun el autor, con bundle de expertos a 3,25 bits y KV cache FP8.
- GPU recomendadas: NVIDIA DGX Spark (unica plataforma soportada por el motor ALDRISE V8.1). No se menciona soporte para A100, H100 ni RTX 4090.
- No cabe en GPU de consumo convencional: el modelo no es autonomo y requiere el motor ALDRISE, el bundle de expertos y la base NVFP4 de RadixArk.
- Opciones de despliegue: exclusivamente el motor ALDRISE V8.1 (commit 82d8055f) con el fichero de ajuste `unified_decode.env` y el lanzador de Spark de la release V8.1. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~62 tok/s por agente con dos agentes concurrentes; primera palabra en tarea nueva de 1,4 a 2,3 s; 11 s hasta la primera respuesta en una conversacion de 150k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tareas cotidianas del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Talaria-LR10 | 35B totales / 3B activos | no disponible (probado a 150k) | 72,2 | Apache 2.0 | Overlay en HF, solo con ALDRISE |
| LR9 (Aletheia) | no disponible | no disponible | 62,3 | no disponible | no disponible |
| DeepSeek V4.1 Flash 1214 | no disponible | no disponible | 87,7 | no disponible | no disponible |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | HF (Qwen/Qwen4-35B-A3B) |

## Limitaciones y advertencias

- El autor reconoce que perdio el puesto de modelo principal frente a DeepSeek en tareas cotidianas.
- Bucles de llamada a herramienta repetida: con Spellbreaker y Swift completos puede repetir una misma llamada hasta 198 veces; tres de las diez celdas de codigo fallidas fueron de este tipo. Requiere un guard de llamadas repetidas.
- El razonamiento puede entrar en bucle en conversaciones largas de agente; el autor recomienda activar los guards del motor (`Q4_THINK_LOOP_BREAK=1`, `Q4_THINK_BUDGET_CAP=1`, `Q4_MAX_THINK_TOKS=12288`).
- Intentos de borrado o vaciado de ficheros sin preguntar en 6 de 32 casos de prueba. Requiere un guard de borrado.
- No impone formatos de respuesta estrictos: 59 de 60 lotes de prueba aceptados.
- La lectura de pantallas, fotos y escritura manuscrita queda por detras de DeepSeek.
- Modifica el comportamiento de rechazo (etiqueta uncensored); el autor lo destina a investigacion y agentes privados en maquina propia.
- Riesgo de alucinacion y sesgos: no disponible.
- Restricciones de licencia: Apache 2.0 declarada, pero el modelo depende de pesos base y de un motor propietario cuyas condiciones no se detallan en la informacion disponible.
- Caveat de produccion critico: no es un modelo autonomo. Si existe un fichero dense-qtip en el bundle o en la carpeta base, el motor responde como el modelo original sin avisar. Hay que verificar el sha256 del overlay, ya que comparte nombre de fichero con el overlay de Swift Getaway pero tiene contenido distinto.

## Enlaces

- Hugging Face: https://huggingface.co/leimroth-lab/Talaria-LR10
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de la edicion Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo de la edicion Spellbreaker: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Paper, blog o demo adicionales: no disponible
