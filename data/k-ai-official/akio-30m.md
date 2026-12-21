# K-Ai-Official/AKIO-30M

## Resumen

AKIO-30M es un modelo de lenguaje de tipo decoder-only desarrollado por K-Ai (Kortex AI) y entrenado desde inicialización aleatoria, sin pesos preentrenados de otros modelos. Con 29.920.128 parámetros (29,92 M), es el hermano mayor de AKIO-10M y forma parte de una familia de modelos nativos orientados a investigación y educación, no a producción. Emplea una arquitectura Transformer con RMSNorm pre-norm, RoPE, SwiGLU y embeddings atados, con una longitud de contexto de 512 tokens.

El modelo está entrenado en indonesio, inglés y japonés, y utiliza un tokenizador SentencePiece BPE de 8000 piezas con byte-fallback, reutilizado de AKIO-10M. La relevancia de este lanzamiento radica en su carácter completamente reproducible y educativo: se publican los datos de entrenamiento, los hiperparámetros, los informes de evaluación y las licencias de cada dataset, lo que permite estudiar el comportamiento de un modelo pequeño entrenado desde cero con un presupuesto de cómputo muy limitado (3000 pasos de optimización en una Tesla T4).

Es importante señalar que el propio autor lo describe como un modelo base para investigación, no como un asistente conversacional ni listo para producción. El entrenamiento cubre aproximadamente 49 millones de tokens, lo que equivale a una sola pasada sobre el corpus y está muy por debajo de la regla heurística de 20 tokens por parámetro, por lo que el checkpoint está infraentrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer, pre-norm RMSNorm, RoPE, SwiGLU, tied embeddings, sin biases |
| Parametros totales | 29.920.128 (29,92 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | Indonesio (id), ingles (en), japones (ja) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |
| Capas / hidden / cabezas / FFN | 14 / 384 / 6 / 1152 |
| Tokenizador | SentencePiece BPE, 8000 piezas, byte-fallback |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

AKIO-30M es un Transformer decoder-only con 14 capas, dimensión oculta de 384, 6 cabezas de atención y dimensión de feed-forward de 1152. Utiliza normalización RMSNorm en configuración pre-norm, embeddings posicionales rotatorios (RoPE), activación SwiGLU, embeddings atados entre entrada y salida, y elimina todos los sesgos (biases). No es una arquitectura estándar de `transformers`: requiere el archivo `akio_model.py` incluido en el repositorio para cargar el modelo.

El entrenamiento se realizó con objetivo de modelado de lenguaje causal (entropía cruzada next-token), optimizador AdamW, warmup con decaimiento coseno y gradient clipping. Se ejecutaron 3000 pasos de optimización con batch de 32 x 1 acumulación x 512 tokens, lo que supone 49.152.000 tokens vistos durante el entrenamiento sobre un corpus de 47.125.334 tokens. Se usó precisión mixta torch.float16 sobre una Tesla T4, con PyTorch 2.14.1+cu130, sentencepiece 0.2.3, datasets 5.0.1 y safetensors 0.8.0. No hubo RLHF ni DPO: es un modelo base puro.

Los datos de entrenamiento proceden de tres fuentes públicas: Wikipedia en indonesio, inglés y japonés (configuraciones 20231101.id, .en y .ja, con licencias CC-BY-SA-3.0 y GFDL), TinyStories en inglés (CDLA-Sharing-1.0) y GSM8K en inglés (MIT), usado tanto para entrenamiento como para evaluación. No se emplearon datos privados. El autor advierte que las licencias de los datasets pueden imponer condiciones de atribución o share-alike que afecten al uso o redistribución del modelo.

## Capacidades

- Generación de texto autoregresiva en indonesio, inglés y japonés.
- Modelado de lenguaje causal con ventana de contexto de 512 tokens.
- Capacidad básica de razonamiento matemático, influida por la inclusión de GSM8K en el corpus de entrenamiento.
- Generación de texto tipo narrativa breve, influida por TinyStories.
- No soporta tool calling ni function calling.
- No soporta modo agente ni razonamiento multi-paso estructurado.
- No dispone de modo thinking ni etiquetas think.
- No tiene capacidades de visión, audio ni multimodalidad.
- No es un modelo instruido: no sigue instrucciones ni mantiene conversaciones coherentes.

## Casos de uso

- Investigación educativa sobre entrenamiento desde cero: el modelo permite reproducir y analizar el efecto del tamaño y del presupuesto de tokens en un Transformer pequeño, ya que se publican hiperparámetros, manifiesto de datasets e informes de evaluación.
- Estudio de tokenización multilingüe: al reutilizar un tokenizador SentencePiece BPE de 8000 piezas con byte-fallback sobre indonesio, inglés y japonés, sirve para analizar la eficiencia de tokenización en lenguas con distintos sistemas de escritura.
- Análisis de curvas de aprendizaje y scaling laws a escala reducida: la comparación publicada entre AKIO-10M y AKIO-30M con el mismo presupuesto de tokens (unos 49 M) permite estudiar el efecto del tamaño del modelo con datos controlados.
- Evaluación de pérdida y perplejidad en conjuntos held-out: el modelo se puede usar como línea base de referencia para medir pérdida next-token en textos en indonesio, inglés y japonés con ventanas de 512 tokens.
- Docencia sobre arquitecturas Transformer modernas: implementa RMSNorm pre-norm, RoPE, SwiGLU y embeddings atados en un código propio y legible (`akio_model.py`), útil para explicar cada componente en un aula.
- Experimentos de fine-tuning de bajo coste: con 29,92 M de parámetros y un repositorio de 0,1 GB, cabe en cualquier GPU consumer y permite probar técnicas de ajuste supervisado o LoRA sobre un modelo propio sin depender de pesos de terceros.
- Estudio de sesgos y alucinación en modelos pequeños: las generaciones de ejemplo publicadas muestran hechos incorrectos y repeticiones, lo que lo convierte en un caso práctico para analizar estos fenómenos en modelos infraentrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K accuracy, etc.) en la información disponible. El autor publica métricas de pérdida y perplejidad sobre conjuntos held-out, así como una comparación con AKIO-10M:

| Metrica | Valor |
|---|---|
| Validation loss (todos los idiomas) | 2,902 |
| Validation perplexity (por token) | 18,207 |
| Held-out GSM8K-test text loss | 1,903 |

Comparación de pérdida next-token media con AKIO-10M (mismo tokenizador, mismas ventanas held-out, menor es mejor):

| Conjunto held-out | AKIO-10M loss | AKIO-30M loss |
|---|---|---|
| id | 2,947 | 2,701 |
| en | 3,173 | 2,904 |
| ja | 3,491 | 3,220 |
| math | 2,223 | 1,947 |
| math_test | 2,174 | 1,903 |
| all_validation | 3,169 | 2,902 |

El autor advierte que la perplejidad por token depende del tokenizador y no debe compararse con modelos que usen otro tokenizador. No se evaluaron benchmarks de comprensión lectora, código ni seguimiento de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (29,92 M de parámetros equivalen a unos 60 MB de pesos); en cuantizaciones de 8 o 4 bits sería aún menor, aunque no se publican versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el propio autor entrenó en una Tesla T4, y para inferencia basta una GPU integrada o una RTX de gama baja.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU.
- Opciones de despliegue: no es compatible con `transformers` de serie; requiere cargar `akio_model.py` y `model.safetensors` con safetensors, más el tokenizador SentencePiece (`akio_sp.model`). No hay versiones GGUF publicadas para llama.cpp, Ollama ni vLLM/TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia muy baja en GPU, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AKIO-30M | 29,92 M | 512 | id, en, ja | CC-BY-SA-4.0 | Entrenado desde cero, base, no instruido |
| AKIO-10M | No disponible en la informacion | No disponible | id, en, ja | No disponible en la informacion | Hermano menor, mismo tokenizador y presupuesto de tokens; pérdida peor en todos los conjuntos |
| TinyStories-based models | No disponible | No disponible | en | No disponible | Referencia habitual para modelos pequeños entrenados con historias sintéticas; no se dispone de comparación directa publicada |

No se dispone de comparaciones publicadas con modelos de tamaño similar (por ejemplo, modelos de 30 M de parámetros de otras familias) en la información proporcionada.

## Limitaciones y advertencias

- Modelo base no instruido: no sigue instrucciones ni mantiene conversaciones; el autor indica explícitamente que no es un asistente de chat ni está listo para producción.
- Infraentrenado: unos 49 M de tokens vistos, aproximadamente una pasada sobre el corpus, muy por debajo de la regla heurística de 20 tokens por parámetro para un modelo de este tamaño.
- Riesgo alto de alucinación: las generaciones de ejemplo publicadas contienen hechos incorrectos (por ejemplo, situar Indonesia en África del Norte o afirmar que la capital de Francia está en un área de la Iglesia Luterana) y repeticiones.
- Contexto muy limitado: 512 tokens, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Cobertura lingüística restringida a indonesio, inglés y japonés; no hay evaluación en castellano.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribución y share-alike; además, las licencias de los datasets de entrenamiento (CC-BY-SA-3.0, GFDL, CDLA-Sharing-1.0, MIT) pueden imponer condiciones adicionales de atribución o redistribución.
- Arquitectura no estándar: no es compatible con `transformers`; requiere código propio (`akio_model.py`) y el tokenizador SentencePiece incluido en el repositorio.
- Sin versiones cuantizadas publicadas (GGUF, AWQ, GPTQ) ni soporte conocido en vLLM, TGI, llama.cpp u Ollama.
- Sin evaluación en benchmarks estándar de razonamiento, código o seguimiento de instrucciones; las métricas publicadas se limitan a pérdida y perplejidad.
- Sesgos desconocidos: no se publica análisis de sesgos; el corpus combina Wikipedia, TinyStories y GSM8K, lo que puede sesgar el estilo y el dominio de las generaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/AKIO-30M
- Modelo hermano AKIO-10M: https://huggingface.co/K-Ai-Official/AKIO-10M
- Dataset Wikipedia (multilingüe): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
