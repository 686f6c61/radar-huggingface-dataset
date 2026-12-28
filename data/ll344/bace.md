# Ll344/BACE

## Resumen

BACE es una familia de checkpoints de modelos Qwen2.5-Instruct ajustados mediante aprendizaje por refuerzo para tareas de interacción multiturno y toma de decisiones secuencial. Lo publica el usuario Ll344 en Hugging Face y se distribuye en tres tamaños (1,5B, 3B y 7B parámetros) especializados en tres entornos: ALFWorld (control de entornos domésticos simulados), WebShop (compra en tiendas web simuladas) y Search (búsqueda multi-salto con recuperación de documentos). La idea central es estimar el valor de una acción a partir de un grafo de transiciones observadas, combinando el resultado medio y el mejor resultado de los caminos que siguen a esa acción.

El paquete es relevante para investigadores que trabajan en agentes LLM con aprendizaje por refuerzo por su comparación sistemática entre tamaños de un mismo backbone bajo el mismo método. El tamaño total del repositorio es de 93,6 GB porque agrupa 8 checkpoints independientes en BF16 (los 7B ocupados por varias tareas dominan el volumen) junto a tokenizadores y ficheros de configuración. La model card marca `inference: false`, lo que sugiere que el paquete está pensado para reproducir el entrenamiento y evaluar checkpoints, no como un endpoint listo para servir sin preparación.

La licencia es mixta y por subcarpeta: los checkpoints 1,5B y 7B van bajo Apache 2.0 y los 3B bajo la Qwen Research License Agreement, solo para investigación o evaluación no comercial salvo licencia separada de Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (base Qwen2.5-Instruct), con ajuste por aprendizaje por refuerzo |
| Parametros totales | 1,5B, 3B y 7B segun checkpoint |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-Instruct; no se indica en la ficha del modelo) |
| Tipos de cuantizacion | no disponible; los checkpoints se publican en BF16 safetensors |
| Idiomas soportados | no disponible (sin etiquetas de idioma en la ficha) |
| Licencia | Mixta por subcarpeta: Apache 2.0 para 1.5B y 7B; Qwen Research License Agreement para 3B (no comercial, requiere licencia aparte de Alibaba Cloud para uso comercial) |
| Formato de pesos | safetensors en BF16, con tokenizer y configuración por carpeta |

## Arquitectura y entrenamiento

BACE parte de Qwen2.5-Instruct en tres tamaños (1,5B, 3B y 7B) y añade un ajuste por refuerzo específico para agentes multiturno. El método no se describe en detalle en la información disponible más allá de la idea central: estima el valor de cada acción a partir de un grafo de transiciones observadas, combinando la media de los resultados y el mejor resultado de los caminos posteriores a esa acción. No se indica el número de tokens de entrenamiento, la composición del dataset, ni si se usaron técnicas como DPO, PPO o GRPO; tampoco se detalla si hay ventana de contexto ampliada o innovaciones de atención.

La distribución en el repositorio es por combinación de tarea y tamaño. ALFWorld y WebShop tienen checkpoints en 1,5B, 3B y 7B; Search solo en 3B y 7B. Cada carpeta es un checkpoint Qwen2.5-Instruct autocontenido en BF16 con tokenizer, configuración y ficheros `LICENSE` y `Notice`. La model card no documenta el algoritmo de entrenamiento en detalle ni hiperparámetros, por lo que cualquier reproducción del método deberá apoyarse en el paper asociado o en los informes de W&B enlazados.

## Capacidades

- Generación de texto y razonamiento en el backbone Qwen2.5-Instruct, reajustado para agentes multiturno.
- Toma de decisiones secuencial en entornos de interacción: ALFWorld, WebShop y Search multi-salto.
- Evaluación de acciones basada en grafo de transiciones (método central de BACE).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no se menciona explícitamente).
- Soporte de agentes y razonamiento multi-paso: sí, es el propósito principal de los checkpoints.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Agente de compra en tiendas simuladas: los checkpoints de WebShop sirven para investigar agentes que navegan catálogos, comparan productos y ejecutan compras; el formato multiturno de los entornos encaja con el ajuste de BACE.
- Control de entornos domésticos simulados: los checkpoints de ALFWorld aplican a investigación de agentes que ejecutan acciones físicas o de manipulación de objetos en entornos de benchmark, con métricas de éxito reportadas.
- Búsqueda multi-salto sobre corpus: los checkpoints de Search permiten estudiar agentes que combinan consultas, recuperación de documentos y síntesis de respuestas, evaluados con EM en NQ, TriviaQA, HotpotQA y similares.
- Estudio comparativo de escalado en agentes RL: el repositorio ofrece la misma receta en 1,5B, 3B y 7B, lo que permite cuantificar el efecto del tamaño de backbone sobre el éxito en tareas de agente.
- Reproducción de investigaciones sobre aprendizaje por refuerzo con LLM: por la estructura del repo (torch, reinforcement-learning, multi-turn), sirve para validar variantes del estimador de valor de acción de BACE frente a baselines en los mismos entornos.
- Punto de partida para ajuste específico en dominio propio: al estar disponibles los checkpoints en BF16 con tokenizer y configuración, un equipo puede partir de ALFWorld o WebShop y ajustar con datos propios, siempre respetando la licencia de la subcarpeta elegida.

