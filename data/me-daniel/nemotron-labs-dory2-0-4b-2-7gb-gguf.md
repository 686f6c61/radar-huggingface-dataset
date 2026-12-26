# Me-Daniel/Nemotron-Labs-Dory2.0-4B-2.7GB-GGUF

## Resumen
Dory2.0 4B es un modelo de razonamiento de tamano pequeno (4.116.202.816 parametros) desarrollado por NVIDIA Labs, orientado a matematicas, generacion de codigo y uso de herramientas. Su rasgo diferencial es que se trata de un modelo con capas "en bucle" (looped): el usuario elige cuantas veces se ejecutan las capas intermedias por paso, de modo que puede intercambiar velocidad por capacidad de computo sin cambiar de pesos.

Esta ficha documenta la cuantizacion GGUF publicada por Me-Daniel, pensada para equipos con poca memoria. El archivo principal de 2.7 GB (Q4_K_M) esta disenado para tarjetas graficas de 4 GB y Macs de 8 GB; existe tambien un Q5_K_M de 3.0 GB para equipos con mas margen. El autor afirma que el Q4_K_M de 2.7 GB queda un 71% mas cerca de los pesos originales que un Q4_K_M estandar del mismo tamano (deriva de 0.0036 frente a 0.0124).

El modelo es relevante ahora porque permite ejecutar un modelo razonador con soporte de tool calling en hardware de consumo, algo que hasta hace poco requeria GPUs de centro de datos. La licencia es OpenMDW 1.1, idioma soportado solo ingles segun los metadatos, y la ejecucion depende de una rama de desarrollo de llama.cpp dado que el soporte para la arquitectura Dory no esta todavia en una release oficial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas repetibles en bucle (looped model); configurable entre 1 y 4 pasadas (dory2.num_loops) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Configurable; probado a 8K y 32K tokens (8K en 4 GB de VRAM, 32K en equipos con mas memoria) |
| Tipos de cuantizacion | GGUF Q4_K_M (2.7 GB), Q5_K_M (3.0 GB); generadas con imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (license_name: openmdw-1.1) |
| Formato de pesos | GGUF (safetensors/BF16 en el modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16) |

## Arquitectura y entrenamiento
Dory2.0 4B emplea una arquitectura derivada de transformer en la que determinadas capas intermedias pueden recorrerse varias veces por token generado (looped layers). El numero de bucles es un parametro de inferencia: 1 bucle prioriza velocidad, 2 es la recomendacion por defecto de NVIDIA, y 3 o 4 incrementan la capacidad de computo efectiva para tareas complejas como agentes. Segun NVIDIA, la mayor parte de la mejora se concentra en el segundo bucle (por ejemplo, AIME25 pasa de 74.8 a 91.4 a 1 y 2 bucles).

El modelo dispone de modo "think" (razona antes de responder) que puede desactivarse mediante el chat template para respuestas rapidas. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La cuantizacion GGUF se ha generado con imatrix y se compara frente al Q4_K_M estandar producido por las herramientas de llama.cpp.

## Capacidades
- Generacion de texto en ingles con razonamiento multi-paso ("thinking mode" activable o desactivable).
- Razonamiento matematico y resolucion de problemas, evaluado en AIME25 y en pruebas propias de matematicas de hasta 8K tokens.
- Generacion de codigo y resolucion de tareas de programacion en entorno real (evaluado en SWE-bench Verified).
- Soporte de tool calling / function calling; evaluado en BFCL.
- Capacidad de agentes y ejecucion de tareas en terminal (evaluado en Terminal-Bench 2.1).
- Decodificacion configurable mediante el numero de bucles (1 a 4) para ajustar latencia frente a computo.
- No se reportan capacidades de vision, audio ni otros idiomas distintos del ingles.

## Casos de uso
- Asistente de razonamiento local en portatiles o equipos con 8 GB de RAM: ejecutar el Q4_K_M con 2 bucles permite razonamiento matematico en local sin GPU dedicada ni conexion de red.
- Agentes de codigo en estaciones de trabajo: con 4 bucles y contexto de 16K-32K, el modelo alcanza un 65.5% en SWE-bench Verified, suficiente para asistencia automatizada en tareas de reparacion de codigo moderadas.
- Automatizacion de llamadas a APIs: el soporte de tool calling (74.8% en BFCL) permite construir flujos donde el modelo decide que herramienta invocar y con que parametros.
- Atencion al cliente o asistente conversacional en ingles: con 8K de contexto y modo thinking desactivado, se obtienen respuestas rapidas (hasta 80 tokens/s con 1 bucle en Apple M5 Pro) apropiadas para atencion interactiva.
- Evaluacion de agentes en terminal: la puntuacion de 30.1-30.8 en Terminal-Bench 2.1 con 3-4 bucles sirve para prototipos de agentes que ejecutan comandos en un entorno controlado.
- Educacion y resolucion de problemas matematicos: el 94.5% en matematicas hasta 8K tokens lo hace util como tutor interactivo para problemas de competicion.
- Despliegue en continuo de bajo coste: el modelo cabe en una RTX con 4-6 GB, lo que permite ejecutar un servicio de razonamiento o generacion de codigo en hardware modesto.

