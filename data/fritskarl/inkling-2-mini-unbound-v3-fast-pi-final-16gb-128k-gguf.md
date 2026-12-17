# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF es una cuantizacion GGUF realizada por fritskarl sobre el checkpoint Inkling-2-Mini-Unbound-v3-Fast-pi-final, un modelo de tipo Mixture of Experts (MoE) orientado a tareas de agente de programacion. El modelo deriva de una cadena de ajustes sobre Inkling-2-Mini (thinkingmachines), pasando por la variante sin censura "Unbound" (nokeepai), el ajuste "Fast" (Lucebox) y el adaptador final "pi" de harness-hub, con un drafter de decodificacion especulativa DFlash 2 de incoai.

La contribucion principal de esta publicacion es el mapa de cuantizacion por capa (Q3mix), que reduce el peso del modelo a 10,3 GiB frente a los 12,0 GiB de la variante IQ3_M, liberando 1,7 GiB de VRAM. Ese margen permite cargar en una GPU de 16 GB el modelo completo junto con el drafter especulativo y una ventana de contexto de 128K, todo residente en la tarjeta. El autor reporta que, con el motor PolyStrata en una RTX 5060 Ti, un turno de agente tarda unos 2,4 s frente a los 3,4 s de llama.cpp con el mismo archivo.

El modelo esta pensado para ejecucion local en una unica GPU de consumo y para flujos de agente de programacion autonomos con compactacion de contexto. Es texto unicamente y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con bucle de iteracion tipo `inkling2_loop` |
| Parametros totales | No disponible (el recuento del hub no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K (131.072 tokens) |
| Tipos de cuantizacion | Q3mix (mapa por capa, 10,3 GiB); drafter en Q8_0; existe variante IQ3_M del mismo checkpoint |
| Idiomas soportados | No disponible (la model card indica "texto unicamente") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); drafter tambien en safetensors para PolyStrata |
| Tamano del repo | 11,6 GB |
| Tamano del archivo principal | 11.044.894.752 B (10,3 GiB) |
| Tamano del drafter | 537.695.040 B (0,5 GiB) |
| Decodificacion especulativa | Si, con drafter DFlash 2 (incoai, Apache 2.0) |
| Modalidades | Texto unicamente |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts con un mecanismo de bucle propio (`inkling2_loop`) que el motor PolyStrata y llama.cpp soportan de forma nativa. El checkpoint es el resultado de una cadena de ajustes sucesivos: Inkling-2-Mini de thinkingmachines como base, la variante Unbound de nokeepai que elimina los rechazos, el ajuste Fast de Lucebox y el adaptador pi-final de harness-hub orientado a tareas de agente. Sobre ese checkpoint, fritskarl aplica una cuantizacion por capa con mapa de tipos por tensor (`quant-map.txt`, compatible con `llama-quantize --tensor-type-file`), que asigna tipos de cuantizacion distintos a cada capa en lugar de un esquema uniforme.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en las etapas de ajuste. La innovacion tecnica destacable de esta publicacion es la combinacion de cuantizacion por capa agresiva con decodificacion especulativa mediante un drafter DFlash 2 cuantizado a Q8_0, que cabe en el margen de VRAM liberado. El autor menciona que PolyStrata usa nucleos tensoriales FP4 en las RTX 50 y lee prompts aproximadamente el doble de rapido que llama.cpp.

## Capacidades

- Generacion de texto conversacional y de codigo, con soporte de modo de razonamiento configurable (el autor lo ejecuta con thinking en nivel `high`).
- Soporte de agente de programacion multi-paso: el benchmark del autor ejecuta tareas autonomas de hasta 330 turnos con compactacion de contexto intermedia.
- Mantenimiento de hechos plantados a traves de la compactacion de contexto (8 de 8 en las ejecuciones reportadas).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- Decodificacion especulativa con drafter DFlash 2 para acelerar la generacion.
- Capacidad multilingue: no disponible.
- Vision y audio: no disponibles; el modelo es solo de texto.
- Modelo sin censura ("Unbound"): no aplica filtros de rechazo, lo que incluye seguir instrucciones potencialmente daninas.

## Casos de uso

- Agente de programacion autonomo en local: el modelo puede ejecutar tareas largas como escribir docstrings y tests para decenas de modulos Python, con compactacion de contexto a mitad de tarea, gracias a la ventana de 128K y al soporte de hasta cientos de turnos de herramienta.
- Asistente de codigo en IDE con herramientas: la compatibilidad con llama.cpp y endpoints permite integrarlo en flujos de function calling donde el modelo invoca ejecucion de tests, lectura de ficheros y comandos de shell.
- Automatizacion de refactorizaciones en pipelines de CI: el modelo puede analizar modulos y generar parches o tests que luego se validan en el pipeline, con el drafter reduciendo la latencia por turno a unos 2,4-3,4 s.
- Generacion de documentacion tecnica a partir de codigo fuente: con 128K de contexto puede ingerir varios ficheros completos y producir docstrings y guias coherentes entre modulos.
- Ejecucion local en estacion de trabajo con GPU de 16 GB: el tamano de 10,3 GiB mas el drafter de 0,5 GiB permite mantener modelo, contexto y drafter en una RTX 5060 Ti o similar, sin desbordar a RAM del sistema.
- Investigacion sobre cuantizacion y decodificacion especulativa: el repositorio incluye el mapa de cuantizacion por tensor y mediciones comparativas entre PolyStrata y llama.cpp, util para reproducir experimentos de compresion de MoE.
- Entornos con requisitos de privacidad: al ejecutarse integramente en hardware local, es adecuado para procesar codigo propietario sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta mediciones propias de velocidad en su tarea de agente (80 modulos Python, thinking `high`, contexto 128K) sobre RTX 5060 Ti 16 GB:

