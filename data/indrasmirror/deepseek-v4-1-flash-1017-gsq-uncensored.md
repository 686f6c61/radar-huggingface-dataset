# IndrasMirror/DeepSeek-V4.1-Flash-1017-GSQ-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-Uncensored es una cuantizacion mixta de precision extremadamente agresiva del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, publicada por el usuario IndrasMirror. El modelo original es un Mixture-of-Experts (MoE) de gran escala con 40 capas y 384 expertos enrutados por capa (top-6 por token), lo que suma 15.360 expertos y aproximadamente 543.600 millones de pesos en la parte experta, mas un experto compartido, Hyper-Connections, atencion dispersa CSA y una memoria n-gram denominada Engram. La cuantizacion reduce el peso de los expertos a una media de 2,25 bits por peso, lo que permite ejecutar el modelo en una unica GPU de consumo (RTX 4090 de 24 GB) apoyada en 90 GB de RAM y almacenamiento NVMe.

El paquete no es un GGUF estandar de llama.cpp, Ollama o LM Studio: emplea tipos de cuantizacion por experto que esos runtimes no cargan. Requiere el motor Xolotl (antes Strata-DSV4.1), construido especificamente para este modelo y esta clase de hardware, sobre la base de Strata. El repositorio incluye tres builds (V4, V3 y V2) y un modo rapido opcional (`v4-fast/`) que sustituye los dos formatos de experto mas grandes por copias Q2_K, logrando un aumento de velocidad de en torno al 26-27 % a costa de cierta perdida de calidad.

