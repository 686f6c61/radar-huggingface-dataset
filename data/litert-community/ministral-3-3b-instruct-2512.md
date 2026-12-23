# litert-community/Ministral-3-3B-Instruct-2512

## Resumen

Ministral-3-3B-Instruct-2512 en formato LiteRT-LM es una conversion cuantizada del modelo Mistral AI `mistralai/Ministral-3-3B-Instruct-2512`, publicada por la comunidad `litert-community` para inferencia en dispositivo (on-device) con el runtime LiteRT-LM de Google (el motor que sucede a TensorFlow Lite). El paquete incluye el decodificador de texto del modelo Ministral-3 (3.000 millones de parametros) con cuantizacion int4 por bloques de 32, pensada para ejecutarse en moviles Android, portatiles con GPU y equipos de escritorio mediante WebGPU.

La relevancia de esta ficha radica en que expone un LLM de 3B en un formato de despliegue ligero (~2,34 GB) con mediciones reales de latencia y throughput en varios dispositivos, algo poco habitual en la documentacion de modelos abiertos. El contexto efectivo esta limitado a 4096 tokens (system prompt, prompt y respuesta incluidos), lo que condiciona sus casos de uso a interacciones cortas y tareas acotadas.

Se trata de una variante cuantizada y text-only: el torre de vision Pixtral del modelo base se ha eliminado en la conversion, y la licencia Apache-2.0 se mantiene desde el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (decodificador de texto de Ministral-3; sin torre de vision) |
| Parametros totales | 3B (aproximado, segun el nombre del modelo; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens de KV cache (system + prompt + respuesta); el system prompt por defecto consume 523 tokens |
| Tipos de cuantizacion | int4 por bloques (block 32), simetrica, con clipping OCTAV; tabla de embeddings en INT8; matriz de salida en int4; activaciones en float16 por defecto (32-bit disponible en LiteRT-LM 0.21.0) |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos ficheros de 2,34 GB: `q4_block32_ekv4096` y `q4_gpu_composite_v0200` |

## Arquitectura y entrenamiento

La ficha no documenta detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO). Lo que si se describe es la conversion: el modelo Mistral AI se transforma a LiteRT-LM mediante `litert-torch` (antes `ai-edge-torch`), con cuantizacion int4 por bloques de 32 y clipping OCTAV. La tabla de embeddings se externaliza para que cada seccion del fichero quede por debajo de 2 GiB, requisito para cargar en iOS.

El fichero `q4_gpu_composite_v0200` (publicado el 2026-12-23) incorpora una reescritura del grafo para GPU: el fichero anterior escribia la KV cache con dos operaciones `DYNAMIC_UPDATE_SLICE` por capa y ejecutaba la atencion con `BATCH` (el texto de la model card se corta en ese punto). Segun las pruebas del autor, el fichero composite copia correctamente numeros largos en prompts de 2.300 a 3.600 tokens, mientras que el fichero block32 solo acerto 3 de 12 casos en esa prueba. Ambos ficheros comparten pesos, plantilla de chat, token de parada y tokenizador.

## Capacidades

- Generacion de texto en modo chat con plantilla de conversacion y token de parada incluidos en el paquete.
- Razonamiento aritmetico basico: en las pruebas del autor sobre GSM8K, el modelo acerto 90 de las primeras 100 preguntas con el fichero composite y 92 con el block32 (maximo 1.024 tokens nuevos por respuesta), sin diferencia significativa entre ambos.
- Copia fiable de cadenas numericas largas (48 digitos) en prompts de hasta ~3.600 tokens con el fichero `q4_gpu_composite_v0200` en GPU.
- Conversaciones multi-turno cortas: se verifico una conversacion de tres turnos en Mac y Windows.
- Recuperacion de hechos al inicio de un prompt de ~2.070 tokens (system prompt por defecto incluido).
- Ejecucion en navegador mediante WebGPU (demo oficial de LiteRT-LM).
- No dispone de vision: la torre Pixtral del modelo base se elimino en la conversion.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistentes en movil Android sin conexion: el fichero `q4_block32_ekv4096` (2,34 GB) se ejecuta en GPU movil con LiteRT-LM 0.19.0 o posterior; en un Galaxy S26 alcanza 22,1 tok/s de decodificacion y 338 tok/s de prefill con TTFT de 3,07 s, suficiente para respuestas conversacionales breves.
- Chat web local en el navegador: la demo oficial carga el modelo con WebGPU y permite probar el asistente sin instalacion, util para prototipado y para entornos donde no se pueden instalar binarios.
- Automatizacion de calculos sencillos y extraccion de datos: con un 90-92 % de acierto en las primeras 100 preguntas de GSM8K, es adecuado para tareas aritmeticas de pocos pasos dentro de un flujo con contexto corto (menos de 4.096 tokens).
- Procesamiento de documentos cortos con copia literal de identificadores: el fichero composite en GPU copia numeros de 48 digitos en prompts de hasta ~3.600 tokens, lo que sirve para extraer referencias, codigos o importes de fragmentos de texto.
- Despliegue en portatiles con GPU consumer: verificado en un GeForce RTX 5080 Laptop GPU con LiteRT-LM 0.20.0-0.21.0; permite un asistente local para consultas rapidas y conversaciones de tres turnos.
- Inferencia en Apple Silicon: en un Mac Studio M4 Max con LiteRT-LM 0.17.1 se midieron 129,5 tok/s de decodificacion, 1.340 tok/s de prefill y TTFT de 201 ms, apto para aplicaciones interactivas de escritorio.
- Evaluacion comparativa de runtimes en edge: el paquete forma parte del proyecto edge-compat, que publica mediciones por dispositivo y runtime, util para decidir entre LiteRT-LM y alternativas en un parque de dispositivos concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de dispositivo y una prueba parcial de GSM8K:

