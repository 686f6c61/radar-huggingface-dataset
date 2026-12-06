# DavidSeyserHF/droplet-1

## Resumen

Droplet-0.3 es un modelo de lenguaje de 1.400 millones de parámetros desarrollado por Tide (Viena), presentado como su primer modelo público. Se trata de un fine-tune de ByteDance/Ouro-1.4B-Thinking orientado especificamente a tareas de agente: generacion de codigo y uso de herramientas (tool calling) en entornos de terminal. Su interes radica en que combina una arquitectura poco habitual, el transformer con profundidad recurrente (looped transformer), con un entrenamiento especifico de agente que le permite competir en benchmarks de function calling con modelos notablemente mayores.

La arquitectura Ouro comparte 24 capas que se ejecutan hasta 4 veces por token (R=4) con una compuerta de salida temprana (early-exit gate), de modo que el coste computacional se adapta a la dificultad del token. El modelo usa formato ChatML con razonamiento en etiquetas think y llamadas a herramientas en JSON estilo Hermes. Es el modelo que impulsa Harbor, el agente de terminal de Tide, y esta pensado para ejecutarse en un portatil.

Con 217 descargas y licencia Apache-2.0, es relevante ahora como ejemplo de modelo pequeno especializado en agentes que prioriza la eficiencia de tokens (aproximadamente un 30% menos tokens por respuesta que su base) frente a la precision bruta en codigo. Su punto fuerte declarado es el function calling; su punto debil, la deteccion de irrelevancia (negarse a invocar una herramienta cuando ninguna encaja).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ouro: transformer con profundidad recurrente (looped transformer), 24 capas compartidas ejecutadas hasta 4 veces por token (R=4), con compuerta de salida temprana |
| Parametros totales | 1.434.652.673 |
| Parametros activos | no disponible (no es MoE; el coste varia por token segun las iteraciones efectivas del bucle) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo se distribuye en safetensors; el despliegue via vLLM se evalua en bf16) |
| Idiomas soportados | no disponible oficialmente; el autor indica entrenamiento mayoritariamente en ingles (datos de agente y codigo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code por la arquitectura recurrente) |

## Arquitectura y entrenamiento

Droplet-0.3 parte de ByteDance/Ouro-1.4B-Thinking, un modelo de 1.400 millones de parametros con arquitectura de profundidad recurrente: un unico bloque de 24 capas se reutiliza hasta cuatro veces por token, con una compuerta de salida temprana que decide cuando detener la recursion. Este diseno desacopla el numero de parametros del coste de computo efectivo, permitiendo un razonamiento iterativo mas profundo sin aumentar el tamano del modelo. El fine-tune mantiene esa arquitectura y anade capacidades de agente.

El entrenamiento combina supervised fine-tuning sobre trazas de agente y uso de herramientas, seguido de GRPO (optimizacion de politica con recompensas relativas de grupo) y una fusion de pesos mediante SLERP. El formato de chat es ChatML con razonamiento en etiquetas think y llamadas a herramientas en JSON estilo Hermes. El autor declara que el modelo sacrifica parte de la precision bruta en codigo respecto a su base a cambio de aproximadamente un 30% menos de tokens por respuesta y un uso de herramientas mucho mas solido.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) integrado en el formato de chat.
- Generacion de codigo en Python y otros lenguajes, con soporte de funciones completas.
- Tool calling / function calling en JSON estilo Hermes, incluyendo llamadas paralelas y multiples.
- Uso como agente multi-paso en entornos de terminal (Harbor) y flujos de agente con herramientas.
- Capacidades conversacionales multi-turno orientadas a tareas de agente.
- Deteccion de irrelevancia (capacidad de no invocar herramientas), aunque es su area mas debil.
- Capacidades multilingues: no documentadas; el entrenamiento se centra en ingles.

## Casos de uso

- Agente de terminal para desarrollo: integrado en Harbor, el modelo puede interpretar instrucciones en lenguaje natural, decidir que comandos ejecutar y encadenar pasos multi-turno, adecuado por su entrenamiento especifico en tool calling y su tamano reducido para ejecucion local.
- Asistente de codigo en el editor: genera funciones completas y parchea archivos; su menor consumo de tokens por respuesta (frente a su base) reduce coste y latencia en sesiones interactivas.
- Automatizacion de tareas con herramientas externas: puede emitir llamadas JSON a APIs, con soporte de llamadas paralelas y multiples, util para orquestar flujos que consultan varios servicios a la vez.
- Ejecucion en portatil o estacion de trabajo sin GPU de datacenter: con 1.400 millones de parametros cabe en hardware de consumo, lo que permite prototipar agentes localmente sin depender de la nube.
- Agentes moviles o de borde: los buenos resultados en HammerBench EN (uso de herramientas en movil) lo hacen adecuado para asistentes que invocan funciones de aplicacion en dispositivos.
- Evaluacion y experimentacion con arquitecturas recurrentes: sirve como referencia practica para estudiar transformers con profundidad recurrente en tareas de agente, gracias a su licencia permisiva y su formato abierto.
- Generacion de codigo en pipelines de CI/CD: puede integrarse en tareas automatizadas de generacion o revision de codigo, aunque requiere supervision por su tamano.

