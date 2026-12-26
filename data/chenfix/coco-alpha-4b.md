# chenfix/CoCo-Alpha-4B

## Resumen

CoCo-Alpha-4B es un agente LLM de 4.000 millones de parametros especializado en *alpha mining* para finanzas cuantitativas. Lo desarrolla el autor de Hugging Face `chenfix` (repositorio `chenfix/CoCo-Alpha-4B`) y parte de `Qwen/Qwen3-4B-Thinking-2507`. Su funcion es recibir un factor alpha semilla junto con su puntuacion de backtest y evolucionarlo en varias rondas: razona sobre los resultados, propone nuevas expresiones de factor, lee la retroalimentacion y refina sus propuestas.

El modelo opera en solitario en despliegue, sin orquestacion multiagente ni memoria externa, y esta orientado al mercado de acciones A de China (universo CSI500). Su relevancia practica es que un modelo de 4B, entrenado especificamente para esta tarea, supera a agentes single-LLM y multi-LLM de mayor tamano (Kimi-K3, DeepSeek-V4-Pro con AlphaAgent, QuantaAlpha y AlphaPROBE) en metricas de backtest como retorno anualizado excesivo, ratio de informacion, IC y RankIC, tanto dentro como fuera de ventana.

La arquitectura es un transformer causal denso (`Qwen3ForCausalLM`, 36 capas) con pesos en bf16, publicados en safetensors, y licencia Apache-2.0, lo que permite uso comercial sin restricciones significativas. El checkpoint corresponde al paso de entrenamiento 450, seleccionado por mejor puntuacion de validacion y reportado como CoCo-Alpha-4B (v8p2) en el articulo arXiv:2612.23219.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso Qwen3 (`Qwen3ForCausalLM`, 36 capas) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

CoCo-Alpha-4B se construye sobre `Qwen/Qwen3-4B-Thinking-2507`, un transformer causal denso de 36 capas y 4.022.468.096 parametros. No es un modelo MoE ni hibrido: todos los parametros participan en cada inferencia. El ajuste fino parte de un modelo base con modo de razonamiento ("thinking"), y el modelo final conserva esa capacidad de razonar antes de proponer expresiones de factor.

El entrenamiento se etiqueta en la model card y en los metadatos del Hub con `reinforcement-learning`, `opd` (destilacion on-policy, por sus siglas habituales en la literatura) y `post-train`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO convencionales. El checkpoint publicado es el paso 450, elegido por mejor puntuacion de validacion, e identificado en el articulo como variante v8p2. Existen otras variantes de entrenamiento (v6, v7 y v8p1) cuyos pesos no estan en este repositorio.

La innovacion principal es el bucle de evolucion de alfas: el agente recibe un factor semilla y su backtest, genera expresiones en un DSL de factores (campos `$` y funciones definidos en un prompt de sistema), invoca herramientas definidas en un esquema JSON y usa la retroalimentacion del backtest para refinar la siguiente ronda. No hay orquestacion multiagente: un unico modelo gestiona el ciclo completo.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking": el modelo reflexiona sobre los resultados de backtest antes de emitir propuestas.
- Generacion y refinamiento de expresiones de factor en un DSL especifico, con campos y funciones definidos en el prompt de sistema.
- Tool calling / function calling mediante un esquema JSON incluido en el repositorio (`tool_schema.json`).
- Razonamiento iterativo multironda: propone, lee retroalimentacion y ajusta, sin memoria externa ni varios agentes.
- Evaluacion de metricas financieras de backtest a partir de la retroalimentacion recibida (IC, IR, drawdown, etc., tal como se reportan en los benchmarks).
- Capacidad multilingue limitada al ingles segun los metadatos; no se declara soporte de espanol ni otros idiomas.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Investigacion cuantitativa en acciones A de China: usar el modelo para evolucionar factores semilla en el universo CSI500, iterando sobre el DSL de factores con retroalimentacion real de backtest; el modelo fue entrenado y evaluado en ese mercado, por lo que es el escenario natural de uso.
- Generacion automatizada de candidatos de alfa: integrar el modelo en un pipeline que reciba semillas de la libreria Alpha158 y produzca expresiones nuevas en cada ronda, reduciendo el trabajo manual de exploracion de factores.
- Sistemas de investigacion sin orquestacion compleja: al operar como agente unico con tool calling, se puede desplegar en entornos donde montar frameworks multiagente resulta costoso o arriesgado.
- Evaluacion de estrategias long-only con rebalanceo periodico: los benchmarks del modelo usan carteras con el 10% superior de acciones por z-score y rebalanceo cada 5 dias habiles, de modo que el modelo encaja en ese tipo de simulacion.
- Pruebas de robustez fuera de ventana: el modelo mantuvo metricas positivas (AER 0.407, IR 3.657) en el periodo 2024-02 a 2025-12, lo que permite usarlo como base para validar ideas antes de su despliegue en produccion.
- Prototipado de agentes financieros en GPU de consumo: con 4B parametros y pesos bf16, cabe en tarjetas de 8-16 GB (segun precision) y permite iterar rapidamente en local.
- Investigacion academica reproducible: el paper arXiv:2612.23219 y los archivos de prompt y esquema permiten reproducir el protocolo de evolucion de alfas con un modelo abierto y licencia permisiva.

