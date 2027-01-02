# mltv/DeepSeek-V4.1-Flash-1214-MH-MXFP4-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-MH-MXFP4-EXL3 es una cuantizacion de precision mixta de DeepSeek-V4.1-Flash-1214, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) desarrollado originalmente por DeepSeek y publicado en una variante sin censura por OpenUncensored. La cuantizacion ha sido creada por el usuario mltv con el objetivo de ejecutar el modelo completo en ocho GPU Tesla V100-SXM2 de 32 GB (arquitectura Volta, sm70), un hardware sin soporte nativo para los formatos habituales de cuantizacion moderna.

El modelo combina dos formatos: MXFP4 nativo para un subconjunto de expertos enrutados (2.631 expertos) y EXL3 para el resto (12.729 expertos), lo que reduce el peso total de los bancos de expertos a 216,40 GB con una media de 3,185 bits por peso. El repositorio completo ocupa 231,8 GB e incluye pesos divididos, un borrador para decodificacion especulativa y componentes densos en GGUF.

Su relevancia actual radica en que demuestra que es posible servir un modelo MoE de gran tamano en hardware Volta mediante una seleccion cuidadosa de expertos a precision nativa, manteniendo un 95,03 % de acuerdo en el siguiente token respecto a la referencia MXFP4 y alcanzando 186,37 tok/s en decodificacion HTTP con un cliente unico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de tipo transformer, con componentes Engram compartidos; cuantizacion mixta MXFP4 + EXL3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (2.631 expertos enrutados) y EXL3 (12.729 expertos enrutados); media de 3,185 bits por peso en los bancos de expertos; componente denso en GGUF |
| Idiomas soportados | no disponible (se mencionan pruebas funcionales en ingles, ruso y chino) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF (bancos EXL3 divididos en `parts/` y `experts/`, registros nativos en `packed576/`, denso en `dense.gguf`, borrador en `drafter/`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek (familia DeepSeek-V4.1-Flash-1214). La cuantizacion MH parte de la edicion sin censura de OpenUncensored y aplica una seleccion por experto: se midio cuanto cambiaba la salida de cada experto bajo EXL3 y se restauraron expertos completos a los valores MXFP4 originales de DeepSeek dentro del presupuesto de memoria de cada tarjeta. El resultado son 2.631 expertos enrutados a precision nativa MXFP4 y 12.729 en EXL3, con un total de 216,40 GB en bancos de expertos.

La seleccion se realizo con 3 millones de tokens de calibracion: 25 % codigo fuente, 12 % sesiones de agente, 30 % matematicas y ciencia, 20 % documentacion y dialogo, y 13 % prosa y traduccion. Los datasets citados en la model card incluyen `nvidia/Nemotron-Terminal-Corpus`, `NousResearch/hermes-function-calling-v1`, `mizinovmv/ru_glaive-function-calling-v2` y `llamafactory/glaive_toolcall_zh`, orientados a terminal, codigo y tool calling. No se detallan en la informacion disponible los datos de preentrenamiento del modelo original ni si hubo RLHF o DPO.

La cuantizacion incorpora un borrador (`drafter/`) para decodificacion especulativa y depende de componentes compartidos de PLI Labs V-8 (Engram y cabeza gruesa opcional). El acuerdo con la referencia MXFP4 es del 95,03 % global, 98,41 % en Python y 97,89 % en tokens de tool call, con una KL media de 0,0485 nats sobre 299.186 posiciones.

## Capacidades

- Generacion de texto en modo texto unicamente (la release es text-only).
- Razonamiento y resolucion de problemas de codigo, matematicas y ciencia.
- Generacion y analisis de codigo, con enfasis en trazar comandos fallidos y verificar correcciones.
- Tool calling y function calling, con acuerdo del 97,89 % en tokens de tool call frente a la referencia.
- Sesiones de agente multi-paso: leer un codebase, ejecutar comandos y comprobar la correccion.
- Decodificacion especulativa mediante el borrador incluido en `drafter/`.
- Capacidades multilingues parciales: pruebas funcionales en ingles, ruso y chino, incluidos seis tests de tool use.
- Variante sin censura: puede responder a peticiones que el modelo original rechazaria.
- No se documentan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Asistencia de programacion en terminal: el modelo puede leer un repositorio, localizar un fallo en un script y ejecutar comandos de verificacion, gracias a su entrenamiento orientado a codigo y tool calling.
- Agentes autonomos de depuracion: integrado en un bucle de agente que llama a herramientas de shell y comprueba resultados, con decodificacion especulativa para reducir latencia por paso.
- Atencion al cliente con tool calling: dado su soporte de function calling en ingles, ruso y chino, puede gestionar conversaciones que requieran consultar APIs o bases de datos.
- Generacion de codigo en pipelines de CI/CD: el acuerdo del 98,41 % en Python respecto a la referencia MXFP4 hace viable su uso en tareas de autocompletado y revision, siempre que se valide la salida.
- Analisis de documentacion tecnica y traduccion: la calibracion incluye un 13 % de prosa y traduccion, lo que favorece tareas de resumen y traduccion entre los idiomas soportados.
- Investigacion sobre cuantizacion en hardware antiguo: sirve como referencia reproducible para estudiar el impacto de precision mixta por experto en modelos MoE sobre Volta.
- Evaluacion de modelos sin censura: util para investigacion sobre seguridad, sesgos y comportamiento de modelos sin alineacion estricta en entornos controlados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo con MXFP4 de referencia (global) | 95,03 % |
| Acuerdo con MXFP4 de referencia (Python) | 98,41 % |
| Acuerdo con MXFP4 de referencia (tokens de tool call) | 97,89 % |
| KL media sobre 299.186 posiciones | 0,0485 nats |
| Pruebas funcionales (ingles, ruso, chino) | 24/24, incluidos 6 de tool use |
| Decodificacion HTTP, cliente unico, lector SSD | 186,37 tok/s, 353 ms hasta el primer token |
| Primera pasada (ocho V100, lector Quick) | 183,49 tok/s (MH) vs 175,06 tok/s (PLI V-8) |
| Repeticion exacta | 189,33 tok/s (MH) vs 191,00 tok/s (PLI V-8) |
| Mismas prompts, nuevas semillas | 175,74 tok/s (MH) vs 171,06 tok/s (PLI V-8) |

Las mediciones comparativas con PLI V-8 usan ocho prompts por pasada (dos de codigo, razonamiento, prosa y derecho), 1.024 tokens de entrada y 500 de salida, temperatura 1, `top_k=0` y un limite de 34 GiB de memoria host. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible. El acuerdo con la referencia mide la primera eleccion del modelo sobre los mismos prefijos, no el exito en la tarea.

## Requisitos de hardware

- Configuracion de referencia: 8 x Tesla V100-SXM2 de 32 GB con paralelismo PP2 x TP4; todos los expertos enrutados caben en memoria de GPU.
- Memoria de pesos: 231,83 GB de descarga MH mas 110,65 GB de componentes compartidos de PLI V-8 (Engram y cabeza gruesa opcional). Los bancos de expertos ocupan 216,40 GB.
- No cabe en GPU de consumo: el tamano total excede cualquier tarjeta individual actual; requiere un nodo multi-GPU con al menos 8 tarjetas de 32 GB o equivalente.
- Despliegue: orientado al stack Megaspeed Honeypot V-8 de PLI Labs con soporte compacto de MXFP4 y un perfil de instalacion separado; el instalador estandar descarga los pesos de PLI, no los de MH, y cambiar `MODEL_DIR` no es suficiente.
- Componentes: `dense.gguf` no es un checkpoint autonomo; requiere los bancos divididos y los ficheros compartidos.
- Latencia y throughput: 186,37 tok/s y 353 ms hasta el primer token con el lector SSD y 42 GiB de memoria host; en torno a 175-190 tok/s con el lector Quick segun la pasada.
- No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Bancos de expertos | Licencia | Hardware objetivo | Throughput primera pasada | Notas |
|---|---|---|---|---|---|
| MH (este) | 216,40 GB, 3,185 bits/peso | MIT | 8 x V100-SXM2 32 GB | 183,49 tok/s | 95,03 % acuerdo con MXFP4 de referencia |
| PLI Labs V-8 | 225,33 GB | no disponible en la informacion | 8 x V100-SXM2 32 GB | 175,06 tok/s | Textos de calibracion distintos, sin comparacion directa de acuerdo |
| DeepSeek-V4.1-Flash-1214 original | no disponible | no disponible | no disponible | no disponible | Modelo base de DeepSeek |
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | no disponible | Edicion sin censura de OpenUncensored |

## Limitaciones y advertencias

- Variante sin censura: puede responder a peticiones daninas que el modelo original rechazaria; no es apta para despliegues orientados al publico sin filtros adicionales.
- El acuerdo con la referencia mide la primera eleccion del modelo, no la calidad de la tarea; la KL media de 0,0485 nats implica divergencia acumulada en generaciones largas.
- Solo texto: no tiene vision ni audio.
- Idiomas soportados no documentados oficialmente; las pruebas se limitan a ingles, ruso y chino.
- Dependencia de componentes de terceros (PLI Labs V-8, Engram, cabeza gruesa) bajo su propia revision; el instalador estandar no funciona sin cambios.
- Requiere parches de soporte MXFP4 compacto y un perfil de instalacion especifico; no es plug-and-play.
- Tamano de 231,8 GB mas 110,65 GB de componentes compartidos: inviable fuera de nodos multi-GPU.
- Licencia MIT declarada por el cuantizador, pero la licencia del modelo base no se detalla en la informacion disponible.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), lo que limita la comparacion con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/mltv/DeepSeek-V4.1-Flash-1214-MH-MXFP4-EXL3
- Modelo base (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Edicion sin censura: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Stack Megaspeed Honeypot V-8 (PLI Labs): https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4
- Documentacion de cuantizacion PLI: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4/blob/6fdbe730069abe5df310b0d3a24a258ef2acc869/docs/quantization.md
- Parche de soporte MXFP4 compacto: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4/pull/2
- Pesos compartidos PLI V-8: https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4/tree/99ff0c16fd1ebbaec24f2c8d074374859e4f0a07
- Receta P4 (dgx-spark-deepseek-v41): https://github.com/sudoingX/dgx-spark-deepseek-v41/tree/f8f20b370e41a3a220bc7d1ab96a61e4daa84964
