# Me-Daniel/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Dory2.0 4B es un modelo de razonamiento de pequeno tamano desarrollado por NVIDIA Labs, orientado a matematicas, generacion de codigo y uso de herramientas (tool calling). Esta ficha corresponde a la cuantizacion GGUF publicada por el usuario Me-Daniel a partir del checkpoint oficial en BF16 (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`), preparada para su ejecucion con llama.cpp en equipos de recursos limitados.

Su rasgo diferencial es que se trata de un modelo con capas en bucle (*looped*): el usuario decide cuantas veces se ejecutan las capas intermedias en cada paso de generacion (1, 2, 3 o 4 iteraciones), lo que permite intercambiar velocidad por capacidad de computo segun la dificultad de la tarea. Ademas, incorpora un modo de razonamiento interno que puede desactivarse para obtener respuestas rapidas.

La cuantizacion `Q4_K_M` (2,7 GB) se presenta como especialmente fiel al modelo original: segun la model card, su deriva (*drift*) es un 71 % menor que la de un `Q4_K_M` estandar del mismo tamano, con un rendimiento en tareas practicamente identico al del modelo en BF16. Esta pensada para tarjetas graficas de 4 GB de VRAM y Macs con 8 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas en bucle (*looped*), configurable entre 1 y 4 iteraciones de las capas intermedias |
| Parametros totales | 4.116.202.816 (aprox. 4,1 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (recomendado 8.192 en configuraciones ajustadas de VRAM; 16.384 para tareas dificiles) |
| Tipos de cuantizacion | GGUF: `Q4_K_M` (2,7 GB) y `Q5_K_M` (3,0 GB), generadas con imatrix |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 en safetensors |

## Arquitectura y entrenamiento

Dory2.0 4B emplea una arquitectura transformer con un mecanismo de *looping*: las capas intermedias pueden ejecutarse varias veces por cada paso de generacion, de modo que el modelo reutiliza computo adicional sin aumentar el numero de parametros. NVIDIA recomienda 2 iteraciones como configuracion inicial, 1 cuando prima la velocidad y 4 para tareas complejas como agentes. El modelo incluye un modo de razonamiento extenso (etiquetas think) que precede a la respuesta final y que puede desactivarse mediante `enable_thinking: false` en la plantilla de chat.

Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card del modelo base si documenta resultados en benchmarks de matematicas (AIME25) y de agentes (SWE-bench Verified, Terminal-Bench 2.1) para cada numero de iteraciones, lo que sugiere un entrenamiento orientado especificamente a razonamiento, codigo y uso de herramientas. El modelo GGUF se genero con llama.cpp usando imatrix, y su evaluacion mide tanto la tarea resuelta como la deriva respecto al original.

## Capacidades

- Generacion de texto y razonamiento paso a paso con modo de pensamiento activado (etiquetas think), desactivable para respuestas directas.
- Razonamiento matematico, con resultados destacados en AIME25 (74,8 a 94,6 segun el numero de iteraciones) y en problemas de matematicas de hasta 8K tokens.
- Generacion y edicion de codigo, con resultados medidos en SWE-bench Verified (47,1 a 65,5 segun las iteraciones).
- Tool calling y function calling (evaluado con BFCL: 299 de 400 tareas en la cuantizacion frente a 298 del original).
- Uso de agentes multi-paso, incluido control de terminal (Terminal-Bench 2.1: 14,5 a 30,8 segun las iteraciones).
- Cumplimiento de instrucciones exactas (134 de 200 prompts en la cuantizacion frente a 134 del original).
- Control de capacidad de computo via numero de bucles (1-4), ajustable en tiempo de ejecucion con `--override-kv "dory2.num_loops=int:N"`.
- Capacidad de contexto largo de hasta 32.768 tokens con plantilla Jinja (`--jinja`).
- Solo ingles: no se documenta soporte multilingue.

## Casos de uso

- Asistente de matematicas en local: util para resolver problemas escolares o universitarios en portatiles sin GPU dedicada potente, aprovechando el modo de pensamiento y 4 bucles para problemas dificiles (94,6 en AIME25 con 4 bucles).
- Agente de programacion en terminal: puede integrarse en un entorno de linea de comandos para tareas autonomas de edicion y ejecucion (30,1-30,8 en Terminal-Bench 2.1 con 3-4 bucles), recomendando `-c 16384` por los pensamientos largos.
- Chat de atencion al cliente con tool calling: 2,7 GB de peso permite desplegar sobre una GPU consumer de 4 GB o un Mac de 8 GB, gestionando conversaciones multi-turno con llamadas a herramientas via la plantilla Jinja y `--jinja`.
- Automatizacion de tareas con instrucciones estrictas: util en pipelines que requieren seguir formatos exactos (134 de 200 prompts correctos en la evaluacion), como generacion de informes estructurados o extraccion de campos.
- Generacion de codigo asistida en estaciones de trabajo con 6 GB o mas: usando `Q5_K_M` (3,0 GB) y 2 bucles, manteniendo buena calidad con lectura de 871 tokens/s y escritura de 49 tokens/s en M5 Pro.
- Docencia e investigacion de modelos en bucle: permite experimentar con el numero de iteraciones (1 a 4) en el mismo dispositivo para estudiar la relacion entre computo, latencia y calidad.
- Inferencia offline en equipos modestos: Mac de 8 GB con alrededor de 5,7 GB disponibles para GPU segun la model card, usando `Q4_K_M` y contexto 8K (3,1 GB con 2 bucles).

## Benchmarks y rendimiento

Resultados publicados en la model card, con dos bucles y sin muestreo aleatorio (tareas resueltas, cuantizacion `Q4_K_M` frente al original en BF16):

| Prueba | Original | `Q4_K_M` |
|---|---|---|
| Tool calls (BFCL, 400) | 298 | 299 |
| Instrucciones exactas (200) | 134 | 134 |
| Matematicas hasta 8K tokens (200) | 189 | 189 |
| Matematicas hasta 4K tokens (200) | 177 | 171 |
| Deriva (*drift*) | 0,0124 (Q4_K_M estandar) | 0,0036 (-71 %) |

Porcentajes de tareas resueltas detallados en la model card (dos bucles, sin muestreo aleatorio):

| Prueba | Original | `Q4_K_M` |
|---|---|---|
| Tool calls (porcentaje) | 74,5 % | 74,8 % |
| Instrucciones exactas | 67,0 % | 67,0 % |
| Matematicas hasta 8K tokens | 94,5 % | 94,5 % |
| Matematicas hasta 4K tokens | 88,5 % | 85,5 % |

NVIDIA reporta resultados del modelo original segun numero de bucles:

| Benchmark | 1 bucle | 2 bucles | 3 bucles | 4 bucles |
|---|---|---|---|---|
| Matematicas (AIME25) | 74,8 | 91,4 | 93,2 | 94,6 |
| Agente de codigo (SWE-bench Verified) | 47,1 | 61,5 | 64,1 | 65,5 |
| Agente de terminal (Terminal-Bench 2.1) | 14,5 | 25,8 | 30,8 | 30,1 |

## Requisitos de hardware

- VRAM estimada (medidas en Mac M5 Pro con 48 GB, incluyendo modelo, contexto y memoria de trabajo, una conversacion): `Q4_K_M` con 2 bucles ocupa 3,1 GB a 8K y 4,0 GB a 32K; `Q5_K_M` con 2 bucles ocupa 3,4 GB a 8K y 4,3 GB a 32K. Otros 0,2 GB permanecen en RAM convencional (calculos de la model card).
- GPU recomendadas: tarjeta de 4 GB con `Q4_K_M` y contexto 8K; 6 GB o mas con `Q5_K_M`. En CUDA puede requerirse algo mas de memoria que en Mac por el driver y la pantalla.
- Cabe en GPU consumer y Apple Silicon: Mac con 8 GB (`Q4_K_M`, unos 5,7 GB disponibles para GPU si macOS permite su uso habitual de dos tercios de la memoria) y Mac de 16 GB o mas (`Q5_K_M`).
- Opciones de despliegue: llama.cpp con la rama `nemotron-academia` del fork `shan18/llama.cpp` (la rama oficial aun no soporta Dory; existe el PR #32766), creando el servidor con `llama-server` y la plantilla `--jinja`. Despliegue e inferencia remota compatible con endpoints.
- Latencia y throughput medidos en M5 Pro: `Q4_K_M` con 2 bucles lee 874 tokens/s y escribe 55 tokens/s; con 4 bucles lee 529 y escribe 34. `Q5_K_M` con 2 bucles: 871 y 49; con 4 bucles: 533 y 30. Con 1 bucle `Q4_K_M` alcanza 80 tokens/s de escritura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Formato |
|---|---|---|---|---|---|
| Dory2.0 4B (`Q4_K_M`) | 4,1 B | 32K | AIME25 94,6 (original, 4 bucles); SWE-bench Verified 65,5 | OpenMDW 1.1 | GGUF / BF16 |
| Dory2.0 4B (`Q5_K_M`) | 4,1 B | 32K | No disponible (model card menciona que es algo mas fiel al original) | OpenMDW 1.1 | GGUF |
| Alternativas de misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de modelos comparables; la unica referencia interna es la comparacion frente a un `Q4_K_M` estandar de llama.cpp (deriva 0,0124 frente a 0,0036).

## Limitaciones y advertencias

- Soporte experimental en llama.cpp: la rama oficial no incluye Dory; hay que compilar el fork `nemotron-academia` (commit `c7a2009584dce855eb7dece379010e89f1ceb521`) o esperar al PR #32766. El formato del GGUF puede cambiar cuando se integre oficialmente.
- Idiomas: solo ingles; no es fiable para castellano sin evaluacion previa.
- Tool calling multiple: cuando una solicitud requiere varias llamadas a herramientas simultaneas, Dory tiende a emitir solo una. El modelo original presenta el mismo comportamiento segun la model card.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la model card no aporta tasas de alucinacion.
- Caida en matematicas con contexto limitado: con 4K tokens de margen el modelo pasa de 177 a 171 casos (88,5 % a 85,5 %); se recomienda `-c 16384` para tareas dificiles por la tendencia a pensamientos largos.
- Rendimiento en GPU no medido: la model card declara explicitamente que todas las mediciones se hicieron en Mac; en CUDA la memoria puede ser mayor.
- Licencia OpenMDW 1.1: se debe verificar en https://openmdw.ai/license/1-1/ las condiciones exactas de uso comercial y redistribucion antes de usar en produccion.
- Sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base en BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Pull request de llama.cpp para Dory: https://github.com/ggml-org/llama.cpp/pull/32766
- Fork de llama.cpp con soporte Dory: https://github.com/shan18/llama.cpp (rama `nemotron-academia`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`)
