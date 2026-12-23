# alphaend-labs/coco-alpha-4b-1.0

## Resumen

CoCo-Alpha-4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por alphaend-labs, especializado en la minería de factores alfa (alpha mining) para finanzas cuantitativas. Parte del modelo base Qwen/Qwen3-4B-Thinking-2507 y se ha ajustado mediante aprendizaje por refuerzo y post-entrenamiento para actuar como un agente autónomo que, dada una expresión de factor semilla y su puntuación de backtest, razona sobre los resultados y propone expresiones de factor mejoradas en múltiples rondas.

El modelo opera sin orquestación multiagente ni memoria externa: en cada ronda emite etiquetas think con su razonamiento y, a continuación, llamadas a herramienta en formato JSON para evaluar factores. Está orientado al mercado de acciones A de China (universo CSI500) y su relevancia radica en que un modelo de solo 4B parámetros supera en sus propios benchmarks a agentes basados en modelos mucho mayores como Kimi-K3 en la tarea de evolución de factores alfa.

La licencia es Apache-2.0, lo que facilita su uso en investigación y desarrollo. El repositorio ocupa 8,1 GB e incluye el prompt de sistema y el esquema de herramientas necesarios para reproducir el protocolo de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM), 36 capas |
| Parámetros totales | 4.022.468.096 (4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantización | no disponible (pesos publicados en bf16; compatible con cuantizaciones estándar de transformers/vLLM) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

CoCo-Alpha-4B es un ajuste fino del modelo Qwen/Qwen3-4B-Thinking-2507, un transformer causal de 36 capas con 4B parámetros en precisión bf16. El entrenamiento se realizó mediante post-entrenamiento con aprendizaje por refuerzo (RL) y una técnica denominada OPD (según las etiquetas del repositorio), orientada a mejorar la capacidad del modelo para razonar sobre resultados de backtest y proponer factores alfa cada vez mejores.

El checkpoint publicado corresponde al paso de entrenamiento 450, seleccionado por obtener la mejor puntuación de validación. El modelo fue entrenado con un prompt de sistema específico que define un DSL de factores (campos `$` disponibles y funciones) y un protocolo de evolución multi-ronda, junto con un esquema de herramientas que incluye la función `evaluate_factor`. Durante el entrenamiento, la herramienta devolvía respuestas de éxito o fallo con el valor de `Information_Ratio_with_cost`, y el modelo aprendía a interpretar esa retroalimentación para refinar sus propuestas. Los datos de entrenamiento corresponden al mercado de acciones A de China (CSI500, 2023).

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think) antes de emitir la respuesta final.
- Llamada a herramientas (tool calling / function calling) en formato JSON mediante bloques `tool_call`, con el esquema `evaluate_factor`.
- Razonamiento multi-paso y evolución iterativa de factores alfa a lo largo de múltiples rondas (hasta 5 rondas por semilla en la evaluación).
- Interpretación de retroalimentación estructurada (éxito/fallo y valores numéricos de backtest) para refinar propuestas.
- Generación de expresiones de factor en un DSL específico con campos `$` y funciones como `ZSCORE`, `REGBETA` y `SEQUENCE`.
- Operación como agente autónomo sin orquestación multiagente ni memoria externa.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Investigación en factores alfa: el modelo recibe una expresión de factor semilla y su Information Ratio y propone variantes mejoradas en varias rondas, lo que acelera la exploración del espacio de factores en un pipeline de investigación cuantitativa.
- Automatización de pipelines de backtest: integrar el modelo con un backtester propio que implemente el DSL del prompt de sistema permite generar y evaluar candidatos de factor de forma iterativa sin intervención humana.
- Generación de expresiones en DSL financiero: el modelo produce expresiones válidas con funciones como `ZSCORE` y `REGBETA` sobre campos de precio y volumen, útiles para prototipado rápido de señales.
- Agente de razonamiento con tool calling en producción: su soporte de tool calling y su formato de mensajes compatible con vLLM y endpoints OpenAI permiten desplegarlo como agente que consulta servicios externos de evaluación.
- Evaluación comparativa de agentes: sirve como referencia de bajo coste (4B parámetros) frente a agentes basados en modelos mucho mayores en tareas de evolución de factores.
- Investigación en aprendizaje por refuerzo aplicado a finanzas: el checkpoint y el protocolo de evaluación documentado facilitan reproducir experimentos de RL sobre tareas de minería de factores.
- Prototipado de estrategias cuantitativas en entornos de investigación: con un backtester compatible, el modelo puede generar carteras de factores top-10 combinados con pesos iguales tras normalización z-score, como en el protocolo de evaluación del autor.

## Benchmarks y rendimiento

Resultados de evolución de alfa sobre semillas de test Alpha158 (no vistas en entrenamiento) en el mercado CSI500. Para cada método se combinan los 10 mejores alfas por IR en ventana con pesos iguales tras normalización z-score; la cartera va larga en el 10% superior de acciones y rebalancea cada 5 días de negociación con costes de transacción.