## Benchmarks y rendimiento

Resultados de evolucion de alfas sobre semillas de prueba Alpha158 (no vistas en entrenamiento) en el mercado CSI500. La cartera combina los 10 mejores alfas por IR con pesos iguales tras normalizar por z-score, va larga en el 10% superior de acciones y rebalancea cada 5 dias habiles con costes de transaccion.

**En ventana** (2023-01-01 a 2024-01-01, mercado bajista):

| Metodo | Entrenable | AER↑ | IR↑ | MDD↑ | IC↑ | ICIR↑ | RankIC↑ | RankICIR↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Kimi-K3 | No | 0.126 | 2.358 | -0.018 | 0.0280 | 2.953 | 0.0378 | 3.595 |
| DeepSeek-V4-Pro | No | 0.059 | 1.468 | -0.016 | 0.0155 | 1.649 | 0.0214 | 1.977 |
| Qwen3-4B-Thinking | No | 0.070 | 0.936 | -0.045 | 0.0322 | 1.952 | 0.0445 | 3.081 |
| AlphaAgent (Kimi-K3) | No | 0.099 | 1.430 | -0.039 | 0.0442 | 1.734 | 0.0797 | 3.391 |
| QuantaAlpha (Kimi-K3) | No | 0.046 | 0.498 | -0.060 | 0.0450 | 2.042 | 0.0752 | 3.604 |
| AlphaPROBE (Kimi-K3) | No | 0.191 | 3.665 | -0.018 | 0.0478 | 3.720 | 0.0560 | 4.487 |
| CoCo-Alpha-4B (v6) | Si | 0.419 | 4.943 | -0.028 | 0.0893 | 6.146 | 0.0912 | 5.183 |
| CoCo-Alpha-4B (v8p2), este modelo | Si | **0.582** | **5.433** | -0.021 | **0.1166** | **6.171** | **0.1163** | 4.988 |

**Fuera de ventana** (2024-02-01 a 2025-12-31):

| Metodo | Entrenable | AER↑ | IR↑ | MDD↑ | IC↑ | ICIR↑ | RankIC↑ | RankICIR↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Kimi-K3 | No | -0.039 | -0.509 | -0.146 | -0.0121 | -0.898 | -0.0082 | -0.552 |
| Qwen3-4B-Thinking | No | -0.207 | -2.537 | -0.407 | 0.0029 | 0.185 | 0.0090 | 0.532 |
| AlphaPROBE (Kimi-K3) | No | -0.066 | -0.953 | -0.179 | -0.0016 | -0.131 | 0.0014 | 0.103 |
| CoCo-Alpha-4B (v6) | Si | 0.123 | 1.033 | -0.049 | 0.0207 | 1.486 | 0.0507 | 2.675 |
| CoCo-Alpha-4B (v7) | Si | 0.075 | 0.838 | -0.072 | 0.0463 | 2.575 | **0.0714** | 3.364 |
| CoCo-Alpha-4B (v8p2), este modelo | Si | **0.407** | **3.657** | **-0.040** | **0.0761** | **4.251** | 0.0617 | **3.948** |

AER: retorno anualizado excesivo; IR: ratio de informacion; MDD: caida maxima; IC/ICIR: coeficiente de informacion y su IR; RankIC/RankICIR: IC por rangos y su IR. Un guion doble (--) indica que el backtest rechazo el compuesto top-10 de Qwen3-1.7B, rankeable en solo 17 de los 49 dias de rebalanceo de 2023 (se exigen al menos 20). Unica metrica con ventaja de v7 sobre v8p2: RankIC en ventana (0.0714 frente a 0.0617), y RankICIR en ventana segun la tabla (v6: 5.183 frente a v8p2: 4.988).

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generales de texto en la informacion disponible.

