# DAXZEIT/Inkling-2-Mini-pi-adapted-UD-IQ4_XS-NInfer-v3

## Resumen

Inkling-2-Mini-pi-adapted-UD-IQ4_XS-NInfer-v3 es una cuantizacion publicada por DAXZEIT del adaptador pi de harness-hub, fusionado sobre el modelo base Inkling 2 Mini de Thinking Machines. El artefacto combina los pesos de texto en formato UD-IQ4_XS con las 96 matrices de atencion adaptadas en Q8_0, la torre de vision tambien en Q8_0 y los dos drafters de decodificacion especulativa (DSpark y DFlash2) empaquetados en un unico fichero. El objetivo declarado es servir el modelo en GPUs de 24 GB, concretamente una RTX 3090, manteniendo contexto largo y vision residente en GPU.

La propuesta tecnica se centra en la economia de tokens dentro de sesiones de agente de codigo. Segun las mediciones del autor, bajo el harness pi el modelo adaptado alcanza los mismos resultados que el base con un 31% menos de llamadas a herramientas, un 42% menos de tokens de salida y un 43% menos de tiempo total, a costa de razonar bastante menos antes de actuar. La velocidad de decodificacion se mantiene en torno a 145 tok/s en sesiones pi.

El modelo es relevante para quienes necesitan desplegar un agente de codigo multimodal con contexto muy largo en hardware de consumo. La model card documenta contexto de 262.144 tokens con cache KV RK8V4 en una RTX 3090, y arranque a 400.000 tokens con 5.402 MiB de KV y 224 MiB libres. La licencia es Apache 2.0. No se dispone de informacion sobre el numero de parametros ni sobre los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped-transformer, vision y decodificacion especulativa (DSpark, DFlash2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (perfil de servicio); arranque hasta 400.000 tokens |
| Tipos de cuantizacion | UD-IQ4_XS (texto), Q8_0 (matrices de atencion adaptadas y torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (fichero unico con texto, vision y drafters) |

## Arquitectura y entrenamiento

La informacion disponible describe una arquitectura MoE con looped-transformer, torre de vision y dos drafters de decodificacion especulativa empaquetados en el mismo artefacto. El adaptador pi se fusiona sobre el modelo base Inkling 2 Mini de Thinking Machines, afectando a 96 matrices de atencion que se guardan en Q8_0 mientras el resto de pesos de texto queda en UD-IQ4_XS. La torre de vision tambien se mantiene en Q8_0 para permanecer residente en GPU.

No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El adaptador pi esta disenado para el harness pi 1.8.0 con nivel de razonamiento "high", que es el ajuste para el que fue entrenado. La innovacion destacable es la integracion de decodificacion especulativa con dos drafters (DSpark y DFlash2) y una cache KV en formato RK8V4 que permite sostener contextos de cientos de miles de tokens en una GPU de 24 GB.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (nivel "high" en el harness pi).
- Codigo y tareas de agente: correccion de bugs, implementacion de funcionalidades y escritura de scripts a partir de especificaciones.
- Vision image-text-to-text mediante torre de vision residente en GPU.
- Tool calling y function calling, con integracion en el harness pi a traves de la API `openai-completions`.
- Razonamiento multi-paso y uso de agentes con sesiones largas de decenas de miles de tokens de prompt.
- Decodificacion especulativa con los drafters DFlash2 y DSpark para acelerar la generacion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de codigo autonomo en una sola GPU de 24 GB: el modelo puede ejecutar tareas de correccion de bugs y desarrollo con un suite de tests, como documenta la model card en tres tareas con `unittest`, manteniendo el contexto de la sesion en la RTX 3090.
- Sustitucion de un agente base por uno con menos consumo de tokens: en pipelines donde el coste por sesion importa, el adaptador reduce llamadas a herramientas y tokens de salida con los mismos resultados, segun las mediciones del autor.
- Analisis de repositorios grandes: con 262.144 tokens de contexto (y arranque hasta 400.000) puede cargar extractos extensos de codigo y documentacion en una sola sesion sin trocear.
- Tareas de vision sobre capturas o diagramas: la torre de vision en Q8_0 permite procesar imagenes junto con texto en el mismo flujo image-text-to-text.
- Diagnostico de trazas y errores: la model card incluye un benchmark con un traceback a diagnosticar, lo que encaja con flujos de triaje de incidencias en produccion.
- Automatizacion de scripts de analisis de logs a partir de una especificacion, con tests unitarios como criterio de aceptacion.
- Despliegue en estaciones de trabajo con una unica RTX 3090 o similar para equipos que no tienen acceso a clusters.

## Benchmarks y rendimiento

La model card reporta comparativas entre el modelo base y el adaptado bajo pi, sobre tres tareas de codigo con tests y tres ejecuciones cada una.

| Metrica (9 ejecuciones) | Base UD-IQ4_XS | pi-adapted UD-IQ4_XS | Cambio |
|---|---:|---:|---:|
| Ejecuciones con todos los tests pasando | 9 / 9 | 9 / 9 | — |
| Llamadas a herramientas | 78 | 54 | −31% |
| Peticiones al servidor | 77 | 61 | −21% |
| Tokens de salida | 50.657 | 29.329 | −42% |
| Tokens de razonamiento | 30.778 | 13.022 | −58% |
| Otros tokens de salida | 19.879 | 16.307 | −18% |
| Tiempo total | 427 s | 245 s | −43% |

| Tarea | Llamadas a herramientas | Tokens de salida | Tiempo |
|---|---:|---:|---:|
| Encontrar y corregir dos bugs en un paquete pequeno | 8,7 → 6,3 | 5.196 → 2.574 | 47 s → 26 s |
| Anadir TTL por clave a un almacen clave-valor con formato de snapshot | 7,7 → 3,3 | 8.086 → 4.170 | 66 s → 32 s |
| Escribir un script de analisis de logs a partir de una especificacion | 9,7 → 8,3 | 3.604 → 3.033 | 30 s → 24 s |

| Carga de trabajo | Base UD-IQ4_XS | pi-adapted UD-IQ4_XS |
|---|---:|---:|
| Sesiones pi, todas las peticiones | 132,9 tok/s | 144,6 tok/s |
| Peticiones de menos de 150 tokens de salida | 162,3 tok/s | 162,3 tok/s |
| Peticiones de 150 a 600 tokens de salida | 141,7 tok/s | 137,1 tok/s |
| Peticiones de 600 tokens o mas | 129,7 tok/s | 145,4 tok/s |
| Borradores DFlash2 aceptados en sesiones pi | 53,5% | 57,2% |
| Benchmark general, 700 tokens por peticion | 134,2 tok/s | 136,6 tok/s / 132,5 tok/s |
| Borradores DFlash2 aceptados en el benchmark general | 44,9% | 46,6% / 43,8% |

La model card tambien cita los resultados del adaptador original en Terminal-Bench 2.1 y SWE-bench Pro: entre 22 y 33% menos llamadas a herramientas, alrededor de 40% menos tokens de salida, y una mejora de 44,2% a 56,9% en Terminal-Bench 2.1 con limite de una hora por tarea.

| Contexto | Prefill | Tiempo | Decodificacion a esa profundidad |
|---|---:|---:|---:|
| 150.000 tokens | 2.490 y 2.583 tok/s | 60 s | 118–133 tok/s |
| 300.000 tokens | 1.898 y 1.924 tok/s | 158 s | 86–95 tok/s |
| 399.470 tokens | 1.649 y 1.641 tok/s | 243 s | 64 tok/s |

## Requisitos de hardware

- GPU objetivo declarada: 24 GB de VRAM, probada en una NVIDIA RTX 3090.
- Perfil de servicio de 262.144 tokens de contexto con cache KV RK8V4, vision residente en GPU, expertos en GPU y DFlash2 con `--draft-min-p 0.5`: deja 1,89 GiB libres en la tarjeta.
- Perfil de 400.000 tokens: 5.402 MiB de claves y valores RK8V4 y 224 MiB libres en la RTX 3090. Un prompt de 403.390 tokens se rechaza de inmediato.
- Tamano del repositorio: 17,2 GB, coherente con el empaquetado de pesos de texto, vision y drafters en un unico fichero.
- Runtime: NInfer-all release `2026-11-30.3`, con la libreria `ninfer`.
- Harness de referencia: pi 1.8.0 con API `openai-completions` y nivel de pensamiento "high".
- Throughput medido en sesiones pi: 144,6 tok/s de media, con 145,4 tok/s en peticiones de 600 tokens o mas.
- No se dispone de datos sobre otros backends de despliegue (vLLM, llama.cpp, Ollama, TGI) en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted UD-IQ4_XS NInfer v3 | no disponible | 262.144 (hasta 400.000) | 144,6 tok/s en sesiones pi; 31% menos llamadas a herramientas que el base | Apache 2.0 | Hugging Face, formato NInfer |
| Inkling-2-Mini-pi-adapted (base UD-IQ4_XS) | no disponible | 262.144 | 132,9 tok/s en sesiones pi; 78 llamadas a herramientas en el benchmark | Apache 2.0 | Hugging Face |
| Inkling 2 Mini (modelo original) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La informacion proporcionada solo permite comparar con el modelo base y su variante sin adaptador. No se dispone de datos de otros modelos de la misma categoria para una comparativa mas amplia.

## Limitaciones y advertencias

- El adaptador puede fusionar pasos que la tarea pide mantener separados: en una partida de ajedrez por CLI encadeno simulacion y movimiento en una sola llamada de shell en 22 de 24 movimientos, jugando antes de poder leer la comprobacion. En otra sesion con el mismo brief mantuvo los pasos separados en los 196 movimientos, lo que indica variabilidad entre sesiones.
- El ahorro de tokens proviene en gran parte de razonar menos (58% menos tokens de razonamiento), lo que puede afectar a tareas que requieren deliberacion extensa.
- La model card no documenta sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos.
- Las mediciones se realizaron con un unico perfil de servicio (RTX 3090, NInfer, pi 1.8.0, temperatura 1.0, una peticion activa); el rendimiento en otros entornos puede diferir.
- El formato NInfer v3 y la libreria `ninfer` limitan la portabilidad a otros runtimes sin conversion previa.
- El repositorio tiene 12 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del adaptador original antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DAXZEIT/Inkling-2-Mini-pi-adapted-UD-IQ4_XS-NInfer-v3
- Modelo base (adaptador pi): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Harness pi: https://github.com/earendil-works/pi
