# K-Ai-Official/AKIO-10M

## Resumen

AKIO-10M es el primer modelo de lenguaje nativo desarrollado por K-Ai (Kortex AI), un transformer decoder-only de 10.081.536 parámetros entrenado desde inicialización aleatoria, sin pesos preentrenados de ningún otro modelo. Está diseñado como modelo base para investigación y educación en indonesio, inglés y japonés, con una longitud de contexto de 512 tokens y un tokenizador SentencePiece BPE de 8000 piezas con byte-fallback.

El modelo emplea una arquitectura compacta de 10 capas, dimensión oculta 256, 4 cabezas de atención y FFN de 704, con RMSNorm pre-norm, RoPE, SwiGLU y embeddings atados. Se entrenó sobre 47.125.334 tokens procedentes de Wikipedia (id, en, ja), TinyStories y GSM8K, en una única ejecución de 3000 pasos con precisión mixta float16 sobre una Tesla T4. Su relevancia radica en ser un ejercicio de reproducibilidad completa y transparente: código, datos, configuración y evaluación están documentados en el repositorio.

No es un asistente conversacional ni está listo para producción. Es un modelo de continuación de texto con conocimiento factual débil y sin ajuste por instrucciones, pensado para experimentación con modelos multilingües pequeños entrenados desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm RMSNorm, RoPE, SwiGLU, embeddings atados, sin biases |
| Parametros totales | 10.081.536 (10,08 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Indonesio (id), inglés (en), japonés (ja) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 10 capas con dimensión oculta 256, 4 cabezas de atención y FFN de 704. Utiliza normalización RMSNorm en configuración pre-norm, codificación posicional rotatoria (RoPE), activación SwiGLU, embeddings de entrada y salida atados y ausencia total de sesgos en las capas lineales. El tokenizador es SentencePiece BPE con 8000 piezas y byte-fallback, entrenado para los tres idiomas.

El entrenamiento se realizó desde inicialización aleatoria con objetivo de modelado de lenguaje causal (entropía cruzada next-token), optimizador AdamW, warmup con decaimiento coseno y gradient clipping. La ejecución `small` constó de 3000 pasos con batch efectivo de 32 secuencias de 512 tokens, sobre un corpus de 47.125.334 tokens. Se usó precisión mixta float16 en una Tesla T4, con PyTorch 2.14.1, sentencepiece 0.2.3, datasets 5.0.1 y safetensors 0.8.0. Los datos provienen exclusivamente de fuentes públicas: Wikipedia en indonesio, inglés y japonés (20231101), TinyStories y GSM8K. No se emplearon datos privados ni se aplicó RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto por continuación de prompt (modelado de lenguaje causal) en indonesio, inglés y japonés.
- Capacidad multilingüe limitada a los tres idiomas del corpus de entrenamiento.
- No soporta tool calling ni function calling.
- No soporta razonamiento agéntico ni multi-step reasoning.
- No tiene modo de razonamiento explícito (etiquetas think) ni capacidades de visión o audio.
- No está ajustado por instrucciones: no sigue directrices, solo continúa texto.
- Capacidades matemáticas y de comprensión lectora mínimas según el propio autor; no se evaluaron benchmarks de código ni de instrucciones.

## Casos de uso

- Investigación educativa sobre entrenamiento desde cero: el repositorio incluye notebook reproducible (`AKIO_10M_GPU_T4.ipynb`), manifiesto de datasets y configuración, lo que permite estudiar el ciclo completo de entrenamiento de un LM pequeño en una GPU consumer.
- Experimentación con tokenizadores multilingües: útil para comparar el comportamiento de un SentencePiece BPE de 8000 piezas con byte-fallback en indonesio, inglés y japonés sobre textos cortos.
- Estudio de dinámicas de entrenamiento: con 3000 pasos y 47 M de tokens, sirve como caso base para analizar curvas de pérdida, perplejidad y efecto de hiperparámetros en modelos de ~10 M de parámetros.
- Evaluación de técnicas de decodificación: permite probar temperature, top-k y top-p sobre un modelo de continuación puro sin sesgo de ajuste por instrucciones.
- Docencia sobre arquitecturas transformer: la implementación propia (`akio_model.py`) con RMSNorm, RoPE y SwiGLU es un ejemplo didáctico de una arquitectura decoder-only moderna sin dependencias de `transformers`.
- Prototipado de pipelines de generación de texto en entornos con recursos muy limitados: el modelo cabe en cualquier GPU consumer y puede ejecutarse en CPU, útil para validar infraestructura de inferencia antes de escalar a modelos mayores.
- Análisis de sesgos y reproducción de datos de entrenamiento: al estar documentados los datasets y sus licencias, permite auditar qué conocimiento y sesgos provienen de Wikipedia, TinyStories y GSM8K.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pérdida de validación (todos los idiomas) | 3,169 |
| Perplejidad de validación (por token) | 23,778 |
| Pérdida en texto held-out de GSM8K-test | 2,174 |

Ventanas de 512 tokens, pérdida media next-token. La perplejidad por token depende del tokenizador y no debe compararse con otros modelos. No se evaluaron benchmarks de comprensión lectora, código ni seguimiento de instrucciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K accuracy) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float16 (10 M de parámetros), holgadamente por debajo de cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizó en una Tesla T4.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: al ser una arquitectura personalizada no compatible con `transformers`, requiere cargar `akio_model.py` del repositorio con safetensors y sentencepiece. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AKIO-10M | 10,08 M | 512 | id, en, ja | CC-BY-SA-4.0 | Hugging Face, arquitectura propia |
| TinyStories-1M (ejemplo de la categoría) | ~1 M | 512 | en | MIT (según el dataset) | Hugging Face |
| Modelos SmolLM2-135M | 135 M | 8192 | en (principalmente) | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre AKIO-10M y alternativas de su categoría en la información proporcionada. La comparativa se limita a parámetros, contexto, idiomas, licencia y disponibilidad; los benchmarks de los modelos alternativos no están incluidos en la información disponible.

## Limitaciones y advertencias

- Con ~10 M de parámetros, el conocimiento factual es débil y se esperan errores frecuentes, repeticiones e incoherencias.
- No está ajustado por instrucciones ni por seguridad: continúa texto y no sigue directrices.
- La cobertura de indonesio y japonés es limitada por el tamaño del corpus.
- Puede reproducir sesgos presentes en Wikipedia, TinyStories y GSM8K.
- Las capacidades matemáticas, de comprensión lectora y de código son mínimas y no se evaluaron con benchmarks estándar.
- La licencia CC-BY-SA-4.0 impone atribución y share-alike; las licencias de los datasets de entrenamiento (CC-BY-SA-3.0, GFDL, CDLA-Sharing-1.0, MIT) pueden añadir condiciones adicionales de atribución o redistribución.
- No debe usarse para decisiones que afecten a personas ni como asistente en producción.
- No es compatible con `transformers`; requiere código propio para cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/K-Ai-Official/AKIO-10M
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
