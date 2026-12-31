# lzc0525/LWM-QA-Baselines

## Resumen

LWM-QA-Baselines es un conjunto de puntos de control (checkpoints) publicados por el usuario de Hugging Face lzc0525 que compara siete variantes derivadas de Qwen/Qwen3-1.7B sobre tareas de question answering con y sin pasajes de contexto. El repositorio no contiene un modelo nuevo entrenado desde cero, sino un banco de experimentos que enfrenta al modelo base contra adaptaciones LoRA, capas de Linear Attention (LA) y una técnica denominada LWM, aplicadas solas o combinadas con fine-tuning supervisado (SFT) sobre ejemplos de chain-of-thought de HotpotQA.

La relevancia del repositorio es metodológica: publica las mismas preguntas a las siete variantes y reporta exact match y token F1 en splits oficiales de HotpotQA, MuSiQue-Ans, 2WikiMultiHopQA, NQ, TriviaQA, PopQA y SimpleQA, además de 5.000 casos de estudio por dataset. El repositorio pesa 160,5 GB e incluye pesos safetensors de los checkpoints, adaptadores LoRA y artefactos de evaluación.

El modelo base Qwen3-1.7B aporta la arquitectura transformer, el tokenizador y el conocimiento lingüístico; las modificaciones experimentales se concentran en inyectar atención lineal en capas concretas y en ajustar los pesos con SFT y LWM. La licencia del repositorio no está declarada, por lo que la reutilización comercial queda pendiente de aclaración con el autor y con la licencia de Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-1.7B con variantes que añaden Linear Attention en las capas 4, 8, 12, 16, 20 y 24 y/o modificación de pesos LWM |
| Parametros totales | ~1.700 millones (modelo base Qwen3-1.7B); no se detalla el recuento exacto de las variantes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; los pesos publicados son safetensors en precisión de entrenamiento |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors; checkpoints completos, adaptadores LoRA y ficheros `final.pt` con `config.json` para las variantes LA y LWM |

## Arquitectura y entrenamiento

Todas las variantes parten de Qwen/Qwen3-1.7B, un transformer decoder-only de aproximadamente 1.700 millones de parámetros. Sobre esa base se construyen siete configuraciones: Base sin cambios; LoRA con un adaptador fusionado (se conserva también el adaptador del paso 1.412); LA, que inserta Linear Attention en las capas 4, 8, 12, 16, 20 y 24 manteniendo congelada la base; SFT, un checkpoint completo tras una época de fine-tuning sobre HotpotQA con tasa de aprendizaje 3e-6; SFT + LA, que carga el `final.pt` de la época tres con SFT congelado; LWM, que carga `final.pt` y `config.json` con la base congelada y tasa de lectura 3e-4; y SFT + LWM, con SFT congelado y tasas de aprendizaje de 1e-4 en todos los módulos.

El entrenamiento supervisado se realiza sobre ejemplos de chain-of-thought de HotpotQA. La tasa de aprendizaje de SFT + LWM se seleccionó maximizando la F1 media en los splits de desarrollo de HotpotQA (7.405 ejemplos), MuSiQue-Ans (2.417) y 2WikiMultiHopQA (12.576). No se documentan el número total de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO. La evaluación sin pasajes utiliza las instrucciones compartidas de razonar y dar una respuesta final corta sobre los splits completos de NQ (3.610), TriviaQA (11.313), PopQA (14.267) y SimpleQA (4.326).

## Capacidades

- Generación de texto en inglés con razonamiento explícito en formato chain-of-thought cuando se le pide.
- Question answering extractivo y de múltiples saltos con pasajes de contexto (HotpotQA, MuSiQue, 2WikiMultiHopQA).
- Question answering closed-book (sin contexto) sobre NQ, TriviaQA, PopQA y SimpleQA.
- Ajuste mediante adaptadores LoRA y fine-tuning supervisado completo.
- Variantes con atención lineal insertada en capas intermedias para estudiar el efecto de LA frente a atención estándar.
- Capacidades de tool calling, agentes, visión, audio o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación comparativa de técnicas de adaptación: usar el repositorio como banco de referencia para medir el efecto de LoRA, LA, LWM y SFT sobre el mismo modelo base con las mismas preguntas y métricas.
- Investigación en question answering multi-salto: los checkpoints SFT y SFT + LWM sirven para reproducir experimentos sobre HotpotQA y 2WikiMultiHopQA con splits oficiales.
- Estudio de atención lineal en capas concretas: la variante LA permite analizar el impacto de sustituir atención estándar por atención lineal en las capas 4, 8, 12, 16, 20 y 24 con la base congelada.
- Análisis de error y casos cualitativos: los 5.000 casos por dataset de TriviaQA y PopQA permiten inspeccionar generaciones originales y comparar aciertos exactos entre SFT y SFT + LWM.
- Prototipado de asistentes de preguntas y respuestas en inglés sobre dominios cerrados: la variante SFT + LWM alcanza los mejores valores en SimpleQA y en la media de benchmarks con pasajes.
- Reproducibilidad de experimentos de fine-tuning: el repositorio documenta tasas de aprendizaje, número de épocas y ficheros `log.jsonl` con la configuración de cada campaña.
- Selección de checkpoint para despliegue ligero: las variantes de ~1.700 millones de parámetros caben en GPUs de consumo en cuantización de 8 o 4 bits, aunque la cuantización no está incluida en el repositorio.

## Benchmarks y rendimiento

Resultados reportados como exact match / token F1 (%). En negrita el mejor valor y subrayado el segundo mejor por métrica, según el autor.

QA con pasajes:

| Modelo | HotpotQA | MuSiQue | 2WikiMultiHopQA |
|---|---:|---:|---:|
| Base | 15.41 / 36.18 | 6.62 / 18.89 | 14.92 / 35.73 |
| LoRA | 61.04 / 74.94 | 37.53 / 46.96 | 51.26 / 60.58 |
| LA | 57.04 / 70.92 | 29.87 / 39.79 | 51.99 / 60.71 |
| SFT | 62.08 / 75.86 | 38.64 / 48.76 | 55.03 / 64.50 |
| SFT + LA | 61.92 / 75.79 | 38.27 / 48.72 | 55.61 / 65.00 |
| LWM | 62.00 / 75.89 | 36.41 / 46.48 | 57.17 / 66.40 |
| SFT + LWM | 62.50 / 76.29 | 39.18 / 49.22 | 56.89 / 66.31 |

QA closed-book sobre splits completos:

| Modelo | NQ | TriviaQA | PopQA | SimpleQA |
|---|---:|---:|---:|---:|
| Base | 1.52 / 8.91 | 12.87 / 24.00 | 1.48 / 8.76 | 0.99 / 5.88 |
| LoRA | 10.64 / 17.38 | 24.26 / 31.50 | 11.77 / 15.51 | 1.53 / 6.57 |
| LA | 4.52 / 8.52 | 13.46 / 20.51 | 7.35 / 10.47 | 0.90 / 4.97 |
| SFT | 10.61 / 17.46 | 25.24 / 32.17 | 12.34 / 16.14 | 1.48 / 6.55 |
| SFT + LA | 9.92 / 16.40 | 24.26 / 31.28 | 11.68 / 15.51 | 1.50 / 6.49 |
| LWM | 7.98 / 13.45 | 20.83 / 27.71 | 9.93 / 13.82 | 1.36 / 6.34 |
| SFT + LWM | 10.36 / 16.96 | 25.13 / 31.70 | 11.62 / 15.33 | 1.57 / 6.62 |

Casos de estudio TriviaQA y PopQA (5.000 identificadores por dataset, seleccionados con sesgo hacia SFT + LWM):

| Modelo | TriviaQA 5k | PopQA 5k |
|---|---:|---:|
| Base | 13.64 / 24.92 | 1.70 / 9.19 |
| LoRA | 25.70 / 33.05 | 12.66 / 16.81 |
| LA | 13.10 / 20.44 | 7.86 / 11.12 |
| SFT | 24.30 / 31.90 | 12.12 / 16.47 |
| SFT + LA | 25.38 / 32.66 | 12.32 / 16.73 |
| LWM | 21.42 / 28.63 | 10.40 / 14.63 |
| SFT + LWM | 28.78 / 35.15 | 13.58 / 17.30 |

Notas del autor: los resultados de 2WikiMultiHopQA usan las cadenas de referencia disponibles porque el fichero de alias no estaba accesible; PopQA cuenta cada ID de test una sola vez, incluidas preguntas repetidas; SimpleQA usa las mismas métricas de cadena que el resto de benchmarks, por lo que no es comparable con la precisión oficial basada en juez; en los splits completos de TriviaQA y PopQA, SFT supera a SFT + LWM en ambas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 3,4 GB solo para pesos de un modelo de 1.700 millones de parámetros, más memoria para el contexto y los pasajes; no se publica una medición concreta en el repositorio.
- Cuantización: no se incluyen ficheros GGUF ni cuantizaciones; la cuantización a 8 o 4 bits reduciría la huella a aproximadamente 2 GB o 1 GB de pesos, pero es un paso manual no documentado por el autor.
- Cabe en GPU de consumo: con 6-8 GB de VRAM es viable en fp16 para contextos moderados; modelos como RTX 3060, RTX 4070 o RTX 4090 pueden albergarlo, aunque no hay mediciones publicadas.
- GPU de centro de datos: A100, H100 o L40S son suficientes para inferencia y para reproducir el fine-tuning completo, que requiere la base congelada más los módulos adicionales.
- Opciones de despliegue: el repositorio no documenta servidores de inferencia; al estar en safetensors con arquitectura Qwen3, son aplicables vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF, sin garantías de que las variantes LA y LWM sean compatibles con esos motores sin adaptar el código.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado HotpotQA (EM / F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-1.7B (base) | ~1,7B | no disponible en esta ficha | 15.41 / 36.18 | licencia de Qwen3-1.7B, no detallada aquí | Hugging Face |
| LWM-QA-Baselines (variante SFT + LWM) | ~1,7B | no disponible | 62.50 / 76.29 | no disponible | Hugging Face |
| LWM-QA-Baselines (variante LoRA) | ~1,7B | no disponible | 61.04 / 74.94 | no disponible | Hugging Face |
| Alternativas de ~1-2B para QA closed-book | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del propio repositorio; no se han publicado datos de modelos externos comparables en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no indica licencia, por lo que el uso comercial y la redistribución no están autorizados de forma explícita; deben verificarse también los términos de Qwen/Qwen3-1.7B.
- Idiomas: solo se declara inglés; no hay evidencia de capacidades multilingües.
- Alucinación: el modelo base obtiene resultados muy bajos en closed-book (EM 0,99-12,87% según dataset), lo que indica una tendencia alta a respuestas incorrectas sin contexto; el SFT sobre HotpotQA no garantiza fiabilidad factual.
- Sesgo de los datos de entrenamiento y evaluación: el SFT se realiza con ejemplos chain-of-thought de HotpotQA, lo que puede sobreajustar el formato de respuesta y el razonamiento a ese estilo.
- Selección sesgada en casos de estudio: los 5.000 identificadores de TriviaQA y PopQA se eligieron favoreciendo a SFT + LWM; en los splits completos, SFT supera a SFT + LWM en ambas métricas.
- SimpleQA: las puntuaciones usan exact match y token F1, no la precisión oficial con juez, por lo que no son comparables con los resultados publicados del benchmark.
- 2WikiMultiHopQA: los resultados usan cadenas de referencia alternativas al no estar disponible el fichero de alias, lo que puede afectar la comparabilidad.
- Variantes LA y LWM: requieren cargar `final.pt` y `config.json` con la base o el SFT congelados; no son checkpoints estándar de Transformers y pueden no funcionar directamente en vLLM, TGI o llama.cpp sin adaptación.
- Contexto: la longitud máxima de contexto de las variantes no está documentada, lo que complica estimar el coste en memoria de los pasajes largos.
- Tamaño del repositorio: 160,5 GB, lo que implica requisitos de almacenamiento y descarga elevados para un modelo de 1,7B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lzc0525/LWM-QA-Baselines
- Casos de estudio (5k): https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/cases_5k/README.md
- Puntuaciones completas CSV: https://huggingface.co/lzc0525/LWM-QA-Baselines/resolve/main/evaluation/scores.csv
- Respuestas alineadas: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/README.md
- Manifiesto: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/manifest.json
- Evaluación HotpotQA: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/hotpotqa/README.md
- Evaluación MuSiQue: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/musique/README.md
- Evaluación 2WikiMultiHopQA: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/2wikimultihopqa/README.md
- Evaluación NQ: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/nq/README.md
- Evaluación TriviaQA: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/triviaqa/README.md
- Evaluación PopQA: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/popqa/README.md
- Evaluación SimpleQA: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/simpleqa/README.md
- Pesos Base: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/baseline/base/model
- Pesos LoRA: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/baseline/lora/model
- Pesos LA: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/baseline/la/model
- Pesos SFT: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/baseline/sft/model
- Pesos SFT + LA: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/lwm_old/campaign_history/qa-s512-e3-runpod-20261225/train/sft_la
- Pesos LWM: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/lwm_delta/lwm/model
- Pesos SFT + LWM: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/lwm_delta/lwm_sft/model
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
