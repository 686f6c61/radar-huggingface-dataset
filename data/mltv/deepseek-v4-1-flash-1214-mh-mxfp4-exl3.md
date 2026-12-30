# mltv/DeepSeek-V4.1-Flash-1214-MH-MXFP4-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-MH-MXFP4-EXL3 es una cuantizacion mixta de precision del modelo DeepSeek-V4.1-Flash-1214 (arquitectura MoE), realizada por el usuario mltv a partir de la version sin censura de OpenUncensored. No es un modelo entrenado desde cero: es un checkpoint cuantizado orientado a la inferencia de sesiones de codigo y agentes sobre ocho GPU Tesla V100 SXM2 de 32 GB con paralelismo PP2 x TP4.

La propuesta diferencial es un esquema de precision mixta en el que los expertos enrutados se reparten entre valores MXFP4 nativos (2.631 expertos) y pesos EXL3 (12.729 expertos), seleccionados midiendo cuanto cambia la salida de cada experto bajo EXL3 sobre 3 millones de tokens de calibracion. El resultado son 216,40 GB de bancos de expertos a 3,185 bits por peso, con un 95,03 % de coincidencia en la siguiente ficha respecto a la referencia MXFP4.

Es relevante para quienes mantienen infraestructura V100 (sm70), un hardware sin soporte nativo para muchos formatos modernos de cuantizacion, porque permite ejecutar un MoE de gran tamano a 186,37 tok/s de decodificacion por cliente con un lector SSD, un una ventana de 353 ms hasta el primer token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida de los tags `moe` y `deepseek_v41`); detalles de capas no disponibles |
| Parametros totales | No disponible de forma explicita; el tamaño de descarga es 231,83 GB y hay 15.360 expertos enrutados (2.631 MXFP4 + 12.729 EXL3) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 nativo + EXL3 (3,185 bits/peso de media en el banco de expertos); `dense.gguf` para capas densas |
| Idiomas soportados | No disponible en los metadatos (la evaluacion funcional cubre ingles, ruso y chino) |
| Licencia | MIT |
| Formato de pesos | EXL3 (repositorio `mltv/DeepSeek-V4.1-Flash-1214-MH-MXFP4-EXL3`), incluye `dense.gguf` (no ejecutable por si solo), material de `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored` y `deepseek-ai/DeepSeek-V4.1-Flash-1214` como base |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura MoE, y esta ficha corresponde a su cuantizacion. No se reentrena: el procedimiento consiste en medir cómo cambia la salida de cada experto bajo EXL3 y restaurar a valores MXFP4 originales de DeepSeek los expertos completos que caben en el presupuesto de memoria de cada tarjeta. La seleccion se hizo con 3 millones de tokens: 25 % codigo fuente, 12 % sesiones de agente, 30 % matematicas y ciencia, 20 % documentacion y dialogo, y 13 % prosa y traduccion.

Las capas densas incorporan las ediciones de OpenUncensored, y el modelo se anota con capacidad de decodificacion especulativa (hay un `drafter/` en los archivos). Los datasets listados en la ficha (`nvidia/Nemotron-Terminal-Corpus`, `NousResearch/hermes-function-calling-v1`, `mizinovmv/ru_glaive-function-calling-v2`, `llamafactory/glaive_toolcall_zh`) corresponden a las tareas de calibracion/uso de tool-calling del cuantizador, no a datos de entrenamiento de este checkpoint.

## Capacidades

- Generacion de texto de proposito general con enfasis en codigo y sesiones de agente.
- Tool calling / function calling, con seleccion de calibracion tomada de datasets de llamadas a herramientas en ingles, ruso y chino.
- Soporte de decodificacion especulativa (componente `drafter/` incluido en los archivos).
- Inferencia en V100 (sm70) con precision mixta MXFP4 + EXL3.
- Multi-step reasoning y trazas de comandos, orientado a depurar en repositorios de codigo.
- Comportamiento sin censura heredado de `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`.
- Idiomas: no documentado en la model card; la evaluacion funcional informa de 24/24 tareas aprobadas en ingles, ruso y chino.

## Casos de uso

- Depuracion de codigo en repositorios grandes: el modelo se anota explicitamente para "leer un codebase, rastrear un comando fallido, llamar a una herramienta y comprobar el arreglo", que es exactamente el bucle de un agente de desarrollo sobre 8x V100.
- Agentes de terminal: combinado con `nvidia/Nemotron-Terminal-Corpus` en la calibracion, y con un lector SSD para offload de expertos, es adecuado para sesiones interactivas largas (186,37 tok/s por cliente, 353 ms al primer token).
- Asistentes de function-calling multilingue: las calibraciones cubren llamadas a funciones en ingles, ruso y chino (`hermes-function-calling-v1`, `ru_glaive-function-calling-v2`, `glaive_toolcall_zh`), lo que permite usarlo en backends de agentes con instrucciones en esos idiomas.
- Planificacion de proyectos con herramientas: el ejemplo de la model card describe usar una herramienta de planificacion para identificar la ruta critica de un proyecto, un caso de multi-step con tool calling.
- Analisis y transformacion de datos/CSV: el ejemplo de "por que un script de Python perdio la ultima fila de un CSV" ilustra el uso para auditar scripts de arenero.
- Cuantizacion de referencia y evaluacion de esquemas: util para investigadores que quieran reproducir el metodo de seleccion de expertos (KL media de 0,0485 nats sobre 299.186 posiciones) y comparar precisión mixta MXFP4/EXL3 en V100.
- Razonamiento matematico y cientifico: el 30 % del panel de calibracion es matematicas y ciencia, con una coincidencia de 98,41 % en tokens de Python y 97,89 % en tokens de tool calls.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de la model card son metricas de fidelidad respecto a la referencia MXFP4 y de rendimiento en 8x V100:

