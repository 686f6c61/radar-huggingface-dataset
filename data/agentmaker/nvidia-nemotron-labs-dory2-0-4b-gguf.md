# AgentMaker/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Dory 2.0 4B es un modelo de lenguaje de 4.116.202.816 parametros (aproximadamente 4,1 mil millones) publicado por NVIDIA bajo el paraguas Nemotron Labs y distribuido en formato GGUF. Esta ficha concreta corresponde a la recreacion no oficial de AgentMaker, que ha cuantizado el GGUF BF16 original de NVIDIA a Q4_K_M y Q6_K sin reentrenamiento, sin matriz de importancia y sin pesos de terceros, con el objetivo de ejecutarlo en CPU sin GPU ni API alojada.

El aspecto diferencial del modelo es su arquitectura con repeticion de capas (looping): ejecuta 14 capas de entrada, repite 24 capas intermedias un numero configurable de veces y termina con 14 capas de salida. El numero de bucles (`dory2.num_loops`) modifica el coste computacional por token sin cambiar los pesos, de modo que el usuario puede intercambiar velocidad por capacidad de computo en tiempo de ejecucion. Con dos bucles, el runtime ejecuta 76 capas por token; los ficheros vienen por defecto a cuatro bucles.

La relevancia practica reside en que demuestra inferencia de un modelo de 4B en CPU con cuantizaciones agresivas (2,69 GB para Q4_K_M y 3,39 GB para Q6_K) a velocidades utilizables en portatiles y escritorios, aunque requiere un runtime con soporte explicito de `dory2`, no basta con soporte GGUF generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con repeticion de capas: 14 capas de entrada, 24 capas intermedias repetidas un numero configurable de bucles, 14 capas de salida |
| Parametros totales | 4.116.202.816 (datos del Hub para los pesos) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible en la model card; las pruebas se realizaron con 4.096 tokens de contexto |
| Tipos de cuantizacion | Q4_K_M y Q6_K (GGUF); el modelo base de referencia esta en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`), etiquetada como `other` en el Hub |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con un bloque de capas repetido: 14 capas iniciales, un nucleo de 24 capas que se aplica tantas veces como indique el parametro `dory2.num_loops`, y 14 capas finales. Con dos bucles el modelo ejecuta 76 capas por token (14 + 24 + 24 + 14) y con un bucle ejecuta 52. Los pesos no cambian entre configuraciones; solo lo hace la profundidad efectiva y, por tanto, la latencia y la velocidad de generacion. Las pruebas reportadas usan caches KV separadas por bucle.

No se ha publicado informacion sobre el dataset de entrenamiento, numero de tokens, composicion del corpus ni sobre procesos de alineacion como RLHF, DPO o RL. Los autores de esta cuantizacion tampoco aportan datos de entrenamiento: parten del GGUF BF16 de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF` y aplican cuantizacion directa. Las unicas cifras de calidad facilitadas son mediciones de perplejidad y divergencia KL frente a BF16 sobre un texto en ingles (vease la seccion de benchmarks). No se documentan innovaciones de entrenamiento como decodificacion especulativa o atencion linear.

## Capacidades

- Generacion de texto conversacional: la etiqueta del pipeline es `text-generation` y el modelo aparece marcado como `conversational`.
- Modelo base para cuantizacion: los ficheros GGUF permiten ejecutar el modelo en CPU via llama.cpp.
- Control de profundidad efectiva en tiempo de ejecucion mediante `dory2.num_loops`, lo que permite ajustar coste computacional por token.
- Ejecucion local sin GPU y sin API alojada, con huella de memoria entre 2,74 GiB y 4,29 GiB segun configuracion.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el modelo declara unicamente ingles.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil: con Q4_K_M a dos bucles se obtienen 8,11 tokens/s y 3,95 GiB de pico en un Core i7-1165G7, lo que permite mantener una conversacion interactiva sin GPU ni conexion externa.
- Procesamiento de texto en entornos air-gapped: al ejecutarse integramente en CPU con llama.cpp, encaja en maquinas sin acelerador y sin salida a red, con la unica dependencia de un binario compilado con soporte `dory2`.
- Resumen y generacion de texto en escritorio Linux: en un Ryzen 7 5800X con Q4_K_M a dos bucles se miden 41,63 tokens/s de prompt y 9,14 tokens/s de generacion con 4,13 GiB de RSS, adecuado para procesar lotes moderados de documentos en ingles.
- Ajuste de coste por latencia en produccion de bajo presupuesto: reducir `dory2.num_loops` de cuatro a uno reduce el trabajo por token (de 114 a 52 capas) y eleva la generacion de 3,79 a 9,12 tokens/s en el portatil de pruebas, util cuando la latencia importa mas que la profundidad del modelo.
- Evaluacion e investigacion de arquitecturas con repeticion de capas: el parametro de bucles permite estudiar el efecto de la profundidad efectiva sin reentrenar, comparando calidad (perplejidad, KL) y coste en la misma familia de pesos.
- Banco de pruebas de cuantizacion y memoria: las cifras reportadas de divergencia KL (0,060765 para Q4_K_M y 0,009242 para Q6_K frente a BF16) sirven como caso de estudio para medir el impacto de la cuantizacion en modelos con capas repetidas.
- Despliegue con llama-server en CPU con memoria restringida: la combinacion de `--no-repack` con Q4_K_M a dos bucles reduce el pico de 4,13 a 2,94 GiB en el escritorio de pruebas, lo que permite encajar el modelo en maquinas de 4 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion facilitada es de calidad de cuantizacion, medida con `llama-perplexity` sobre los primeros 20 fragmentos de 1.024 tokens de *Alice's Adventures in Wonderland* (Project Gutenberg), con ocho hilos de CPU, dos bucles y cache `per_loop`:

| Pesos | Perplejidad | Divergencia KL media frente a BF16 |
|---|---:|---:|
| NVIDIA BF16 | 8,3392 | Referencia |
| Q6_K | 8,2962 | 0,009242 |
| Q4_K_M | 8,4687 | 0,060765 |

La referencia con logits guardados midio 8,337595. El autor advierte que la perplejidad ligeramente menor de Q6_K en este pasaje no implica superioridad general sobre BF16, y que se trata de una sola muestra de prosa en ingles, no de un benchmark de codigo o razonamiento.

Rendimiento en CPU, con cuatro hilos, un slot, 4.096 tokens de contexto y medianas de tres peticiones (128 tokens de entrada sin cache, 64 tokens de salida greedy):

| Equipo | Cuantizacion | Bucles | Prompt (tok/s) | Generacion (tok/s) | Memoria pico |
|---|---|---:|---:|---:|---:|
| Intel Core i7-1165G7 (Windows) | Q4_K_M | 1 | 28,49 | 9,12 | 3,85 GiB |
| Intel Core i7-1165G7 (Windows) | Q6_K | 1 | 20,51 | 7,66 | 3,20 GiB |
| Intel Core i7-1165G7 (Windows) | Q4_K_M | 2 | 24,68 | 8,11 | 3,95 GiB |
| Intel Core i7-1165G7 (Windows) | Q6_K | 2 | 11,40 | 5,78 | 3,29 GiB |
| Intel Core i7-1165G7 (Windows) | Q4_K_M | 4 | 11,98 | 3,79 | 4,09 GiB |
| Intel Core i7-1165G7 (Windows) | Q6_K | 4 | 8,94 | 3,26 | 3,44 GiB |
| AMD Ryzen 7 5800X (Fedora 45) | Q4_K_M | 1 | 58,43 | 12,76 | 4,05 GiB |
| AMD Ryzen 7 5800X (Fedora 45) | Q6_K | 1 | 61,44 | 10,64 | 3,50 GiB |
| AMD Ryzen 7 5800X (Fedora 45) | Q4_K_M | 2 | 41,63 | 9,14 | 4,13 GiB |
| AMD Ryzen 7 5800X (Fedora 45) | Q6_K | 2 | 42,07 | 7,48 | 3,57 GiB |
| AMD Ryzen 7 5800X (Fedora 45) | Q4_K_M | 4 | 24,54 | 5,73 | 4,29 GiB |
| AMD Ryzen 7 5800X (Fedora 45) | Q6_K | 4 | 25,46 | 4,67 | 3,73 GiB |

