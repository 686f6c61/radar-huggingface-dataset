# Nanthasit/sakthai-context-3b-merged-v1

## Resumen

SakThai-Context-3B-Merged-v1 es un ajuste fino (merge de pesos completos) del modelo Qwen2.5-3B-Instruct de Alibaba Cloud, desarrollado por el usuario Nanthasit (House of Sak). Esta especializado en tool calling y seleccion de funciones dentro de flujos agenticos, con soporte bilingue ingles-thai y formato chatml. El modelo resuelve la tarea concreta de elegir la herramienta correcta y construir argumentos validos a partir de definiciones de funciones dadas en el prompt.

Con 3,085 millones de parametros en precision bf16, ocupa un repositorio de 6,2 GB y se distribuye como pesos safetensors compatibles con transformers y text-generation-inference. Su relevancia actual radica en que demuestra que un modelo de 3B puede alcanzar cifras de seleccion de herramienta muy altas (89 % en el bench propio del autor) sin GPU de datacenter, aunque el propio autor advierte de que no supera a su modelo base en la generacion de argumentos exacta (AST de BFCL v3: 68,8 % frente a 84,1 % de Qwen2.5-3B-Instruct).

La licencia es Qwen Research License, restringida a uso no comercial, y el autor ha corregido explicitamente en la model card una atribucion previa erronea a Apache 2.0. La model card incluye una correccion del 25 de diciembre de 2026 que matiza las comparativas con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5, segun tag `qwen2`) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El repositorio distribuye pesos bf16; no se declaran cuantizaciones GGUF oficiales en esta version |
| Idiomas soportados | Ingles y thai (`en`, `th`) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | safetensors (bf16), compatible con transformers; repo de 6,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso con atencion completa y RoPE, y se obtiene mediante un proceso de ajuste fino seguido de merge de pesos completos (`merged`). La tarea objetivo es el tool calling y la seleccion de funciones en escenarios agenticos: dado un conjunto de herramientas descritas en formato JSON, el modelo debe decidir cuales invocar, en que orden y con que argumentos. El autor etiqueta el entrenamiento con el dataset `Nanthasit/sakthai-cycle-suite-v1` y usa formato chatml.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La model card incluye una evaluacion comparativa con el modelo base y reconoce una calibracion de prompt: las puntuaciones del modelo base citadas originalmente se midieron con el prompt de SakThai, que penaliza a Qwen plano en torno a 16 puntos; con su propia plantilla de chat, Qwen2.5-3B-Instruct obtiene 84,1 % de AST frente al 68,8 % de este ajuste.

## Capacidades

- Seleccion de herramientas (tool selection) en escenarios de una y varias llamadas: 89,0 % global en sakthai-bench-v2 y 89,8 % en BFCL v3 Non-Live AST Selection.
- Llamadas paralelas a funciones: 78,0 % de seleccion en bench-v2 y 84,0 % en BFCL v3 Parallel Selection.
- Multi-turno en seleccion de herramientas: 92,7 % en benchmark propio.
- Deteccion de irrelevancia (cuando no hay herramienta aplicable): 100 % cuando no se ofrecen herramientas y 88,7 % cuando se ofrecen pero no aplican en bench-v2; 59,6 % en BFCL v3 Irrelevance.
- Generacion de argumentos para herramientas, tanto en modo estricto (36,7 % de coincidencia exacta global) como parcial (52,3 %).
- Cobertura de herramientas no vistas en entrenamiento (held-out tools): 85,4 %.
- Razonamiento conversacional generico de texto, heredado de Qwen2.5-3B-Instruct, con bilingue ingles-thai.
- Compatibilidad con text-generation-inference y endpoints compatibles del Hub.

## Casos de uso

- Agente de atencion al cliente con router de herramientas: el modelo decide entre consultar pedidos, abrir incidencias o escalar a un humano a partir de la definicion de funciones; su 96,7 % en seleccion simple y 92,7 % en multi-turno lo hace adecuado para dialogos con estado.
- Orquestacion de microservicios en un asistente interno: para peticiones que requieren llamadas encadenadas o paralelas, el modelo emite el conjunto de herramientas correcto en el 78-92 % de los casos segun categoria, aunque conviene validar argumentos antes de ejecutar.
- Prototipado de agentes en edge o en portatiles: con 3B en bf16 y pesos de 6,2 GB, cabe en una GPU de 8 GB en cuantizacion 8 bits o parcial en bf16, lo que permite experimentar con flujos agenticos sin datacenter.
- Asistente bilingue ingles-thai para herramientas empresariales: el modelo mantiene la seleccion de funciones en ambos idiomas, util para aplicaciones con equipos mixtos.
- Evaluacion rapida de benchmarks de function calling en pipelines de investigacion: al estar orientado a BFCL y bench-v2, sirve como baseline interno reproducible (no verificado externamente).
- Filtro de relevancia previo a ejecucion de herramientas: el 100 % de deteccion de irrelevancia en ausencia de herramientas y 88,7 % cuando existen pero no aplican permite usarlo como clasificador de "no hay accion posible".
- Generacion asistida de plantillas de llamada en chatbots de bajo coste: para casos simples (seleccion 96,7 %), puede operar con pocos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente).

