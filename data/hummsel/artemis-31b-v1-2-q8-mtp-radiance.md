# hummsel/artemis-31b-v1.2-q8-mtp-radiance

## Resumen

Artemis-31B-v1.2 Q8 MTP Radiance es un contenedor cuantizado en formato `.rad` del modelo Artemis-31B-v1.2 de TheDrummer, un finetune de Gemma-4-31B orientado a roleplay, escritura creativa y conversacion. Lo publica el usuario hummsel y empaqueta en un unico fichero portable los pesos en cuantizacion int8/Q8, los metadatos de arquitectura, la plantilla de chat, el tokenizador, la receta de cuantizacion y el drafter MTP de decodificacion especulativa.

La relevancia de esta ficha radica en que demuestra un flujo de despliegue autocontenido: no requiere el checkpoint original ni un fichero de drafter separado, y activa la decodificacion especulativa de forma automatica mediante `num-speculative-tokens: auto`. El contenedor pesa 33,62 GiB, emplea la arquitectura `gemma4` con 60 capas y 5376 de dimension oculta, y declara una longitud de contexto de entrenamiento de 262.144 tokens.

El modelo esta pensado exclusivamente para generacion de texto en ingles. Su licencia declarada es Apache 2.0, aunque el finetune de partida (TheDrummer/Artemis-31B-v1.2) no declara licencia explicita en Hugging Face, lo que introduce una advertencia legal relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4` (`Gemma4ForConditionalGeneration`), transformer con drafter MTP |
| Parametros totales | 31B (segun denominacion del modelo base; no se detalla desglose en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (contexto de entrenamiento declarado) |
| Tipos de cuantizacion | Q8/int8 simetrico (`codes=i8, group=128, scale=f16, clamp=sym`) en lineales del tronco; cabeza de salida int8 con escala bf16; embeddings y MTP en bf16; presupuesto de 8,125 bpw con sobrecarga de escalas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con caveat: el finetune base no declara licencia explicita) |
| Formato de pesos | RAD2 (little-endian), contenedor `.rad` autocontenido de 33,62 GiB (36.099.395.584 bytes) |

## Arquitectura y entrenamiento

El contenedor envuelve un finetune de Gemma-4-31B-it (Google) realizado por TheDrummer, con arquitectura `gemma4` de 60 capas, dimension oculta 5376 y vocabulario de 262.144 tokens. Sobre el tronco se aplica una cuantizacion int8/Q8 con grupos de 128 y escalas en f16, manteniendo embeddings y el modulo MTP en bf16. El contenedor incluye 1093 tensores de pesos (33,61 GiB en planos de peso) y una receta de cuantizacion embebida que permite reconstruir el fichero con `rad-convert`.

La innovacion tecnica principal es la integracion del drafter MTP (`gemma4_assistant`) bajo el prefijo `draft.`, lo que habilita decodificacion especulativa sin ficheros externos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el finetune. La plantilla de chat de Gemma-4 desactiva `enable_thinking` por defecto, pero la configuracion de ejemplo lo activa para parsear el canal de razonamiento en `reasoning_content`; por peticion puede desactivarse con `"reasoning_effort": "none"`.

## Capacidades

- Generacion de texto en ingles con enfasis en roleplay, escritura creativa y conversacion multi-turno.
- Razonamiento con canal de pensamiento opcional (etiquetas think), activable o desactivable por peticion.
- Decodificacion especulativa automatica mediante el drafter MTP embebido.
- Contexto largo de hasta 262.144 tokens, adecuado para conversaciones extensas y documentos largos.
- Capacidades de codigo y matematicas heredadas del modelo base Gemma-4-31B-it (no se detallan evaluaciones especificas en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades de vision o audio: no disponible en la informacion proporcionada (aunque la clase `Gemma4ForConditionalGeneration` sugiere multimodalidad en el base, no se confirma en la ficha).

## Casos de uso

- Roleplay y personajes conversacionales: el finetune de TheDrummer esta orientado a roleplay y la ventana de 262.144 tokens permite mantener personajes y trasfondos extensos sin truncar el historial.
- Escritura creativa asistida: generacion de ficcion, dialogos y narrativa con coherencia a lo largo de capitulos largos gracias al contexto extendido.
- Chatbots de atencion al cliente en ingles: conversaciones multi-turno con memoria de contexto amplia y decodificacion especulativa para reducir latencia en produccion.
- Generacion de codigo en pipelines: el modelo base Gemma-4-31B-it tiene capacidades de codigo; el contenedor puede servir como backend de generacion en herramientas de desarrollo, aunque no se confirma soporte de tool calling.
- Razonamiento con modo thinking: tareas que requieren cadena de pensamiento explicita, activando `enable_thinking` y capturando `reasoning_content` para auditoria o depuracion.
- Despliegue en infraestructura AMD: el contenedor esta probado en 2x AMD Radeon AI PRO R9700 con Radiance 2.11.0, util para entornos que no usan CUDA.
- Evaluacion de cuantizacion Q8 frente a W5: la receta embebida y los ficheros de configuracion permiten reproducir y comparar precisiones en el mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares en la model card).

Unicos datos de rendimiento disponibles, medidos en 2x AMD Radeon AI PRO R9700 con diez regeneraciones del mismo prompt de roleplay:

| Contenedor | Velocidad media (t/s) |
|---|---|
| Q8 + MTP | 59,3 |
| W5 + MTP (comparacion) | 67,3 |

La model card advierte que los tok/s exactos dependen de la longitud de contexto, concurrencia, tipo de KV cache, build de kernels y carga del sistema.

## Requisitos de hardware

- VRAM estimada para inferencia: 33,62 GiB de pesos mas KV cache; una GPU de 32 GB no es suficiente para el contenedor completo con KV sin offloading.
- GPU recomendadas: dos GPU con `tp: 2` (probado en 2x AMD Radeon AI PRO R9700); no se especifican modelos NVIDIA en la model card.
- Cabe en consumer GPU: no en una sola tarjeta de 24-32 GB sin offload; requiere configuracion explicita de offload/placement o dos GPU.
- Opciones de despliegue: Radiance 2.11.0 o superior con arquitectura `gemma4` y soporte de kernels int8/w8a8; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Ahorro de memoria opcional: `kv-cache-dtype: i8` en el bloque de modelo.
- Latencia y throughput estimados: 59,3 t/s medios con Q8 + MTP en el setup de referencia.
- Requisito de software: Radiance con soporte de arquitectura `gemma4` y kernels `libr4d`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artemis-31B-v1.2 Q8 MTP Radiance (este) | 31B | 262.144 | Q8/int8, 8,125 bpw | apache-2.0 (con caveat) | Hugging Face, formato `.rad` |
| TheDrummer/Artemis-31B-v1.2 | 31B | no disponible | checkpoint original | no declara licencia explicita | Hugging Face |
| TheDrummer/Artemis-31B-v1.2-MTP | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| google/gemma-4-31B-it | 31B | no disponible | bf16 (base) | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos enlazados en la model card; no hay datos de rendimiento comparativo mas alla del Q8 frente a W5 del mismo modelo.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion inherente a modelos de 31B en tareas factuales; la model card no documenta mitigaciones.
- Sesgos conocidos: no documentados en la model card, pero heredados del base Gemma-4 y del finetune de roleplay.
- Restriccion de licencia: el finetune de partida (TheDrummer/Artemis-31B-v1.2) no declara licencia explicita en Hugging Face; el repositorio no la relicencia, lo que genera incertidumbre legal para uso comercial.
- Requiere Radiance con soporte `gemma4` e int8/w8a8; no es portable a otros motores de inferencia como vLLM o llama.cpp.
- Una sola GPU de 32 GB no basta para el contenedor completo con KV cache sin offloading.
- El rendimiento en tok/s depende fuertemente del contexto, la concurrencia y el build de kernels.
- El modo thinking esta desactivado por defecto en la plantilla de chat; hay que activarlo explicitamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria del contenedor.
- La cuantizacion Q8 no es bit-identica a GGUF Q8_0; es una rejilla propia de Radiance con grupos de 128.

## Enlaces

- Hugging Face: https://huggingface.co/hummsel/artemis-31b-v1.2-q8-mtp-radiance
- Modelo base (finetune): https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Drafter MTP: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Modelo original Gemma-4: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