## Benchmarks y rendimiento
Resultados del modelo original con distinto numero de bucles (datos de NVIDIA recogidos en la model card):

| Benchmark | 1 bucle | 2 bucles | 3 bucles | 4 bucles |
|---|---:|---:|---:|---:|
| AIME25 (matematicas) | 74.8 | 91.4 | 93.2 | 94.6 |
| SWE-bench Verified (agente de codigo) | 47.1 | 61.5 | 64.1 | 65.5 |
| Terminal-Bench 2.1 | 14.5 | 25.8 | 30.8 | 30.1 |

Comparativa del Q4_K_M de 2.7 GB frente al modelo original (2 bucles, sin muestreo aleatorio):

| Prueba | Original | Q4_K_M 2.7 GB |
|---|---:|---:|
| Tool calls (BFCL) | 74.5% | 74.8% |
| Instrucciones exactas | 67.0% | 67.0% |
| Matematicas hasta 8K tokens | 94.5% | 94.5% |
| Matematicas hasta 4K tokens | 88.5% | 85.5% |
| Deriva (drift) frente al modelo original | — | 0.0036 (0.0124 en Q4_K_M estandar) |

Tareas resueltas con 2 bucles: 299 de 400 en tool calls frente a 298 del original; 134 de 200 en instrucciones exactas (igual que el original); 189 de 200 en matematicas (igual que el original). En una ronda anterior de matematicas con 4.096 tokens de margen, el cuantizado obtuvo 171 frente a 177 del original.

## Requisitos de hardware
- VRAM estimada: 3.1 GB con Q4_K_M a 2 bucles y contexto 8K; 4.0 GB a 2 bucles y contexto 32K; 3.4 GB con Q5_K_M a 2 bucles y 8K; hasta 5.1 GB con Q5_K_M a 4 bucles y 32K. Ademas, unos 0.2 GB permanecen en RAM del sistema.
- GPU recomendadas: tarjetas con 4 GB para Q4_K_M (8K de contexto) y 6 GB o mas para Q5_K_M. No se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion proporcionada.
- Cabe en GPU de consumo: si, una tarjeta de 4 GB puede ejecutar Q4_K_M a 8K; una de 6 GB o mas puede ejecutar Q5_K_M. Tambien Macs de 8 GB (Q4_K_M) y de 16 GB o mas (Q5_K_M). Un Mac de 8 GB reserva unos 5.7 GB a la GPU.
- Opciones de despliegue: llama.cpp (llama-server), sobre la rama nemotron-academia del repositorio de shan18; no esta todavia en una release oficial (PR #32766). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: en Apple M5 Pro (48 GB) con Q4_K_M y 2 bucles, 874 tokens/s de lectura y 55 de escritura; con 4 bucles, 529 de lectura y 34 de escritura. Con Q5_K_M y 2 bucles, 871 de lectura y 49 de escritura. Con 1 bucle, hasta 80 tokens/s de escritura.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la informacion disponible. La unica referencia cuantitativa es el propio modelo original NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, que se usa como punto de partida en las tablas de benchmarks anteriores.

## Limitaciones y advertencias
- Soporte limitado a un solo idioma (ingles); no se garantiza calidad en castellano u otros idiomas.
- Alucinaciones: el modelo razona antes de responder y, segun la model card, tiende a "pensar mucho" en preguntas dificiles, lo que puede alargar la respuesta y, si el contexto es insuficiente (por ejemplo 4K), deteriorar los resultados matematicos (85.5% frente a 88.5% del original).
- En tareas que requieren varias llamadas a herramientas simultaneas, el modelo suele emitir solo una, tanto en el original como en el cuantizado.
- La arquitectura Dory no esta integrada en la release oficial de llama.cpp; se requiere una rama especifica, por lo que el formato de GGUF podria cambiar y obligar a reintentar la conversion.
- Rendimiento medido unicamente en Apple Mac en la model card; no hay datos verificados en GPU NVIDIA con la rama actual, y el autor anticipa que la memoria de CUDA puede ser algo mayor.
- Licencia OpenMDW 1.1: es necesario revisar el documento de licencia (openmdw.ai/license/1-1/) para confirmar condiciones de uso comercial; la licencia no es equivalente a Apache 2.0 ni MIT.
- Las puntuaciones de benchmarks corresponden al modelo original con pesos BF16, no al cuantizado, salvo los casos indicados como Q4_K_M.

## Enlaces
- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Me-Daniel/Nemotron-Labs-Dory2.0-4B-2.7GB-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Pull request de llama.cpp para soporte Dory: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de desarrollo de llama.cpp usada: https://github.com/shan18/llama.cpp (rama nemotron-academia)
