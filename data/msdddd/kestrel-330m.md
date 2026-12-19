# MSDDDD/Kestrel-330M

## Resumen

Kestrel-330M es un modelo de lenguaje de 335.973.376 parámetros entrenado desde cero por un único autor (MSDDDD) sobre una sola GPU (NVIDIA RTX PRO 6000 Blackwell), con un presupuesto de entrenamiento de 6.000 millones de tokens. Se trata de un modelo base (no ajustado por instrucciones) que continúa texto y cuya versión conversacional se publica por separado como Kestrel-330M-Chat.

La arquitectura es un decoder transformer de estilo Llama/Qwen3 con 16 capas, dimensión oculta de 1024, 16 cabezas de atención y 4 cabezas KV (GQA), FFN SwiGLU de tamaño 2816, RMSNorm, QK-norm, RoPE con theta de 500.000 y una longitud de contexto de 2048 tokens. Los pesos se cargan como Qwen3, pero requieren `trust_remote_code=True` porque un módulo `modeling_kestrel.py` añade el soft-cap de logits (30) con el que se entrenó el modelo.

Su relevancia es metodológica más que de rendimiento: demuestra que un entrenamiento desde cero con optimizador Muon, mezcla de datos curada (código, matemáticas, texto educativo) y 6.000 millones de tokens puede superar a Pythia-410M en preguntas de ciencia (ARC) con unas 50 veces menos tokens. Aun así, queda claramente por detrás de SmolLM-360M y Qwen2.5-0.5B, entrenados con entre 100 y 3.000 veces más datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama/Qwen3 (16 capas, hidden 1024, 16 cabezas de atención, 4 cabezas KV con GQA, FFN SwiGLU de 2816, RMSNorm, QK-norm, RoPE theta 500k, soft-cap de logits 30) |
| Parametros totales | 335.973.376 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (el repo solo publica pesos safetensors en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de decoder transformer convencional con mejoras propias de las familias Llama y Qwen3: normalización RMSNorm, QK-norm para estabilizar la atención, RoPE con base 500.000, atención con query grouping (16 cabezas de query y 4 de key/value), capas feed-forward SwiGLU de 2816 unidades, embeddings atados (tied embeddings) y el tokenizador de Qwen2.5 con un vocabulario de 151.936 tokens. La salida pasa por un soft-cap de logits de 30, implementado en `modeling_kestrel.py`, por lo que es obligatorio cargar el modelo con `trust_remote_code=True`; sin ese módulo los resultados empeoran notablemente.

El entrenamiento se realizó desde cero en bf16 con `torch.compile`, usando Muon para las matrices ocultas y AdamW para embeddings y normas, con un schedule warmup–stable–decay y decaimiento lineal en el último 15 % del entrenamiento. El lote fue de aproximadamente 1 millón de tokens por paso durante 5.722 pasos, lo que suma los 6.000 millones de tokens anunciados. La mezcla de datos aproximada fue: texto web educativo de FineWeb-Edu (puntuación ≥ 4) 19 %, código de The Stack (HTML, JavaScript, CSS, TypeScript y Python, filtrado por estrellas y sin ficheros minificados, vendor o generados) aproximadamente 38 %, matemáticas de FineMath 9 %, libros de texto sintéticos de Cosmopedia v2 8 %, Wikipedia 5 %, WebSight 4,5 %, Project Gutenberg 3 % y una pequeña proporción multilingüe de FineWeb-2 y Wikipedia en 10 idiomas. No se menciona RLHF, DPO ni ningún ajuste posterior: es estrictamente un modelo base.

## Capacidades

- Generación de texto por continuación de prompt (modelo base, no conversacional).
- Razonamiento elemental y respuesta a preguntas de ciencia en formato de opción múltiple, evaluado en ARC-Easy y ARC-Challenge.
- Generación de código en varios lenguajes (Python, JavaScript, TypeScript, HTML, CSS), aunque con calidad limitada.
- Capacidad matemática básica derivada del 9 % de FineMath en la mezcla de datos.
- Capacidad multilingüe muy limitada: el modelo está etiquetado solo para inglés, con una pequeña proporción de datos en 10 idiomas.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para agentes ni razonamiento multi-paso.
- No tiene visión, audio ni modo de razonamiento explícito (no hay etiquetas think).
- No es un modelo de chat: no sigue instrucciones de manera fiable.

## Casos de uso

- Investigación sobre entrenamiento eficiente desde cero: sirve como referencia reproducible de qué rendimiento se obtiene con 6.000 millones de tokens, Muon y una mezcla de datos curada en una sola GPU, útil para estudiar leyes de escalado en el régimen de modelos pequeños.
- Punto de partida para fine-tuning específico de dominio: al ser un modelo base de 336M parámetros con licencia Apache-2.0, se puede ajustar con SFT o LoRA sobre datos propios (por ejemplo, clasificación de texto o generación de resúmenes de un dominio concreto) con un coste de cómputo muy bajo.
- Experimentos de destilación y comparación de optimizadores: permite reproducir y contrastar el efecto de Muon frente a AdamW en modelos de menos de 500M de parámetros.
- Prototipado de pipelines de generación de texto en local: con 0,7 GB de pesos en bf16 cabe en cualquier GPU de consumo y permite validar infraestructura de inferencia (transformers, TGI) antes de pasar a modelos mayores.
- Estudio de mezclas de datos: la proporción documentada (38 % código, 19 % texto educativo, 9 % matemáticas, etc.) lo convierte en un caso de análisis para investigar cómo afecta la composición del corpus a tareas como ARC o HumanEval.
- Evaluación comparativa de scripts de benchmarking: el autor documenta una corrección de resultados por un script de evaluación inflado, lo que lo hace útil como caso práctico de buenas prácticas de evaluación (conjuntos de test completos, log-likelihood scoring).
- Generación de texto creativo exploratoria (cuentos, continuaciones) en entornos de investigación, aceptando que la coherencia se degrada tras uno o dos párrafos.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor, con el mismo script de evaluación sobre los conjuntos de test completos (log-likelihood scoring; HellaSwag sobre los 10.042 ejemplos de validación; HumanEval pass@1 con decodificación greedy):

| Tarea | Kestrel-330M | Pythia-410M | SmolLM-360M | Qwen2.5-0.5B |
|---|---|---|---|---|
| Tokens de entrenamiento | 6B | 300B | 600B | ~18T |
| HellaSwag (acc_norm) | 33,2 | 40,5 | 53,6 | 52,2 |
| ARC-Easy (acc) | 57,1 | 52,0 | 70,1 | 64,6 |
| ARC-Challenge (acc_norm) | 28,1 | 24,3 | 36,2 | 32,3 |
| HumanEval (pass@1) | 1,2 | 0,6 | 0,0 | 26,2 |

El autor señala que Kestrel-330M supera a Pythia-410M en las preguntas de ciencia de ARC con unas 50 veces menos tokens de entrenamiento, pero es más débil en finalización de sentido común (HellaSwag). SmolLM-360M y Qwen2.5-0.5B, entrenados con entre 100 y 3.000 veces más datos, siguen siendo claramente superiores. Se incluye una corrección de diciembre de 2026: una versión anterior de la model card reportaba HellaSwag 40,9 además de puntuaciones de WinoGrande y LAMBADA obtenidas con un script previo de hasta 1.000 ejemplos por tarea cuyos resultados de HellaSwag estaban inflados para todos los modelos de la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,7 GB en bf16 (335.973.376 parámetros × 2 bytes), más overhead de activaciones y caché KV para 2048 tokens de contexto.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo se entrenó en una NVIDIA RTX PRO 6000 Blackwell, pero para inferencia es sobradamente suficiente una GPU de consumo.
- Cabe en GPU de consumo: sí, en cualquier RTX moderna (por ejemplo RTX 3060, 4060, 4090) e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requisito obligatorio por el módulo `modeling_kestrel.py`); el tag `text-generation-inference` y `endpoints_compatible` indica compatibilidad con TGI y con los endpoints gestionados de Hugging Face. No se documentan pesos GGUF para llama.cpp ni Ollama, y la necesidad de código remoto complica su conversión directa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag | ARC-Easy | ARC-Challenge | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| Kestrel-330M | 336M | 2048 | 33,2 | 57,1 | 28,1 | 1,2 | Apache-2.0 | Hugging Face (requiere `trust_remote_code`) |
| Pythia-410M | 410M | 2048 | 40,5 | 52,0 | 24,3 | 0,6 | Apache-2.0 | Hugging Face (EleutherAI) |
| SmolLM-360M | 360M | 2048 | 53,6 | 70,1 | 36,2 | 0,0 | Apache-2.0 | Hugging Face (HuggingFaceTB) |
| Qwen2.5-0.5B | 0,5B | 32.768 | 52,2 | 64,6 | 32,3 | 26,2 | Apache-2.0 | Hugging Face (Alibaba/Qwen) |