| Metrica | MH | PLI V-8 |
|---|---:|---:|
| Bancos de expertos | 216,40 GB | 225,33 GB |
| Primera pasada | 183,49 tok/s | 175,06 tok/s |
| Repeticion exacta | 189,33 tok/s | 191,00 tok/s |
| Nuevos seeds, mismos prompts | 175,74 tok/s | 171,06 tok/s |
| Coincidencia siguiente token (global / Python / tool-call) | 95,03 % / 98,41 % / 97,89 % | no disponible |
| KL media respecto a referencia (299.186 posiciones) | 0,0485 nats | no disponible |
| Decodificacion single-client con lector SSD (42 GiB host) | 186,37 tok/s, 353 ms TTFT | no disponible |
| Tareas funcionales (EN/RU/ZH) | 24/24 (ambas versiones) | 24/24 |

Nota: el benchmark PLI usa textos distintos, por lo que no hay comparacion directa de coincidencia.

## Requisitos de hardware

- VRAM: configuracion de referencia probada en 8 x Tesla V100-SXM2 de 32 GB (256 GB agregados) con PP2 x TP4; los expertos enrutados ocupan 216,40 GB en memoria de GPU.
- Descarga: 231,83 GB totales (166,93 GB de bancos EXL3, 49,46 GB de registros MXFP4, 15,43 GB de `dense.gguf`, `drafter/` y `base/`), mas 110,65 GB opcionales/sero compartidos de PLI V-8 (Engram y `coarse-head`).
- Host: la prueba de 186,37 tok/s uso el lector SSD con limite de memoria de host de 42 GiB; la comparacion PLI/MH uso 34 GiB.
- GPU recomendadas: V100-SXM2 32 GB (unico perfil probado). No cabe en consumer GPU: 231,83 GB de peso descargado y 216,40 GB de bancos de expertos exceden cualquier RTX 4090 (24 GB) o RTX 5090.
- Despliegue: requiere el proyecto Megaspeed Honeypot V-8 con soporte compacto MXFP4 (PR #2) y un perfil de instalacion separado; el instalador stock descarga pesos de PLI, no de MH. No es un checkpoint autocontenido: `dense.gguf` no funciona solo.
- Latencia/throughput: 186,37 tok/s en decodificacion HTTP por cliente con el prototipo de lector SSD, 353 ms hasta el primer token; 183,49 tok/s primera pasada con el lector Quick.

## Comparativa con modelos similares

| Aspecto | MH (este) | PLI Labs V-8 | Version sin cuantizar / sin censura | Version original |
|---|---|---|---|---|
| Base | DeepSeek-V4.1-Flash-1214 (OpenUncensored) | DeepSeek-V4.1-Flash-1214 | DeepSeek-V4.1-Flash-1214-Uncensored | DeepSeek-V4.1-Flash-1214 |
| Bancos de expertos | 216,40 GB | 225,33 GB | no disponible | no disponible |
| Precision | MXFP4 + EXL3 mixta | EXL3 + MXFP4 (mayor peso a texto legal) | nativa | nativa |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Licencia | MIT | no disponible | no disponible | no disponible |
| Hardware | 8x V100 32 GB | 8x V100 32 GB | no disponible | no disponible |

## Limitaciones y advertencias

- La descarga de los pesos puede estar incompleta: la model card avisa de "upload in progress" y recomienda esperar a `SHA256SUMS` antes de descargar. No hay garantia de integridad hasta entonces.
- La coincidencia del 95,03 % mide la primera eleccion del modelo de referencia sobre los mismos prefijos, no el exito en la tarea. La KL media de 0,0485 nats implica divergencias acumuladas en generaciones largas.
- Hereda las limitaciones de la base: no hay datos publicados sobre contexto, idiomas oficiales ni sesgos. El base es una version sin censura, lo que reduce los rechazos a peticiones nocivas y los filtros de seguridad; no es apto para despliegues donde se exijan politicas de contenido.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible; no hay forma de comparar su calidad con modelos de la misma clase fuera de las metricas internas.
- No es portable fuera del ecosistema Megaspeed Honeypot V-8: el instalador stock no lo descarga y cambiar `MODEL_DIR` no basta; requiere soporte compacto MXFP4 y un perfil de instalacion separado.
- Requiere al menos 231,83 GB de almacenamiento para la descarga, mas 110,65 GB opcionales de PLI V-8, y 42 GiB de memoria de host para el mejor throughput informado.
- Solo se ha probado en V100-SXM2 32 GB; no hay datos de otro hardware (A100, H100) ni de consumer GPU.
- El modelo es solo texto (no vision ni audio); el titulo de la ficha indica 8 tarjetas, y el rendimiento medido es para un único cliente HTTP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mltv/DeepSeek-V4.1-Flash-1214-MH-MXFP4-EXL3
- Base sin cuantizar sin censura: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Repositorio Megaspeed Honeypot V-8: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4
- Soporte compacto MXFP4 (PR #2): https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4/pull/2
- Documento de cuantizacion de PLI: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4/blob/6fdbe730069abe5df310b0d3a24a258ef2acc869/docs/quantization.md
- Weights compartidos PLI V-8 (Engram y coarse-head): https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4/tree/99ff0c16fd1ebbaec24f2c8d074374859e4f0a07
- Receta P4: https://github.com/sudoingX/dgx-spark-deepseek-v41/tree/f8f20b370e41a3a220bc7d1ab96a61e4daa84964
- Archivos citados en la model card (no enlazados externamente): `CALIBRATION.md`, `EVALUATION.md`, `LICENSE`, `NOTICE`, `SHA256SUMS`, `SHARED.sha256`
