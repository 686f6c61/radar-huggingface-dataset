# kingjones777/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF es una cuantizacion a 4 bits de un modelo de mezcla de expertos (MoE) de 98.492.739.727 parametros, publicada por el usuario kingjones777 a partir del edit no censurado de AtomicChat y del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. El modelo activa aproximadamente 7B parametros por token (designacion A7B), lo que permite inferencia con un coste computacional muy inferior al que sugieren los casi 100.000 millones de parametros totales.

La aportacion principal de este repositorio no es el modelo en si, sino el formato de cuantizacion: ROCmFP4, un tipo de tensor de 4 bits (4,25 bits por peso, una escala por cada 32 pesos) disenado especificamente para GPUs AMD, combinado con MXFP4 para los expertos. El paquete ocupa 49,70 GiB en dos ficheros GGUF divididos y esta optimizado y medido sobre un Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada, con velocidades de 2.614 tok/s en prefill y 79,0 tok/s de generacion.

Su relevancia radica en que demuestra una via de ejecucion local de un MoE de ~95-98B en hardware AMD de consumo con memoria unificada, sin GPU dedicada de datacenter, usando un bloque de prediccion multi-token integrado en el propio modelo (sin modelo borrador externo). La licencia es la mistral-5-ecosystem-open-weight-license y el formato solo lo interpreta correctamente el runtime Super Roc 0.26.6 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) de tipo transformer, con bloque de prediccion multi-token (MTP) integrado y capas recurrentes; cuantizacion hibrida ROCmFP4/MXFP4 |
| Parametros totales | 98.492.739.727 (98,49B) |
| Parametros activos | Aproximadamente 7B (designacion A7B; cifra exacta no disponible) |
| Longitud de contexto | 65.536 tokens (segun la recipe incluida) |
| Tipos de cuantizacion | Q4_ROCMFP4_FAST-MXFP4: 4,33 bits por peso de media. Expertos en MXFP4 (4,25 bpp), atencion/shared experts/FFN en ROCmFP4 (4,25 bpp), head de salida y embeddings en Q8_0 (8,5 bpp), routers y capas recurrentes en FP32 (32 bpp) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | mistral-5-ecosystem-open-weight-license (campo license: other) |
| Formato de pesos | GGUF dividido en dos ficheros (44.412.962.112 bytes + 8.953.957.568 bytes; 53,4 GB en total), mas superroc-recipe.json y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture of Experts: de los 98,49B de parametros totales, solo una fraccion (~7B) se activa por token, lo que separa la calidad efectiva de los parametros totales de la memoria necesaria y del coste de calculo. La cuantizacion delega los expertos en MXFP4 y las capas densas (atencion, shared experts, feed-forward) en ROCmFP4, manteniendo routers y capas recurrentes en FP32 para no degradar el enrutamiento ni la dinamica de estado. El modelo base incluye un bloque de prediccion multi-token embebido, lo que permite decodificacion especulativa sin un modelo borrador separado.

Sobre el entrenamiento no hay informacion publicada en los datos disponibles: no se especifican numero de tokens, composicion del dataset, ni fases de RLHF/DPO. El modelo es una variante "uncensored" derivada de un edit de AtomicChat sobre el modelo preview de Mistral, por lo que la alineacion de seguridad presumiblemente fue eliminada o reducida respecto al original. La unica validacion descrita en la model card son nueve comprobaciones cortas (aritmetica, calculo temporal, logica, JSON, Python, SQLite, traduccion y una operacion bit a bit) resueltas correctamente con drafting activado y desactivado, con mensajes identicos en ambos modos; el propio autor advierte que este conjunto no establece exactitud general ni mide comportamiento de rechazo.

## Capacidades

- Generacion de texto conversacional multi-turno, con rol de system/user/assistant.
- Razonamiento paso a paso configurable mediante el parametro reasoning_effort (la recipe fija "low"). La model card no menciona etiquetas think; el razonamiento puede consumir tokens de salida antes de la respuesta final.
- Generacion de codigo verificada en las pruebas del autor para Python y consultas SQLite.
- Datos estructurados: produccion de JSON correcto en el conjunto de pruebas reportado.
- Aritmetica y logica basica: el test de ejemplo (23 x 14 - 29 = 293) se resuelve correctamente.
- Traduccion y operaciones bit a bit, dentro del conjunto de comprobaciones cortas publicado.
- Decodificacion especulativa nativa con el bloque MTP propio (drafting off/on sin modelo auxiliar).
- Ventana de contexto configurada de 65.536 tokens mediante la recipe.
- API compatible con OpenAI a traves de `superroc serve` en `/v1/chat/completions`.
- El soporte de tool calling / function calling y de agentes no se documenta en la informacion disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de programacion local en estaciones de trabajo AMD Strix Halo: con 65.536 tokens de contexto y 79,0 tok/s de generacion, el modelo puede mantener sesiones de refactorizacion o revision sobre repositorios completos sin salir del equipo; la decodificacion especulativa integrada acelera la generacion de codigo secuencial.
- Atencion al cliente automatizada en on-premise: la ventana de 65.536 tokens permite conversaciones multi-turno con historial largo y documentos de referencia, y la API compatible con OpenAI reduce el coste de integracion con backends ya existentes.
- Procesado de documentos extensos en local: prompts de 32.768 tokens se prefijan a 2.601 tok/s en el hardware de referencia, lo que hace viable resumir, extraer entidades o responder preguntas sobre contratos y manuales largos en un solo paso de prefill.
- Generacion de JSON estructurado para pipelines de automatizacion: las pruebas del autor cubren JSON y SQLite; el modelo puede alimentar flujos donde se exige salida parseable sin servicios en la nube.
- Ejecucion local con requisitos de confidencialidad o uso sin restricciones de contenido: la variante "uncensored" evita rechazos en prompts legítimos de seguridad ofensiva, analisis de malware o temas sensibles, a cambio de perder las garantias de alineacion del modelo original.
- Prototipado e investigacion de cuantizacion en AMD: el repositorio sirve como referencia reproducible de ROCmFP4 frente a MXFP4 y de la recipe de rendimiento, con medidas publicadas por sesion unica.
- Despliegue en clústeres de memoria unificada sin GPU dedicada: un equipo con 128 GiB de memoria unificada ejecuta el paquete completo de 49,70 GiB y deja margen para runtime y contexto.