| Metrica | Galaxy S26 (LiteRT-LM prebuilt-adac974b, GPU) | Pixel 8a (LiteRT-LM 0.16.0, GPU) | Mac Studio M4 Max (LiteRT-LM 0.17.1, GPU) |
|---|---|---|---|
| Decode (tok/s) | 22,1 | 6,8 | 129,5 |
| Prefill (tok/s) | 338 | 8 | 1.340 |
| TTFT | 3,07 s | 1,68 s | 201 ms |
| Operaciones delegadas | 1210/1210 | 1187/1187 | 1210/1210 |

Prueba GSM8K (Windows PC, GeForce RTX 5080 Laptop GPU, LiteRT-LM 0.21.0, maximo 1.024 tokens nuevos): 90/100 con `q4_gpu_composite_v0200` y 92/100 con `q4_block32_ekv4096`, sin diferencia significativa.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero pesa 2,34 GB; con activaciones float16 y KV cache de 4.096 tokens, el consumo total queda en el entorno de 3-4 GB, aunque la model card no publica una cifra exacta.
- GPU recomendadas: Apple M4 Max (Mac Studio), GeForce RTX 5080 Laptop GPU y GPU integradas de Galaxy S26 y Pixel 8a, todas verificadas. No se han probado otras GPU ni Raspberry Pi.
- Cabe en GPU consumer: si, en portatiles con GPU dedicada (RTX 5080 Laptop verificado) y en Apple Silicon; en moviles Android con GPU compatible con LiteRT-LM 0.19.0 o posterior.
- Opciones de despliegue: LiteRT-LM (runtime oficial, versiones 0.17.1 a 0.21.0 verificadas), API `litert-lm-api`, WebGPU en navegador y el runtime Android `com.google.ai.edge.litert:litert`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks; el mejor caso medido es 129,5 tok/s de decode en M4 Max y el peor 6,8 tok/s en Pixel 8a.
- Almacenamiento: 2,34 GB por fichero; el repo completo ocupa 14,1 GB.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el propio modelo base `mistralai/Ministral-3-3B-Instruct-2512` (Apache-2.0) es la alternativa directa en formato original, con torre de vision Pixtral incluida y sin la restriccion de contexto de 4.096 tokens impuesta por el KV cache de esta conversion; no se dispone de cifras de rendimiento del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: 4.096 tokens en total (system, prompt y respuesta); el system prompt por defecto consume 523, dejando unos 3.570 tokens utiles.
- Problema conocido en GPU con el fichero `q4_block32_ekv4096`: copia mal numeros largos cuando el prompt completo supera ~2.048 tokens (observado en Mac y Windows, no probado en moviles). Para GPU de escritorio se recomienda el fichero `q4_gpu_composite_v0200` con LiteRT-LM 0.20.0 o posterior.
- El fichero composite no se ha probado en GPU Android ni en iPhone; su velocidad no se ha medido.
- Las respuestas con activaciones float16 pueden diferir entre los dos ficheros; con activaciones de 32 bits coinciden letra por letra.
- Sin vision: la torre Pixtral se elimino, por lo que no admite imagenes.
- No se documentan idiomas soportados ni sesgos conocidos; el riesgo de alucinacion es el habitual en un modelo de 3B cuantizado a int4.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de licencia del modelo base Mistral AI.
- La model card contiene texto truncado en la seccion de problemas conocidos; no se dispone de la lista completa de incidencias del runtime.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Ministral-3-3B-Instruct-2512
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Ministral-3-3B-Instruct-2512
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha edge-compat del modelo: https://github.com/john-rocky/edge-compat/blob/main/cards/ministral3-3b/CARD.md
- Mediciones Android (tres runtimes): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
