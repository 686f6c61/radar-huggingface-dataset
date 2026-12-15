# kingjones777/LFM2.5-2.6B-ROCmFP4-COHERENT-GGUF

## Resumen

LFM2.5-2.6B-ROCmFP4-COHERENT-GGUF es una cuantizacion de 4 bits en formato ROCmFP4 del modelo LiquidAI/LFM2.5-2.6B, publicada por el usuario kingjones777. El objetivo no es otro que ofrecer una version del checkpoint optimizada para GPU integradas AMD de arquitectura gfx1151, en concreto la Radeon 8060S del Ryzen AI Max+ 395 (Strix Halo), un escenario de memoria unificada donde los k-quants estandar de llama.cpp no aprovechan al maximo el ancho de banda disponible.

El modelo base es un transformer de 2.697.198.592 parametros (~2,6B) con una ventana de contexto de 131.072 tokens, orientado a generacion de texto conversacional, tool calling y razonamiento con modo thinking opcional. Esta cuantizacion concreta ocupa 1.593.894.944 bytes (1,48 GiB) y usa una mezcla de 166 tensores ROCmFP4, 99 tensores F32 y un tensor Q6_K para el embedding de tokens.

Su relevancia es acotada pero real: es, segun el autor, la primera build ROCmFP4 de un checkpoint LFM2.5, y solo funciona con el fork ROCmFPX de llama.cpp, no con llama.cpp estandar. Las mediciones publicadas reportan 104,7 tok/s de generacion y 3072,9 tok/s de procesamiento de prompt en la configuracion indicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (transformer de LiquidAI, con estado recurrente) |
| Parametros totales | 2.697.198.592 (~2,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | ROCmFP4 (166 tensores), Q6_K (embedding de tokens), F32 (99 tensores) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (ftype 102, `Q4_0_ROCMFP4_COHERENT`), 266 tensores |
| Tamano del archivo | 1.593.894.944 bytes (1,48 GiB) |
| Modelo base | LiquidAI/LFM2.5-2.6B |
| Libreria | gguf / llama.cpp (fork ROCmFPX) |

## Arquitectura y entrenamiento

La cuantizacion conserva la arquitectura `lfm2` del modelo base de LiquidAI, que combina capas de atencion con estado recurrente, algo que se deduce de las menciones del autor al "recurrent state rollback" y a los ficheros `lfm2.cpp` / `lfm2moe.cpp` del runtime. El modelo tiene 266 tensores y ata su proyeccion de salida al tensor `token_embd.weight`, por lo que no existe un `output.weight` separado que proteger en la cuantizacion.

El proceso de cuantizacion es el elemento diferencial: se aplica el formato ROCmFP4, un formato de tensor en tiempo de ejecucion que solo existe en el fork ROCmFPX de llama.cpp (desarrollado por Carlo Pasquale y colaboradores). El autor distingue dos niveles, LEAN (ftype 101) y COHERENT (ftype 102), que difieren unicamente en el tipo del embedding de tokens: Q5_K para LEAN y Q6_K para COHERENT. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo RLHF o DPO; esos datos corresponden a la model card de LiquidAI, no a esta cuantizacion.

Un hallazgo tecnico destacable y documentado por el autor: la decodificacion especulativa DSpark que publica LiquidAI para este modelo produce una perdida neta de rendimiento en este hardware (-19,1%, de 103,1 a 83,4 tok/s, con longitud media aceptada de 2,58 y tamano de bloque 9). El autor identifica dos causas en el runtime: `lfm2.cpp` no rellena `t_layer_inp[]`, lo que provoca un aborto en `GGML_ASSERT(t_layer_inp[il] != nullptr)` que requiere un parche de una linea, y una vez parcheado llama.cpp avisa de que el rollback del estado recurrente no es compatible con `draft-dspark`, cayendo a una ruta de checkpoint que no es bit-exacta para el estado recurrente de LFM2. Por eso no se publica ningun draft ROCmFP4.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat compatible con el campo `chat_template_kwargs.enable_thinking`.
- Modo thinking activable por peticion (en el ejemplo de despliegue se lanza desactivado con `--think off`); la salida de ejemplo muestra etiquetas think en la continuacion.
- Tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en modo automatico.
- Razonamiento multi-paso y uso como agente, con cache de prompt funcional (4815 de 4854 tokens cacheados en el segundo turno).
- Generacion de codigo: se midio a 106,3 tok/s como media de dos prompts de codigo.
- Ventana de contexto larga de 131.072 tokens, cargada efectivamente en las pruebas.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: el modelo cabe en 1,48 GiB de memoria unificada y sostiene 131.072 tokens de contexto, lo que permite sesiones largas con historial extenso sin salir del equipo. Es adecuado porque el throughput medido (103-105 tok/s) hace la interaccion fluida en tiempo real.
- Automatizacion de agentes con tool calling: con 7/8 en llamadas requeridas y 7/8 en automatico, puede orquestar funciones en un flujo local. Encaja en entornos donde no se quiere enviar datos a la nube y se dispone de GPU AMD Strix Halo.
- Generacion de codigo asistida en IDE local: a 106,3 tok/s en prompts de codigo, es viable para autocompletado y explicacion de fragmentos dentro de un editor, siempre que el cliente hable con un servidor compatible con OpenAI (`endpoints_compatible`).
- Procesamiento de documentos largos: los 131.072 tokens de contexto permiten resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada, con cache de prompt que evita recalcular el prefijo en turnos sucesivos.
- Servidor de inferencia personal via Lemonade: el autor documenta `lemonade pull` y `lemonade chat` con el binario ROCm configurado, lo que facilita desplegarlo como backend local para otras aplicaciones.
- Razonamiento con modo thinking en tareas de analisis: activando el modo thinking por peticion se obtienen trazas de razonamiento antes de la respuesta, util para depuracion de problemas o explicaciones paso a paso en un entorno sin conexion.
- Evaluacion e investigacion de formatos de cuantizacion: al ser la primera build ROCmFP4 de LFM2.5, sirve como referencia para medir el impacto de ROCmFP4 frente a k-quants en gfx1151.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas son de rendimiento de inferencia, medidas en Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), ROCm 7.13.0 y 125 GB de memoria unificada:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 1 s |
| Prompt tok/s (p1k) | 3072,9 |
| Prompt tok/s (p8k) | 2172,9 |
| Generacion tok/s (p1k) | 103,17 |
| Generacion tok/s (p8k) | 88,7 |
| Generacion de codigo tok/s | 106,3 (media de 2 prompts) |
| Generacion con `llama-cli -ngl 999 -fa on -c 512 -n 64` | 104,7 tok/s |
| Generacion con `-c 2048 -n 512`, 3 repeticiones | 103,1 tok/s |
| Tool calls (requeridas / automatico) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / total) | 4815 / 4854 |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |
| DSpark con `--spec-draft-n-max 8` | 83,4 tok/s (-19,1%) |