## Benchmarks y rendimiento

No se han publicado resultados academicos de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si publica mediciones de rendimiento de inferencia en un Ryzen AI Max+ 395 (gfx1151, 128 GiB), con Super Roc 0.26.6, ROCm 10.2, perfil de potencia "performance" y medianas de tres ejecuciones:

| Carga de trabajo | Mediana (tok/s) |
|---|---:|
| Prefill de 16.384 tokens sin cache (drafting off) | 2.614 |
| Prefill de 32.768 tokens sin cache (drafting off) | 2.601 |
| Razonamiento greedy en dos prompts de programacion | 79,0 |
| Razonamiento con muestreo en los mismos prompts | 74,2 |

Para comparar, el NemoChonk Nano original reporta 2.639 tok/s de prefill y 79,5 tok/s de generacion con la misma configuracion. La primera version del paquete, en perfil equilibrado y sin los ajustes de velocidad, midio 1.831 y 1.817 tok/s en prompts de 2.048 y 8.192 tokens, y 44,36 tok/s de generacion.

## Requisitos de hardware

- Memoria: los pesos ocupan 49,70 GiB; el fichero completo suma 53,4 GB. Hace falta ademas memoria para runtime y contexto (no cuantificada en la informacion disponible).
- Hardware de referencia: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada, perfil de potencia "performance".
- Otras GPUs AMD: build preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 adicional (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas para estos chips.
- GPUs con menos memoria que el modelo: el runtime puede mantener algunas capas en memoria de sistema a menor velocidad.
- GPU NVIDIA / consumer dedicada: no soportado segun la informacion disponible; el formato ROCmFP4 tipo 101 es especifico de AMD y los lectores GGUF genericos pueden rechazar estos pesos.
- Opciones de despliegue: Super Roc 0.26.6 o posterior (`superroc serve`, con receta automatica, contexto de 65.536 y `--cache-disk off`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2.614 tok/s de prefill a 16K, 2.601 tok/s a 32K y 79,0 tok/s de generacion en single-session, con decodificacion especulativa del bloque MTP integrado.
- Multiples sesiones o concurrencia: no se han publicado datos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (NemoChonk-Nano-95B-A7B-Uncensored ROCmFP4) | 98,49B (A7B activos) | 65.536 | 2.601-2.614 tok/s prefill; 79,0 tok/s gen. (Strix Halo) | mistral-5-ecosystem-open-weight-license | GGUF ROCmFP4/MXFP4 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | No disponible (familia 95B A7B) | No disponible | Hasta 2.639 tok/s prefill y 79,5 tok/s gen. segun la model card | No disponible | No disponible |
| AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF | No disponible | No disponible | No disponible | No disponible (misma licencia que el base) | GGUF |

No se dispone de datos sobre otros MoE comparables (por ejemplo, alternativas de ~100B con ~7B activos) en la informacion proporcionada, por lo que no se puede establacer una comparativa de calidad frente a ellos.

## Limitaciones y advertencias

- Requiere Super Roc 0.26.6 o posterior: los lectores GGUF genericos pueden rechazar los tensores ROCmFP4 (tipo 101). Hugging Face etiqueta el repositorio con un numero de cuantizacion que no coincide con los 4,33 bpp reales.
- La variante es "uncensored": se ha reducido o eliminado la alineacion de seguridad del modelo original, con mayor probabilidad de contenido inapropiado o de cumplir peticiones que el modelo base rechazaria. Debe desplegarse con controles propios si se expone a usuarios.
- Riesgo de alucinacion no medido: la unica validacion son nueve comprobaciones cortas; ni exactitud general ni tasa de rechazo estan cuantificadas.
- El razonamiento consume tokens de salida antes de la respuesta final; con `reasoning_effort` bajo esta emision es menor, pero debe contemplarse en `max_tokens` y en el coste de latencia.
- Idiomas soportados no documentados; no hay garantia de cobertura multilingue fuera de lo observado en pruebas puntuales.
- Rendimiento medido en un unico chip (gfx1151) y una sola sesion; en RDNA 3, RDNA 3.5 distinta de Strix Halo o RDNA 4 solo existe un build preview sin cifras.
- Con modelos de casi 50 GiB en memoria unificada, el throughput cae si alguna capa se desplaza a memoria de sistema o si el sistema compite por ancho de banda.
- Licencia mistral-5-ecosystem-open-weight-license (campo `license: other`): es necesario revisar el LICENSE.md enlazado antes de uso comercial; las obligaciones exactas no se detallan en la informacion disponible.
- No hay datos publicados de soporte de tool calling, agentes o vision; no deben asumirse en produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF
- Modelo base cuantizado (AtomicChat): https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF
- Modelo base original (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (LICENSE.md en AtomicChat): https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF/blob/2d97c7fa3125be8cd9be881d815518bfcdbe8d71/LICENSE.md
- Releases de Super Roc: https://github.com/kingjones30/superroc/releases
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencia de compatibilidad AMD (issue #4): https://github.com/kingjones30/superroc/issues/4
- Video de demostracion: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF/resolve/main/media/nemochonk-nano-95b-a7b-uncensored.mp4
