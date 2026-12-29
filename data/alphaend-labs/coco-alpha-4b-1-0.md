# alphaend-labs/coco-alpha-4b-1.0

## Resumen

CoCo-Alpha-4B es un LLM agente de 4.000 millones de parámetros especializado en *alpha mining* (minería de factores alfa) para finanzas cuantitativas. Lo desarrolla alphaend-labs y parte de Qwen3-4B-Thinking-2507, sobre el que se ha aplicado un post-entrenamiento con aprendizaje por refuerzo. Dado un factor alfa semilla y su puntuación de backtest, el agente razona sobre los resultados, propone nuevas expresiones de factor, lee la retroalimentación del entorno y refina sus propuestas a lo largo de múltiples rondas.

El modelo opera de forma autónoma en despliegue, sin orquestación multi-agente ni memoria externa, y está orientado al mercado de acciones A de China (universo CSI500). Su relevancia radica en que un modelo de 4B entrenado específicamente supera en su tarea a agentes basados en modelos mucho mayores no entrenables (Kimi-K3, DeepSeek-V4-Pro) en métricas de backtest como exceso de rentabilidad anualizado (AER) e information ratio (IR). El checkpoint publicado corresponde al paso de entrenamiento 450 y se reporta en el artículo como CoCo-Alpha-4B (v8p2).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, 36 capas) |
| Parámetros totales | 4.022.468.096 (4B, bf16) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3ForCausalLM de 36 capas con 4B parámetros en bf16 del modelo base Qwen/Qwen3-4B-Thinking-2507. Sobre esa base se ha realizado un post-entrenamiento con aprendizaje por refuerzo (etiquetas `reinforcement-learning`, `opd`, `post-train`), orientado a la evolución iterativa de factores alfa. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas adicionales como DPO o RLHF.

La innovación principal es el protocolo de evolución multi-ronda: el agente recibe un factor semilla y su puntuación de backtest, razona, propone expresiones en un DSL de factores definido en el prompt de sistema, lee la retroalimentación y refina. El despliegue requiere el prompt de sistema exacto (`system_prompt.txt`) y el esquema de herramientas (`tool_schema.json`) incluidos en el repositorio, que definen el DSL y el protocolo de evolución. El checkpoint publicado corresponde al paso 450, seleccionado por mejor puntuación de validación.

## Capacidades

- Razonamiento iterativo sobre resultados de backtest y evolución de factores alfa en múltiples rondas.
- Generación de expresiones de factor en un DSL específico (campos `$` y funciones disponibles definidos en el prompt de sistema).
- Uso de herramientas (tool calling) conforme al esquema `tool_schema.json`.
- Operación autónoma como agente único, sin orquestación multi-agente ni memoria externa.
- Modo de razonamiento tipo *thinking* heredado del modelo base Qwen3-4B-Thinking.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Generación automatizada de factores alfa para carteras cuantitativas: el agente evoluciona factores semilla sobre el universo CSI500 y propone expresiones candidatas que se evalúan con backtest, reduciendo el trabajo manual de investigación.
- Investigación de estrategias sistemáticas en acciones A de China: integrado en un pipeline que ejecuta backtests y devuelve puntuaciones, el modelo refina factores ronda a ronda dentro de la ventana de evolución.
- Selección de cartera basada en factores: los factores generados se combinan con ponderación igual tras normalización z-score para construir carteras long top-10% con rebalanceo cada 5 días de negociación.
- Prototipado rápido de pipelines de *alpha mining*: al ser un modelo de 4B desplegable localmente, permite iterar sobre el protocolo de evolución sin depender de APIs de modelos mayores.
- Evaluación comparativa de agentes financieros: sirve como referencia entrenable frente a agentes no entrenables (Kimi-K3, DeepSeek-V4-Pro, AlphaAgent, QuantaAlpha, AlphaPROBE) en benchmarks de evolución de alfa.
- Automatización de tareas de razonamiento con tool calling en dominios financieros estructurados: el esquema de herramientas y el DSL permiten integrarlo en entornos que ejecutan y validan expresiones de forma programática.
- Despliegue en entornos con recursos limitados: su tamaño de 4B permite inferencia en GPU de consumo, a diferencia de los modelos de referencia de mayor tamaño.

## Benchmarks y rendimiento

Resultados de evolución de alfa sobre semillas de test Alpha158 (no vistas en entrenamiento) en el mercado CSI500. Para cada método se combinan los top-10 alfas por IR en ventana con pesos iguales tras normalización z-score; cartera long top-10% de acciones, rebalanceo cada 5 días de negociación con costes de transacción. MDD: valores más cercanos a cero son mejores.

**En ventana** (2023-01-01 a 2024-01-01, mercado bajista):