## Benchmarks y rendimiento

### ALFWorld y WebShop (resultados del paper)

| Benchmark | Metrica | 1.5B | 3B | 7B |
|---|---|---|---|---|
| ALFWorld Seen | Success Rate (%) | 87,62 | 88,33 | 95,00 |
| ALFWorld Unseen | Success Rate (%) | 86,07 | 86,82 | 91,54 |
| WebShop | Score | 82,63 | 81,06 | 87,84 |
| WebShop | Success Rate (%) | 74,67 | 73,20 | 79,13 |

### Search (%)

| Benchmark | 3B | 7B |
|---|---|---|
| NQ | 45,48 | 48,34 |
| TriviaQA | 60,43 | 65,96 |
| PopQA | 47,75 | 47,74 |
| HotpotQA | 40,00 | 46,41 |
| 2WikiMultiHopQA | 38,93 | 43,84 |
| MuSiQue | 16,31 | 21,49 |
| Bamboogle | 68,15 | 72,18 |
| Avg. (batch macro) | 45,29 | 49,42 |
| Micro EM | 45,24 | 49,28 |

El promedio batch macro pondera por igual cada conjunto de datos tras promediar sus puntuaciones por lote; el micro EM cuenta coincidencias exactas sobre todos los ejemplos. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 3 GB en BF16 para el 1,5B, unos 6 GB para el 3B y unos 14 GB para el 7B, excluyendo caché KV. La ficha no indica longitud de contexto, por lo que el impacto de la caché KV no se puede acotar.
- GPU recomendadas: A100, H100 o L40S para servir el 7B con holgura y contexto amplio; V100, A10G o L4 para el 3B; RTX 3090 y similares para el 1,5B.
- Cabe en GPU de consumo: el 1,5B y el 3B caben en GPU de 8–12 GB; el 7B en RTX 4090 (24 GB) en BF16 con contexto moderado.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama (tras conversión a GGUF), dado que el repositorio está en formato transformers con safetensors. La model card fija `inference: false`, por lo que conviene revisar la configuración antes de servir.
- Latencia y throughput: no disponibles; no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en agentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BACE (1.5B/3B/7B) | 1,5B, 3B y 7B | no disponible | ALFWorld Seen 87,62–95,00; WebShop Score 81,06–87,84 | Mixta: Apache 2.0 (1.5B/7B) y Qwen Research (3B) | Hugging Face |
| Qwen2.5-1.5B/3B/7B-Instruct (base) | 1,5B, 3B y 7B | Heredado del base | No disponible en esta ficha | Apache 2.0 (1.5B/7B) y Qwen Research (3B) segun el caso | Hugging Face |
| Otros agentes RL sobre Qwen2.5 | no disponible | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Licencia mixta por subcarpeta: los checkpoints 3B están bajo la Qwen Research License Agreement, restringida a uso no comercial de investigación o evaluación; el uso comercial requiere licencia separada de Alibaba Cloud.
- La model card indica `inference: false`, por lo que los checkpoints no están pensados para servirse sin preparación previa; habrá que revisar configuración y tokenizer.
- No se han publicado datos sobre sesgos, idiomas soportados ni riesgo de alucinación específicos de estos checkpoints.
- Los benchmarks se reportan solo en los tres entornos de agente; no hay MMLU, HumanEval, GSM8K ni otras evaluaciones generales que permitan valorar el impacto del ajuste sobre las capacidades base.
- El ajuste RL puede degradar capacidades generales del backbone Qwen2.5-Instruct; no hay evaluación que confirme o descarte esa pérdida.
- El repositorio ocupa 93,6 GB, lo que implica descargas parciales obligatorias por subcarpeta; hay que mantener juntos los shards y su índice.
- La información pública no detalla hiperparámetros, dataset de entrenamiento ni ablations, lo que dificulta la reproducción del método sin consultar el paper o los informes de W&B.

## Enlaces

- Hugging Face: https://huggingface.co/Ll344/BACE
- Curvas de entrenamiento WebShop 7B en W&B: https://wandb.ai/zhangyukun1010-fudan-university/BACE-WebShop-7B/reports/BACE-on-WebShop--VmlldzoxODQ4NDQyMQ==
- ALFWorld 1.5B: https://huggingface.co/Ll344/BACE/tree/main/alfworld/1.5b
- ALFWorld 3B: https://huggingface.co/Ll344/BACE/tree/main/alfworld/3b
- ALFWorld 7B: https://huggingface.co/Ll344/BACE/tree/main/alfworld/7b
- WebShop 1.5B: https://huggingface.co/Ll344/BACE/tree/main/webshop/1.5b
- WebShop 3B: https://huggingface.co/Ll344/BACE/tree/main/webshop/3b
- WebShop 7B: https://huggingface.co/Ll344/BACE/tree/main/webshop/7b
- Search 3B: https://huggingface.co/Ll344/BACE/tree/main/search/3b
- Search 7B: https://huggingface.co/Ll344/BACE/tree/main/search/7b
- Licencia Apache 2.0 (1.5B): https://huggingface.co/Ll344/BACE/blob/main/alfworld/1.5b/LICENSE
- Qwen Research License Agreement (3B): https://huggingface.co/Ll344/BACE/blob/main/alfworld/3b/LICENSE
- Modelo base Qwen2.5-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