### sakthai-bench-v2 (500 filas, multiset-selection-v2, BF16)

| Metrica | Valor |
|---|---|
| Overall Tool Selection | 89,0 % |
| Overall Strict Argument Match | 36,7 % |
| Partial Argument Match | 52,3 % |
| Held-Out Tools Selection | 85,4 % |
| Multi-Turn Selection | 92,7 % |
| Simple Selection | 96,7 % |
| Simple Strict Arguments | 36,0 % |
| Parallel Selection | 78,0 % |
| Parallel Strict Arguments | 37,3 % |
| Irrelevance (Tools Provided) | 88,7 % |
| Irrelevance (No Tools) | 100,0 % |

### Berkeley Function Calling Leaderboard v3 (Non-Live AST + Irrelevance, 1.240 filas, BF16)

| Metrica | Valor |
|---|---|
| Non-Live AST Macro-4 Selection | 89,8 % |
| Non-Live AST Macro-4 AST | 68,8 % |
| BFCL v3 Overall Micro-5 Selection | 85,4 % |
| BFCL v3 Overall Micro-5 AST | 69,5 % |
| BFCL v3 Simple Selection | 99,0 % |
| BFCL v3 Simple AST | 84,5 % |
| BFCL v3 Multiple Selection | 98,0 % |
| BFCL v3 Multiple AST | 84,5 % |
| BFCL v3 Parallel Selection | 84,0 % |
| BFCL v3 Parallel AST | 56,0 % |
| BFCL v3 Parallel Multiple Selection | 78,0 % |
| BFCL v3 Parallel Multiple AST | 50,0 % |
| BFCL v3 Irrelevance | 59,6 % |

Comparacion relevante declarada por el autor: Qwen2.5-3B-Instruct base, con su propia plantilla de chat, alcanza 84,1 % de AST en BFCL v3 frente a 68,8 % de este modelo.

## Requisitos de hardware

- VRAM estimada: 6,2 GB en bf16 (pesos completos); aproximadamente 3-3,5 GB en cuantizacion 8 bits y 1,8-2,2 GB en 4 bits.
- GPU recomendadas: A100/H100 sobradas para latencia baja; tambien una RTX 4090 (24 GB) permite ejecutar varias instancias en paralelo en bf16.
- GPU consumer: cabe en tarjetas de 8 GB en bf16 ajustado o cuantizado (RTX 3070, RTX 4060 Ti 8 GB) y sin problemas en 16 GB (RTX 4060 Ti 16 GB, RTX 4080).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference; la arquitectura Qwen2 permite tambien vLLM, llama.cpp y Ollama, aunque no hay GGUF oficiales en esta version.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | BFCL v3 AST | bench-v2 selection | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v1 (este) | 3B | 68,8 % | 89,0 % | Qwen Research (no comercial) | Publico en HF |
| sakthai-context-3b-merged-v8.1 (flagship de la familia) | 3B | 86,5 % | 86,0 % | Qwen Research | Publico, con GGUF |
| sakthai-context-3b-merged-v6 | 3B | 77,3 % | 89,4 % | Qwen Research | Publico, con GGUF |
| Qwen2.5-3B-Instruct (modelo base) | 3,09B | 84,1 % (con su plantilla) | no disponible | Qwen Research | Publico en HF |

El modelo base supera a esta version en AST de BFCL v3 (84,1 % frente a 68,8 %), por lo que el ajuste mejora la seleccion en su propio benchmark pero degrada la generacion precisa de argumentos. Dentro de la familia SakThai, la version v8.1 es la recomendada para tool calling, mientras que v1 conserva mejor seleccion en bench-v2 (89,0 %).

## Limitaciones y advertencias

- Licencia Qwen Research License: uso exclusivamente no comercial. La model card corrige una atribucion previa erronea a Apache 2.0; cualquier producto comercial exige revisar los terminos o negociar con Alibaba Cloud.
- Argumentos estrictos bajos: 36,7 % de coincidencia exacta global en bench-v2 y 68,8 % de AST en BFCL v3; en llamadas paralelas el AST cae al 50-56 %. Es insuficiente si los argumentos deben ejecutarse sin validacion posterior.
- Deteccion de irrelevancia en BFCL v3 del 59,6 %: riesgo alto de invocar herramientas cuando no procede.
- Resultados no verificados por terceros; el propio autor ha publicado una correccion indicando que v1 no supera al modelo base en tool calling en BFCL v3.
- Idiomas limitados a ingles y thai; no se declaran capacidades multilingues adicionales. Para castellano no hay evaluacion disponible.
- Riesgo de alucinacion en definiciones de herramientas y argumentos generados, constante en modelos de 3B.
- No hay cuantizaciones GGUF oficiales listadas para esta version, lo que complica el despliegue en entornos edge sin conversion manual.
- El repositorio ocupa 6,2 GB; conviene comprobar el espacio antes de descargar en entornos de CI.
- Sesgos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de evaluacion y calibracion: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard en vivo de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recommendada de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Version previa de 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Berkeley Function Calling Leaderboard v3 (dataset): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