## Requisitos de hardware

- VRAM/memoria: el archivo pesa 1,48 GiB, por lo que la huella de pesos es baja; en memoria unificada de Strix Halo se comparte con el sistema. El autor midio sobre 125 GB de memoria unificada y una configuracion de 128 GB.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151). El formato ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp; llama.cpp estandar no carga el archivo.
- GPU consumer: no disponible para tarjetas NVIDIA o AMD de escritorio; el formato esta atado a gfx1151 y al fork ROCmFPX.
- Opciones de despliegue: llama.cpp con el fork ROCmFPX (`llama-cli -ngl 999 -fa on -c 2048 -n 512`), Super Roc 0.20.1 (`superroc serve ... --context 131072 -t 0 --presence-penalty 0 --think off`) y Lemonade como cliente.
- Latencia y throughput: 3072,9 tok/s de prompt a 1k y 2172,9 a 8k; 103,17 tok/s de generacion a 1k y 88,7 a 8k; 104,7 tok/s con la configuracion de llama-cli indicada.
- No usar decodificacion especulativa DSpark en esta configuracion: degrada el rendimiento un 19,1%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Rendimiento | Licencia |
|---|---|---|---|---|---|
| LFM2.5-2.6B-ROCmFP4-COHERENT (esta ficha) | ~2,6B | 131.072 | GGUF ROCmFP4, solo fork ROCmFPX | 103-105 tok/s en gfx1151 | lfm1.0 |
| LiquidAI/LFM2.5-2.6B (original) | ~2,6B | 131.072 | safetensors / GGUF k-quants | no medido en esta ficha | lfm1.0 |
| Builds GGUF de terceros (unsloth y otros) | ~2,6B | 131.072 | GGUF k-quants en llama.cpp estandar | no medido en esta ficha | lfm1.0 |
| LFM2.5-1.2B y LFM2.5-8B-A1B | 1,2B / 8B | no disponible | GGUF | DSpark tambien negativo (-28,4% / -38,0%) | lfm1.0 |

El autor afirma haber comparado el contenido del repositorio con todas las builds publicas de este modelo y que todas las demas (incluida la de LiquidAI y la de unsloth) usan k-quants estandar; no se ejecuto ni se midio ninguna build de terceros.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato ROCmFP4 solo funciona en el fork ROCmFPX de llama.cpp; llama.cpp estandar no lo carga. Esto limita el despliegue a un runtime mantenido por la comunidad.
- Hardware muy especifico: las metricas y el formato estan orientados a gfx1151 (Ryzen AI Max+ 395 / Radeon 8060S); no hay datos de rendimiento en otras GPU.
- Decodificacion especulativa DSpark desaconsejada: produce perdida de rendimiento y, tras el parche necesario, el rollback del estado recurrente no es bit-exacto, con divergencia reproducible 3/3 frente a la salida greedy del modelo objetivo.
- Licencia lfm1.0: es una licencia "other" con terminos propios; deben revisarse las condiciones de uso comercial antes de produccion.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas para esta cuantizacion; la cuantizacion a 4 bits puede degradar la precision respecto al modelo base.
- Solo se han medido 7/8 en tool calling, por lo que hay un caso de fallo en llamadas requeridas y otro en modo automatico.
- El autor declara que la comparacion con otras builds es solo de contenido del repositorio, sin ejecucion ni benchmark de terceros.
- El modelo base tiene estado recurrente, lo que complica tecnicas de aceleracion como la decodificacion especulativa en el runtime actual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/LFM2.5-2.6B-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
