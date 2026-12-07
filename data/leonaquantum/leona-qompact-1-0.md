# LeonaQuantum/leona-qompact-1.0

## Resumen

Leona-qompact-1.0 (identificado en la model card como leona-qasm-1.0-beta) es un adaptador LoRA sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por LeonaQuantum, especializado en la generacion de programas OpenQASM 3 a partir de descripciones en lenguaje natural. Resuelve un problema muy concreto: los modelos de proposito general rara vez producen codigo de circuitos cuanticos sintacticamente valido y semanticamente correcto, y este adaptador eleva la tasa de exito de un 9,5% (modelo base) a un 93,2% en el conjunto de validacion.

El adaptador no modifica la arquitectura del modelo base: es un conjunto de pesos PEFT de rango bajo (rank 16) que se carga sobre Qwen3.8-27B. El repositorio ocupa 2,4 GB en formato safetensors y se distribuye bajo licencia Apache 2.0. La evaluacion se ha realizado con decodificacion greedy, un maximo de 4096 tokens nuevos y prompts exclusivamente en ingles.

Es relevante ahora porque el ecosistema de computacion cuantica (Qiskit, MQT Bench, QASM-Eval) demanda generacion automatizada de circuitos verificables, y este adaptador demuestra que un fine-tuning LoRA pequeno puede especializar un modelo de 27B en un dominio tecnico estrecho con resultados medibles y reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3.8-27B |
| Parametros totales | no disponible (adaptador LoRA; el base tiene 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA de rango 16, alpha 32 y dropout 0, durante 1000 pasos, con batch efectivo de 16, learning rate pico de 5e-5 y longitud de secuencia de 4096. El checkpoint `main` corresponde al paso 1000; existen checkpoints intermedios etiquetados `clean-v12-step-200`, `-400`, `-600`, `-800` y `-1000`. Se probo con Transformers 5.22.1, PEFT 0.21.2 y PyTorch 2.8.0.

El conjunto de entrenamiento consta de 22 260 ejemplos (22 123 dentro del limite de longitud). Aproximadamente el 58% fueron generados por los generadores de circuitos propios del proyecto; el resto proviene de QCircuitBench, Agent-Q, QASM-Eval, MQT Bench, QASMBench, circuitos OpenQASM verificados de Qly y quantum-circuits-21k. Los batches de entrenamiento se muestrearon al 70% de fuentes publicas y al 30% de datos generados. Los datasets no se redistribuyen y conservan sus licencias originales. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de programas OpenQASM 3 completos a partir de prompts en lenguaje natural.
- Construccion de circuitos para algoritmos concretos: QAOA, QFT, teleportacion, estados GHZ, graph states, product RY, phase oracle, basis state.
- Traduccion entre representaciones QASM (tarea QASM translation).
- Generacion de secuencias de puertas y circuitos con reset y feedback.
- Soporte de tareas tipo agente (Agent-Q QAOA), con razonamiento multi-paso orientado a circuitos.
- Manejo de timing y pulse-level QASM (QASM-Eval timing y pulse).
- Generacion de circuitos clasicos combinados con cuanticos (QASM-Eval classical).
- Capacidades generales heredadas del base Qwen3.8-27B (texto, razonamiento, codigo), aunque el adaptador esta especializado y puede degradar el rendimiento general fuera del dominio.
- No se documentan capacidades de vision ni audio para el adaptador.

## Casos de uso

- Generacion automatizada de circuitos de benchmarking: el adaptador produce circuitos QAOA y QFT con tasas de exito del 95,7% y 98,6% en test, utiles para poblar suites de evaluacion de compiladores y simuladores cuanticos.
- Asistente para investigadores en computacion cuantica: traducir una descripcion verbal de un algoritmo (por ejemplo, "prepara un estado GHZ de 3 qubits y mide") a un programa OpenQASM 3 ejecutable, reduciendo el tiempo de prototipado.
- Traduccion y migracion de codigo QASM: la tarea QASM translation alcanza un 97,1% en test, lo que permite convertir circuitos entre dialectos o versiones con supervision minima.
- Generacion de circuitos para docencia: crear ejemplos de teleportacion, entrelazamiento y oraculos de fase a partir de enunciados en ingles, con salida directamente simulable.
- Integracion en pipelines de CI para hardware cuantico: generar y validar circuitos de calibracion (reset and feedback, timing) antes de enviarlos a un backend, con una tasa de truncamiento por limite de tokens del 0,3% en validacion.
- Prototipado de circuitos con agentes: usar el adaptador como componente de generacion dentro de un agente que descompone una tarea cuantica en subtareas (Agent-Q QAOA, 93,2% en test) y valida cada circuito con un checker externo.
- Generacion de circuitos de suma modular y aritmetica cuantica: aunque con limitaciones (ver benchmarks), puede emplearse como punto de partida que un humano revise para tareas MQT.

## Benchmarks y rendimiento

Resultados publicados por el autor. Decodificacion greedy, maximo 4096 tokens nuevos, prompts en ingles. Los prompts no puntuables por el checker cuentan como no superados.

| Conjunto | Prompts | Modelo base | Adaptador |
|---|---|---|---|
| Test | 2494 | no ejecutado | 93,9% |
| Validation | 2479 | 9,5% | 93,2% |

Desglose por split (validacion):

| Split | Prompts | Modelo base | Adaptador |
|---|---|---|---|
| Core | 1999 | 7,1% | 96,8% |
| Advanced | 480 | 19,4% | 78,1% |

Desglose por split (test):

| Split | Prompts | Adaptador |
|---|---|---|
| Core | 2092 | 95,5% |
| Advanced | 402 | 85,6% |

Tareas destacadas en validacion (modelo base vs adaptador):

| Tarea | Prompts | Base | Adaptador |
|---|---|---|---|
| QAOA | 348 | 12,9% | 98,0% |
| Product RY | 345 | 0,0% | 99,1% |
| Gate sequence | 275 | 0,0% | 100,0% |
| Agent-Q QAOA | 201 | 0,5% | 93,0% |
| Teleportation | 199 | 0,0% | 98,5% |
| Graph state | 193 | 2,1% | 100,0% |
| Reset and feedback | 171 | 0,0% | 98,2% |
| QASM translation | 125 | 74,4% | 92,0% |
| GHZ | 116 | 0,0% | 98,3% |
| QASM-Eval timing | 93 | 63,4% | 94,6% |
| QASM-Eval complex | 93 | 0,0% | 34,4% |
| Phase oracle | 69 | 0,0% | 94,2% |
| QASM-Eval classical | 62 | 38,7% | 62,9% |
| QFT | 59 | 0,0% | 100,0% |
| Basis state | 58 | 0,0% | 100,0% |
| QASM-Eval pulse | 31 | 29,0% | 93,5% |
| MQT QFT | 15 | 0,0% | 46,7% |
| MQT half adder | 12 | 0,0% | 0,0% |
| MQT full adder | 12 | 0,0% | 0,0% |
| MQT modular adder | 2 | 0,0% | 100,0% |

Tareas destacadas en test (solo adaptador):

| Tarea | Prompts | Adaptador |
|---|---|---|
| QAOA | 347 | 95,7% |
| Product RY | 312 | 99,4% |
| Gate sequence | 299 | 100,0% |
| Agent-Q QAOA | 281 | 93,2% |
| Teleportation | 198 | 95,5% |
| Reset and feedback | 184 | 97,8% |
| Graph state | 180 | 100,0% |
| GHZ | 149 | 96,6% |
| QASM translation | 139 | 97,1% |
| Basis state | 77 | 100,0% |
| QFT | 74 | 98,6% |
| Phase oracle | 66 | 92,4% |
| MQT QFT | 38 | 44,7% |
| QASM-Eval timing | 31 | 87,1% |
| QASM-Eval classical | 31 | 80,6% |
| QASM-Eval complex | 31 | 6,5% |
| QASM-Eval pulse | 28 | 100,0% |
| MQT modular adder | 12 | 0,0% |
| MQT full adder | 12 | 0,0% |
| MQT half adder | 5 | 0,0% |

## Requisitos de hardware

- El adaptador pesa 2,4 GB, pero requiere cargar el modelo base Qwen3.8-27B completo: en bfloat16 son aproximadamente 54 GB de VRAM solo para pesos.
- GPU recomendadas para bf16 sin cuantizar: A100 80 GB, H100 80 GB o configuraciones multi-GPU. Con cuantizacion 4-bit el base puede caber en una RTX 4090 (24 GB) o RTX 3090, aunque el autor no publica resultados con cuantizacion.
- Despliegue: la model card solo documenta el uso con Transformers + PEFT (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; la integracion de adaptadores LoRA en vLLM seria posible en teoria pero no esta verificada por el autor.
- La generacion usa greedy decoding con hasta 4096 tokens nuevos; la latencia y el throughput no se publican.
- Revision del base fijada por el autor: `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables especializados en generacion OpenQASM 3 en la informacion proporcionada. La comparacion mas directa es contra el propio modelo base sin adaptador.

| Modelo | Parametros | Contexto | Test | Licencia |
|---|---|---|---|---|
| leona-qompact-1.0 (adaptador) | LoRA sobre 27B | 4096 | 93,9% | apache-2.0 |
| Qwen3.8-27B (base) | 27B | no disponible | 9,5% (validacion) | no disponible en esta ficha |
| Alternativas especializadas en QASM | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en tareas aritmeticas MQT: 0,0% en half adder, full adder y modular adder (test), y 44,7% en MQT QFT. No es fiable para circuitos aritmeticos.
- QASM-Eval complex cae al 6,5% en test y 34,4% en validacion: los circuitos complejos siguen siendo un punto debil.
- El adaptador solo se ha evaluado con prompts en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Es un adaptador especializado: puede degradar las capacidades generales del modelo base fuera del dominio de OpenQASM.
- Riesgo de alucinacion en programas QASM sintacticamente plausibles pero semanticamente incorrectos; el propio autor valida con un checker externo, por lo que en produccion es imprescindible validar la salida.
- Los datasets de entrenamiento no se redistribuyen y cada uno mantiene su licencia; el uso comercial del adaptador esta cubierto por Apache 2.0, pero conviene revisar las licencias de los datos subyacentes.
- El nombre del repositorio (leona-qompact-1.0) no coincide con el titulo de la model card (leona-qasm-1.0-beta); verificar la version antes de desplegar.
- No hay informacion sobre sesgos, latencia ni comportamiento con cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/LeonaQuantum/leona-qompact-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Resultados de evaluacion: `eval_results.json` en el repositorio
- Figuras de validacion y test: `figures/validation_by_task.png`, `figures/test_by_task.png` en el repositorio