## Requisitos de hardware

- El modelo tiene 4.022.468.096 parametros. En bf16 (precision de publicacion) los pesos ocupan aproximadamente 8 GB, de modo que el repo de 8.1 GB coincide con esa cifra.
- VRAM estimada para inferencia: alrededor de 9-10 GB en bf16 incluyendo cache de activaciones y KV; con cuantizacion a 8 bits, unos 4.5-5 GB; a 4 bits, unos 3-4 GB (estimaciones orientativas, no publicadas por el autor).
- Cabe en GPU de consumo: RTX 4090 (24 GB) en bf16 sin problemas; RTX 4080/4070 Ti Super (16 GB) en bf16 ajustado; RTX 4060 Ti 16 GB y tarjetas de 8-12 GB solo con cuantizacion.
- GPU de datacenter recomendadas: A100, H100, H200 o L40S, donde el modelo ocupa una fraccion minima de la memoria y permite batching elevado.
- Opciones de despliegue: transformers (via incluida en la model card), text-generation-inference (indicado en los tags `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp u Ollama si se generan conversiones GGUF no publicadas.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrenable | AER en ventana | IR en ventana | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| CoCo-Alpha-4B (v8p2) | Agente single-LLM para alfa mining | 4B | Si | 0.582 | 5.433 | Apache-2.0 | Abierto, repo chenfix |
| AlphaPROBE (Kimi-K3) | Agente multi-LLM para alfa mining | No disponible (Kimi-K3) | No | 0.191 | 3.665 | No disponible | No disponible |
| AlphaAgent (Kimi-K3) | Agente multi-LLM para alfa mining | No disponible (Kimi-K3) | No | 0.099 | 1.430 | No disponible | No disponible |
| QuantaAlpha (DeepSeek-V4-Pro) | Agente multi-LLM para alfa mining | No disponible (DeepSeek-V4-Pro) | No | 0.145 | 1.463 | No disponible | No disponible |
| Qwen3-4B-Thinking-2507 | LLM general con thinking (base) | 4B | No | 0.070 | 0.936 | Apache-2.0 | Abierto, Qwen |

La comparativa mide rendimiento segun las tablas del propio articulo. No se dispone de datos de parametros de los modelos de terceros usados dentro de los agentes multi-LLM en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere el prompt de sistema y el esquema de herramientas exactos usados en entrenamiento (`system_prompt.txt` y `tool_schema.json` incluidos en el repo). Sin ellos, el rendimiento es impredecible porque el formato de las expresiones de factor y el protocolo multironda forman parte del entrenamiento.
- Validado exclusivamente en acciones A de China (universo CSI500). Su traslado a otros mercados o activos no esta evaluado.
- Idiomas: solo se declara ingles; no hay soporte documentado de espanol ni de otras lenguas.
- Contexto: la model card no publica la longitud de contexto efectiva del checkpoint; aunque herede la de Qwen3-4B-Thinking-2507, este dato no esta disponible en la informacion proporcionada.
- Ruido de evaluacion: la variabilidad entre variantes de entrenamiento (v6, v7, v8p1 y v8p2) es alta en algunas metricas (por ejemplo, MDD en ventana: -0.015 en v8p1 frente a -0.021 en v8p2; AER en ventana de v8p1 fue 0.210 frente a 0.582 en v8p2). El resultado puede depender del paso de entrenamiento elegido.
- Riesgo de alucinacion: aunque el modelo ejecuta funciones y lee un backtest, las expresiones de factor propuestas pueden ser sintacticamente validas pero economicamente erróneas; se requiere validacion externa antes de invertir.
- Aviso financiero: los resultados de backtest no garantizan rendimientos futuros; los autores aplican costes de transaccion, pero no se detallan otros costes de mercado.
- Uso comercial: licencia Apache-2.0 sin restricciones relevantes, pero el uso en decisiones de inversion reales conlleva responsabilidad regulatoria del operador.
- No se han publicado resultados de benchmarks generales de texto, matematicas o codigo; no se puede evaluar su competencia fuera de la tarea de alpha mining.

## Enlaces

- Hugging Face: https://huggingface.co/chenfix/CoCo-Alpha-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Paper: https://arxiv.org/abs/2612.23219
- Prompt de sistema: system_prompt.txt (dentro del repositorio de Hugging Face)
- Esquema de herramientas: tool_schema.json (dentro del repositorio de Hugging Face)
- Repositorio citado en el ejemplo de uso (distinto del de metadatos): https://huggingface.co/alphaend-labs/coco-alpha-4b-1.0
