# DAXZEIT/Inkling-2-Mini-pi-adapted-UD-IQ4_XS-NInfer-v3

## Resumen

Inkling 2 Mini pi-adapted UD-IQ4_XS NInfer v3 es una cuantizacion del adaptador pi de harness-hub sobre el modelo base Inkling 2 Mini de Thinking Machines, empaquetada por DAXZEIT en el formato propietario NInfer v3. El resultado fusiona el adaptador dentro del modelo base y combina pesos de texto en UD-IQ4_XS con las 96 matrices de atencion adaptadas en Q8_0, la torre de vision tambien en Q8_0 y los dos drafters de decodificacion especulativa (DSpark y DFlash2) en un unico fichero de 17,2 GB.

El modelo esta disenado para un proposito muy concreto: servir como agente de codificacion bajo el harness pi en GPUs de 24 GB. Segun la model card, en una RTX 3090 mantiene una ventana de contexto de 262.144 tokens con cache KV RK8V4, vision residente en GPU y decodificacion especulativa DFlash2, dejando 1,89 GiB libres y decodificando a 145 tok/s dentro de sesiones pi. La adaptacion reduce el numero de llamadas a herramientas y de tokens de razonamiento frente al modelo base.

La relevancia de esta ficha es doble: por un lado documenta un artefacto de inferencia de nicho (formato NInfer, no estandar en el ecosistema), y por otro ilustra el patron de adaptadores que optimizan el comportamiento agentico (menos pasos, menos tokens de pensamiento) a costa de perder robustez en tareas que requieren leer resultados intermedios antes de actuar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y lazo (looped-transformer), con torre de vision y decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (perfil de servicio medido) |
| Tipos de cuantizacion | UD-IQ4_XS (texto), Q8_0 (96 matrices de atencion adaptadas y torre de vision); cache KV RK8V4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (fichero unico `.ninfer`, 17,2 GB) |
| Modelo base | harness-hub/Inkling-2-Mini-pi-adapted |
| Modelo original | thinkingmachines/Inkling-2-Mini |
| Runtime | NInfer-all (release 2026-11-30.3 o posterior) |
| Drafters incluidos | DSpark y DFlash2 |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura de mezcla de expertos con componentes de transformer en lazo (looped-transformer), segun las etiquetas del repositorio. Sobre esa base, harness-hub entreno un adaptador pi orientado a sesiones de agente de codificacion con nivel de pensamiento alto, y DAXZEIT fusiono dicho adaptador en los pesos y lo cuantizo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal del artefacto es el empaquetado: un unico fichero NInfer v3 que contiene pesos de texto UD-IQ4_XS, las 96 matrices de atencion adaptadas en Q8_0 (preservando la precision donde el adaptador modifica el comportamiento), la torre de vision en Q8_0 y ambos drafters de decodificacion especulativa. El runtime aplica cache KV con formato RK8V4 (claves a 8 bits, valores a 4 bits) y residencia de expertos en GPU, lo que permite sostener 262.144 tokens de contexto en 24 GB. La decodificacion especulativa con DFlash2 alcanza una tasa de aceptacion de borradores del 57,2% en sesiones pi y del 46,6% en banco general.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (nivel `high` en el harness pi).
- Generacion y modificacion de codigo en tareas de agente, incluyendo lectura de repositorios y ejecucion de tests.
- Tool calling y function calling a traves de la API `openai-completions`.
- Razonamiento multi-paso y comportamiento agentico bajo el harness pi.
- Vision: pipeline `image-text-to-text` con torre de vision residente en GPU.
- Decodificacion especulativa integrada mediante los drafters DSpark y DFlash2.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Reparacion de bugs en paquetes pequenos: el modelo localiza y corrige fallos partiendo de una suite de tests fallida, con un coste medido de 6,3 llamadas a herramientas y 2.574 tokens de salida por tarea en la RTX 3090 de referencia.
- Implementacion de funcionalidades con snapshot de formato: anadir TTL por clave a un almacen clave-valor, incluyendo la serializacion, en 3,3 llamadas y 4.170 tokens de salida.
- Generacion de scripts de analisis a partir de especificacion: escribir un script de analisis de logs en 8,3 llamadas y 3.033 tokens, adecuado para tareas de codificacion acotadas con criterio de exito claro.
- Agente de codificacion en estacion de trabajo con GPU de 24 GB: desplegado con NInfer-all en una RTX 3090, sirve sesiones pi con prompts de 35.000 a 50.000 tokens a 145 tok/s.
- Procesamiento de imagenes junto a codigo: la torre de vision permite pasar capturas de pantalla, diagramas o trazas visuales al agente en el mismo contexto de 262.144 tokens.
- Evaluacion de adaptadores agenticos: util como referencia para medir el ahorro en llamadas a herramientas y tokens de razonamiento frente al modelo base en pipelines de investigacion.
- Automatizacion de tareas con contexto largo: analisis de repositorios completos o trazas extensas que requieren decenas de miles de tokens de entrada sin truncar.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX 3090 de 24 GB con NInfer-all `2026-11-30.3`, harness pi 1.8.0, temperatura 1,0 y una peticion activa. Tres tareas de codificacion con tests unitarios, tres ejecuciones cada una.

