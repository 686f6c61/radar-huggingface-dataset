# kingjones777/LFM2.5-1.2B-Instruct-ROCmFP4-GGUF

## Resumen

LFM2.5-1.2B-Instruct-ROCmFP4-GGUF es una cuantizacion comunitaria en formato GGUF del modelo instructivo LFM2.5-1.2B-Instruct de LiquidAI, publicada por el usuario kingjones777. Su rasgo diferencial es que emplea el formato de tensor ROCmFP4, un formato de 4 bits con dos escalas por cada 32 pesos (4,5 bits por peso de media) disenado especificamente para GPUs AMD y soportado por el motor de inferencia Super Roc, un fork de llama.cpp orientado al chip Strix Halo (Ryzen AI Max+ 395, gfx1151, Radeon 8060S).

El modelo base es un transformer de 1.200 millones de parametros con arquitectura `lfm2`, pensado para ejecucion local en hardware de consumo y en placas integradas con memoria unificada. Esta cuantizacion reduce el peso del fichero a unos 0,69 GB, lo que permite cargar el modelo en la VRAM o en la memoria unificada de un Ryzen AI Max+ 395 con una longitud de contexto declarada de hasta 128.000 tokens.

Su relevancia radica en que es la primera compilacion ROCmFP4 publicada de un checkpoint LFM2.5, y en que reporta cifras de rendimiento medidas en hardware AMD especifico: entre 198 y 223 tok/s de generacion y mas de 5.000 tok/s de procesamiento de prompt en un Ryzen AI Max+ 395 con 128 GB, con soporte de tool calling y modo de razonamiento opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (transformer; el modelo base es LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1,2B (segun el nombre del modelo base; no verificado en el repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens cargados segun la model card; ejemplo de ejecucion con 32.768 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso) en capas feed-forward, recurrentes y atencion; Q6_K (6,56 bits) en el embedding de entrada; media de 4,74 bits/peso; normas y escalas en FP32 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (148 tensores; fichero de 695.755.456 bytes, 0,65 GiB) |

Ficheros incluidos:

| Fichero | Cuantizacion | Bits/peso medios | Tamano |
|---|---|---:|---:|
| `LFM2.5-1.2B-Instruct-Q4_0_ROCMFP4_COHERENT.gguf` | mixta 4 y 6 bits | 4,74 | 0,69 GB |
| `LFM2.5-1.2B-Instruct-Q4_0_ROCMFP4_LEAN.gguf` | mixta 4 y 6 bits | 4,74 | 0,69 GB |

Ambos ficheros contienen los mismos 148 tensores byte a byte; solo difiere la clave `general.file_type` (102, COHERENT, frente a 101, LEAN).

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `lfm2` de LiquidAI, que combina capas de atencion con capas recurrentes dentro de un mismo transformer. La cuantizacion conserva esa estructura: las capas feed-forward, las capas recurrentes y la atencion se almacenan en ROCmFP4, mientras que el embedding de entrada (y la proyeccion de salida, ligada a este) se mantiene en Q6_K. Las normas y las escalas permanecen en precision completa FP32.

ROCmFP4 es un formato de 4 bits desarrollado para GPUs AMD que emplea 4,5 bits por peso con dos escalas por cada 32 pesos. Procede del trabajo del fork ROCmFPX de llama.cpp, sobre el que se construye el motor Super Roc. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base se ajusto con RLHF o DPO. La model card menciona un modo de razonamiento opcional que se activa por peticion mediante `chat_template_kwargs.enable_thinking`, lo que implica el uso de etiquetas think en la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en formato instruct (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento opcional ("thinking"), desactivado por defecto en los comandos de ejemplo y activable por peticion.
- Tool calling / function calling: la model card reporta 7/7 y 7/8 llamadas correctas segun el modo (`tool_choice` required o auto) en distintas mediciones.
- Generacion de codigo: se han medido velocidades especificas con prompts de codigo (202,2 a 223,3 tok/s).
- Cache de prompt: en la medicion reportada, 4.833 de 4.853 tokens del segundo turno se sirvieron desde cache.
- Contexto largo: carga hasta 128.000 tokens en el ejemplo de ejecucion.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: el modelo cabe en 0,69 GB y genera a cerca de 200 tok/s, lo que permite mantener conversaciones interactivas multi-turno con cache de prompt (4.833 de 4.853 tokens reutilizados en el segundo turno) sin salir del equipo.
- Automatizacion de agentes con tool calling: la model card reporta 7/7 llamadas correctas con `tool_choice` en modo required y auto, por lo que es adecuado para flujos de agente de un solo paso o cadenas cortas donde se invocan funciones locales (ficheros, APIs internas, shell).
- Generacion de codigo asistida en el editor: con 202 a 223 tok/s en prompts de codigo, la latencia es compatible con autocompletado y generacion de fragmentos en IDE sobre hardware AMD integrado.
- Procesamiento de documentos largos: con 128.000 tokens de contexto cargados, puede resumir o extraer informacion de contratos, informes o transcripciones sin fragmentar el texto.
- Prototipado e investigacion de formatos de cuantizacion: al ser la primera compilacion ROCmFP4 de un checkpoint LFM2.5, sirve como banco de pruebas para evaluar el impacto de este formato frente a k-quants estandar en GPUs AMD.
- Despliegue en entornos con memoria unificada (Lemonade y Super Roc): la integracion documentada con Lemonade (`lemonade pull` y `lemonade chat`) permite ofrecer el modelo como servicio local compatible con endpoints OpenAI.
- Clasificacion y enrutado de texto en pipelines internos: con un coste de carga de 1 segundo y throughput de tres cifras, es viable como primer eslabon de un pipeline que decide que consultas requieren un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card indica explicitamente que no hay mediciones de calidad registradas para el fichero LEAN.

Si se publican mediciones de velocidad de inferencia en Super Roc 0.20.0 sobre Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.13.0, una peticion a la vez, temperatura 0:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 1 s |
| Procesamiento de prompt, p1k | 5.303,6 tok/s |
| Procesamiento de prompt, p8k | 3.344,4 tok/s |
| Generacion, p1k | 198,69 tok/s |
| Generacion, p8k | 158,39 tok/s |
| Generacion de codigo | 202,2 tok/s (media de 2 prompts) |
| Procesamiento de prompt, 1.585 tokens (medicion posterior) | 6.992,6 tok/s |
| Generacion tras ese prompt, hasta 256 tokens | 210,7 tok/s |
| Generacion de codigo, 6 prompts (rango) | 223,3 tok/s (222,6-223,9) |
| Tool calls correctas, required / auto | 7/8 / 7/8 (primera medicion); 7/7 / 7/7 (segunda) |
| Cache de prompt, turno 2 | 4.833 / 4.853 tokens |
| Contexto cargado | 128.000 tokens |
| Drafter | desactivado |

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 0,69 GB (0,65 GiB), por lo que la huella de pesos es inferior a 1 GB; a esto hay que sumar la cache KV para el contexto configurado, que puede dominar el consumo si se usan ventanas de 128.000 tokens.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo). Es el unico chip con velocidades publicadas.
- Otras GPUs AMD (vista previa): builds de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para estos chips.
- GPUs NVIDIA: no disponible; los tipos de tensor ROCmFP4 no estan soportados por Hugging Face y requieren el runtime Super Roc o ROCmFPX.
- Cabe en GPU de consumo: si, dado el tamano de 0,69 GB, aunque el soporte depende de que la GPU sea AMD y de la disponibilidad de builds compatibles.
- Si la GPU tiene menos memoria que el modelo, Super Roc puede mantener algunas capas en memoria de sistema a menor velocidad.
- Opciones de despliegue: Super Roc (`superroc serve ... llm --model ...`), integracion con Lemonade (`lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`), y los builds de ROCmFPX. llama.cpp estandar no reconoce los tipos de tensor ROCmFP4 sin el fork.
- Latencia y throughput: ver la tabla de benchmarks; en el chip objetivo se superan los 5.000 tok/s de procesamiento de prompt y los 198 tok/s de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-ROCmFP4-GGUF (esta ficha) | 1,2B | 128.000 tokens (segun model card) | ROCmFP4 + Q6_K, 4,74 bits/peso, 0,69 GB | lfm1.0 | Hugging Face, motor Super Roc / ROCmFPX, preview en otras AMD |
| LiquidAI/LFM2.5-1.2B-Instruct (GGUF oficial) | 1,2B | no disponible en esta busqueda | k-quants estandar | lfm1.0 | Hugging Face, llama.cpp |
| Builds GGUF de LFM2.5-1.2B-Instruct de terceros (p. ej. unsloth) | 1,2B | no disponible en esta busqueda | k-quants estandar | lfm1.0 | Hugging Face, llama.cpp |

La model card afirma, tras comparar el contenido del repositorio el 2026-08-22, que todas las compilaciones GGUF publicas del modelo (incluida la de LiquidAI y las de terceros) usan k-quants estandar, y que esta es la primera con ROCmFP4. No se ejecutaron ni compararon benchmarks de esas compilaciones de terceros.

## Limitaciones y advertencias

- No hay mediciones de calidad publicadas para esta cuantizacion; el impacto de ROCmFP4 en la precision frente al modelo base o a k-quants no esta cuantificado.
- Los tipos de tensor ROCmFP4 no son reconocidos por Hugging Face, por lo que la etiqueta de cuantizacion del repositorio puede mostrar un valor distinto del real.
- El soporte se limita a GPUs AMD con el runtime Super Roc o ROCmFPX; en NVIDIA o en llama.cpp estandar el fichero no funciona tal cual.
- Las velocidades publicadas corresponden a un unico chip (Ryzen AI Max+ 395) y a una peticion concurrente; no hay datos de throughput con batching ni de otros chips.
- El repositorio no esta verificado por Hugging Face y su alcance de recuento de parametros no esta verificado.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; es un riesgo general de los modelos de 1,2B y debe validarse en el caso de uso concreto.
- Sesgos conocidos e idiomas soportados: no disponible.
- Licencia lfm1.0: es una licencia personalizada; debe revisarse el texto enlazado antes de cualquier uso comercial.
- El modo de razonamiento viene desactivado por defecto en los comandos de ejemplo; su activacion puede aumentar la longitud de las respuestas y la latencia.
- Los ficheros COHERENT y LEAN son identicos byte a byte en este modelo; no debe esperarse ninguna diferencia de comportamiento entre ellos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/LFM2.5-1.2B-Instruct-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/blob/main/LICENSE
- Motor Super Roc: https://github.com/kingjones30/superroc
- Builds de vista previa para otras AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
