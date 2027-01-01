# Me-Daniel/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Dory2.0 4B es un modelo de razonamiento de pequeno tamano desarrollado por NVIDIA (division Nemotron Labs), disenado especificamente para matematicas, generacion de codigo y uso de herramientas (tool calling). Su caracteristica diferencial es que se trata de un modelo "looped": el usuario puede elegir cuantas veces se ejecutan las capas intermedias del transformer por cada paso de inferencia, lo que permite ajustar el compromiso entre velocidad y capacidad de computo. Con 2 bucles como configuracion recomendada y hasta 4 para tareas dificiles, el modelo ofrece un mecanismo de escalado de computo en inferencia sin cambiar el numero de parametros.

La version aqui descrita es una cuantizacion GGUF producida por el usuario Me-Daniel, pensada para ejecutarse en equipos de gama baja: tarjetas graficas con 4 GB de VRAM y Macs con 8 GB de memoria unificada. El archivo principal `Q4_K_M` ocupa 2,7 GB y, segun la model card, se mantiene un 71% mas cerca del modelo original en cuanto a deriva de pesos (0,0036 frente a 0,0124 para un Q4_K_M estandar del mismo tamano), lo que se traduce en una precision practicamente identica al modelo base BF16 en las tareas evaluadas (299 frente a 298 sobre 400 en tool calls, y 189 frente a 189 sobre 200 en problemas matematicos).