Mediciones adicionales reportadas: en Intel, con `--no-repack` y Q4_K_M a dos bucles, la memoria pico baja de 3,95 a 2,74 GiB a costa de caer a 14,60 tok/s de prompt y 6,28 tok/s de generacion. En AMD, la misma bandera reduce el RSS de 4,13 a 2,94 GiB con 45,59 tok/s de prompt y 9,10 tok/s de generacion. En el portatil, la generacion de Q6_K a dos bucles oscilo entre 3,75 y 6,28 tok/s entre pruebas, sin causa medida.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma directa; el modelo esta pensado para ejecucion en CPU. La memoria de trabajo pico medida es de 2,74 GiB a 4,29 GiB segun cuantizacion, bucles y bandera de repacking.
- GPU recomendadas: no disponibles en la informacion proporcionada; las pruebas son exclusivamente en CPU.
- Cabe en GPU consumer: no disponible; no se documenta ejecucion en GPU. El modelo entra en un portatil con 16 GB de RAM y en equipos de escritorio con 4 GB de memoria disponible para el proceso.
- Opciones de despliegue: llama.cpp con soporte `dory2`. La model card indica compilar el fork `shan18/llama.cpp`, rama `nemotron-academia`, en el commit `957aeb2e512bf105175ef5992d61d4e1842c9755`, o consultar el PR upstream #32766 de `ggml-org/llama.cpp`. No se mencionan vLLM, Ollama ni TGI.
- Compilacion en Windows: MSVC 19.50.35727.0, Ninja y CMake 4.5.1 en release con `GGML_NATIVE=ON`, usando shell de desarrollador x64 de Visual Studio.
- Latencia y throughput estimados: 9,12 tokens/s de generacion y 28,49 tokens/s de prompt en Core i7-1165G7 con Q4_K_M a un bucle; 12,76 tokens/s de generacion y 58,43 tokens/s de prompt en Ryzen 7 5800X en la misma configuracion.

## Comparativa con modelos similares

No se dispone de datos publicados comparables en la informacion proporcionada para modelos de la misma categoria con arquitectura de capas repetidas. La unica comparacion disponible es interna, entre cuantizaciones del propio modelo y el BF16 de referencia:

| Variante | Tamano | Perplejidad | KL frente a BF16 | Generacion (i7-1165G7, 2 bucles) |
|---|---:|---:|---:|---:|
| NVIDIA BF16 | no disponible | 8,3392 | Referencia | no disponible |
| Q6_K | 3,39 GB | 8,2962 | 0,009242 | 5,78 tok/s |
| Q4_K_M | 2,69 GB | 8,4687 | 0,060765 | 8,11 tok/s |

## Limitaciones y advertencias

- Requisito de runtime no estandar: el modelo no funciona en cualquier build de llama.cpp; hace falta una compilacion con soporte explicito de `dory2`. El soporte de GGUF generico es insuficiente.
- Cuantizacion no oficial: estas build las ha realizado AgentMaker, no NVIDIA, y no han pasado por entrenamiento adicional, matriz de importancia ni pesos de terceros.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion ni de fidelidad factual; no hay datos para acotarlo.
- Idiomas: el modelo declara unicamente ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Licencia: OpenMDW 1.1. Se debe consultar el texto completo en https://openmdw.ai/license/1-1/ antes de uso comercial, porque las condiciones de redistribucion y uso no se resumen en la model card.
- Rendimiento en contexto largo: las mediciones usan peticiones cortas (128 tokens de entrada y 64 de salida con 4.096 tokens de contexto); no se ha medido el comportamiento en ventanas completas ni el tiempo hasta una respuesta correcta.
- Variabilidad no explicada: la generacion de Q6_K a dos bucles en el portatil oscilo entre 3,75 y 6,28 tokens/s sin causa medida.
- Memoria inconsistente entre equipos: en el Ryzen 7 5800X el fichero mas pequeno (Q4_K_M) alcanzo un pico mayor que el Q6_K por un buffer de repacking de 1.231,84 MiB; desactivarlo reduce el pico pero penaliza el rendimiento.
- El perfil por defecto de los ficheros es de cuatro bucles, la configuracion mas lenta de las medidas; hay que seleccionar explicitamente dos o un bucle en el arranque.
- Contexto maximo: no se publica la longitud de contexto soportada; el valor de 4.096 tokens corresponde solo a la configuracion del benchmark.

## Enlaces

- https://huggingface.co/AgentMaker/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/tree/a08b6fd522cfca5b2a5d63cb075073da944125c9
- https://github.com/shan18/llama.cpp/tree/957aeb2e512bf105175ef5992d61d4e1842c9755
- https://github.com/ggml-org/llama.cpp/pull/32766
- https://huggingface.co/AgentMaker/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/resolve/main/Dory2.0-4B-Q6_K.gguf?download=true
- https://huggingface.co/AgentMaker/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/resolve/main/Dory2.0-4B-Q4_K_M.gguf?download=true
- https://www.gutenberg.org/cache/epub/11/pg11.txt
- https://openmdw.ai/license/1-1/