Kestrel-330M es competitivo con Pythia-410M en ARC pese a usar unas 50 veces menos tokens de entrenamiento, pero queda por detrás de SmolLM-360M y Qwen2.5-0.5B en todas las tareas evaluadas, especialmente en HumanEval y HellaSwag. Frente a Qwen2.5-0.5B, la diferencia de contexto es notable: 2048 tokens frente a 32.768.

## Limitaciones y advertencias

- Hechos: el modelo afirma con seguridad datos incorrectos; no debe usarse como fuente de información factual.
- Salidas largas: pierde coherencia y puede desviarse del tema tras uno o dos párrafos.
- Preguntas e instrucciones: al ser un modelo base, no responde preguntas ni sigue instrucciones de forma fiable.
- Contenido sin filtrar: aprendió de texto web y puede generar contenido sesgado, ofensivo o desagradable, incluso a partir de prompts inocuos; no se ha aplicado ningún ajuste de seguridad.
- Código: el código que genera suele parecer plausible pero es incorrecto con frecuencia.
- Idioma: solo inglés etiquetado; el soporte multilingüe es marginal.
- Contexto: 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Licencia: los pesos son Apache-2.0, pero los datos de entrenamiento provienen de conjuntos públicos con sus propias licencias y términos de uso, que deben revisarse para uso comercial.
- Dependencia de código remoto: requiere `trust_remote_code=True`; sin el módulo `modeling_kestrel.py` los resultados empeoran mucho, lo que supone un riesgo de seguridad y de portabilidad en producción.
- Uso previsto: investigación, experimentación y fine-tuning, no producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MSDDDD/Kestrel-330M
- Versión conversacional: https://huggingface.co/MSDDDD/Kestrel-330M-Chat
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- SmolLM corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Project Gutenberg: https://huggingface.co/datasets/manu/project_gutenberg
- The Stack deduplicado: https://huggingface.co/datasets/bigcode/the-stack-dedup
- WebSight: https://huggingface.co/datasets/HuggingFaceM4/WebSight
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
