# abuzardawar/Qwen3-4B-TeleTables-v2-4bit

## Resumen

Qwen3-4B-TeleTables-v2-4bit es un ajuste fino mediante QLoRA del modelo Qwen3-4B-Instruct-2507 en su variante cuantizada a 4 bits para MLX, desarrollado por el usuario abuzardawar. El modelo esta especializado en la interpretacion y el razonamiento sobre tablas extraidas de especificaciones tecnicas 3GPP (Release 18-19), un dominio donde los modelos generalistas rinden de forma especialmente debil segun el leaderboard GSMA Open Telco AI.

El problema que aborda es concreto: la tarea TeleTables (interpretacion closed-book de tablas de especificaciones 3GPP) es la de peor rendimiento en todos los modelos evaluados en el leaderboard de GSMA. Este ajuste busca mejorar esa capacidad manteniendo el rendimiento general en el resto de la suite de evaluacion ot-lite, y todo ello con un coste de entrenamiento minimo: se realizo en un Apple M2 con 16 GB de memoria unificada.

Se trata de un adaptador LoRA fusionado sobre el modelo base cuantizado, con solo 3,67 millones de parametros entrenables (0,091 % del total). El resultado es un modelo de aproximadamente 4 mil millones de parametros, empaquetado en formato MLX safetensors de 4 bits, con licencia Apache 2.0 y un tamano de repositorio de 2,3 GB. Su relevancia radica en demostrar que la adaptacion ligera y de bajo coste puede aportar capacidades de dominio especifico en telecomunicaciones sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste QLoRA fusionado |
| Parametros totales | no disponible (modelo base Qwen3-4B; recuento sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); adaptador LoRA entrenado en QLoRA |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507-4bit, un transformer decoder-only cuantizado a 4 bits para el framework MLX de Apple. Sobre el se aplico un ajuste QLoRA con `mlx-lm` en un Apple M2 con 16 GB de memoria unificada. La configuracion LoRA emplea `num_layers=8`, `rank=8`, `scale=10.0` y `dropout=0.05`, lo que resulta en 3,67 millones de parametros entrenables (0,091 % del total). La optimizacion uso AdamW con scheduler coseno (learning rate de 2e-5 a 1e-6, 20 pasos de warmup), tamano de batch efectivo 8 (`batch_size=2` con `grad_accumulation_steps=4`), `mask_prompt=true` y 150 iteraciones. La perdida de validacion descendio de 3,039 en la iteracion 1 a 0,740 en la 150, y el adaptador se fusiono con el modelo base mediante `mlx_lm.fuse`.

Los datos de entrenamiento son 2.105 ejemplos limpios (1.937 de entrenamiento y 168 de validacion) derivados de 1.180 tablas estructuradas extraidas directamente de especificaciones 3GPP publicas en `3gpp.org`: TS 38.101-1 (RF de UE NR FR1), TS 38.104 (RF de estacion base NR), TS 38.212 (multiplexacion y codificacion de canal), TS 38.211 (canales fisicos y modulacion), TS 38.213 (procedimientos de control), TS 38.321 (MAC), TS 23.501 (arquitectura 5GS) y TR 38.901 (modelo de canal). La mezcla es 38,1 % de preguntas de opcion multiple de cinco respuestas closed-book con distractores de la misma columna y 61,9 % de preguntas y respuestas factuales abiertas sobre tablas 3GPP, mas replay de preservacion de formato telecom. El autor verifico cero colisiones contra las 1.673 huellas de preguntas de los siete splits de test de `GSMA/ot-lite`, de modo que no se usaron preguntas, opciones ni respuestas de `GSMA/ot-lite` ni `GSMA/ot-full` durante el entrenamiento.

## Capacidades

- Interpretacion y razonamiento sobre tablas de especificaciones 3GPP: consulta de valores numericos en tablas de canales fisicos, modulacion, MAC y arquitectura 5GS.
- Preguntas de opcion multiple closed-book sobre contenido normativo de telecomunicaciones.
- Preguntas y respuestas factuales abiertas sobre parametros y configuraciones definidos en las especificaciones.
- Preservacion de formato telecom (replay) para mantener respuestas estructuradas en el dominio.
- Capacidades generales heredadas del modelo base Qwen3-4B-Instruct-2507 (generacion de texto, razonamiento e instrucciones), aunque el ajuste se centra en el dominio de tablas 3GPP.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Consulta de parametros de especificaciones 3GPP: un ingeniero de radio puede preguntar cuantos slots por trama de radio existen para una numerologia mu concreta en TS 38.211 y obtener la respuesta a partir de la tabla correspondiente, sin abrir el documento.
- Asistencia en diseno de redes 5G: el modelo interpreta tablas de RF de UE (TS 38.101-1) y de estacion base (TS 38.104) para resolver dudas sobre bandas, potencias y requisitos de emision en tareas de planificacion.
- Formacion tecnica interna: sirve como tutor de consulta rapida sobre arquitectura 5GS (TS 23.501) y procedimientos MAC (TS 38.321), respondiendo preguntas cerradas con distractores plausibles.
- Validacion de configuraciones: dado un conjunto de parametros de capa fisica o de control, el modelo puede contrastarlos contra los valores tabulados en las especificaciones y senalar discrepancias.
- Prototipado en Apple Silicon: al ejecutarse con MLX en un M2 de 16 GB, permite desplegar un asistente de dominio telecom en portatiles sin GPU dedicada, util para demos y pruebas internas.
- Generacion de preguntas de evaluacion: el modelo puede producir preguntas de opcion multiple sobre tablas 3GPP para bancos de test internos de equipos de telecomunicaciones.
- Extraccion de hechos normativos: en pipelines de documentacion tecnica, puede responder consultas factuales sobre valores de tablas para alimentar bases de conocimiento o asistentes de soporte.

