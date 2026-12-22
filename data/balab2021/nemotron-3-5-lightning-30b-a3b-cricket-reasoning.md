# Balab2021/Nemotron-3.5-Lightning-30B-A3B-Cricket-Reasoning

## Resumen

Nemotron-3.5-Lightning-30B-A3B-Cricket-Reasoning es un ajuste fino por SFT de parámetros completos del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por el usuario Balab2021. El modelo está especializado en razonamiento aritmético sobre cricket T20 International: cálculo de run rate, required rate, proyecciones, strike rate y hitos (milestones). Se entrenó sobre 458.247 trazas de razonamiento verificadas paso a paso del dataset CricketData-T20-Reasoning-Qwen3.8-Full.

La arquitectura subyacente es nemotron_h (familia Nemotron de NVIDIA), con un total de 30.000 millones de parámetros y aproximadamente 3.000 millones activos por token (configuración MoE, indicada por el sufijo A3B). Mantiene el contexto de 256K tokens del modelo base y el formato nativo de razonamiento de Nemotron con etiquetas think, terminando la respuesta con la línea "Final answer: <number>".

Su relevancia radica en que demuestra una mejora medible en un dominio muy concreto: la precisión en un conjunto de 600 preguntas de validación pasa del 89,6% en el modelo base al 97,0% tras el ajuste, con una reducción de tokens generados de 1.700 a 519 de media y eliminación total de truncamientos a 6.144 tokens. Es un caso de estudio de especialización vertical sobre un modelo MoE grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (transformer MoE, segun nomenclatura A3B del modelo base) |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (según el sufijo A3B; no verificado) |
| Longitud de contexto | 256K tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un modelo MoE de 30B parámetros totales y ~3B activos con arquitectura nemotron_h y ventana de contexto de 256K tokens. El ajuste fue de parámetros completos (incluidas las capas MTP, multi-token prediction), entrenado con Megatron-Bridge 0.6.1 (contenedor NeMo 26.08.01) sobre 2 nodos de 8 GPU H100 80GB, con paralelismo TP2 / SP / EP8, recomputación selectiva y precisión BF16.

El entrenamiento usó 458.247 filas de entrenamiento (se descartaron 455 con más de 3.300 tokens de razonamiento), una época, secuencias empaquetadas de 4.096 tokens (73.263 paquetes, 97,7% de eficiencia) y pérdida calculada solo sobre el turno del asistente. Optimizador Adam (beta2 0,95, weight decay 0,1), learning rate 5e-6 con decaimiento coseno hasta 5e-7 y 30 pasos de warmup. Batch global de 128 secuencias empaquetadas (~524K tokens por paso), 573 pasos en total. Pérdida de validación final de 0,371 (0,394 en el paso 100). El turno del asistente se entrena en el formato nativo de razonamiento de Nemotron (etiquetas think y respuesta final en la línea "Final answer: <number>").

## Capacidades

- Razonamiento aritmético paso a paso sobre cricket T20 International: run rate, required rate, proyecciones, strike rate y milestones.
- Generación de texto en formato conversacional (pipeline text-generation, compatible con endpoints).
- Modo de razonamiento activable mediante `enable_thinking=True` en vLLM o Transformers.
- Salida estructurada con la línea final "Final answer: <number>" cuando se usa el system prompt del dataset.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo está especializado en cadenas de razonamiento aritmético de dominio.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.
- Capacidades generales de código, matemáticas fuera del dominio o conocimiento general: no documentadas tras el ajuste.

## Casos de uso

- Análisis en directo de partidos T20: el modelo calcula run rate actual y required rate a partir del marcador y las bolas restantes, usando su cadena de razonamiento para mostrar los pasos intermedios antes de la respuesta numérica.
- Proyecciones de puntuación final: dado el estado de un innings, estima la puntuación proyectada al final de las 20 overs y la compara con objetivos de victoria, aprovechando el entrenamiento específico en proyecciones.
- Cálculo de strike rate y eficiencia de bateadores: responde consultas sobre strike rate individual o de equipo con el formato de respuesta "Final answer: <number>".
- Seguimiento de hitos (milestones): determina cuántas carreras o bolas faltan para alcanzar un hito (medio siglo, century, récord de equipo), tarea en la que el modelo alcanza un 99,6% de precisión en la evaluación.
- Asistente de análisis para medios o comentaristas: integrado como backend de un chatbot que responde preguntas numéricas sobre el partido en curso, con respuestas más concisas que el modelo base (519 tokens de media frente a 1.700).
- Evaluación de escenarios hipotéticos ("what-if"): simula cómo cambia el required rate si caen wickets o se anotan ciertas carreras en las bolas restantes, un caso típico de razonamiento multi-paso aritmético.
- Generación de informes post-partido: produce resúmenes numéricos de rendimiento (run rate por over, strike rates, hitos alcanzados) a partir de datos estructurados del partido.
- Fine-tuning base para otros dominios deportivos: al ser un SFT completo documentado con hiperparámetros, sirve como receta reproducible para especializar modelos MoE grandes en dominios numéricos concretos.

## Benchmarks y rendimiento

Evaluación sobre 600 preguntas de partidos no vistos, con 4 muestras por pregunta (temperatura 1,0, top_p 0,95):

| Metrica | Modelo base | Fine-tuned |
|---|---|---|
| Precisión global | 89,6% | 97,0% |
| Chase rate | 77,8% | 94,1% |
| Milestone | 99,4% | 99,6% |
| Run rate | 91,8% | 97,1% |
| Tokens generados (media) | 1.700 | 519 |
| Truncados a 6.144 tokens | 4,9% | 0,0% |
| Pérdida de validación final | no disponible | 0,371 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 65,8 GB en safetensors BF16; la inferencia en BF16 requiere aproximadamente 60 GB de VRAM solo para pesos, más memoria para KV cache y activaciones, por lo que no cabe en GPU de consumo.
- GPU recomendadas: H100 80GB (usada en entrenamiento con 16 GPU), A100 80GB o configuraciones multi-GPU con tensor parallelism.
- En GPU de consumo (RTX 4090 de 24 GB) solo sería viable con cuantización agresiva (por ejemplo 4 bits, ~15-18 GB), no disponible en la información proporcionada; no se documentan pesos GGUF.
- Opciones de despliegue: vLLM y Transformers (mencionados en la model card), con `enable_thinking=True`. Soporte de llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles. Como referencia indirecta, el modelo ajustado genera 519 tokens de media frente a 1.700 del base, lo que reduce el coste de inferencia por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-Cricket-Reasoning | 30B totales / ~3B activos | 256K | 97,0% en benchmark de cricket T20 | nvidia-open-model-license | Hugging Face (22 descargas, 0 likes) |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 30B totales / ~3B activos | 256K | 89,6% en el mismo benchmark | nvidia-open-model-license | Hugging Face (modelo oficial de NVIDIA) |
| Alternativas especializadas en cricket T20 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (especialización en razonamiento aritmético de cricket) en la documentación proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste se centra exclusivamente en aritmética de cricket T20 International; el rendimiento en otras tareas (código, conocimiento general, otros deportes) no está documentado y previsiblemente se degrada respecto al modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado fuera del dominio; dentro del dominio, el 3,0% de respuestas incorrectas en el benchmark indica que persiste un margen de error numérico.
- Limitaciones de idioma: los idiomas soportados no están documentados; el dataset de entrenamiento tiene nombres en inglés y el system prompt está en inglés.
- Restricciones de licencia: la nvidia-open-model-license (etiquetada como "other") impone condiciones adicionales sobre el uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- Recuento de parámetros no verificado: el tamaño de 30B y los ~3B activos provienen del nombre del modelo y no de un recuento verificado de pesos.
- Modelo de nicho con muy baja adopción (22 descargas, 0 likes) y sin validación comunitaria; no se recomienda su uso en producción sin evaluación propia.
- Requiere el system prompt específico del dataset para obtener el formato "Final answer: <number>"; sin él, el comportamiento de salida no está garantizado.
- El entrenamiento se realizó con 16 GPU H100 80GB; reproducir el ajuste completo exige infraestructura de alto coste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Balab2021/Nemotron-3.5-Lightning-30B-A3B-Cricket-Reasoning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/Balab2021/CricketData-T20-Reasoning-Qwen3.8-Full
- Métricas de entrenamiento (Weights & Biases): https://wandb.ai/balabala76/nemotron35-cricket-reasoning/runs/8qh82u2z