La relevancia actual del modelo radica en su propuesta de compresion extrema: mantener un MoE de mas de 500.000 millones de parametros en una maquina de escritorio mediante una asignacion por niveles (ternario, 2 bits, 3 bits y FP4 nativo), con los expertos mas "calientes" preservados en su formato original. La licencia es MIT y el autor declara el modelo como "uncensored", es decir, sin el alineamiento de seguridad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas, 384 expertos enrutados por capa (top-6), experto compartido, Hyper-Connections, atencion dispersa CSA y memoria Engram n-gram |
| Parametros totales | 543,6 mil millones en expertos enrutados (15.360 expertos); el dato de safetensors del repo indica 35.405.824, cifra que no concuerda con la model card y probablemente refleje solo un subconjunto o un error de metadatos |
| Parametros activos | top-6 expertos por token (no se especifica el total activo exacto) |
| Longitud de contexto | no disponible (la model card menciona pruebas con prompts de 6,5K y 8K, pero no declara la ventana maxima) |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bits/peso, 57,7 % de los pesos expertos), Q2_0 (2,25 bits, 22,7 %), Q3_K (3,44 bits, 12,7 %), MXFP4 nativo (4,25 bits, 6,9 %); media de 2,25 bits en expertos; mitad densa en Q8_0 (requantizable a Q6_K al cargar); embeddings, compresor e indexador en F16; normas, router y mHC en F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor propio del motor Xolotl (no GGUF compatible con llama.cpp/Ollama/LM Studio); builds V4 (163 GB), V4-fast (40 GB adicionales) y V3 (163 GB), V2 (152 GB) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer MoE de 40 capas con 384 expertos enrutados por capa y enrutamiento top-6 por token, lo que da 15.360 expertos y 543,6 mil millones de pesos en la parte experta. Incorpora un experto compartido, Hyper-Connections (mHC), atencion dispersa CSA y una memoria n-gram llamada Engram. Esta ficha describe la cuantizacion, no el entrenamiento original: la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica principal de esta publicacion es el esquema de cuantizacion por niveles (XQ mixed-tier). Cada proyeccion gate/up y down de cada experto recibe su propio formato segun su "temperatura" de uso: los 1.056 expertos mas calientes se conservan exactamente en su FP4 nativo (MXFP4, repack sin perdida), mientras que los expertos frios se comprimen a ternario (PTQ1_0) con mayor frecuencia. La asignacion se guia por un fichero de ranking de expertos (`rank-1017-v4.bin`, 123 KB) generado a partir de datos reales de agente y codigo. El modo rapido opcional (`v4-fast/`) aplica una idea de "comprimir y luego corregir" inspirada en PROMETHEVS: sustituye los 1.056 expertos FP4 nativos y los 1.778 Q3_K por copias Q2_K construidas con una matriz de importancia derivada de 120 prompts de codigo y agente, reduciendo a la mitad los bytes que cruzan el bus de RAM y el NVMe por token.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base DeepSeek-V4.1-Flash-1017.
- Razonamiento multi-paso y modo "thinking" (la model card menciona "thinking on" en las pruebas del banco Gauntlet), con etiquetas think.
- Generacion y edicion de codigo, incluyendo tareas agenticas de codigo evaluadas por tests ocultos.
- Uso como agente con tool calling y ejecucion multi-turno (las pruebas del Gauntlet usan 10 turnos).
- Capacidades multilingues: no disponibles (la model card no las declara).
- Variante "uncensored": el autor indica que se ha eliminado el alineamiento de seguridad del modelo base.
- Ejecucion en hardware de consumo mediante el motor Xolotl, con modo rapido opcional para tiradas largas de agente, borradores y chat.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local: el modelo puede generar y revisar codigo en una estacion de trabajo con RTX 4090, sin depender de la nube, gracias a la cuantizacion a 2,25 bits medios que lo hace caber en 24 GB de VRAM mas RAM del sistema.
- Agentes de codigo multi-turno: las pruebas del Gauntlet (10 turnos, thinking activado) muestran que resuelve tareas de codigo complejas con tests ocultos, por lo que encaja en pipelines de agente que iteran sobre un repositorio.
- Automatizacion de tareas de larga duracion: el modo rapido (`v4-fast/`) decodifica a 41,1 tok/s frente a 32,6 tok/s en tareas agenticas reales, lo que lo hace adecuado para ejecuciones prolongadas donde el coste por token importa.
- Experimentacion e investigacion en cuantizacion: el repositorio documenta el esquema por niveles, los rankings de expertos y las metricas de acuerdo top-1 y KL, lo que lo convierte en una referencia practica para estudiar compresion de MoE.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en hardware local y con licencia MIT, puede usarse en escenarios donde los datos no pueden salir de la maquina.
- Generacion de borradores y chat interactivo: el modo rapido esta pensado explicitamente para borradores y conversacion, donde la perdida de calidad (top-1 86,16 % frente a 87,01 %) es aceptable.
- Evaluacion comparativa de motores de inferencia: sirve para medir el rendimiento de Xolotl frente a otros motores en hardware de consumo con modelos MoE grandes.

## Benchmarks y rendimiento

Los datos disponibles son mediciones internas del autor sobre el modelo cuantizado, no benchmarks academicos estandar. Se presentan a continuacion.

| Metrica | V4 normal | V4 fast | Contexto |
|---|---:|---:|---|
| Decodificacion, prompt 8K (RTX 4090, densa Q6_K) | 26,1 tok/s | 33,0 tok/s (+27 %) | sonda fija de 8K |
| Top-1 short34 | 87,01 % | 86,16 % | conjunto corto de 34 casos |
| NLL short34 | 0,512 | 0,540 | conjunto corto de 34 casos |
| Gauntlet v3-small (6 tareas, 10 turnos, 2 ejecuciones) | 8/12 resueltas, puntuacion 4,99 | 8/12 resueltas, puntuacion 4,99 | tareas de codigo agentico |
| Decodificacion en Gauntlet | 32,6 tok/s | 41,1 tok/s (+26 %) | durante las tareas |

| Calidad frente al modelo completo | V4 | V3 |
|---|---:|---:|
| Acuerdo top-1 (7 filas reservadas, ruta de referencia Python) | 85,7 % | 81,5 % |

