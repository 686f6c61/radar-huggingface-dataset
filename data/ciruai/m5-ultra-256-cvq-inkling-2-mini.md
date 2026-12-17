# ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini

## Resumen

M5-Ultra-256-CVQ-Inkling-2-Mini es un checkpoint cuantizado en formato CVQ (Ciru Vector Quantization) del modelo base thinkingmachines/Inkling-2-Mini, publicado por ciruai. No es un modelo entrenado desde cero, sino una recuantizacion de los pesos expertos de un modelo de arquitectura mixture-of-experts (MoE) para ejecutarse en Apple Silicon, concretamente en una maquina Apple M5 Ultra con 256 GiB de memoria unificada mediante el motor Ciru RCS. El repositorio contiene unicamente los pesos expertos de las 24 capas en dos precisiones (3,13 y 4,13 bits por peso); el resto del modelo se lee del checkpoint original.

La relevancia de este lanzamiento es practica: demuestra la viabilidad de ejecutar modelos MoE de gran tamano en hardware Apple Silicon con cuantizacion vectorial agresiva (3-4 bits) manteniendo calidad cercana al original (KL medio de 0,013 en la variante de 4 bits) y velocidades de decodificacion de 170 tok/s en un solo stream y hasta 403 tok/s con 8 streams. El contexto soportado alcanza hasta 1M tokens, con un consumo de 47-50 GiB en esa configuracion.

