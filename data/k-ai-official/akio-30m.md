# K-Ai-Official/AKIO-30M

## Resumen

AKIO-30M es un modelo de lenguaje causal de 29,92 millones de parámetros desarrollado por K-Ai (Kortex AI) y entrenado desde inicialización aleatoria, sin reutilizar pesos de ningún modelo preentrenado existente. Es el hermano mayor de AKIO-10M y emplea una arquitectura Transformer decoder-only con RMSNorm pre-norm, RoPE, SwiGLU y embeddings atados, con una ventana de contexto de 512 tokens y un tokenizador SentencePiece BPE de 8.000 piezas con byte-fallback.

El modelo se entrenó sobre texto en indonesio, inglés y japonés procedente de Wikipedia en esos tres idiomas, TinyStories y GSM8K, con un presupuesto total de aproximadamente 49 millones de tokens vistos. Es un modelo base orientado a investigación y educación, no un asistente conversacional ni un sistema listo para producción.

Su relevancia radica en ser un ejercicio reproducible de entrenamiento desde cero en un hardware modesto (una Tesla T4) y con un presupuesto de cómputo muy reducido, útil como referencia didáctica para estudiar el comportamiento de modelos pequeños y multilingües.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm RMSNorm, RoPE, SwiGLU, embeddings atados, sin sesgos |
| Parámetros totales | 29.920.128 (29,92 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible (el repo solo publica pesos en safetensors en precisión original; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Indonesio (id), inglés (en), japonés (ja) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (model.safetensors) |

Detalles adicionales de arquitectura: 14 capas, dimensión oculta 384, 6 cabezas de atención y dimensión FFN de 1152. Tokenizador SentencePiece BPE con 8.000 piezas y byte-fallback, reutilizado de AKIO-10M.

## Arquitectura y entrenamiento

El modelo es un Transformer causal decoder-only con normalización RMSNorm en modo pre-norm, codificación posicional rotatoria (RoPE), activación SwiGLU en el bloque feed-forward, embeddings de entrada y salida atados y ausencia de términos de sesgo en las capas lineales. La implementación es propia: no es compatible con la librería `transformers` y requiere cargar el módulo `akio_model.py` incluido en el repositorio.

El entrenamiento se realizó con objetivo de modelado de lenguaje causal (entropía cruzada next-token), optimizador AdamW, warmup con decaimiento coseno y recorte de gradiente. La ejecución fue en modo `small`, con 3.000 pasos de optimizador, batch de 32 con acumulación 1 y secuencias de 512 tokens, lo que supone 49.152.000 tokens vistos sobre un corpus de 47.125.334 tokens. Se usó precisión mixta en torch.float16 sobre una Tesla T4, con PyTorch 2.14.1+cu130, sentencepiece 0.2.3, datasets 5.0.1 y safetensors 0.8.0. No se emplearon datos privados ni técnicas de RLHF o DPO documentadas.

## Capacidades

- Generación de texto autoregresiva en indonesio, inglés y japonés.
- Modelado de lenguaje base: continuación de texto y perplejidad evaluable sobre corpus de validación.
- Exposición limitada a texto matemático y de razonamiento por la inclusión de GSM8K en el corpus de entrenamiento (aunque el propio autor indica que GSM8K también se usó solo para evaluación).
- Exposición a narrativa corta en inglés mediante TinyStories.
- No dispone de soporte documentado de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo thinking.
- No es un modelo instruido: no sigue instrucciones ni mantiene formatos conversacionales.

## Casos de uso

- Investigación educativa sobre entrenamiento desde cero: el modelo sirve para reproducir un pipeline completo de preentrenamiento (tokenizador, dataset, bucle de entrenamiento, evaluación de perplejidad) en una única GPU T4, con presupuesto de cómputo mínimo.
- Estudio de dinámicas de escalado en modelos pequeños: comparar AKIO-30M con AKIO-10M permite analizar cómo cambia la pérdida de validación al triplicar parámetros con el mismo presupuesto de tokens, usando el mismo tokenizador y las mismas ventanas de evaluación.
- Experimentos de multilingüismo de bajos recursos: al cubrir indonesio, inglés y japonés con un vocabulario compartido de 8.000 piezas, es útil para estudiar interferencia entre idiomas y calidad del byte-fallback en un modelo pequeño.
- Evaluación de tokenizadores SentencePiece BPE: el vocabulario reducido con byte-fallback permite analizar el compromiso entre compresión y robustez ante caracteres fuera del vocabulario en japonés e indonesio.
- Docencia sobre arquitecturas Transformer: la implementación propia en `akio_model.py` (RMSNorm, RoPE, SwiGLU, embeddings atados) es un material didáctico compacto y legible para explicar cada componente.
- Línea base en benchmarks de perplejidad: puede usarse como referencia mínima en experimentos que comparen modelos pequeños con el mismo esquema de evaluación (ventanas de 512 tokens, split de validación con hash).

## Benchmarks y rendimiento

El autor publica métricas de pérdida y perplejidad sobre texto retenido, así como la comparación con AKIO-10M usando el mismo tokenizador y las mismas ventanas de evaluación.

| Métrica | Valor |
|---|---|
| Pérdida de validación (todos los idiomas) | 2,902 |
| Perplejidad de validación por token | 18,207 |
| Pérdida en GSM8K-test retenido | 1,903 |

Comparativa de pérdida media next-token con AKIO-10M (menor es mejor):

| Conjunto retenido | AKIO-10M | AKIO-30M |
|---|---|---|
| id | 2,947 | 2,701 |
| en | 3,173 | 2,904 |
| ja | 3,491 | 3,220 |
| math | 2,223 | 1,947 |
| math_test | 2,174 | 1,903 |
| all_validation | 3,169 | 2,902 |

El autor advierte que la perplejidad por token depende del tokenizador y no debe compararse con modelos que usen otro tokenizador. No se publican resultados en benchmarks estándar como MMLU, HumanEval o GSM8K exact-match; el autor indica explícitamente que no se evaluaron comprensión lectora, código ni seguimiento de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 60-120 MB en fp16 (29,92 M parámetros × 2 bytes ≈ 60 MB de pesos, más activaciones y caché KV para 512 tokens), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el propio autor entrenó en una Tesla T4. Funciona también en CPU.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o integrada moderna, e incluso en Raspberry Pi y dispositivos móviles.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, TGI ni llama.cpp de serie. El despliegue documentado consiste en descargar el repositorio y cargar `akio_model.py` con PyTorch y safetensors. No se documentan conversiones a GGUF ni integración con Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, la inferencia en GPU consumer debería ser de milisegundos por token, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AKIO-30M | 29,92 M | 512 | id, en, ja | cc-by-sa-4.0 | Hugging Face, implementación propia |
| AKIO-10M | ~10 M (no confirmado en la ficha) | 512 | id, en, ja | cc-by-sa-4.0 | Hugging Face, mismo autor y tokenizador |
| Modelos tipo TinyStories (p. ej. GPT-Neo de ~30-125 M) | 30-125 M | 512-1024 | principalmente en | variables (MIT/Apache en la mayoría) | Hugging Face, compatibles con `transformers` |

La comparación más directa es con AKIO-10M, del mismo autor y con el mismo tokenizador: AKIO-30M reduce la pérdida de validación global de 3,169 a 2,902 con el mismo presupuesto de tokens. Frente a modelos pequeños compatibles con `transformers`, AKIO-30M pierde interoperabilidad con el ecosistema estándar (vLLM, llama.cpp, Ollama) a cambio de una implementación didáctica propia y de cobertura multilingüe en indonesio y japonés. No se dispone de comparativas con benchmarks estandarizados frente a otras alternativas.

## Limitaciones y advertencias

- Tamaño muy reducido (29,92 M de parámetros): conocimiento factual débil, errores frecuentes y tendencia a la repetición y a la incoherencia, como muestran las generaciones de ejemplo del propio autor.
- No es un asistente conversacional ni sigue instrucciones; no debe usarse como chatbot.
- Ventana de contexto de 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo alto de alucinación: los ejemplos publicados contienen afirmaciones falsas (por ejemplo, situar Indonesia en África del Norte) y bucles de repetición.
- Cobertura lingüística limitada a indonesio, inglés y japonés; el rendimiento en japonés es el más débil de los tres según las pérdidas de validación.
- Licencia cc-by-sa-4.0: permite uso comercial, pero impone atribución y share-alike sobre obras derivadas, lo que puede afectar a la redistribución de pesos ajustados o productos derivados. Los datasets de entrenamiento tienen licencias propias (cc-by-sa-3.0, GFDL, cdla-sharing-1.0, MIT) que pueden añadir condiciones de atribución.
- No compatible con `transformers`: requiere cargar código propio del repositorio, lo que complica la integración en pipelines estándar y la auditoría de seguridad.
- Entrenamiento muy corto (3.000 pasos, ~49 M de tokens): el autor indica que un entrenamiento más largo con más datos está planificado; esta versión debe considerarse un checkpoint intermedio de investigación.
- No se han evaluado comprensión lectora, generación de código ni seguimiento de instrucciones, por lo que no hay evidencia de rendimiento en esas tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/AKIO-30M
- Modelo hermano AKIO-10M: https://huggingface.co/K-Ai-Official/AKIO-10M
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