| Configuracion | s/turno | Pausa en compactacion | Primer turno tras compactar | Duracion total (turnos) | VRAM en uso |
|---|---:|---:|---:|---|---|
| Este archivo en PolyStrata, con pi-warm-compact | 2,48 / 2,26 / 2,40 | 0 s | 12 / 17 / 13 s | 436 s (176) / 737 s (326) / 423 s (177) | 14,5 GB, todo en GPU |
| Este archivo en PolyStrata, sin pi-warm-compact | 2,37 / 2,85 | 48 / 51 s | 20 / 20 s | 773 s (327) / 704 s (247) | 14,5 GB |
| Este archivo en llama.cpp + DFlash 2, con pi-warm-compact | 3,40 / 3,45 / 3,32 | 0 s | 11 / 7 / 7 s | 1.150 s (338) / 871 s (253) / 1.062 s (320) | 15,4 GB, todo en GPU |
| IQ3_M (12,0 GiB) en llama.cpp, sin drafter, con pi-warm-compact | 5,31 | 0 s | 15 s | 1.308 s (247) | 15,7 GB, sin margen para drafter |
| IQ3_M en llama.cpp, sin drafter ni pi-warm-compact | 5,30 | 93 s | 35 s | 877 s (166) | 15,7 GB |

Todas las ejecuciones superaron los tests y retuvieron 8 de 8 hechos plantados tras la compactacion. El autor senala que PolyStrata reduce el tiempo por turno un 30 % respecto a llama.cpp con el mismo archivo y drafter. En un Mac M3 Max, la variante oQ4e del mismo checkpoint reporta 2,45-2,98 s/turno en oMLX + Splash, frente a 5,6-6,1 s/turno del IQ3_M en la beta Metal de PolyStrata. La muestra de pruebas es limitada: una maquina y diez ejecuciones autonomas.

## Requisitos de hardware

- VRAM estimada: 14,5 GB en PolyStrata y 15,4 GB en llama.cpp con drafter, para modelo + contexto 128K + drafter, todo en GPU.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada por el autor); cualquier GPU NVIDIA de 16 GB o mas; las RTX 50 aprovechan los nucleos tensoriales FP4 de PolyStrata.
- Cabe en GPU de consumo de 16 GB; la variante IQ3_M (12,0 GiB) tambien cabe pero deja solo unos 0,6 GB, sin margen para el drafter.
- Opciones de despliegue: PolyStrata (recomendado por el autor, con soporte nativo de `inkling2_loop`), llama.cpp (b12898) y, en Mac, oMLX + Splash con la variante oQ4e.
- Latencia y throughput: 2,26-2,48 s/turno en PolyStrata con pi-warm-compact y 3,32-3,45 s/turno en llama.cpp con DFlash 2; la pausa de compactacion pasa de 93 s (llama.cpp sin pi-warm-compact) a 0 s con pi-warm-compact.
- PolyStrata sirve una peticion cada vez y el soporte de Inkling es experimental.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tarea del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (Q3mix, 10,3 GiB) | MoE, totales no disponibles | 128K | 2,26-2,48 s/turno (PolyStrata); 3,32-3,45 s/turno (llama.cpp) | Apache 2.0 | GGUF en Hugging Face |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final IQ3_M (12,0 GiB) | MoE, totales no disponibles | 128K | 5,30-5,31 s/turno en llama.cpp sin drafter | Apache 2.0 | GGUF en Hugging Face |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final oQ4e | MoE, totales no disponibles | 128K | 2,45-2,98 s/turno en M3 Max (oMLX + Splash) | Apache 2.0 | MLX, para Apple Silicon |
| LuceLoop-26B-Fast-GGUF (modelo base) | 26B segun el nombre del repo | No disponible | No disponible | No disponible | GGUF en Hugging Face |

No se dispone de datos de benchmarks estandar que permitan comparar calidad con modelos de otros autores.

## Limitaciones y advertencias

- Modelo sin censura: la variante Unbound elimina los rechazos y sigue instrucciones daninas; la responsabilidad de uso y del filtrado en la aplicacion recae en el usuario.
- Pruebas limitadas: una sola maquina, diez ejecuciones autonomas a 128K y las mediciones de cuantizacion; la validacion del checkpoint es mayor en la build oQ4e MLX.
- Solo texto: no admite vision ni audio.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue.
- La cuantizacion Q3mix a 10,3 GiB puede degradar la calidad frente al checkpoint original, aunque el autor indica que es casi identica a IQ3_M.
- PolyStrata es experimental para Inkling y sirve una peticion cada vez, lo que limita el despliegue en produccion con concurrencia.
- El drafter Q8_0 de llama.cpp solo funciona con llama.cpp; PolyStrata descarga su propia version.
- El recuento de parametros del hub no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fiabilidad factual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Variante IQ3_M del mismo checkpoint: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Variante oQ4e MLX: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Drafter DFlash 2 (incoai): https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base LuceLoop-26B-Fast-GGUF: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Adaptador pi de harness-hub: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor PolyStrata: https://github.com/simplexai-labs/PolyStrata
- Agente pi: https://github.com/earendil-works/pi
- Benchmark pi-warm-compact: https://github.com/fritskarl/pi-warm-compact