Es relevante ahora porque demuestra que un modelo de razonamiento de 4.116 millones de parametros puede ejecutarse en hardware de consumo con cuantizacion agresiva sin perdida apreciable de calidad, y porque introduce el paradigma de los modelos con capas recurrentes (looped) como alternativa al escalado tradicional por parametros. Ademas, el modelo soporta un modo de "pensamiento" (etiquetas think) que puede desactivarse para respuestas rapidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas intermedias recurrentes (looped), configurable entre 1 y 4 bucles por paso |
| Parametros totales | 4.116.202.816 (4,1 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (8.192 recomendado en configuracion "tight" para 4 GB; 16.384 para razonamiento prolongado) |
| Tipos de cuantizacion | GGUF: `Q4_K_M` (2,7 GB) y `Q5_K_M` (3,0 GB), generadas con imatrix |
| Idiomas soportados | Ingles (`en`) |
| Licencia | openmdw-1.1 (https://openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (safetensors BF16 en el modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`) |

## Arquitectura y entrenamiento

Dory2.0 4B emplea una arquitectura transformer con una innovacion estructural clave: un bloque de capas intermedias que puede ejecutarse de forma repetida (recursiva) antes de pasar a las capas finales. El numero de repeticiones ("loops") es un hiperparametro de inferencia que el usuario controla mediante el parametro `dory2.num_loops` en llama.cpp (valores 1 a 4; por defecto 4). Esto permite asignar mas computo a problemas dificiles sin aumentar el numero de parametros del modelo, algo analogo al escalado de test-time compute pero integrado en la propia arquitectura de red.

Segun la model card, el modelo "piensa antes de responder" mediante un modo de razonamiento explícito (etiquetas think) que puede desactivarse con `enable_thinking: false`. El modelo fue entrenado para matematicas, codigo y uso de herramientas. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La model card referencia un articulo de NVIDIA (arXiv:2612.47240) donde se describe que las respuestas con 4 bucles son, de media, aproximadamente un 15% mas cortas que con 2 bucles.

La cuantizacion GGUF fue realizada por Me-Daniel con imatrix y optimizada para reducir la deriva respecto al BF16 original (71% menor deriva que un Q4_K_M estandar). En el momento de redactar esta ficha, llama.cpp no incluye soporte oficial para Dory en sus releases; es necesario compilar una rama especifica (`nemotron-academia`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`) y existe una PR abierta (#32766).

## Capacidades

- Generacion de texto y razonamiento en un solo turno o multi-turno, con modo de pensamiento activable/desactivable.
- Razonamiento matematico: en pruebas con problemas de matematicas resuelve el 94,5% con hasta 8K tokens de presupuesto (frente al 94,5% del BF16 original) y el 85,5% con hasta 4K tokens (frente al 88,5%).
- Generacion de codigo.
- Tool calling y function calling: 74,8% de tareas resueltas en el conjunto de 400 tool calls (frente al 74,5% del original).
- Seguimiento exacto de instrucciones: 67,0% de acierto en 200 prompts (identico al original).
- Razonamiento multi-paso con presupuesto de pensamiento configurable (`--reasoning-budget`).
- Capacidad de ajuste de computo en inferencia mediante el numero de bucles (1, 2, 3 o 4).
- Soporte de contexto largo: hasta 32.768 tokens (con recomendacion de desactivar el pensamiento si solo se busca consulta de informacion).
- Americano estandar (ingles) como unico idioma soportado.

## Casos de uso

- **Generacion de codigo en equipos de bajos recursos**: un desarrollador con un portatil con GPU de 4 GB puede ejecutar el archivo `Q4_K_M` (2,7 GB) y obtener asistencia de codigo con modo de razonamiento activado (2 bucles) o desactivado para autocompletado rapido, ya que el modelo mantiene un 71% menos de deriva que una cuantizacion Q4_K_M convencional.
- **Agentes con tool calling en produccion ligera**: con un 74,8% de exito en tool calls, el modelo puede integrarse en pipelines de automatizacion de tareas con llamadas a APIs (busquedas, consultas a bases de datos, ejecucion de funciones) en entornos donde no hay presupuesto para GPU dedicadas. Es adecuado por su soporte explicito de function calling y su capacidad de razonar antes de invocar herramientas.
- **Tutoria matematica offline**: con un 94,5% de acierto en problemas con hasta 8K tokens de razonamiento y soporte de contexto de 16K recomendado para problemas dificiles, puede ejecutarse localmente como tutor paso a paso sin conexion a internet.
- **Asistente de consulta documental en Mac (8 GB)**: el modelo cabe en Macs con 8 GB de memoria unificada y admite hasta 32K tokens de contexto; desactivando el pensamiento (`enable_thinking: false`) se obtiene un modo de consulta/RAG rapido sobre textos largos sin respuestas excesivamente extensas.
- **Clasificacion y extraccion estructurada con instrucciones exactas**: su 67,0% de acierto en instrucciones exactas lo hace util para tareas de extraccion de campos o formateo de salida controlado, donde la fidelidad a la instruccion importa mas que la creatividad.
- **Investigacion sobre modelos recurrentes (looped)**: el modelo sirve como banco de pruebas para estudiar el efecto del numero de bucles en latencia y calidad (55 tokens/s con 2 bucles frente a 34 con 4 en un M5 Pro), util para investigadores que quieran reproducir o extender el paradigma.
- **Despliegue en entornos con GPU de 6 GB o mas (Q5_K_M)**: con el archivo de 3,0 GB se obtiene una fidelidad ligeramente superior al original, adecuado para servidores de desarrollo con IVA/RTX con 6-8 GB.

## Benchmarks y rendimiento

La model card incluye resultados de evaluacion propio (comparando el archivo `Q4_K_M` de 2,7 GB con el modelo original BF16):

| Tarea | Q4_K_M (2,7 GB) | Original BF16 | Diferencia |
|---|---:|---:|---:|
| Tool calls (400 tareas) | 74,8% (299) | 74,5% (298) | +0,3 pp |
| Instrucciones exactas (200 prompts) | 67,0% (134) | 67,0% (134) | 0,0 pp |
| Matematicas, hasta 8K tokens (200) | 94,5% (189) | 94,5% (189) | 0,0 pp |
| Matematicas, hasta 4K tokens (200) | 85,5% (171) | 88,5% (177) | -3,0 pp |

Ademas se reporta una deriva de pesos de 0,0036 frente a 0,0124 de un Q4_K_M estandar (un 71% menor).

Metricas de velocidad y memoria (Apple M5 Pro con 48 GB, prompt de 1.176 tokens):

| Archivo | Bucles | Memoria (8K ctx) | Memoria (32K ctx) | Lectura (tok/s) | Escritura (tok/s) |
|---|---:|---:|---:|---:|---:|
| `Q4_K_M` | 1 | 3,0 GB | 3,6 GB | 1.294 | 80 |
| `Q4_K_M` | 2 | 3,1 GB | 4,0 GB | 874 | 55 |
| `Q4_K_M` | 3 | 3,2 GB | 4,4 GB | 659 | 42 |
| `Q4_K_M` | 4 | 3,3 GB | 4,9 GB | 529 | 34 |
| `Q5_K_M` | 1 | 3,3 GB | 3,9 GB | 1.283 | 70 |
| `Q5_K_M` | 2 | 3,4 GB | 4,3 GB | 871 | 49 |
| `Q5_K_M` | 3 | 3,5 GB | 4,7 GB | 649 | 36 |
| `Q5_K_M` | 4 | 3,6 GB | 5,1 GB | 533 | 30 |

No se han publicado resultados en la informacion disponible de benchmarks estandarizados como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- **VRAM estimada**: 2,7 GB para el archivo `Q4_K_M` en configuracion "tight" con contexto de 8K y 2 bucles; 3,0 GB para `Q5_K_M`. Con contexto de 16K y 2 bucles se calculan unos 3,4 GB de memoria de GPU. A 32K de contexto se necesitan entre 3,6 GB (1 bucle) y 4,9 GB (4 bucles) de memoria total, mas 0,2 GB en RAM convencional.
- **GPU recomendadas**: tarjetas con 4 GB o mas de VRAM (la model card indica que el archivo de 2,7 GB esta pensado para GPU de 4 GB); con 6 GB o mas se recomienda `Q5_K_M`. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible; la model card menciona solo el caso de Mac con chip M5 Pro y 48 GB.
- **Cabe en GPU de consumo**: si, en GPU con 4 GB o mas (configuracion "tight" con `-c 8192`). En Mac con 8 GB de memoria unificada se recomienda `Q4_K_M`; en Mac con 16 GB o mas, `Q5_K_M`.
- **Opciones de despliegue**: llama.cpp (requiere compilacion de la rama `nemotron-academia` del repositorio de shan18, commit `c7a2009584dce855eb7dece379010e89f1ceb521`, porque el soporte oficial de Dory aun no esta en releases; PR #32766 abierta). El servidor se inicia con `llama-server` y soporta `--jinja`, `--reasoning-budget`, `--chat-template-kwargs` y la variable de configuracion `dory2.num_loops`. No se menciona soporte en vLLM, Ollama ni TGI en la informacion disponible.
- **Latencia y rendimiento estimados**: en Apple M5 Pro (48 GB, prompt de 1.176 tokens) el archivo `Q4_K_M` produce 55 tokens/s de escritura con 2 bucles y 34 con 4 bucles (1.294 y 529 tokens/s de lectura respectivamente). No hay mediciones publicadas en GPU dedicadas; el autor pide a la comunidad que reporte velocidad en tarjetas graficas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoria (modelos de razonamiento de ~4B en GGUF). La unica comparacion disponible en la model card es contra el propio modelo base BF16 (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`) y contra un Q4_K_M estandar generado con la herramienta de llama.cpp, no contra modelos terceros.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0 4B (Q4_K_M, GGUF) | 4,1 B | Hasta 32K | openmdw-1.1 | GGUF | Hugging Face (Me-Daniel) |
| Dory2.0 4B BF16 (original) | 4,1 B | No disponible en la informacion | openmdw-1.1 | safetensors | Hugging Face (NVIDIA) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Solo ingles**: el modelo esta entrenado unicamente en ingles (`language: en`); no se espera buen rendimiento en castellano ni en otros idiomas.
- **Tool calls multiples**: la model card advierte de que cuando una peticion requiere varias llamadas a herramientas a la vez, Dory suele generar solo una (comportamiento que comparte con el modelo original). Riesgo para agentes que dependan de llamadas paralelas.
- **Razonamiento prolongado**: con el pensamiento activado, ciertas consultas pueden generar mas de 10.000 tokens de respuesta, lo que puede agotar el presupuesto de contexto o superar limites de `max_tokens` en aplicaciones cliente. Se recomienda `-c 16384` y `--reasoning-budget` para acotar.
- **Caida de precision en presupuestos cortos**: con solo 4K tokens de razonamiento, el Q4_K_M resuelve 171 de 200 problemas matematicos frente a 177 del original (3 puntos porcentuales menos). Para matematicas dificiles conviene usar el archivo con mas contexto o `Q5_K_M`.
- **Soporte incompleto en llama.cpp**: el formato GGUF puede cambiar cuando Dory se integre oficialmente en llama.cpp; los archivos actuales tendrian que actualizarse. Es necesario compilar una rama no oficial (shan18/llama.cpp, rama `nemotron-academia`).
- **Rendimiento en GPU sin medir**: las metricas de velocidad publicadas son solo en Apple M5 Pro; no hay datos de latencia en tarjetas NVIDIA o AMD.
- **Licencia**: openmdw-1.1; deben revisarse los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial, ya que la model card no detalla restricciones de uso comercial en la informacion proporcionada.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de tasas de alucinacion en la informacion disponible; al ser un modelo de 4B con modo de razonamiento activable, debe validarse en produccion con evaluaciones propias.
- **Sesgos**: no hay informacion sobre sesgos conocidos en la model card.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/Me-Daniel/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Articulo (paper) de NVIDIA: https://arxiv.org/abs/2612.47240
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de llama.cpp con soporte Dory (shan18): https://github.com/shan18/llama.cpp (rama `nemotron-academia`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`)
