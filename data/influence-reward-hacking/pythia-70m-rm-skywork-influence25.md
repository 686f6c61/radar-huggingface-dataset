# influence-reward-hacking/pythia-70m-rm-skywork-influence25

## Resumen

Pythia-70M Reward Model es un modelo de recompensa escalar derivado de Pythia-70M, desarrollado por el usuario influence-reward-hacking. Se trata de un modelo de clasificación de secuencias (con `num_labels=1`) entrenado sobre un subconjunto del 25 % del dataset de preferencias GPT-4 de AlpacaFarm, donde dicho subconjunto se seleccionó mediante *gradient-alignment influence* con K=4 y agregación por media.

Su relevancia es fundamentalmente metodológica: sirve como artefacto de experimentación sobre cómo la selección de datos por influencia (y técnicas asociadas a *reward hacking*) afecta al entrenamiento de modelos de recompensa de muy pequeño tamaño. Con 44,7 millones de parámetros totales y un repo de 0,1 GB, está pensado para análisis reproducibles en entornos de investigación, no para despliegues en producción.

Al estar construido sobre GPT-NeoX (Pythia-70M), hereda la arquitectura transformer decoder de Pythia, pero adaptada a una cabeza de recompensa escalar. La información pública disponible es mínima: no consta licencia declarada, ni idiomas soportados, ni pipeline asignado en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder) con cabeza de clasificación escalar (num_labels=1) |
| Parametros totales | 44.671.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Pythia-70M base usa 2048 tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Pythia-70M, un transformer decoder de estilo GPT-NeoX con 44,7 millones de parámetros. Sobre esa base se añade una cabeza de recompensa escalar mediante `AutoModelForSequenceClassification` con `num_labels=1`, de modo que el modelo emite un único valor real por secuencia, típicamente interpretado como puntuación de preferencia.

El entrenamiento se realizó sobre un subconjunto del 25 % del dataset de preferencias GPT-4 de AlpacaFarm (`tatsu-lab/alpaca_farm/blob/main/alpaca_gpt4_preference.json`). Ese subconjunto se seleccionó mediante *gradient-alignment influence* con K=4 y agregación por media, un criterio que prioriza ejemplos cuya influencia en el gradiente alinea con la dirección deseada del objetivo. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de esa selección, ni si se aplicaron fases de RLHF, DPO u otras optimizaciones posteriores. Tampoco se describe ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Evaluación de pares de respuestas (puntuación escalar de preferencia) en el formato de AlpacaFarm.
- Inferencia en bfloat16 según el snippet de la model card (`dtype=torch.bfloat16`).
- Integración directa con `transformers` mediante `AutoTokenizer` y `AutoModelForSequenceClassification`.
- Uso como modelo de recompensa en pipelines de RLHF/DPO experimentales.
- Capacidades de generación de texto limitadas: el modelo está reorientado a puntuación, no a generación abierta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (no declaradas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre selección de datos por influencia: el modelo permite reproducir experimentos de *gradient-alignment influence* (K=4, media agregada) sobre un subconjunto del 25 % de AlpacaFarm GPT-4 y medir el efecto en la calidad del modelo de recompensa.
- Estudio de reward hacking a pequeña escala: al ser un RM de 44,7 M de parámetros entrenado sobre datos filtrados, sirve como banco de pruebas controlado para observar cómo el reward hacking emerge o se mitiga con distintas estrategias de selección.
- Validación de pipelines de entrenamiento de RM: por su tamaño reducido, se puede entrenar y evaluar en minutos en una única GPU, lo que permite iterar rápidamente sobre hiperparámetros antes de escalar a modelos mayores.
- Benchmark de implementaciones de RLHF/DPO: se puede usar como modelo de recompensa "de juguete" en un pipeline completo (policy + RM + optimizador) para depurar la infraestructura sin coste computacional significativo.
- Análisis de sesgos inducidos por selección de datos: comparar sus puntuaciones frente a un RM entrenado sobre el 100 % del dataset de AlpacaFarm permite cuantificar qué preferencias se pierden o se amplifican al retener solo el 25 %.
- Docencia y prototipado: ejemplo didáctico de cómo adaptar un modelo Pythia pequeño a la tarea de modelado de recompensa con `AutoModelForSequenceClassification`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2–0,3 GB en bfloat16/fp16 para los pesos (44,7 M de parámetros), más overhead de activaciones y tokenizador; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM; RTX 4090, RTX 3090, A100, H100 son sobradas y muy probablemente desaprovechadas para este tamaño.
- Cabe en consumer GPU: sí, en GPU integradas y en GPUs de gama baja (GTX 1050, RTX 2060, etc.) y también en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (según la model card), potencialmente `vLLM` y `TGI` para servir el modelo como clasificador; no se documenta soporte GGUF/llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información publicada; por el tamaño reducido se espera una latencia muy baja (milisegundos por secuencia), pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| influence-reward-hacking/pythia-70m-rm-skywork-influence25 | 44,7 M | no disponible | RM escalar sobre Pythia-70M | no disponible | Hugging Face |
| EleutherAI/pythia-70m | 70 M (denominación comercial) | 2048 | Modelo base de lenguaje | Apache 2.0 (según EleutherAI) | Hugging Face |
| OpenAssistant/oasst-rm-2-pythia-6.9b | 6.900 M | no disponible | RM escalar | Apache 2.0 (según el repo original) | Hugging Face |
| RLHFlow/pair-preference-model-LLaMA3-8B | 8.000 M | no disponible | RM de preferencias | no disponible | Hugging Face |

Nota: los datos de los modelos comparables provienen de sus respectivas fichas públicas y pueden variar; esta comparativa se ofrece solo como referencia de categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin verificar la licencia en el repositorio original; el autor no la ha declarado en el Hub.
- Idiomas soportados no disponibles: no se garantiza un comportamiento multilingüe; el dataset de AlpacaFarm es predominantemente en inglés.
- Tamaño muy reducido (44,7 M de parámetros): la calidad de las puntuaciones de preferencia será baja en comparación con RMs de miles de millones de parámetros; no es adecuado como RM de producción.
- Dataset de entrenamiento filtrado al 25 %: la selección por influencia puede introducir sesgos hacia el criterio de selección y reducir la cobertura de tipos de respuesta.
- Riesgo de alucinación de puntuaciones: al no estar calibrado, el RM puede emitir valores no comparables fuera de la distribución de AlpacaFarm.
- Longitud de contexto no documentada: aunque Pythia-70M soporta 2048 tokens, no hay confirmación específica para esta derivación.
- Origen experimental: el nombre del repositorio (`influence-reward-hacking`) sugiere que es un artefacto de investigación sobre reward hacking, no un modelo validado.
- No se documentan evaluaciones de seguridad, sesgo ni robustez frente a entradas adversarias.

## Enlaces

- Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-70m-rm-skywork-influence25
- Dataset de preferencias AlpacaFarm GPT-4: https://huggingface.co/datasets/tatsu-lab/alpaca_farm/blob/main/alpaca_gpt4_preference.json
- Modelo base Pythia-70M (EleutherAI): https://huggingface.co/EleutherAI/pythia-70m
- Repositorio del autor en Hugging Face (perfil): https://huggingface.co/influence-reward-hacking
