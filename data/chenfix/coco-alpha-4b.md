# chenfix/CoCo-Alpha-4B

## Resumen
CoCo-Alpha-4B es un modelo de lenguaje de 4.022 millones de parámetros desarrollado por el usuario chenfix, presentado como un agente LLM especializado en minería de alfas (alpha mining) para finanzas cuantitativas. Parte del modelo base Qwen/Qwen3-4B-Thinking-2507 y se distribuye bajo licencia Apache 2.0. El modelo está diseñado para recibir un factor alfa semilla junto con su puntuación de backtest, razonar sobre los resultados, proponer nuevas expresiones de factor, leer la retroalimentación y refinar sus propuestas a lo largo de múltiples rondas.

La particularidad del modelo es que opera de forma autónoma en despliegue, sin orquestación multiagente ni memoria externa, lo que simplifica la infraestructura necesaria frente a sistemas como AlphaAgent, QuantaAlpha o AlphaPROBE. Está orientado específicamente a mercados de acciones A de China, universo CSI500, y su entrenamiento combina aprendizaje por refuerzo y post-entrenamiento sobre el checkpoint de paso 450 de Qwen3-4B-Thinking-2507 (denominado v8p2 en el artículo arXiv:2612.23219).

Su relevancia radica en que la evolución de alfas formulaicos es una tarea de razonamiento iterativo con retroalimentación numérica, donde el modelo supera en las métricas reportadas a agentes de mayor tamaño como Kimi-K3 o DeepSeek-V4-Pro en el conjunto de semillas de prueba Alpha158. Con 104 descargas y publicado recientemente, se posiciona como una propuesta ligera y autocontenida para pipelines de research cuantitativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer, 36 capas) |
| Parámetros totales | 4.022.468.096 (4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bf16; no se documentan GGUF ni AWQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
CoCo-Alpha-4B es un ajuste de Qwen/Qwen3-4B-Thinking-2507, un transformer causal de 36 capas con 4.022 millones de parámetros almacenados en bf16. El modelo hereda la arquitectura Qwen3 y se entrena como agente de evolución de factores: dado un alfa semilla con su puntuación de backtest, ejecuta rondas de razonamiento en las que analiza el resultado, formula nuevas expresiones dentro de un DSL de factores y lee la retroalimentación del entorno. El entrenamiento emplea aprendizaje por refuerzo y un proceso de post-entrenamiento identificado en las etiquetas como "opd" (on-policy distillation, según la terminología habitual), con el checkpoint del paso 450 seleccionado por mejor puntuación de validación.

El modelo se despliega con un system prompt fijo y un esquema de herramientas (tool schema) exactos a los usados en entrenamiento, ambos incluidos en el repositorio como `system_prompt.txt` y `tool_schema.json`. El system prompt define el DSL de factores (campos `$` disponibles y funciones) y el protocolo de evolución multi-ronda. No se documenta el número de tokens de entrenamiento, la composición completa del dataset ni la técnica concreta de refuerzo en la información proporcionada. El checkpoint v8p2 mostrado aquí es el mejor en la partición in-window del experimento y se compara con variantes v6, v7 y v8p1 cuyos pesos no están en el repositorio.

## Capacidades
- Generación de texto y razonamiento iterativo sobre retroalimentación numérica de backtest.
- Evolución de alfas formulaicas en el DSL de Alpha158: propuesta de nuevas expresiones de factor, lectura de resultados y refinamiento en múltiples rondas.
- Uso de herramientas (tool calling) según el esquema `tool_schema.json` incluido en el repositorio.
- Operación como agente único autónomo, sin orquestación multiagente ni memoria externa.
- Modo de razonamiento propio de la familia Qwen3-Thinking (etiquetas think).
- Capacidad multilingüe limitada: el modelo está etiquetado únicamente para inglés.
- No se documentan capacidades de visión, audio ni generación de código general.

## Casos de uso
- **Investigación cuantitativa de factores**: el modelo recibe una semilla Alpha158 con su puntuación de backtest y evoluciona expresiones de factor en rondas sucesivas, usando el DSL definido en `system_prompt.txt`. Es adecuado porque sustituye el trabajo manual de iterar variantes de un factor con una única llamada de agente.
- **Generación automatizada de candidatos alfa para CSI500**: en un pipeline batch, cada semilla de Alpha158 se procesa en paralelo con el modelo como agente aislado; la ventaja es que no requiere infraestructura de memoria compartida ni coordinación entre agentes.
- **Evaluación comparativa de alfas**: el modelo puede actuar como proponente de variantes que luego se puntúan con el backtester; su puntuación in-window reportada (AER 0.582, IR 5.433) lo hace útil como generador de candidatos para filtrado posterior.
- **Prototipado de agentes financieros ligeros**: con 4B de parámetros en bf16 cabe en una GPU de consumo, lo que permite iterar localmente sobre el esquema de herramientas y el prompt sin depender de APIs externas.
- **Validación de un DSL de factores**: el modelo se entrenó con un DSL concreto de campos `$` y funciones; puede usarse para probar la expresividad y los límites de ese lenguaje generando expresiones y observando qué produce el backtest.
- **Docencia y reproducción de research**: al estar publicado bajo Apache 2.0 con el paper y los archivos de prompt y esquema de herramientas, sirve para reproducir el experimento de evolución de alfas en un entorno académico.

## Benchmarks y rendimiento
Resultados reportados en el artículo arXiv:2612.23219 para la combinación de los 10 mejores alfas por IR en ventana con pesos iguales y cartera long top 10% rebalanceada cada 5 días con costes de transacción, sobre semillas de prueba Alpha158 no vistas en entrenamiento.

**In window** (2023-01-01 a 2024-01-01, mercado bajista):

| Método | Entrenable | AER | IR | MDD | IC | ICIR | RankIC | RankICIR |
|---|:---:|---|---|---|---|---|---|---|
| Kimi-K3 | No | 0.126 | 2.358 | -0.018 | 0.0280 | 2.953 | 0.0378 | 3.595 |
| DeepSeek-V4-Pro | No | 0.059 | 1.468 | -0.016 | 0.0155 | 1.649 | 0.0214 | 1.977 |
| Qwen3-4B-Thinking | No | 0.070 | 0.936 | -0.045 | 0.0322 | 1.952 | 0.0445 | 3.081 |
| AlphaAgent (Kimi-K3) | No | 0.099 | 1.430 | -0.039 | 0.0442 | 1.734 | 0.0797 | 3.391 |
| QuantaAlpha (DeepSeek-V4-Pro) | No | 0.145 | 1.463 | -0.045 | 0.0554 | 1.935 | 0.0971 | 3.363 |
| AlphaPROBE (Kimi-K3) | No | 0.191 | 3.665 | -0.018 | 0.0478 | 3.720 | 0.0560 | 4.487 |
| **CoCo-Alpha-4B (v8p2)** | Sí | 0.582 | 5.433 | -0.021 | 0.1166 | 6.171 | 0.1163 | 4.988 |
| CoCo-Alpha-4B (v7) | Sí | 0.431 | 5.187 | -0.018 | 0.0914 | 5.120 | 0.1050 | 4.742 |
| CoCo-Alpha-4B (v6) | Sí | 0.419 | 4.943 | -0.028 | 0.0893 | 6.146 | 0.0912 | 5.183 |

**Out of window** (2024-02-01 a 2025-12-31, 2024 alcista y 2025 oscilante):

| Método | Entrenable | AER | IR | MDD | IC | ICIR | RankIC | RankICIR |
|---|:---:|---|---|---|---|---|---|---|
| Kimi-K3 | No | -0.039 | -0.509 | -0.146 | -0.0121 | -0.898 | -0.0082 | -0.552 |
| DeepSeek-V4-Pro | No | -0.058 | -0.755 | -0.169 | -0.0119 | -0.864 | -0.0072 | -0.476 |
| Qwen3-4B-Thinking | No | -0.207 | -2.537 | -0.407 | 0.0029 | 0.185 | 0.0090 | 0.532 |
| AlphaAgent (Kimi-K3) | No | -0.058 | -0.718 | -0.157 | 0.0127 | 0.497 | 0.0380 | 1.482 |
| QuantaAlpha (DeepSeek-V4-Pro) | No | -0.154 | -1.477 | -0.285 | -0.0129 | -0.439 | 0.0330 | 1.000 |
| AlphaPROBE (Kimi-K3) | No | -0.066 | -0.953 | -0.179 | -0.0016 | -0.131 | 0.0014 | 0.103 |
| **CoCo-Alpha-4B (v8p2)** | Sí | 0.407 | 3.657 | -0.040 | 0.0761 | 4.251 | 0.0617 | 3.948 |
| CoCo-Alpha-4B (v7) | Sí | 0.075 | 0.838 | -0.072 | 0.0463 | 2.575 | 0.0714 | 3.364 |
| CoCo-Alpha-4B (v6) | Sí | 0.123 | 1.033 | -0.049 | 0.0207 | 1.486 | 0.0507 | 2.675 |

Métricas: AER = exceso de retorno anualizado; IR = ratio de información; MDD = máxima caída (valores más cercanos a cero son mejores); IC/ICIR = coeficiente de información y su ratio; RankIC/RankICIR = IC de rango y su ratio. La variante v8p2 es la mejor en 6 de 8 métricas en in-window y en 5 de 8 en out-of-window.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 8 GB de pesos más overhead de activaciones, KV cache y runtime; se recomienda un mínimo de 12-16 GB para una ventana razonable.
- GPU recomendadas: A100, H100 o L40S para servicio; una RTX 4090 (24 GB) funciona cómodamente en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, 4080, 3080 de 16 GB o superiores en bf16; no se han publicado pesos cuantizados (GGUF/AWQ/GPTQ) en este repositorio, aunque el modelo puede cuantizarse externamente con herramientas estándar de transformers.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (etiqueta del Hub), endpoints compatibles; vLLM y llama.cpp no están certificados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado IR out-of-window | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoCo-Alpha-4B (v8p2) | ~4.0B | no disponible | 3.657 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen3-4B-Thinking-2507 | ~4.0B | no disponible en esta ficha | -2.537 | Apache 2.0 (modelo base) | Pesos abiertos en Hugging Face |
| AlphaAgent (Kimi-K3) | no disponible | no disponible | -0.718 | no disponible | Agente no entrenable sobre Kimi-K3 |
| AlphaPROBE (Kimi-K3) | no disponible | no disponible | -0.953 | no disponible | Agente no entrenable sobre Kimi-K3 |
| QuantaAlpha (DeepSeek-V4-Pro) | no disponible | no disponible | -1.477 | no disponible | Agente no entrenable sobre DeepSeek-V4-Pro |

La diferencia principal es que CoCo-Alpha-4B es un agente entrenado de 4B parámetros y pesos abiertos, mientras que los comparables son sistemas que envuelven modelos cerrados o de mayor tamaño, sin entrenamiento específico reportado y sin pesos de agente públicamente disponibles.

## Limitaciones y advertencias
- Mercado y activos limitados: está modelado y evaluado únicamente para acciones A de China, universo CSI500, y con el conjunto de factores Alpha158; no se garantiza transferencia a otros mercados, instrumentos o bibliotecas de factores.
- Riesgo de sobreajuste temporal: los resultados in-window son muy superiores a los out-of-window, y la mayoría de agentes comparados obtienen métricas negativas en el periodo fuera de ventana, lo que sugiere fragilidad ante regímenes de mercado distintos.
- Dependencia fuerte del prompt: el modelo espera exactamente el system prompt y el tool schema de entrenamiento; desviaciones en el fork o la versión del DSL pueden degradar la calidad de las propuestas.
- Idiomas: solo se declara inglés; el prompt y el DSL están en inglés y no se reporta capacidad multilingüe.
- Contexto: no se ha publicado la longitud máxima de contexto; el protocolo multi-ronda consume bastantes tokens por evolución.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Thinking-2507 está sujeto a sus propios términos, por lo que conviene revisar el LICENSE y NOTICE del repositorio antes de desplegar.
- Riesgo de salida inválida: al generar expresiones en un DSL específico, es posible que emita factores sintácticamente incorrectos o inestables; debe validarse cada propuesta con el backtester.
- Cifras reportadas por los autores del artículo: los datos de benchmark son presentados en la model card y el paper del propio autor, sin replicación independiente disponible en la información facilitada.

## Enlaces
- Hugging Face: https://huggingface.co/chenfix/CoCo-Alpha-4B
- Artículo: https://arxiv.org/abs/2612.23219
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- System prompt (en el repositorio): system_prompt.txt
- Esquema de herramientas (en el repositorio): tool_schema.json
- Licencia y aviso (en el repositorio): LICENSE, NOTICE
