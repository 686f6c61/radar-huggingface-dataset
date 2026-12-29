# flintglass/Inkling-2-Mini-PrismC-GGUF

## Resumen

Inkling-2-Mini-PrismC-GGUF es la distribucion en formato GGUF (cuantizacion Q4_K_M) del modelo flintglass/Inkling-2-Mini-PrismC, un ajuste fino del modelo base thinkingmachines/Inkling-2-Mini especializado en programacion de sistemas en ISO C17. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0. Su proposito es generar codigo C17 que compile sin avisos con GCC en modo estricto (`-std=c17 -O2 -Wall -Wextra -Werror -Wshadow`) y pase comprobaciones en tiempo de ejecucion con UBSan.

El modelo base tiene 26.070.385.152 parametros segun los metadatos del Hub y arquitectura MoE con aproximadamente 3.000 millones de parametros activos (indicado como "26B-A3B MoE" en la model card). El ajuste se realizo sobre el corpus sintetico flintglass/PrismC-Hard-Corpus, donde cada solucion se compila y ejecuta con GCC real, y se selecciono el checkpoint con criterio estricto de validacion (`best_epoch=2`).

Es relevante porque la model card reporta una mejora de 44,41 puntos en Pass@1 sobre el modelo base en pruebas adversariales ocultas (de 0,64% a 45,05%) y una tasa de compilacion sin avisos del 84,4% frente al 1,0% del base, con una reduccion del 39,2% en tokens de salida promedio. El artefacto GGUF de 16,28 GB permite ejecutarlo con llama.cpp u Ollama sin necesidad de infraestructura de servidor dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (26B-A3B, segun la model card); arquitectura interna del transformer no detallada |
| Parametros totales | 26.070.385.152 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones ("A3B") |
| Longitud de contexto | No disponible (el ejemplo de quickstart usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo) |
| Idiomas soportados | No disponible (la ficha indica "conversational") |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Inkling-2-Mini-PrismC-Q4_K_M.gguf`, 16,28 GB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de 26B parametros totales y unos 3B activos, derivada de thinkingmachines/Inkling-2-Mini. La model card no detalla la arquitectura interna del transformer, el numero de capas, cabezas de atencion ni la configuracion exacta del router de expertos. El ajuste fino se hizo mediante PEFT LoRA, cuyo adaptador se publica por separado en flintglass/Inkling-2-Mini-PrismC.

El entrenamiento se realizo unicamente sobre el corpus sintetico flintglass/PrismC-Hard-Corpus, generado con google/gemma-4-26b-a4b-it (Apache-2.0) y verificado en vivo con GCC C17 en modo `-Werror` y UBSan, con `-lm` para enlazar la libreria matematica. La evaluacion se efectua en visible y en tests unitarios adversariales ocultos, con seleccion de checkpoint estricta solo por validacion (`best_epoch=2`). No se indican el numero de tokens de entrenamiento, la composicion exacta del dataset (salvo que contiene cabeceras de biblioteca estandar de C17 y algoritmos autonomos) ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de codigo ISO C17 conforme, con enfasis en cumplir `-Werror` y UBSan en GCC
- Compilacion sin avisos: 84,4% de tasa en el conjunto de evaluacion `hard_test` (n=313)
- Resolucion de tareas de tests unitarios visibles (76,4%) y ocultos adversariales (45,1%)
- Programacion de sistemas: cabeceras de biblioteca estandar, algoritmos y utilitarios en C autonomo
- Destacada eficiencia de tokens: promedio de 1093,3 tokens de salida por solucion, un 39,2% menos que el base
- Conversacion multi-turno (etiqueta "conversational" en el Hub)
- Compatible con endpoints y con el ecosistema llama.cpp / Ollama
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido

## Casos de uso

- Desarrollo de utilidades y algoritmos en C17: el modelo genera soluciones que pasan compilacion estricta con `-Werror` y UBSan, por lo que es adecuado para integrarlo en pipelines de revision sobre codigo C de sistemas.
- Generacion de tests y correccion de errores en C: con su tasa de exito del 76,4% en pruebas visibles y longitud media de salida de 1093 tokens, puede redactar tests unitarios y corregir avisos de compilacion en bucles CI.
- Prototipado rapido de algoritmos autocontenidos: implementacion de estructuras de datos, parsers o rutinas matematicas que solo dependan de la biblioteca estandar de C17 y `libm`.
- Tutorizacion tecnica en C17: explicacion de patrones y resolución de dudas sobre compilacion con GCC y UBSan, orientada a desarrolladores de sistemas.
- Automatizacion en entornos locales: mediante llama.cpp u Ollama puede desplegarse en estaciones de trabajo con una GPU de consumo, sin conexion a servicios en la nube.
- Evaluacion comparativa de generacion de codigo C: sirve como referencia para comparar modelos en tareas de compilacion estricta, con metricas publicadas de Pass@1.
- Rellenado de funciones aisladas en refactorizaciones: el modelo es especialista en fragmentos de una unidad de traduccion, por lo que encaja en tareas de completado acotadas y verificables con compiler.

## Benchmarks y rendimiento

Evaluacion `hard_test` (n=313, mismo conjunto base y ajustado), con GCC C17 `-Werror` y UBSan:

| Modelo | Pass@1 C17 | Compilacion sin avisos | Tests visibles | Tests ocultos | Tokens de salida |
|---|---:|---:|---:|---:|---:|
| Inkling-2-Mini-PrismC (26B-A3B MoE) | 45,05% | 84,4% | 76,4% | 45,1% | 1093,3 |
| Gemma-4-31B-IT | 43,13% | 78,0% | 73,8% | 43,1% | 1310,6 |
| DeepSeek-V3.2 | 37,06% | 73,2% | 60,4% | 37,1% | 1117,7 |
| Qwen3.8-27B | 24,28% | 50,2% | 43,5% | 24,3% | 1600,4 |
| GPT-OSS-120B | 17,57% | 26,2% | 26,8% | 17,6% | 1952,5 |
| Qwen3.6-35B-A3B | 14,06% | 34,8% | 26,5% | 14,1% | 1586,9 |
| Inkling-2-Mini base (sin ajustar) | 0,64% | 1,0% | 1,0% | 0,6% | 1798,3 |

Estos resultados provienen de la model card del autor y no han sido verificados de forma independiente. No se han publicado resultados de benchmarks en la informacion disponible para tareas generales (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,3 GB en disco para los pesos Q4_K_M; sumando cache KV, conviene reservar entre 17 y 20 GB de VRAM para una ventana de contexto de 8192 tokens.
- GPU recomendadas: modelos con 24 GB o mas de VRAM (RTX 3090, RTX 4090, A6000, L40S, A100, H100). En GPUs consumer, una RTX 4090 de 24 GB permite cargar el modelo con margen.
- ¿Cabe en consumer GPU?: si, en tarjetas de 24 GB (RTX 3090/4090). En GPUs de 16 GB habria que recurrir a cruce CPU/GPU (offload parcial) o a cuantizaciones menores que este repositorio no publica.
- Opciones de despliegue: llama.cpp (`llama-server -hf ...:Q4_K_M`), Ollama (`ollama run hf.co/...`), ademas de cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 C17 (`hard_test`) | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Inkling-2-Mini-PrismC | 26B-A3B MoE | 45,05% | No disponible | Apache-2.0 | GGUF Q4_K_M y LoRA |
| Gemma-4-31B-IT | 31B IT | 43,13% | No disponible | No indicada | No indicada |
| DeepSeek-V3.2 | No indicados | 37,06% | No disponible | No indicada | No indicada |
| Qwen3.8-27B | 27B | 24,28% | No disponible | No indicada | No indicada |
| Inkling-2-Mini base | 26B-A3B MoE | 0,64% | No disponible | Apache-2.0 (heredada) | No indicada |

En la misma tarea de compilacion estricta y tests ocultos, Inkling-2-Mini-PrismC supera en Pass@1 a Gemma-4-31B-IT y DeepSeek-V3.2 (los resultados son del propio autor). No hay datos disponibles sobre contexto, licencia ni modalidades de despliegue de los comparadores en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el dataset es sintetico y generado con Google/Gemma-4-26B-A4B-IT, por lo que puede heredar sesgos de ese generador.
- Riesgo de alucinacion: no se cuantifica. El modelo esta optimizado para C17 y puede producir codigo plausible pero incorrecto fuera de ese ambito.
- Limitacion de distribucion: la evaluacion solo cubre cabeceras de la biblioteca estandar de C17 y algoritmos autocontenidos. Sistemas de construccion multifichro, sockets POSIX y bibliotecas de terceros quedan fuera del alcance evaluado y su rendimiento ahi es desconocido.
- Limitaciones de contexto e idioma: no se publican datos sobre la longitud de contexto efectiva ni sobre idiomas soportados.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base (Inkling-2-Mini) y del adaptador LoRA.
- Caveat de produccion: 45,05% de Pass@1 en tests ocultos implica que mas de la mitad de las soluciones no pasan la evaluacion adversaria; no es aconsejable usarlo como generador autonomo sin verificacion con compilador.
- Los resultados son solo del autor y no han sido reproducidos de forma independiente.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/flintglass/Inkling-2-Mini-PrismC-GGUF
- Adaptador LoRA: https://huggingface.co/flintglass/Inkling-2-Mini-PrismC
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus
