# Che-01/gpt2-reuters-from-scratch

## Resumen

gpt2-reuters-from-scratch es un modelo de lenguaje causal de tipo GPT-2 entrenado desde cero (pesos inicializados aleatoriamente, sin partir de los pesos preentrenados de GPT-2) por el usuario Che-01. Se entrenó con el objetivo auto-supervisado de predicción del siguiente token sobre el título y el cuerpo de los artículos del dataset `ingeniumacademy/reuters_articles`, empleando un tokenizador específico del mismo corpus (`ingeniumacademy/gpt2-reuters-tokenizer`). El modelo se desarrolló como parte de la asignación académica "Assignment 02 – Self-Supervised Learning".

Arquitectónicamente es un transformer decoder-only pequeño: 6 capas, 6 cabezas de atención, dimensión de embedding de 384, 256 posiciones de contexto y un vocabulario de 52.000 tokens, lo que suma 30.713.856 parámetros. El entrenamiento se realizó durante 5 épocas con batch size de 32, learning rate de 5e-5 con scheduler coseno, weight decay de 0.1 y fp16, sobre una única GPU Tesla T4 en aproximadamente 7,9 minutos.

Su relevancia es fundamentalmente didáctica y de reproducibilidad: documenta de forma transparente la curva de pérdida por época, los resultados finales de train/validation/test y dos experimentos adicionales (menos épocas y menos capas). No es un modelo orientado a producción ni a tareas de razonamiento, sino un ejemplo completo y verificable del ciclo de entrenamiento de un LM causal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (causal LM) |
| Parametros totales | 30.713.856 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (n_positions) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp32/fp16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json` y `generation_config.json` |

Otros parámetros de configuración: n_layer = 6, n_head = 6, n_embd = 384, vocab_size = 52.000, dropout = 0.1, activación gelu_new.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 canónica: un transformer decoder-only con atención causal, 6 capas, 6 cabezas de atención y dimensión de embedding de 384. La función de activación es gelu_new y se aplica dropout de 0.1. El vocabulario de 52.000 tokens corresponde al tokenizador entrenado específicamente sobre el corpus de Reuters (`ingeniumacademy/gpt2-reuters-tokenizer`), lo que lo diferencia del tokenizador BPE original de GPT-2. La ventana de contexto es de 256 posiciones.

El entrenamiento partió de pesos aleatorios y usó el objetivo de predicción del siguiente token sobre título y cuerpo de cada artículo del dataset `ingeniumacademy/reuters_articles`. Hiperparámetros: 5 épocas, batch size por dispositivo de 32, learning rate de 5e-5, scheduler coseno con 84 pasos de warmup, weight decay de 0.1, max_grad_norm de 1.0, fp16 activado y semilla 42. Todo el entrenamiento se completó en 7,9 minutos sobre una Tesla T4. No se documenta ningún tipo de ajuste posterior (RLHF, DPO, SFT) ni innovaciones técnicas como decodificación especulativa o atención lineal.

La evolución de la pérdida de validación fue: época 1 → 5,2368 (perplejidad 188,07); época 2 → 4,723 (112,51); época 3 → 4,4783 (88,08); época 4 → 4,3727 (79,25); época 5 → 4,3556 (77,91). Resultados finales: train loss 3,7455 (perplejidad 42,33), validation loss 4,3556 (perplejidad 77,91) y test loss 4,1651 (perplejidad 64,4). El repositorio incluye además dos ejecuciones experimentales: `epochs_2` (5 → 2 épocas; validation loss 5,0158, test loss 4,7983, perplejidad de test 121,31) y `layers_2` (6 → 2 capas, 23.616.000 parámetros; validation loss 4,4715, test loss 4,281, perplejidad de test 72,31).

## Capacidades

- Generación de texto causal en inglés con estilo de teletipo de agencia de noticias (Reuters), incluyendo títulos y cuerpo de artículo.
- Predicción del siguiente token y modelado de lenguaje auto-supervisado; útil como banco de pruebas para técnicas de entrenamiento.
- Generación con muestreo configurable (temperatura, top-p), tal como se muestra en el ejemplo de uso de la model card.
- Reproducción de experimentos controlados: el repositorio incluye variantes con distinto número de épocas y de capas para comparar el efecto en la pérdida.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no; solo inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- No se documenta soporte de plantillas de chat ni de tokens especiales de rol.

## Casos de uso

- Docencia y aprendizaje de entrenamiento de LMs: sirve como ejemplo completo y reproducible de un pipeline de preentrenamiento causal (tokenizador propio, dataset, hiperparámetros, curvas de pérdida) ejecutable en una GPU T4 en menos de 8 minutos.
- Generación de texto sintético con estética periodística: puede producir titulares y párrafos con apariencia de noticia de agencia para prototipos de interfaz o maquetas de producto, sin que el contenido sea factual.
- Pruebas de infraestructura de inferencia: con 30,7 millones de parámetros y 0,7 GB de repositorio, es adecuado para validar despliegues de transformers, text-generation-inference o endpoints compatibles antes de pasar a modelos mayores.
- Experimentación académica con ablaciones: las variantes `epochs_2` y `layers_2` permiten estudiar el efecto del presupuesto de entrenamiento y de la profundidad sobre la perplejidad sin coste computacional relevante.
- Benchmark de tokenizadores: al emplear un vocabulario de 52.000 tokens entrenado sobre Reuters, sirve para comparar la eficiencia de codificación frente al tokenizador GPT-2 estándar en texto periodístico.
- Generación de datos de relleno para pruebas de pipelines de NLP: textos en inglés con estructura de noticia para validar tokenizadores, clasificadores o sistemas de extracción en entornos de desarrollo.
- Estudio de overfitting y generalización: la brecha entre train (perplejidad 42,33) y validation (77,91) permite analizar el comportamiento de un modelo pequeño con dropout 0.1 sobre un corpus limitado y antiguo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son las métricas de pérdida y perplejidad del propio entrenamiento:

| Split | Loss | Perplejidad |
|---|---|---|
| Train | 3,7455 | 42,33 |
| Validation | 4,3556 | 77,91 |
| Test | 4,1651 | 64,4 |

| Ejecución | Cambio | Parámetros | Validation loss | Test loss | Test perplexity |
|---|---|---|---|---|---|
| main | baseline | 30.713.856 | 4,3556 | 4,1651 | 64,4 |
| epochs_2 | épocas 5 → 2 | 30.713.856 | 5,0158 | 4,7983 | 121,31 |
| layers_2 | capas 6 → 2 | 23.616.000 | 4,4715 | 4,281 | 72,31 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (30,7 millones de parámetros ≈ 123 MB de pesos) y en torno a 0,5 GB contando buffers de activación y contexto; en fp16, aproximadamente 61 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio entrenamiento se realizó en una Tesla T4. Funciona también en CPU para inferencia puntual.
- Cabe holgadamente en GPU de consumo: GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: transformers (compatible con `GPT2LMHeadModel`), text-generation-inference (el tag `text-generation-inference` figura en el repositorio) y endpoints compatibles. No se documentan pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput muy alto y latencias de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gpt2-reuters-from-scratch | 30,7 M | 256 | MIT | Hugging Face | Entrenado desde cero sobre Reuters; perplejidad de test 64,4 |
| GPT-2 small (OpenAI) | 124 M | 1.024 | MIT | Hugging Face | Preentrenado en WebText; tokenizador BPE estándar de 50.257 tokens |
| DistilGPT-2 | 82 M | 1.024 | MIT | Hugging Face | Destilado de GPT-2; orientado a generación ligera en inglés |

La comparación es aproximada: no se dispone de resultados de benchmarks comunes entre estos modelos en la información proporcionada. Frente a GPT-2 small, este modelo es aproximadamente cuatro veces menor en parámetros y ocho veces menor en contexto, pero está especializado en el dominio periodístico de Reuters y su proceso de entrenamiento es completamente auditable.

## Limitaciones y advertencias

- El corpus de entrenamiento es pequeño y antiguo (artículos de Reuters de 1987), lo que limita la cobertura temática y la actualidad del conocimiento.
- El texto generado imita el estilo de Reuters, pero los hechos y las cifras son inventados; no debe usarse como fuente de información factual.
- Riesgo elevado de alucinación por el tamaño reducido del modelo y del dataset.
- Ventana de contexto de solo 256 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés; no hay capacidades multilingües documentadas.
- No soporta tool calling, agentes, visión ni modos de razonamiento.
- El autor indica explícitamente que el modelo es solo para fines de aprendizaje.
- Licencia MIT: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías de calidad ni de idoneidad para producción.
- No se documentan sesgos específicos del corpus más allá de los inherentes a una colección de noticias de agencia de 1987; aun así, deben asumirse sesgos históricos y editoriales del material original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Che-01/gpt2-reuters-from-scratch
- Dataset de entrenamiento: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
