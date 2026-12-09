# giux78/zagreus-3B-sft-v4

## Resumen

zagreus-3B-sft-v4 es un modelo de lenguaje de aproximadamente 3.000 millones de parametros, bilingue italiano/ingles, entrenado desde cero por el autor independiente giux78 sobre la arquitectura SmolLM3. Se trata de la version supervisada (SFT) de una familia mas amplia que incluye variantes posteriores con aprendizaje por refuerzo orientadas a matematicas y a uso de herramientas. El modelo resuelve el problema de dotar a un modelo pequeno de capacidades solidas de function calling, razonamiento hibrido (modo thinking activable) y conversacion multilingue, con un enfasis explicito en el italiano.

La relevancia de esta version radica en que es el punto de partida de las variantes RL del autor y en que incorpora mejoras concretas sobre la version anterior (SFT v3.2), especialmente en llamadas paralelas a funciones, que pasan de 45.0 a 79.0 en BFCL parallel. El contexto es de 32.768 tokens, ampliable a 64k mediante escalado YaRN, y el tokenizador es Llama-3.2 con un vocabulario de 128.256 entradas.

El autor advierte explicitamente que no es un lanzamiento: la licencia y la receta final no estan decididas. El modelo se distribuye en bfloat16 con safetensors y un tamano de repositorio de 6,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3 (transformer, sin codificacion posicional en la atencion) |
| Parametros totales | 3.075.098.624 (~3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (64k con escalado YaRN) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Italiano e ingles; el preentrenamiento tambien vio ES, FR, PT y codigo |
| Licencia | no disponible (el autor indica que no esta decidida) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolLM3, un transformer sin codificacion posicional en la atencion, con tokenizador Llama-3.2 de vocabulario 128.256. El preentrenamiento se realizo desde cero con mas de 3 billones de tokens, seguido de un anneal de 50.000 millones de tokens y una extension de 10.000 millones de tokens para alcanzar el contexto de 32k. Sobre esa base se aplico un SFT de 9,84 millones de filas y aproximadamente 12.500 millones de tokens, con un 39% en modo thinking y un 33% en italiano, durante una epoca y 6.252 pasos, con tasa de aprendizaje 5e-5 coseno y secuencias empaquetadas de 32k, usando 64 dies de GPU AMD MI250X.

La innovacion principal de la version v4 respecto a v3.2 es la reparacion de llamadas paralelas: se anadieron filas de entrenamiento cuyo primer turno de llamada contiene dos o mas llamadas, se fusionan llamadas independientes consecutivas a la misma funcion bajo comprobaciones estrictas y se incorporaron unas 13.000 conversaciones italianas multi-llamada traducidas y verificadas desde ingles. Tambien se anadio un bloque de matematicas no razonadas (OpenMathInstruct-2: GSM8K en ingles e italiano, MATH) y se limitaron todas las trazas de razonamiento a un maximo de 4.096 tokens, descartando las filas mas largas completas. La plantilla, el formato de llamada a herramientas, el bloque de "no llamada" y los hiperparametros se mantienen sin cambios respecto a v3.2.

## Capacidades

- Generacion de texto conversacional en italiano e ingles con soporte de modo thinking activable y desactivable.
- Function calling y tool use, con soporte de llamadas paralelas y multiples llamadas paralelas a la misma funcion.
- Modo thinking hibrido: razonamiento explicito opcional, con trazas de hasta 4.096 tokens en entrenamiento.
- Razonamiento matematico de nivel escolar y de competicion (GSM8K, MATH) en modo no razonado y razonado.
- Generacion de codigo (HumanEval, MBPP) y comprension de codigo en el preentrenamiento.
- Capacidades de agente multi-paso, con baterias internas de agente en ingles e italiano y baterias especificas de robotica y sanidad.
- Manejo del bloque de "no llamada": pedir argumentos faltantes, rechazar herramientas no disponibles y responder sin herramientas.
- Capacidades multilingues limitadas a italiano e ingles en la practica, con exposicion residual a ES, FR y PT.

## Casos de uso

- Asistentes de atencion al cliente en italiano: el modelo gestiona conversaciones multi-turno con hasta 32k tokens de contexto y puede invocar herramientas de consulta de pedidos o estado de cuenta, con un BFCL non-live de 72.2 que indica buena seleccion de funciones.
- Integracion en pipelines de agente con tool calling: las llamadas paralelas (BFCL parallel 79.0) permiten resolver en un solo turno varias consultas independientes, lo que reduce latencia en orquestadores tipo ReAct.
- Generacion de codigo asistida en produccion: HumanEval 46.3 pass@1 y soporte de function calling permiten integrarlo en asistentes de IDE o en tareas de autocompletado con contexto de repositorio.
- Tutoria y resolucion de problemas matematicos en italiano: GSM8K italiano 59.4 en modo no razonado, adecuado para un asistente educativo que priorice respuestas rapidas y verificables.
- Agentes de robotica con instrucciones bilingues: la bateria de robot agent alcanza 82.0, por encima de la version anterior (80.5) y cerca de Domyn-Edge-SFT (82.7), lo que lo hace util en prototipos de control por lenguaje natural.
- Asistencia sanitaria en italiano: la bateria de healthcare agent en italiano sube a 71.5 (desde 65.1), adecuada para triaje conversacional o extraccion de datos con herramientas, siempre con supervision humana.
- Clasificacion y enrutado de intenciones con rechazo controlado: el bloque de irrelevancia (BFCL irrelevance 76.2, live_irrelevance 86.1) permite decidir cuando no invocar ninguna herramienta.

## Benchmarks y rendimiento

Resultados del harness propio del autor, decodificacion greedy, thinking desactivado salvo indicacion contraria. No son envios oficiales a leaderboards y no se midio la variacion entre ejecuciones.

| Test | SFT v3.2 | SFT v4 | Villanova2-2B | Domyn-Edge-SFT |
|---|---:|---:|---:|---:|
| BFCL overall (formula propia), prompt de entrenamiento / bare | 37.6 / 34.8 | 39.8 / 39.0 | 40.3 / – | – |
| BFCL non-live / live | 56.4 / 61.5 | 72.2 / 62.8 | 78.1 / 62.0 | – |
| BFCL parallel / parallel_multiple | 45.0 / 34.0 | 79.0 / 62.0 | – | – |
| BFCL parallel / parallel_multiple, bare prompt | 7.5 / 10.0 | 73.0 / 36.0 | – | – |
| BFCL irrelevance / live_irrelevance | 78.7 / 86.2 | 76.2 / 86.1 | 81.9 / – | – |
| BFCL multi-turn | 8.4 | 7.5 | – | – |
| WorkBench | 18.5 | 16.7 | 20.2 | – |
| Baterias internas de agente EN / IT / v4 | 61.5 / 66.0 / 63.6 | 62.4 / 66.1 / 63.8 | 43.9 / 38.9 / 52.2 | – |
| Robot agent battery (bilingue) | 80.5 | 82.0 | – | 82.7 |
| Healthcare agent battery (italiano) | 65.1 | 71.5 | – | 72.3 |
| Agent battery, 100 casos | 95 | 95 | – | 89 |

| Test | Thinking | SFT v3.2 | SFT v4 | Villanova2-2B |
|---|---|---:|---:|---:|
| GSM8K ingles (1.319) | off | 61.5 | 64.8 | 76.4 |
| GSM8K italiano (1.319) | off | 52.5 | 59.4 | 66.1 |
| MATH-500 | off | 37.8 | 38.0 | 66.6 |
| GSM8K ingles | on | 53.7 (21.8%) | 60.9 (17.4%) | 79.2 |
| GSM8K italiano | on | 52.3 (24.9%) | 59.0 (20.3%) | 72.8 |
| MATH-500 | on | 36.0 (48.8%) | 38.4 (43.6%) | 70.4 |

| Test | SFT v3.2 | SFT v4 | Villanova2-2B | Domyn-Edge-SFT |
|---|---:|---:|---:|---:|
| IFEval, instruction-level loose (prompt-level strict) | 77.0 (65.2) | 79.5 (68.4) | 83.1 | 84.8 |
| MMLU / MMLU italiano (5-shot) | 54.8 / 51.4 | 55.0 / 51.7 | 53.3 / 50.9 | 59.9 / 49.9 |
| HellaSwag / italiano (acc_norm) | 66.2 / 60.2 | 66.2 / 60.5 | 69.0 / 62.1 | 63.7 / 47.4 |
| ARC-Challenge / italiano (acc_norm) | 45.9 / 45.0 | 46.9 / 45.1 | 47.5 / 47.1 | 37.5 / 32.6 |
| HumanEval / MBPP (pass@1) | 46.3 / 36.0 | 46.3 / 35.0 | 43.3 / 41.6 | 38.4 / 41.8 |

Calidad conversacional (Qwen3.6-35B-A3B como juez, escala 0-10): single-turn 7.13 en v4 (7.18 en v3.2); 30 conversaciones multi-turno, dos tercios con herramientas, 5.88 en v4 frente a 7.63 de Domyn-Edge-SFT. El autor senala que una sola generacion del mismo modelo puede mover la puntuacion single-turn hasta 1.4 puntos, por lo que v3.2 y v4 estan empatados en chat.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 6-7 GB solo para pesos, mas overhead de KV cache; con contexto de 32k la cache crece de forma significativa.
- Cuantizacion a 8 bits: aproximadamente 3,5-4 GB; a 4 bits: aproximadamente 2-2,5 GB (estimacion a partir del numero de parametros; el autor no publica cuantizaciones).
- GPU recomendadas: A100 40/80 GB o H100 para despliegues de produccion con contexto largo y concurrencia; RTX 4090 (24 GB), RTX 3090 (24 GB) o L40S para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion a 4-8 bits, y en bf16 en tarjetas de 12 GB o mas con contexto reducido.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving; llama.cpp y Ollama requieren conversion a GGUF, no publicada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL overall | GSM8K EN (off) | IFEval | Licencia |
|---|---|---:|---:|---:|---:|---|
| zagreus-3B-sft-v4 | ~3B | 32k (64k YaRN) | 39.8 | 64.8 | 79.5 | no disponible |
| Villanova2-2B | ~2B | no disponible | 40.3 | 76.4 | 83.1 | no disponible |
| Domyn-Edge-SFT | no disponible | no disponible | no disponible | no disponible | 84.8 | no disponible |

Frente a Villanova2-2B, zagreus-3B-sft-v4 queda por detras en matematicas e IFEval, pero supera claramente en llamadas paralelas (79.0 frente a datos no publicados del rival) y en baterias internas de agente en italiano (66.1 frente a 38.9). Frente a Domyn-Edge-SFT, esta por detras en calidad conversacional multi-turno (5.88 frente a 7.63) y en IFEval, aunque lo supera en MMLU italiano, HellaSwag italiano y ARC-Challenge. Las variantes RL del propio autor (rl-tooluse-v3) son la alternativa natural dentro de la misma familia para tareas de agente.

## Limitaciones y advertencias

- El modo thinking no se detiene con suficiente frecuencia: entre el 17% y el 20% de las respuestas de GSM8K y el 44% de las de MATH-500 en modo thinking se truncan a 8k tokens, y el modo thinking rinde por debajo del modo no razonado en GSM8K ingles.
- Las tareas de agente multi-paso que dependen de resultados previos de herramientas son debiles: BFCL multi-turn 7.5 y calidad multi-turno de 5.9 frente a 7.6 de Domyn-Edge-SFT.
- Puede equivocarse al hacer aritmetica sobre resultados devueltos por herramientas; el autor recomienda verificarlos.
- Licencia no decidida: no hay autorizacion explicita para uso comercial y el modelo se declara "no es un lanzamiento".
- Idiomas efectivos limitados a italiano e ingles; el soporte de ES, FR y PT es residual del preentrenamiento.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de toxicidad en la informacion disponible.
- No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni mediciones de latencia o throughput.
- Los benchmarks son del harness propio del autor, con una sola ejecucion y sin medir variacion entre ejecuciones; no son comparables con envios oficiales a leaderboards.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giux78/zagreus-3B-sft-v4
- Variante RL de matematicas: https://huggingface.co/giux78/zagreus-3B-sft-v4-rl-math
- Variante RL de tool use: https://huggingface.co/giux78/zagreus-3B-sft-v4-rl-tooluse
- Variante RL de tool use v3 (recomendada por el autor para agentes): https://huggingface.co/giux78/zagreus-3B-sft-v4-rl-tooluse-v3
