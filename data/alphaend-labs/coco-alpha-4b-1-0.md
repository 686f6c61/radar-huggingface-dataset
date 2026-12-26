# alphaend-labs/coco-alpha-4b-1.0

## Resumen

CoCo-Alpha-4B es un modelo de lenguaje de 4.022.468.096 parámetros (4B, formato bf16) desarrollado por alphaend-labs, especializado en *alpha mining* para finanzas cuantitativas. Se construye como un ajuste fino de Qwen/Qwen3-4B-Thinking-2507 y utiliza la librería `transformers` con pesos en safetensors. El modelo actúa como agente autónomo: dada una factor alpha semilla y su puntuación de backtest, razona sobre los resultados, propone nuevas expresiones de factor, lee la retroalimentación y refina sus propuestas a lo largo de múltiples rondas, sin orquestación multi-agente ni memoria externa.

El modelo está entrenado específicamente para mercados China A-shares y el universo CSI500, con un protocolo de evolución multi-ronda definido mediante un system prompt y un esquema de herramientas incluidos en el repositorio (`system_prompt.txt` y `tool_schema.json`). Es relevante porque demuestra que un modelo de 4B ajustado con refuerzo puede superar a agentes basados en modelos fronterizos no entrenables (como Kimi-K3 o DeepSeek-V4-Pro) en las métricas de backtest evaluadas.

