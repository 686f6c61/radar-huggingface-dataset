# FlyinGodzilla/AMOR-Mamba2-1.5B

## Resumen

AMOR-Mamba2-1.5B es un modelo de lenguaje de tipo base (no instruido) de 1.537.425.920 parámetros, publicado por el usuario FlyinGodzilla en Hugging Face bajo licencia MIT. Se trata de una variante a escala 1.5B de la arquitectura AMOR ("Adaptive Metacognitive Output Router"), presentada en un artículo con identificador arXiv 2602.13215 y código en GitHub. El modelo parte de un backbone recurrente Mamba2 completo (24 capas mixer-MLP, anchura de modelo 2048) al que se le añaden tres bloques de atención posteriores que actúan como refinamiento condicionado por entropía.

La propuesta técnica es relevante para investigadores porque introduce un mecanismo de puerta (gate) basado en la incertidumbre predictiva del modelo: cada bloque de atención compara la entropía normalizada de salida con un umbral congelado en inferencia y solo aplica una actualización de atención cuando el umbral se dispara. Esto mezcla una columna vertebral recurrente eficiente (Mamba2) con atención selectiva, y se distribuye también con routers destilados opcionales (predictores SiLU de anchura 512).

El modelo se entrenó desde cero sobre FineWeb-Edu con 30.748.520.448 tokens y una ventana de contexto de 3.072 tokens, y se publica como pesos Safetensors en precisión original con código PyTorch personalizado (no es una integración `AutoModel.from_pretrained` de Transformers).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 recurrente (24 capas mixer-MLP) con 3 bloques de atencion añadidos, con puerta de entropia |
| Parametros totales | 1.537.425.920 |
| Parametros activos | no disponible |
| Longitud de contexto | 3.072 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en precision original) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (PyTorch, custom code) |

Otros datos de la model card: vocabulario del tokenizador de 128.256 tokens, semilla 42, paso final de entrenamiento 62.558, 35 descargas y 1 like en el Hub en el momento de la consulta.

## Arquitectura y entrenamiento

AMOR combina un backbone recurrente Mamba2 de 24 capas y anchura 2048 con tres bloques de atención añadidos tras el backbone. Cada bloque lee la entropía normalizada de salida, la compara con un umbral congelado y solo aplica una actualización de atención allí donde la puerta se activa. Las claves y valores provienen de proyecciones del flujo residual y se retienen en cada posición para recuperación futura. El bloque 0 recibe la salida normalizada final del backbone; los bloques 1 y 2 aplican su propia pre-normalización. Una cabeza LM compartida y ligada a los embeddings (embedding-tied) alimenta las tres evaluaciones de entropía y la predicción final. El backbone y los bloques de atención se preentrenan conjuntamente desde cero.

El entrenamiento usa atención densa con máscara de salida, de modo que el gating no reduce los FLOPs de atención durante el entrenamiento. La puerta nativa de entropía es la opción por defecto; opcionalmente se incluyen tres predictores SiLU de anchura 512 con skips lineales (weights y cómputo en fp32 bajo autocast) que aproximan la entropía desde el mismo residual normalizado y usan los umbrales originales; se activan con `--router` o `use_router=True` en `load_model`. El corpus de entrenamiento es FineWeb-Edu, con 30.748.520.448 tokens, contexto de 3.072 tokens y 62.558 pasos finales. No se menciona RLHF ni DPO: es un modelo base sin instrucción.

## Capacidades

- Generación de texto en inglés como modelo base preentrenado (no instruction-tuned).
- Razonamiento de sentido común evaluado en ocho tareas (LAMBADA, HellaSwag, PIQA, ARC-Easy, ARC-Challenge, WinoGrande, OpenBookQA, TruthfulQA-mc2).
- Recuperación (retrieval) a través de las proyecciones de claves y valores retenidas en cada posición.
- Decodificación autoregresiva con caché (`prefill` y `cached decoding` mencionados en la model card).
- Modo de enrutado opcional con predictores destilados (`--router`) para inferencia de secuencia completa, prefill y decodificación con caché.
- Evaluación de contexto largo (LongBench, single-needle) en el marco experimental del artículo.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación en arquitecturas híbridas recurrente-atención: el modelo sirve como referencia reproducible (semilla 42, configuración y resumen de entrenamiento publicados) para estudiar el efecto del gating por entropía frente a backbones Mamba2 puros.
- Evaluación de recuperación de información en contexto largo: las claves y valores retenidos en cada posición permiten probar estrategias de retrieval; la model card reporta medias de seis tareas (SWDE, SQuAD-completion, FDA, TriviaQA, Natural Questions, DROP) y LongBench de 14 tareas.
- Generación de texto en inglés como base para fine-tuning posterior: al ser un modelo base MIT de 1.5B con pesos Safetensors, se puede adaptar a tareas concretas de dominio (clasificación, resumen, continuación) sin restricciones de licencia comercial.
- Experimentos de decodificación eficiente: la combinación de backbone recurrente y puerta de entropía permite medir el coste real de activar atención solo en posiciones con alta incertidumbre, útil para estudiar latencia y ahorro de cómputo.
- Comparación de routers: el paquete incluye routers destilados de anchura 512 que aproximan la entropía; sirve para validar la fidelidad de la puerta nativa frente a la destilada en prefill y decodificación con caché.
- Reproducción de benchmarks de sentido común a escala 1.5B: la model card publica resultados por tarea y desviaciones de repetición de evaluación, útil como línea base para nuevos experimentos con otras variantes (180M, 440M).