## Benchmarks y rendimiento

Evaluacion con `gsma-labs/evals` (Inspect AI) a `temperature=0.0` sobre los siete benchmarks de `GSMA/ot-lite` (media global: 44,0 %):

| Benchmark | Resultado | Muestras |
|---|---|---|
| 3GPP TSG | 27,0 % ± 4,5 % | 100 |
| ORANBench | 73,3 % ± 3,6 % | 150 |
| srsRANBench | 78,7 % ± 3,4 % | 150 |
| TeleLogs | 4,0 % ± 2,0 % | 100 |
| TeleMath | 31,0 % ± 4,6 % | 100 |
| TeleQnA | 70,1 % ± 1,4 % | 1.000 |
| TeleTables | 24,0 % ± 4,3 % | 100 |
| Media global | 44,0 % | — |

No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El modelo fue entrenado y esta pensado para ejecutarse en Apple Silicon; el autor lo entreno en un Apple M2 con 16 GB de memoria unificada.
- El repositorio ocupa 2,3 GB en formato MLX de 4 bits, por lo que la inferencia requiere del orden de esa cantidad de memoria mas el overhead del runtime; el dato exacto de VRAM no esta disponible.
- Al estar en formato MLX, no es directamente compatible con GPUs NVIDIA sin conversion previa; para CUDA seria necesario reconvertir el modelo base y aplicar el adaptador.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` documentado por el autor). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-4B-TeleTables-v2-4bit | ~4B (recuento sin verificar) | no disponible | Tablas 3GPP / telecom | Apache 2.0 | MLX safetensors 4 bits |
| Qwen3-4B-Instruct-2507-4bit (base) | ~4B | no disponible | Generalista | Apache 2.0 | MLX safetensors 4 bits |
| Modelos del leaderboard GSMA Open Telco AI | no disponible | no disponible | Telecom (evaluacion) | no disponible | no disponible |

La comparativa cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia es la media global de 44,0 % en `GSMA/ot-lite`, sin datos de otros modelos para contrastar.

## Limitaciones y advertencias

- El rendimiento en TeleLogs es muy bajo (4,0 %), lo que indica que el ajuste no cubre tareas de analisis de logs de telecomunicaciones.
- TeleTables, la tarea objetivo, alcanza solo el 24,0 %, de modo que la mejora es limitada y el modelo sigue siendo debil en interpretacion de tablas closed-book.
- TeleMath (31,0 %) y 3GPP TSG (27,0 %) tambien muestran margen de mejora amplio; no es adecuado para calculos o razonamiento normativo complejo sin verificacion.
- Riesgo de alucinacion en valores numericos de especificaciones: al ser un ajuste pequeno sobre un modelo de 4B, puede generar cifras plausibles pero incorrectas; conviene contrastar contra el documento original.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el entrenamiento se realizo sobre documentacion tecnica en ingles, por lo que el rendimiento en castellano no esta caracterizado.
- Longitud de contexto: no disponible; el modelo base Qwen3-4B-Instruct-2507 tiene una ventana definida por el modelo original, pero no se confirma en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3; conviene revisar la licencia del modelo original.
- El formato MLX limita el despliegue a hardware Apple Silicon salvo conversion; no hay soporte documentado para vLLM, llama.cpp u otros runtimes.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Modelo con muy poca adopcion (32 descargas, 0 likes) y sin pipeline declarado; no hay garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abuzardawar/Qwen3-4B-TeleTables-v2-4bit
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Leaderboard GSMA Open Telco AI: https://huggingface.co/datasets/GSMA/leaderboard
- Suite de evaluacion GSMA ot-lite: https://huggingface.co/datasets/GSMA/ot-lite
- Herramientas de evaluacion gsma-labs/evals: no disponible como enlace directo en la informacion proporcionada
- Especificaciones 3GPP: https://www.3gpp.org
