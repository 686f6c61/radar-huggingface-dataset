# MHkhan50/agentic-rag-router

## Resumen

Agentic RAG Router es un artefacto de investigación publicado por Muzammal Hussain (usuario MHkhan50) que contiene dos enrutadores neuronales de muy pequeño tamaño (aproximadamente 0,89 M de parámetros cada uno) diseñados para seleccionar, dada únicamente la pregunta del usuario, uno de cinco agentes de question answering ordenados de menor a mayor coste computacional. Los agentes combinan generadores Qwen2.5-1.5B-Instruct y Qwen2.5-7B-Instruct con estrategias que van desde la respuesta directa sin recuperación hasta la recuperación iterativa en hasta tres pasos. El enrutador consume el embedding de `intfloat/multilingual-e5-base` (768 dimensiones) y produce una decisión sobre qué agente invocar.

El interés del modelo no reside en su rendimiento, sino en su valor como evidencia empírica negativa. El paper asociado, *Routers and Cascades Miss a 15-Point Oracle Gap in Multi-Agent RAG*, documenta que un oráculo que eligiese el agente correcto más barato alcanzaría un 61,0 % de accuracy en el conjunto de test de 300 preguntas, mientras que el mejor agente individual llega al 45,7 %. Sin embargo, los enrutadores que solo ven la pregunta —incluidos estos pesos publicados— se quedan a menos de 1,5 puntos de una mezcla fija de agentes con el mismo presupuesto de cómputo, lo que sugiere que el enrutamiento basado solo en la pregunta no captura la información necesaria para explotar esa brecha.