## Benchmarks y rendimiento

Resultados de sentido común publicados en la model card (precisión bruta, %) para este modelo de 1.5B:

| Tarea | Precision (%) |
|---|---:|
| LAMBADA | 39.2 |
| HellaSwag | 38.6 |
| PIQA | 70.9 |
| ARC-Easy | 67.0 |
| ARC-Challenge | 30.2 |
| WinoGrande | 54.7 |
| OpenBookQA | 26.8 |
| TruthfulQA-mc2 | 39.0 |
| **Media de las ocho tareas** | **45.8** |

Recuperación (porcentaje de salidas que contienen la respuesta):

| Tarea | % |
|---|---:|
| SWDE | 33.8 |
| SQuAD-completion | 36.0 |
| FDA | 21.2 |
| TriviaQA | 40.4 |
| Natural Questions | 10.2 |
| DROP | 21.1 |
| **Media de seis tareas** | **27.1** |

LongBench (escala 0-100, error estándar del benchmark):

| Tarea | Puntuacion |
|---|---:|
| NarrativeQA | 1.6 ± 0.15 |
| Qasper | 3.3 ± 0.32 |
| MultiFieldQA-en | 10.1 ± 0.83 |
| HotpotQA | 2.9 ± 0.50 |
| 2WikiMultihopQA | 6.1 ± 0.71 |
| MuSiQue | 1.8 ± 0.37 |
| GovReport | 7.6 ± 0.23 |
| QMSum | 14.7 ± 0.46 |
| MultiNews | 13.2 ± 0.47 |
| TREC | 13.0 ± 2.38 |
| TriviaQA | 13.2 ± 1.49 |
| SAMSum | 7.5 ± 0.51 |
| LCC | 9.3 ± 0.26 |
| RepoBench-P | 11.5 ± 0.29 |
| **Media de 14 tareas** | **8.3 ± 0.23** |

La model card indica que las variantes AMOR de 1.5B mejoran la recuperación media sobre sus backbones recurrentes, mientras que los híbridos seriales mantienen medias de recuperación de seis tareas más altas y obtienen puntuaciones más bajas en LongBench en este contexto experimental. No se publican benchmarks de tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente en la model card; con 1.537.425.920 parámetros en precisión original de pesos Safetensors, el repositorio ocupa 12,3 GB.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: el repositorio es de código PyTorch personalizado; la model card indica explícitamente que **no** es una integración de Transformers (`AutoModel.from_pretrained`), ni un endpoint de chat alojado, ni un paquete GGUF/PocketPal. Se debe usar el loader y el script de generación incluidos (`load_model(directory, device="cuda", use_router=True)`), en una máquina Linux compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card menciona otras escalas de la misma familia (180M y 440M) y compara AMOR con su backbone recurrente y con híbridos seriales, pero no ofrece tablas numéricas de esos modelos en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AMOR-Mamba2-1.5B | 1.537.425.920 | 3.072 tokens | MIT | Hugging Face (custom code) | Media de 8 tareas de sentido común: 45.8 % |
| AMOR-Mamba2-180M | no disponible | no disponible | MIT (misma familia) | Hugging Face | Escala menor para descarga reducida |
| AMOR-Mamba2-440M | no disponible | no disponible | MIT (misma familia) | Hugging Face | Escala intermedia |
| Backbone recurrente Mamba2 1.5B (referencia del paper) | no disponible | no disponible | no disponible | no disponible | Base de comparación en retrieval y LongBench |

No se dispone de datos numéricos de modelos similares de terceros en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base preentrenado y **no** instruction-tuned: no sigue instrucciones de forma fiable sin fine-tuning previo.
- Soporte únicamente en inglés; no hay datos de multilingüismo.
- Ventana de contexto de entrenamiento de 3.072 tokens, reducida para tareas de contexto largo; los resultados de LongBench son bajos (media de 14 tareas: 8,3 sobre 100).
- Riesgo de alucinación propio de un modelo base de 1.5B; las puntuaciones de sentido común (media 45,8 %) indican capacidad limitada en razonamiento.
- No es compatible con `AutoModel.from_pretrained` de Transformers: requiere código PyTorch personalizado y el loader del repositorio, lo que complica su integración en pipelines estándar (vLLM, TGI, llama.cpp, Ollama no están soportados según la model card).
- No se ofrece paquete GGUF ni versión para dispositivos móviles (PocketPal).
- Licencia MIT: permite uso comercial, pero el código y los componentes personalizados deben revisarse por separado.
- El artículo asociado tiene identificador arXiv 2602.13215 y aparece citado como ICLR 2027; conviene verificar la disponibilidad y versión final del paper antes de citarlo.
- Las puntuaciones de benchmarks son estimaciones puntuales; la model card advierte de que las barras de error miden repetibilidad de evaluación, no variación entre entrenamientos independientes.
- El repositorio ocupa 12,3 GB en precisión original, lo que exige espacio en disco y memoria considerable en comparación con el número de parámetros.
- No hay información sobre sesgos, datos de entrenamiento sesgados ni evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FlyinGodzilla/AMOR-Mamba2-1.5B
- Archivos del repositorio: https://huggingface.co/FlyinGodzilla/AMOR-Mamba2-1.5B/tree/main
- Paper (arXiv 2602.13215): https://arxiv.org/abs/2602.13215
- Codigo en GitHub: https://github.com/HaoranZhengRaul/AMOR
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