| Método | Entrenable | AER↑ | IR↑ | MDD↑ | IC↑ | ICIR↑ | RankIC↑ | RankICIR↑ |
|---|:---:|---|---|---|---|---|---|---|
| Kimi-K3 | No | 0.126 | 2.358 | -0.018 | 0.0280 | 2.953 | 0.0378 | 3.595 |
| DeepSeek-V4-Pro | No | 0.059 | 1.468 | -0.016 | 0.0155 | 1.649 | 0.0214 | 1.977 |
| Qwen3-4B-Thinking | No | 0.070 | 0.936 | -0.045 | 0.0322 | 1.952 | 0.0445 | 3.081 |
| AlphaPROBE (Kimi-K3) | No | 0.191 | 3.665 | -0.018 | 0.0478 | 3.720 | 0.0560 | 4.487 |
| CoCo-Alpha-4B (v7) | Sí | 0.431 | 5.187 | -0.018 | 0.0914 | 5.120 | 0.1050 | 4.742 |
| **CoCo-Alpha-4B (v8p2), este modelo** | Sí | **0.582** | **5.433** | -0.021 | **0.1166** | **6.171** | **0.1163** | 4.988 |

**Fuera de ventana** (2024-02-01 a 2025-12-31, 2024 alcista y 2025 oscilante):

| Método | Entrenable | AER↑ | IR↑ | MDD↑ | IC↑ | ICIR↑ | RankIC↑ | RankICIR↑ |
|---|:---:|---|---|---|---|---|---|---|
| Kimi-K3 | No | -0.039 | -0.509 | -0.146 | -0.0121 | -0.898 | -0.0082 | -0.552 |
| DeepSeek-V4-Pro | No | -0.058 | -0.755 | -0.169 | -0.0119 | -0.864 | -0.0072 | -0.476 |
| Qwen3-4B-Thinking | No | -0.207 | -2.537 | -0.407 | 0.0029 | 0.185 | 0.0090 | 0.532 |
| AlphaPROBE (Kimi-K3) | No | -0.066 | -0.953 | -0.179 | -0.0016 | -0.131 | 0.0014 | 0.103 |
| CoCo-Alpha-4B (v7) | Sí | 0.075 | 0.838 | -0.072 | 0.0463 | 2.575 | **0.0714** | 3.364 |
| **CoCo-Alpha-4B (v8p2), este modelo** | Sí | **0.407** | **3.657** | **-0.040** | **0.0761** | **4.251** | 0.0617 | **3.948** |

AER: exceso de rentabilidad anualizado; IR: information ratio; MDD: máximo drawdown; IC/ICIR: information coefficient y su IR; RankIC/RankICIR: rank IC y su IR. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.022 millones de parámetros en bf16 los pesos ocupan aproximadamente 8 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño de 4B sugiere que podría caber en GPU de consumo, pero no se especifican modelos concretos.
- Opciones de despliegue: transformers (biblioteca indicada en el Hub) y text-generation-inference (etiqueta `text-generation-inference`); soporte de endpoints compatible (`endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrenable | IR en ventana | IR fuera de ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CoCo-Alpha-4B (este modelo) | 4B | Sí | 5.433 | 3.657 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Thinking-2507 (base) | 4B | No | 0.936 | -2.537 | no disponible en la ficha | Hugging Face |
| AlphaPROBE (Kimi-K3) | no disponible | No | 3.665 | -0.953 | no disponible | no disponible |
| AlphaAgent (Kimi-K3) | no disponible | No | 1.430 | -0.718 | no disponible | no disponible |
| QuantaAlpha (DeepSeek-V4-Pro) | no disponible | No | 1.463 | -1.477 | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; el modelo genera expresiones en un DSL que debe validarse antes de ejecutar backtests reales.
- Limitaciones de contexto o idioma: solo se declara soporte de inglés y no se especifica la longitud de contexto; el dominio está restringido a finanzas cuantitativas y al mercado CSI500.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar los archivos LICENSE y NOTICE del repositorio.
- Requisito crítico de despliegue: el agente espera el prompt de sistema exacto (`system_prompt.txt`) y el esquema de herramientas (`tool_schema.json`) usados en entrenamiento; desviarse de ese formato puede degradar el comportamiento.
- Los resultados de v6, v7 y v8p1 aparecen en el artículo, pero sus pesos no están en este repositorio.
- Los resultados de backtest no garantizan rendimiento futuro; el rendimiento fuera de ventana es sensible a las condiciones de mercado (bajista en 2023 frente a alcista/oscilante en 2024-2025).
- En la ventana de evaluación, Qwen3-1.7B no pudo ordenarse en 30 de los 49 días de rebalanceo de 2023, por lo que no se reporta.

## Enlaces

- Hugging Face: https://huggingface.co/alphaend-labs/coco-alpha-4b-1.0
- Paper: https://arxiv.org/abs/2612.23219
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Archivos de uso en el repositorio: `system_prompt.txt`, `tool_schema.json`, `LICENSE`, `NOTICE`