La publicación asociada es arXiv:2612.23219, y la licencia es Apache-2.0, lo que permite uso comercial. El modelo está optimizado principalmente para inglés y para la tarea concreta de minería de factores alfa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parámetros totales | 4.022.468.096 (4B, bf16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (pesos en bf16; no se listan cuantizaciones específicas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Thinking-2507, un transformer causal de 36 capas con 4B parámetros en bf16. Sobre esa base se aplica un post-entrenamiento con refuerzo (tags: reinforcement-learning, opd, post-train) orientado a la tarea de alpha mining y al uso de herramientas (tool-use). El entrenamiento incorpora un protocolo de evolución multi-ronda en el que el agente opera de forma autónoma sin orquestación multi-agente ni memoria externa.

El checkpoint utilizado corresponde al paso de entrenamiento 450 (mejor puntuación de validación) y se identifica en el artículo como CoCo-Alpha-4B (v8p2). Existen otras variantes de entrenamiento (v6, v7, v8p1) cuyos pesos no están en este repositorio. Los datos de entrenamiento específicos (número de tokens, composición del dataset) no están disponibles en la información proporcionada. El modelo requiere el system prompt y el esquema de herramientas exactos usados en entrenamiento para funcionar correctamente, que definen un DSL de factores (campos `$` disponibles y funciones) y el protocolo de evolución multi-ronda.

## Capacidades

- Generación de texto y razonamiento orientado a la evolución de factores alpha.
- Propuesta y refinamiento de expresiones de factor en un DSL específico definido por el system prompt.
- Uso de herramientas (tool calling) mediante el esquema `tool_schema.json`.
- Operación como agente autónomo en múltiples rondas de evolución: lee el backtest, razona, propone y refina.
- Evaluación propia de resultados de backtest (AER, IR, MDD, IC, ICIR, RankIC, RankICIR) para la mejora iterativa.
- Capacidad monolingüe en inglés.
- No se reportan capacidades de visión, audio ni otras modalidades.
- No se detalla si dispone de modo de razonamiento explícito con etiquetas think, aunque el modelo base pertenece a la familia Qwen3-Thinking.

## Casos de uso

- Minería de factores alfa automatizada: el agente recibe una factor semilla y su backtest, y evoluciona la expresión a lo largo de rondas para mejorar métricas como IR o AER en el universo CSI500.
- Investigación cuantitativa en China A-shares: búsqueda iterativa de señales dentro del DSL de factores definido por el system prompt y el esquema de herramientas.
- Pipelines de descubrimiento de señales: integración del agente como componente autónomo que llama a herramientas de backtest y consume la retroalimentación sin necesidad de orquestación multi-agente.
- Evaluación comparativa de agentes financieros: banco de pruebas para medir la mejora de un modelo ajustado con refuerzo frente a modelos fronterizos no entrenables en tareas de alpha mining.
- Generación de candidatos para carteras long-only: los alphas propuestos se rankean por IR y se combinan con pesos iguales tras normalización z-score, con rebalanceo cada 5 días de negociación y costes de transacción.
- Experimentación con protocolos de evolución multi-ronda: validación de flujos de trabajo que requieren memoria de resultados previos y refinamiento iterativo de propuestas.
- Investigación metodológica sobre post-entrenamiento con refuerzo (RL, OPD) para tareas de finanzas cuantitativas.

## Benchmarks y rendimiento

Resultados en el mercado CSI500 con semillas de prueba Alpha158 (no vistas en entrenamiento). Para cada método, los 10 mejores alfas por IR en ventana se combinan con pesos iguales tras normalización z-score; la cartera va larga en el 10% superior y se rebalancea cada 5 días de negociación con costes. En MDD, valores más cercanos a cero son mejores.

**En ventana** (ventana de evolución, 2023-01-01 a 2024-01-01, mercado bajista):

| Método | Entrenable | AER↑ | IR↑ | MDD↑ | IC↑ | ICIR↑ | RankIC↑ | RankICIR↑ |
|---|:---:|---|---|---|---|---|---|---|
| Kimi-K3 | No | 0,126 | 2,358 | -0,018 | 0,0280 | 2,953 | 0,0378 | 3,595 |
| DeepSeek-V4-Pro | No | 0,059 | 1,468 | -0,016 | 0,0155 | 1,649 | 0,0214 | 1,977 |
| Qwen3-4B-Thinking | No | 0,070 | 0,936 | -0,045 | 0,0322 | 1,952 | 0,0445 | 3,081 |
| AlphaAgent (Kimi-K3) | No | 0,099 | 1,430 | -0,039 | 0,0442 | 1,734 | 0,0797 | 3,391 |
| AlphaPROBE (Kimi-K3) | No | 0,191 | 3,665 | -0,018 | 0,0478 | 3,720 | 0,0560 | 4,487 |
| CoCo-Alpha-4B (v6) | Sí | 0,419 | 4,943 | -0,028 | 0,0893 | 6,146 | 0,0912 | 5,183 |
| CoCo-Alpha-4B (v7) | Sí | 0,431 | 5,187 | -0,018 | 0,0914 | 5,120 | 0,1050 | 4,742 |
| CoCo-Alpha-4B (v8p1) | Sí | 0,210 | 3,696 | -0,015 | 0,0659 | 4,585 | 0,0814 | 4,672 |
| **CoCo-Alpha-4B (v8p2), este modelo** | Sí | **0,582** | **5,433** | -0,021 | **0,1166** | **6,171** | **0,1163** | 4,988 |

**Fuera de ventana** (2024-02-01 a 2025-12-31, 2024 alcista seguido de 2025 oscilante):

| Método | Entrenable | AER↑ | IR↑ | MDD↑ | IC↑ | ICIR↑ | RankIC↑ | RankICIR↑ |
|---|:---:|---|---|---|---|---|---|---|
| Kimi-K3 | No | -0,039 | -0,509 | -0,146 | -0,0121 | -0,898 | -0,0082 | -0,552 |
| DeepSeek-V4-Pro | No | -0,058 | -0,755 | -0,169 | -0,0119 | -0,864 | -0,0072 | -0,476 |
| Qwen3-4B-Thinking | No | -0,207 | -2,537 | -0,407 | 0,0029 | 0,185 | 0,0090 | 0,532 |
| AlphaPROBE (Kimi-K3) | No | -0,066 | -0,953 | -0,179 | -0,0016 | -0,131 | 0,0014 | 0,103 |
| CoCo-Alpha-4B (v6) | Sí | 0,123 | 1,033 | -0,049 | 0,0207 | 1,486 | 0,0507 | 2,675 |
| CoCo-Alpha-4B (v7) | Sí | 0,075 | 0,838 | -0,072 | 0,0463 | 2,575 | **0,0714** | 3,364 |
| CoCo-Alpha-4B (v8p1) | Sí | -0,042 | -0,550 | -0,115 | 0,0069 | 0,432 | 0,0122 | 0,658 |
| **CoCo-Alpha-4B (v8p2), este modelo** | Sí | **0,407** | **3,657** | **-0,040** | **0,0761** | **4,251** | 0,0617 | **3,948** |

AER: exceso de retorno anualizado; IR: ratio de información; MDD: máxima caída; IC/ICIR: coeficiente de información y su IR; RankIC/RankICIR: IC de rango y su IR. Un guion (--) indica que el backtest rechazó el compuesto top-10 de Qwen3-1.7B, que solo es rankeable en 17 de los 49 días de rebalanceo de 2023 (se requieren al menos 20).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-9 GB para los pesos (4B parámetros a 2 bytes), más overhead de contexto y activaciones.
- GPU recomendadas: GPU con al menos 16 GB de VRAM para bf16 cómodo; GPU con 8 GB solo mediante cuantización (no se listan formatos cuantizados específicos en la información).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y tarjetas de 16 GB; en 8 GB requiere cuantización no documentada.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"`; etiquetas de la Hugging Face Hub: text-generation-inference (TGI) y endpoints_compatible. No se documentan vLLM, llama.cpp ni Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrenable | Contexto | Licencia | Rendimiento (en ventana, AER/IR) |
|---|---|---|---|---|---|
| CoCo-Alpha-4B (v8p2) | 4B | Sí | No disponible | Apache-2.0 | 0,582 / 5,433 |
| Qwen3-4B-Thinking (base) | 4B | No | No disponible | No disponible en la información | 0,070 / 0,936 |
| Kimi-K3 | No disponible | No | No disponible | No disponible | 0,126 / 2,358 |
| DeepSeek-V4-Pro | No disponible | No | No disponible | No disponible | 0,059 / 1,468 |
| AlphaPROBE (Kimi-K3) | No disponible | No | No disponible | No disponible | 0,191 / 3,665 |

El modelo supera a los agentes comparados en la mayoría de métricas en ventana y mantiene el mejor AER e IR fuera de ventana, aunque en esta última ventana AlphaPROBE y otros modelos presentan RankIC competitivos.

## Limitaciones y advertencias

- Alto riesgo de sobreajuste a la tarea y al mercado de entrenamiento: resultados fuera de ventana muestran degradación en varios métodos comparados, y las métricas del propio modelo en 2025 oscilante requieren validación adicional.
- Especialización estrecha: el modelo está entrenado para alpha mining en China A-shares (CSI500) y depende del system prompt y del esquema de herramientas exactos; su uso fuera de ese protocolo no está garantizado.
- Idiomas: solo inglés; no se garantiza funcionamiento en castellano ni en otros idiomas.
- Riesgo de alucinación en la generación de expresiones de factor y en la interpretación de retroalimentaciones de backtest; las métricas reportadas se basan en backtests con costes, pero el modelo no sustituye la validación independiente.
- Sesgos desconocidos: no se documentan sesgos específicos en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3-4B-Thinking-2507 tiene su propia licencia que debe verificarse por separado.
- Restricción técnica: los pesos de otras variantes (v6, v7, v8p1) no están en este repositorio; la reproducibilidad experimental depende del checkpoint del paso 450.
- Uso responsable en producción: los resultados de backtest no implican rendimiento futuro y deben considerarse experimentales.

## Enlaces

- Hugging Face: https://huggingface.co/alphaend-labs/coco-alpha-4b-1.0
- Artículo: https://arxiv.org/abs/2612.23219
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Archivos del repositorio: `system_prompt.txt` y `tool_schema.json` (incluidos en el repositorio de Hugging Face)