Los pesos se liberan explícitamente para permitir la verificación de los números del paper, no como un enrutador recomendado para producción. El modelo es de tipo "other" en el pipeline de Hugging Face, está etiquetado como `research-only` y solo soporta inglés. Su relevancia actual es metodológica: ofrece un punto de referencia reproducible para quienes investigan enrutamiento y cascadas en sistemas RAG multiagente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward sobre embeddings: sigmoid feature gate, Linear 768→384, LayerNorm, GELU, Dropout, Linear 384→5 (`DynamicNeuralRouter`) |
| Parametros totales | Aproximadamente 0,89 M por enrutador (dos enrutadores: `router_correctness.pt` y `router_oracle.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el enrutador consume un único embedding de pregunta; el límite lo impone el tokenizador de `multilingual-e5-base`, 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (diccionario `{"state_dict": ...}`, cargable con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El enrutador es una red `DynamicNeuralRouter` que recibe el embedding de la pregunta —obtenido con `intfloat/multilingual-e5-base` mediante mean pooling y normalización L2— y aplica una compuerta sigmoide sobre las características de entrada, seguida de una capa lineal de 768 a 384 dimensiones, LayerNorm, activación GELU, dropout y una capa lineal final de 384 a 5. La variante `router_correctness` produce cinco sigmoides (una probabilidad de acierto por agente), mientras que `router_oracle` produce un softmax sobre los cinco agentes para predecir cuál es el correcto más barato. Se publican dos semillas de cinco entrenadas; en cada caso se seleccionó la de menor pérdida de validación.

El entrenamiento se realizó sobre 2.000 preguntas en inglés, 500 de cada uno de los conjuntos de validación de NQ-Open, SQuAD v1.1, HotpotQA (distractor) y MuSiQue-Ans, divididas en 1.400 / 300 / 300 (entrenamiento / validación / test). Cada pregunta fue respondida por los cinco agentes en Kaggle con 2 × T4, y una respuesta se considera correcta con token F1 ≥ 0,6. El cómputo se mide por pregunta en GFLOPs. Los cinco agentes son: `A_direct_small` (Qwen2.5-1.5B-Instruct, sin recuperación), `B_direct_large` (Qwen2.5-7B-Instruct, sin recuperación), `C_rag_small` (Qwen2.5-1.5B-Instruct, una recuperación top-5), `D_rag_large` (Qwen2.5-7B-Instruct, una recuperación top-5) y `E_iterative_large` (Qwen2.5-7B-Instruct, hasta 3 pasos de razonamiento/recuperación). El umbral τ* se elige en validación y se almacena en `config.json`.

## Capacidades

- Clasificación de preguntas en una de cinco estrategias de question answering (respuesta directa pequeña/grande, RAG de un paso pequeña/grande, RAG iterativo grande).
- Predicción de probabilidad de acierto por agente (cinco sigmoides) en la variante `router_correctness`.
- Predicción del agente correcto más barato (softmax sobre cinco clases) en la variante `router_oracle`.
- Selección con umbral configurable (τ*) para equilibrar accuracy y cómputo.
- Consumo de embeddings de `intfloat/multilingual-e5-base` con mean pooling y normalización L2.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto: es exclusivamente un clasificador de enrutamiento.
- Capacidades multilingües limitadas: aunque el modelo base de embeddings es multilingüe, el enrutador fue entrenado y evaluado solo en inglés.

## Casos de uso

- Reproducción de resultados de investigación: cargar los pesos y el `config.json` para verificar las cifras del paper sobre las 300 preguntas de test, comparando accuracy y cómputo frente al oráculo y a la mezcla fija.
- Línea base en estudios de enrutamiento RAG: usar `router_correctness` y `router_oracle` como referencia negativa al diseñar enrutadores que sí vean pasajes recuperados o respuestas candidatas.
- Análisis de la brecha oráculo-enrutador: instrumentar el enrutador para medir cuánto se aleja de la cota superior del 61,0 % en distintos subconjuntos de preguntas (NQ-Open, SQuAD, HotpotQA, MuSiQue).
- Evaluación de políticas de coste: ajustar τ* en validación para trazar curvas accuracy-cómputo y comparar con la mezcla fija de agentes en el rango de 15,6–17,6 TFLOPs por pregunta.
- Docencia y divulgación: ejemplo compacto (menos de 1 M de parámetros) de un enrutador neuronal con compuerta sigmoide, útil para explicar arquitecturas de enrutamiento en sistemas multiagente.
- Auditoría de pipelines RAG existentes: integrar el enrutador como sonda para estimar, solo con la pregunta, qué fracción de consultas se beneficiaría de un agente más caro, antes de desplegar recuperación iterativa.

## Benchmarks y rendimiento

Resultados de test publicados en la model card (300 preguntas):

| Enrutador / política | Accuracy | Computo vs agente mas fuerte |
|---|---|---|
| `router_correctness` (agente más barato con P(correct) ≥ 0,80, si no E) | 45,3 % | 97 % |
| `router_oracle` (top agente, τ* = 0) | 43,7 % | 72 % |
| Agente E solo (el más fuerte) | 45,7 % | 100 % |
| Oráculo (cota superior) | 61,0 % | 61 % |

Media de accuracy en el rango de cómputo compartido del paper (15,6–17,6 TFLOPs por pregunta, 5 semillas): enrutador de corrección 0,456 ± 0,002, kNN (k = 15) 0,457, mezcla fija de agentes sin enrutador 0,452. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para el enrutador: insignificante (menos de 1 M de parámetros en FP32, unos pocos MB); el coste real lo domina el modelo de embeddings `intfloat/multilingual-e5-base` (aproximadamente 278 M de parámetros, ~1,1 GB en FP32).
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente para el enrutador y el encoder de embeddings.
- Cabe en cualquier GPU consumer; no requiere A100 ni H100 para el enrutador. Los agentes subyacentes (Qwen2.5-1.5B y 7B) sí condicionan el despliegue real del sistema completo.
- Opciones de despliegue: PyTorch nativo con `torch.load(..., weights_only=True)` y `transformers` para el encoder; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para el enrutador.
- Latencia y throughput: no disponibles en la información proporcionada; el paper reporta cómputo por pregunta en GFLOPs, no latencias medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agentic RAG Router (`router_correctness`) | ~0,89 M | No aplica (embedding de pregunta) | 45,3 % accuracy, 97 % cómputo | Apache 2.0 | Hugging Face, 35 descargas |
| Agentic RAG Router (`router_oracle`) | ~0,89 M | No aplica | 43,7 % accuracy, 72 % cómputo | Apache 2.0 | Hugging Face |
| kNN (k = 15) sobre embeddings e5 | No paramétrico | No aplica | 0,457 accuracy media (rango 15,6–17,6 TFLOPs) | No aplica | Baseline del paper |
| Mezcla fija de agentes sin enrutador | 0 | No aplica | 0,452 accuracy media (mismo rango) | No aplica | Baseline del paper |

No se dispone de comparación con enrutadores comerciales o de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Enrutamiento basado solo en la pregunta: el enrutador nunca ve pasajes recuperados ni respuestas, lo que el paper identifica como causa de la brecha de 15 puntos frente al oráculo.
- Solo inglés: el test previsto con inglés y roman urdu mezclados no se ha ejecutado.
- Los agentes, prompts y umbral de corrección están fijados; un enrutador entrenado para estos cinco agentes no se transfiere a otros sin reentrenamiento.
- Uso exclusivamente de investigación (`research-only`): no es un enrutador recomendado para producción.
- Licencia Apache 2.0 permite uso comercial del código y pesos, pero la model card restringe explícitamente el uso a investigación; conviene revisar esta tensión antes de cualquier despliegue.
- Riesgo de alucinación no aplica directamente al enrutador (es un clasificador), pero sí a los agentes subyacentes que selecciona.
- Sesgos: no documentados en la información disponible; el sesgo de los conjuntos de entrenamiento (NQ-Open, SQuAD, HotpotQA, MuSiQue) puede propagarse a las decisiones de enrutamiento.
- Cifras de accuracy por debajo del mejor agente individual en el caso de `router_oracle` (43,7 % frente a 45,7 %), lo que subraya que el enrutamiento no aporta ganancia en este diseño.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/agentic-rag-router
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24464707
- Código y pipeline de datos (GitHub): https://github.com/MHKhan50/agentic-rag-router
- Software (Zenodo): https://doi.org/10.5281/zenodo.24339546
- Modelo base de embeddings: https://huggingface.co/intfloat/multilingual-e5-base