Ademas, el autor reporta que el ranking V4 logra 86,9 % top-1 y KL 0,306 en las filas reservadas, frente a 86,8 % y 0,316 con el ranking V3. La requantizacion de la mitad densa a Q6_K cuesta poco: KL frente al modelo FP8 de 0,2281 a 0,2306 y acuerdo top-1 de 85,87 % a 85,76 % sobre 100 fixtures. No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: RTX 4090 de 24 GB; el modelo completo reside en RAM y NVMe y se lee durante la decodificacion.
- RAM del sistema: 90 GB recomendados segun la model card.
- Almacenamiento: NVMe; el build V4 ocupa 163 GB y el modo rapido anade 40 GB adicionales.
- GPU recomendadas: RTX 4090 (24 GB) como referencia declarada; no se documentan otras GPU.
- Cabe en GPU de consumo: si, en RTX 4090 con el motor Xolotl; no es compatible con llama.cpp, Ollama ni LM Studio.
- Opciones de despliegue: exclusivamente el motor Xolotl (con `ds41-engine.sh`), construido sobre Strata; requiere la version de Xolotl del 7 de noviembre o posterior para el modo rapido.
- Latencia y throughput: 26,1 tok/s en modo normal y 33,0 tok/s en modo rapido con prompt de 8K; 32,6 y 41,1 tok/s respectivamente en tareas agenticas del Gauntlet.
- La requantizacion de la mitad densa a Q6_K al cargar libera unos 1,7 GB de VRAM para mas expertos y mejora la decodificacion un 11 % tras un prompt de 6,5K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-GSQ-Uncensored (esta ficha) | 543,6B en expertos (top-6) | no disponible | 2,25 bits medios en expertos | MIT | Xolotl en RTX 4090 + 90 GB RAM |
| DeepSeek-V4.1-Flash-1017 (modelo base) | 543,6B en expertos (top-6) | no disponible | FP4/FP8 nativo | no disponible en la informacion | Requiere hardware de datacenter |
| Build V3 del mismo autor | 543,6B en expertos | no disponible | esquema XQ anterior, 163 GB | MIT | Xolotl |
| Build V2 del mismo autor | 543,6B en expertos | no disponible | esquema XQ anterior, 152 GB | MIT | Xolotl |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada; la comparativa se limita al modelo base y a los builds del mismo autor.

## Limitaciones y advertencias

- La cuantizacion es muy agresiva: el acuerdo top-1 con el modelo completo es del 85,7 % en V4 y del 81,5 % en V3, lo que implica divergencias notables en la generacion.
- El modo rapido es lossy (top-1 86,16 % frente a 87,01 % y NLL 0,540 frente a 0,512); el autor lo recomienda solo para tiradas largas de agente, borradores y chat.
- No es compatible con llama.cpp, Ollama ni LM Studio; depende de un motor propio (Xolotl) y de sus versiones especificas.
- La variante "uncensored" elimina el alineamiento de seguridad del modelo base, con el consiguiente riesgo de generar contenido danino o inapropiado en produccion.
- Riesgo de alucinacion inherente al modelo base y agravado por la perdida de precision de la cuantizacion.
- No se declaran idiomas soportados ni longitud de contexto maxima en la informacion disponible.
- El dato de parametros totales de safetensors (35.405.824) no concuerda con la model card (543,6B en expertos); conviene verificar la integridad del repositorio antes de usarlo.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no reflejadas en esta ficha.
- El rendimiento depende fuertemente del NVMe y de la RAM; el modo rapido lee datos del disco durante la decodificacion, por lo que un almacenamiento lento degradara el throughput.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1017-GSQ-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Documentacion del modo rapido: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/XOLOTL_FAST.md
- Herramienta Gauntlet: https://github.com/Indras-Mirror/Xolotl/tree/main/tools/gauntlet
- Strata: https://github.com/Niko1221/Strata
- PROMETHEVS (idea de comprimir y corregir): https://github.com/Magnvs7/Promethevs
- Paper citado en tags: arxiv:2605.00649
- Paper citado en tags: arxiv:2610.02185