| Metrica (9 ejecuciones) | Base UD-IQ4_XS | pi-adapted UD-IQ4_XS | Cambio |
|---|---:|---:|---:|
| Ejecuciones con todos los tests en verde | 9 / 9 | 9 / 9 | — |
| Llamadas a herramientas | 78 | 54 | −31% |
| Peticiones al servidor | 77 | 61 | −21% |
| Tokens de salida | 50.657 | 29.329 | −42% |
| — tokens de razonamiento | 30.778 | 13.022 | −58% |
| — otros tokens de salida | 19.879 | 16.307 | −18% |
| Tiempo total | 427 s | 245 s | −43% |

| Tarea | Llamadas (base → adaptado) | Tokens de salida | Tiempo |
|---|---:|---:|---:|
| Localizar y corregir dos bugs | 8,7 → 6,3 | 5.196 → 2.574 | 47 s → 26 s |
| TTL por clave con snapshot | 7,7 → 3,3 | 8.086 → 4.170 | 66 s → 32 s |
| Script de analisis de logs | 9,7 → 8,3 | 3.604 → 3.033 | 30 s → 24 s |

| Rendimiento de decodificacion | Base | pi-adapted |
|---|---:|---:|
| Sesiones pi, todas las peticiones | 132,9 tok/s | 144,6 tok/s |
| Peticiones de menos de 150 tokens | 162,3 tok/s | 162,3 tok/s |
| Peticiones de 150 a 600 tokens | 141,7 tok/s | 137,1 tok/s |
| Peticiones de 600 tokens o mas | 129,7 tok/s | 145,4 tok/s |
| Borradores DFlash2 aceptados (sesiones pi) | 53,5% | 57,2% |
| Banco general, 700 tokens por peticion | 134,2 tok/s | 136,6 / 132,5 tok/s |
| Borradores DFlash2 aceptados (banco general) | 44,9% | 46,6% / 43,8% |

La model card cita ademas cifras del adaptador original en Terminal-Bench 2.1 y SWE-bench Pro: 22–33% menos llamadas a herramientas, aproximadamente 40% menos tokens de salida y una mejora de 44,2% a 56,9% en Terminal-Bench 2.1 con limite de una hora por tarea. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: perfil medido en RTX 3090 de 24 GB con 15,6 GiB de pesos, 3.687 MiB de claves y valores RK8V4 para 262.144 tokens, 1.287 MiB de workspace, 147 MiB para el anillo y workspace de DFlash2 y 1,89 GiB libres.
- GPU recomendadas: RTX 3090 (24 GB) es la referencia medida; cualquier GPU con 24 GB o mas deberia poder ejecutar el mismo perfil, aunque no se han publicado medidas en otras.
- GPU de consumo: si cabe en tarjetas de 24 GB (RTX 3090, RTX 4090). No hay datos para tarjetas de 16 GB o menos.
- Despliegue: exclusivamente mediante NInfer-all (release `2026-11-24.7` o posterior), con el comando `ninfer-serve`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI al tratarse de un formato `.ninfer` propietario.
- Latencia y throughput: 145 tok/s en sesiones pi y 136,6 tok/s en banco general de 700 tokens, ambos medidos en RTX 3090 con una peticion activa.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para este artefacto ni para sus alternativas directas en la informacion proporcionada. La comparacion disponible es interna, frente al mismo artefacto sin adaptador.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento agentico |
|---|---|---|---|---|---|
| Inkling 2 Mini pi-adapted UD-IQ4_XS (este) | no disponible | 262.144 | Apache 2.0 | NInfer v3 | 54 llamadas, 29.329 tokens de salida en 245 s (9 ejecuciones) |
| Inkling 2 Mini base UD-IQ4_XS | no disponible | 262.144 | Apache 2.0 | NInfer | 78 llamadas, 50.657 tokens de salida en 427 s (9 ejecuciones) |
| harness-hub/Inkling-2-Mini-pi-adapted (adaptador sin cuantizar) | no disponible | no disponible | no disponible | safetensors (presumible) | Cifras de Terminal-Bench 2.1 y SWE-bench Pro citadas en su card |

## Limitaciones y advertencias

- El adaptador pi prioriza la economia de pasos sobre la verificacion intermedia. En una partida de ajedrez por CLI, encadeno simulacion y jugada en una sola llamada de shell en 22 de 24 movimientos, jugo antes de leer el resultado y perdio en 24 movimientos; el modelo base mantuvo los pasos separados y aguanto 44. Para tareas de tipo comprobar-y-actuar, el artefacto base es mas seguro.
- La reduccion del 58% en tokens de razonamiento implica menos deliberacion interna; puede degradar tareas que se benefician de un analisis extenso.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Dependencia total del runtime NInfer-all: no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita el despliegue en infraestructura estandar.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de las cifras del autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador de origen deberian verificarse por separado antes de produccion.
- El perfil medido asume una sola peticion activa; el throughput con concurrencia no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DAXZEIT/Inkling-2-Mini-pi-adapted-UD-IQ4_XS-NInfer-v3
- Modelo base con adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime NInfer-all (releases): https://github.com/iamwavecut/ninfer-all/releases/latest
- Harness pi: https://github.com/earendil-works/pi