## Benchmarks y rendimiento

Resultados declarados por el autor con decodificacion greedy (T=0). Mayor es mejor.

Function calling, BFCL v4 (AST %):

| Prueba | Droplet-0.3 (1.4B) | Qwen3-0.6B | Granite-350M | Qwen3-1.7B |
|---|---|---|---|---|
| Non-live parallel | 85,0 | 67,5 | 70,0 | 88,5 |
| Non-live multiple | 91,0 | 86,0 | 84,5 | 92,5 |
| Parallel + multiple | 74,0 | 69,5 | 55,5 | 80,0 |
| Live multiple | 70,8 | 56,1 | 42,4 | 74,3 |
| Live simple | 69,0 | 61,2 | 61,2 | 76,7 |
| Irrelevance detection | 68,6 | 80,8 | 60,8 | 76,5 |

Uso de herramientas en movil, HammerBench EN (precision de nombre de herramienta %, n=300):

| Prueba | Droplet-0.3 | Ouro-1.4B-Thinking | Qwen3-0.6B | Qwen3-1.7B |
|---|---|---|---|---|
| Single-turn | 69,7 | 0,0* | 43,3 | 53,7 |
| Multi-turn | 46,3 | 33,7 | 28,7 | 29,7 |

Codigo, EvalPlus (pass@1 %, limite de 4.096 tokens; media de tokens de completado entre parentesis):

| Prueba | Droplet-0.3 | Ouro-1.4B-Thinking | Qwen3-1.7B (think) | Qwen3-1.7B (no-think) | Qwen3-0.6B (think) |
|---|---|---|---|---|---|
| HumanEval | 73,8 (1.429) | 79,3 (2.000) | 72,6 (2.361) | 62,2 (146) | 38,4 (2.309) |
| HumanEval+ | 68,3 | 75,0 | 68,3 | 57,3 | 36,6 |
| MBPP | 71,2 (1.306) | 76,5 (1.709) | 73,5 (1.809) | 61,4 (84) | 43,1 (1.718) |

Notas del autor: las puntuaciones de BFCL de los modelos comparados provienen del leaderboard oficial de BFCL v4; Droplet-0.3 se evaluo con el evaluador AST oficial en su arnes de vLLM. HammerBench y EvalPlus se ejecutaron en un unico arnes vLLM identico (bf16) para todos los modelos. *Ouro-1.4B-Thinking no tiene entrenamiento de tool calling y responde en texto plano en single-turn.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 1.434 millones de parametros, en bf16 requiere aproximadamente 2,9 GB solo para pesos, mas overhead de activaciones; en cuantizaciones de 8 bits o 4 bits el requisito baja notablemente, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: el autor menciona ejecucion en Apple Silicon via MLX y en Linux con NVIDIA via CUDA. Para bf16, una GPU de consumo con 8 GB o mas es suficiente en la practica.
- Cabe en GPU de consumo: si, por su tamano; no se especifican modelos concretos.
- Opciones de despliegue: Tide engine (MLX en Apple Silicon, CUDA en Linux), vLLM (usado por el autor para benchmarks) y transformers con trust_remote_code. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor destaca un consumo de tokens aproximadamente un 30% menor que su base, lo que reduce el coste por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling (BFCL v4, live simple) | Codigo (HumanEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Droplet-0.3 | 1,4B | no disponible | 69,0 | 73,8 | Apache-2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible | 76,7 | 72,6 (think) | no disponible | Hugging Face |
| Qwen3-0.6B | 0,6B | no disponible | 61,2 | 38,4 (think) | no disponible | Hugging Face |
| Ouro-1.4B-Thinking | 1,4B | no disponible | 0,0 (single-turn) | 79,3 | Apache-2.0 | Hugging Face |
| Granite-350M | 0,35B | no disponible | 61,2 | no disponible | no disponible | Hugging Face |

Droplet-0.3 se situa por encima de Qwen3-0.6B y Granite-350M en la mayoria de pruebas de function calling y por debajo de Qwen3-1.7B. Frente a su base Ouro-1.4B-Thinking, mejora de forma clara en uso de herramientas a costa de algo de precision en codigo.

## Limitaciones y advertencias

- Es un modelo de 1,4B: puede equivocarse en tipos de archivo o argumentos de herramientas e inventar detalles ocasionalmente; conviene aportar contexto y revisar sus ediciones.
- La deteccion de irrelevancia es su area mas debil (68,6 frente a 80,8 de Qwen3-0.6B): puede invocar herramientas cuando ninguna encaja.
- Entrenado mayoritariamente con datos de agente y codigo en ingles; el rendimiento en otros idiomas no esta documentado.
- Longitud de contexto no disponible, lo que dificulta planificar su uso en conversaciones o repositorios largos.
- No se documentan cuantizaciones oficiales ni soporte en llama.cpp u Ollama; el despliegue con transformers exige trust_remote_code, lo que implica ejecutar codigo del repositorio.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias; verificar la procedencia y los terminos del modelo base.
- Riesgo de alucinacion inherente a su tamano; en produccion requiere validacion de las llamadas a herramientas y de las ediciones de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidSeyserHF/droplet-1
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Agente Harbor: https://harbor.tidesi.org
- Web de Tide: https://tidesi.org