La ficha debe leerse con una advertencia importante: estos pesos solo cargan en Ciru RCS sobre Apple M5 Ultra. No son compatibles con Transformers, MLX ni llama.cpp, lo que limita drasticamente su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), 24 capas (pesos expertos cuantizados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (configuraciones de 256K y 1M) |
| Tipos de cuantizacion | CVQ 3,13 bits/peso (CVQ-3), 3,46 bits/peso (mix CVQ-3/4), 4,13 bits/peso (CVQ-4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CVQ propietario (`.vq4`, `.g4`, `.sc`, `.tiers`, `codebook256.u8`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base thinkingmachines/Inkling-2-Mini es un transformer de tipo mixture-of-experts, segun las etiquetas del repositorio. Este checkpoint no entrena nada: recuantiza los pesos expertos de las 24 capas del modelo original (proyecciones de entrada `w13` y de salida `w2`) en formato CVQ. El formato almacena cada matriz en tres ficheros: codigos empaquetados, escalas `float32` (`.sc`) y niveles de ganancia de 4 bits (`.tiers`). Los ficheros `.vq4` guardan 12 bytes por cada 32 pesos (ocho indices de codebook de 8 bits y 32 bits de signo); los `.g4` guardan un codigo de 4 bits por peso. El codebook compartido tiene 256 entradas (`codebook256.u8`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable es la cuantizacion vectorial CVQ, disenada especificamente para Apple Silicon y el motor Ciru RCS, con soporte de decodificacion especulativa (que produce los mismos tokens que la decodificacion plana, segun la verificacion de 256 de 256 tokens en 4 streams).

## Capacidades

- Generacion de texto en el modelo base (pipeline `text-generation`).
- Razonamiento y codigo: los benchmarks de velocidad se midieron con prompts mixtos y de programacion, lo que sugiere uso previsto en tareas de codigo.
- Tool calling y needle-in-a-haystack: ambas pruebas pasan en las tres configuraciones de cuantizacion segun la model card.
- Contexto largo: soporte de hasta 1M tokens, con presets de 256K y 1M.
- Decodificacion especulativa y batching multi-stream (hasta 8 streams medidos).
- API compatible con OpenAI servida por Ciru RCS en `http://127.0.0.1:18753/v1` con modelo `main`.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon de alta gama: el caso principal es ejecutar un MoE de gran tamano en un Mac con M5 Ultra y 256 GiB sin depender de GPUs NVIDIA, usando Ciru RCS como motor. La cuantizacion a 3-4 bits permite cargar el modelo en 25,8-28,6 GiB y dejar margen para contexto largo.
- Procesamiento de documentos extensos con 1M de contexto: el preset de 1M tokens (47-50 GiB en uso) permite analizar repositorios completos, contratos largos o bases de conocimiento en una sola pasada, con prefill de 9.488-9.428 tok/s en prompts de 32K.
- Asistentes de codigo con tool calling: la model card confirma que las pruebas de tool calling pasan en las tres configuraciones, lo que habilita agentes que invocan funciones y APIs en flujos multi-paso.
- Servicio de inferencia multi-usuario en estacion de trabajo: con 8 streams se alcanzan 403 tok/s (CVQ-3) y 383,9 tok/s (CVQ-4), y con especulacion batcheada hasta 773 tok/s, suficiente para un pequeno equipo de desarrollo compartiendo un servidor local.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece tres configuraciones (3,13, 3,46 y 4,13 bits) desde una sola descarga, util para investigadores que quieran medir el compromiso calidad-velocidad en un mismo modelo.
- Prototipado con API OpenAI-compatible: Ciru RCS expone un endpoint compatible con OpenAI, lo que permite integrar el modelo en aplicaciones existentes sin cambiar el codigo cliente, siempre que se ejecute en el hardware soportado.
- Busqueda needle-in-a-haystack sobre corpus largos: la prueba de needle pasa en las tres configuraciones, lo que respalda su uso en recuperacion de informacion dentro de contextos muy largos.

## Benchmarks y rendimiento

Precision frente al modelo original (teacher-forced sobre 100 posiciones reservadas):

| Configuracion | Bits | Perplejidad | KL medio (max) | Top-1 | Top-10 | Needle / tool calling |
|---|---|---|---|---|---|---|
| CVQ-4 | 4,13 | 16,799 | 0,01329 (0,1059) | 95,0% | 91,9% | pass / pass |
| CVQ-3/4 mix | 3,46 | 15,977 | 0,02060 (0,1535) | 87,0% | 90,9% | pass / pass |
| CVQ-3 | 3,13 | 16,130 | 0,03522 (0,1867) | 87,0% | 89,3% | pass / pass |

Velocidad en Apple M5 Ultra con Ciru RCS (generaciones de 256 tokens, ejecuciones emparejadas):

| Medicion | CVQ-3 | CVQ-4 |
|---|---|---|
| Prefill, prompt de 4K | 11.118 tok/s | 11.016 tok/s |
| Prefill, prompt de 32K | 9.488 tok/s | 9.428 tok/s |
| Decode, 1 stream | 170,6 tok/s | 168,8 tok/s |
| Decode, 1 stream, especulativo | 225-236 tok/s | 234-238 tok/s |
| Decode, 4 streams | 288,4 tok/s | 271,6 tok/s |
| Decode, 4 streams, especulativo batcheado | 403-460 tok/s | 325-410 tok/s |
| Decode, 8 streams | 403,1 tok/s | 383,9 tok/s |
| Decode, 8 streams, especulativo batcheado | 539-773 tok/s | 472-657 tok/s |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La fila CVQ-3/4 mix procede de una version anterior del motor.

## Requisitos de hardware

- Hardware minimo: Apple M5 Ultra con 256 GiB de memoria unificada. No hay soporte para otros equipos.
- Memoria en uso: 25,8 GiB (CVQ-3) o 28,6 GiB (CVQ-4) en la configuracion de benchmark; 47-50 GiB con contexto de 1M tokens.
- Tamano de descarga: 21 GiB (22,2 GB en el repo, 289 ficheros) mas 20,2 GB del checkpoint original thinkingmachines/Inkling-2-Mini, que Ciru RCS descarga por separado.
- GPU: no aplica; el modelo no carga en GPUs NVIDIA ni en CUDA.
- Compatibilidad con consumer GPU: no. No carga en Transformers, MLX ni llama.cpp.
- Motor de despliegue: exclusivamente Ciru RCS 0.2.0-beta.23 o superior, con API OpenAI-compatible en `http://127.0.0.1:18753/v1`.
- Latencia y throughput: prefill de 11.118 tok/s (4K) y 9.488 tok/s (32K); decode de 170,6 tok/s en un stream y hasta 773 tok/s con 8 streams y especulacion batcheada en CVQ-3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| M5-Ultra-256-CVQ-Inkling-2-Mini | no disponible (MoE, 24 capas) | hasta 1M | CVQ propietario | Apache 2.0 | Apple M5 Ultra 256 GiB |
| thinkingmachines/Inkling-2-Mini (original) | no disponible | no disponible | checkpoint original | Apache 2.0 | no disponible |
| M5-Ultra-256-CVQ-GLM-5.3-Flash | no disponible | no disponible | CVQ | no disponible | Apple M5 Ultra 256 GiB |
| M5-Ultra-512-CVQ-Amazon-Ergo-1.1T | no disponible | no disponible | CVQ | no disponible | Apple M5 Ultra 512 GiB |

La comparativa con alternativas de proposito general (por ejemplo, modelos MoE cuantizados en GGUF para llama.cpp) no esta disponible en la informacion proporcionada. Los unicos modelos directamente comparables son los checkpoints hermanos del mismo autor, que comparten formato y motor pero no ofrecen datos de rendimiento en esta ficha.

## Limitaciones y advertencias

- Portabilidad nula: los pesos solo cargan en Ciru RCS sobre Apple M5 Ultra. No funcionan en Transformers, MLX, llama.cpp, vLLM ni TGI.
- Dependencia de un motor propietario y en fase beta (Ciru RCS 0.2.0-beta.23), con riesgo de cambios de formato o de API.
- El repositorio no contiene el modelo completo: solo los pesos expertos de las 24 capas. Es obligatorio descargar tambien el checkpoint original de thinkingmachines/Inkling-2-Mini.
- Hardware extremadamente restrictivo: Apple M5 Ultra con 256 GiB, un equipo de gama muy alta y no accesible para la mayoria de desarrolladores.
- La configuracion CVQ-3/4 mix no tiene preset en la aplicacion y sus datos proceden de una version anterior del motor.
- Perdida de precision cuantificable: Top-1 del 87,0% en CVQ-3 y CVQ-3/4 mix frente al 95,0% de CVQ-4; KL medio de 0,03522 en CVQ-3.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; no se han publicado evaluaciones de factualidad.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y estos pesos son obra de terceros; Ciru no esta afiliada a Thinking Machines.
- El autor no ofrece garantias sobre el mantenimiento del repositorio (0 descargas y 0 likes en el momento de la consulta).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pagina de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guia de instalacion y descargas de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Checkpoint hermano GLM-5.3-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash
- Checkpoint hermano Amazon Ergo 1.1T: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