**En ventana** (2023-01-01 a 2024-01-01, mercado bajista):

| Método | AER | IR | MDD | IC | ICIR | RankIC | RankICIR |
|---|---|---|---|---|---|---|---|
| Qwen3-4B-Thinking (base, agente único) | 0,070 | 0,936 | -0,045 | 0,0322 | 1,952 | 0,0445 | 3,081 |
| Kimi-K3 (agente único) | 0,126 | 2,358 | -0,018 | 0,0280 | 2,953 | 0,0378 | 3,595 |
| AlphaPROBE (Kimi-K3, multiagente) | 0,191 | 3,665 | -0,018 | 0,0478 | 3,720 | 0,0560 | 4,487 |
| CoCo-Alpha-4B (este modelo) | 0,582 | 5,433 | -0,021 | 0,1166 | 6,171 | 0,1163 | 4,988 |

**Fuera de ventana** (2024-02-01 a 2025-12-31, 2024 alcista seguido de 2025 oscilante):

| Método | AER | IR | MDD | IC | ICIR | RankIC | RankICIR |
|---|---|---|---|---|---|---|---|
| Qwen3-4B-Thinking (base, agente único) | -0,207 | -2,537 | -0,407 | 0,0029 | 0,185 | 0,0090 | 0,532 |
| Kimi-K3 (agente único) | -0,039 | -0,509 | -0,146 | -0,0121 | -0,898 | -0,0082 | -0,552 |
| AlphaPROBE (Kimi-K3, multiagente) | -0,066 | -0,953 | -0,179 | -0,0016 | -0,131 | 0,0014 | 0,103 |
| CoCo-Alpha-4B (este modelo) | 0,407 | 3,657 | -0,040 | 0,0761 | 4,251 | 0,0617 | 3,948 |

AER: retorno excedente anualizado; IR: ratio de información; MDD: máxima caída; IC/ICIR: coeficiente de información y su IR; RankIC/RankICIR: IC de rango y su IR. Para MDD, valores más cercanos a cero son mejores. El autor indica que el paper incluye todos los baselines (AlphaAgent, QuantaAlpha, AlphaPROBE con Kimi-K3 y DeepSeek-V4-Pro, y otros agentes de un solo LLM).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB para los pesos (4B parámetros a 2 bytes por parámetro), más memoria para KV cache y activaciones; con contexto de 32.768 tokens la memoria adicional puede ser significativa.
- GPU recomendadas: A100, H100 o GPUs con al menos 16-24 GB de VRAM para bf16 con contexto largo; RTX 4090 (24 GB) es adecuada para bf16 con contexto moderado.
- Compatibilidad con GPU de consumo: sí, cabe en GPUs de consumo de gama alta como RTX 4090; en GPUs de 8-12 GB sería necesario cuantizar.
- Opciones de despliegue: vLLM (el autor proporciona ejemplo con `--max-model-len 32768 --enable-auto-tool-choice --tool-call-parser hermes --reasoning-parser qwen3`), transformers, y endpoints compatibles con OpenAI. No se documentan ejemplos con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en evolución de alfa (IR en ventana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoCo-Alpha-4B | 4B | 32.768 tokens | 5,433 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Thinking-2507 (base) | 4B | no disponible en la información | 0,936 | Apache-2.0 (según modelo base) | Hugging Face |
| Kimi-K3 (agente único) | no disponible | no disponible | 2,358 | no disponible | no disponible |
| AlphaPROBE (Kimi-K3, multiagente) | no disponible | no disponible | 3,665 | no disponible | no disponible |

La comparativa se limita a los baselines reportados por el autor en la model card; no se dispone de datos de parámetros ni contexto de los modelos competidores.

## Limitaciones y advertencias

- El entorno de backtest (backend de `evaluate_factor` y datos de mercado) no se incluye en el repositorio; el agente requiere un backtester propio que implemente el DSL del prompt de sistema.
- El modelo fue entrenado con datos del mercado de acciones A de China (CSI500, 2023); no se ha evaluado en otros mercados, universos o frecuencias.
- Los resultados de backtest no garantizan rendimiento futuro; el modelo se publica solo para fines de investigación y no constituye asesoramiento de inversión.
- El modelo espera un prompt de sistema y un esquema de herramientas exactos (incluidos en el repositorio como `system_prompt.txt` y `tool_schema.json`); desviarse de ellos puede degradar el comportamiento.
- Idiomas soportados limitados al inglés según los metadatos.
- Riesgo de alucinación en la generación de expresiones de factor o en la interpretación de resultados no documentado explícitamente, pero inherente a modelos generativos.
- No se documentan sesgos conocidos en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaend-labs/coco-alpha-4b-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio alternativo citado en la model card: https://huggingface.co/chenfix/CoCo-Alpha-4B
- Archivos auxiliares en el repositorio: `system_prompt.txt` y `tool_schema.json`
- Paper citado (referencia BibTeX en la model card): wu2026cocoalpha, "CoCo-Alpha: Continual Co-Evolvin..." (título truncado en la información disponible; no se proporciona URL)
