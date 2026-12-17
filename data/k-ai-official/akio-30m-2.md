# K-Ai-Official/Akio-30M

## Resumen

Akio-30M es un modelo de lenguaje base de tipo decoder-only Transformer desarrollado por K-Ai (Kortex AI), entrenado desde inicialización aleatoria (sin pesos preentrenados de otros modelos) sobre texto en indonesio, inglés y japonés. Con 29.920.128 parámetros, es el hermano mayor de Akio-10M y comparte con él tokenizador y presupuesto de entrenamiento.

El modelo resuelve un objetivo fundamentalmente educativo y de investigación: servir como referencia reproducible de un entrenamiento completo desde cero en un entorno modesto (una única Tesla T4). No está pensado como asistente conversacional ni como modelo listo para producción; su valor reside en la transparencia del proceso de entrenamiento, la documentación de datos y licencias, y la posibilidad de estudiar el comportamiento de un transformer pequeño.

Su relevancia actual es limitada en términos de capacidad, pero significativa como ejemplo de ingeniería abierta: arquitectura propia (no compatible con `transformers`), tokenizador SentencePiece BPE de 8.000 piezas con byte-fallback, contexto de 512 tokens y licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer, pre-norm RMSNorm, RoPE, SwiGLU, tied embeddings, sin biases |
| Parametros totales | 29.920.128 (29,92 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Indonesio (id), inglés (en), japonés (ja) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: 14 capas, dimensión oculta 384, 6 cabezas de atención, FFN de 1152. Tokenizador SentencePiece BPE con 8.000 piezas y byte-fallback, reutilizado de Akio-10M.

## Arquitectura y entrenamiento

Akio-30M es un transformer causal decoder-only con normalización pre-norm RMSNorm, embeddings rotatorios (RoPE), activación SwiGLU, embeddings de entrada y salida compartidos (tied embeddings) y sin términos de sesgo. La arquitectura es personalizada: no se carga con `transformers`, sino con un módulo `akio_model.py` incluido en el repositorio.

El entrenamiento usó objetivo de modelado de lenguaje causal (entropía cruzada next-token) con AdamW, warmup y decaimiento coseno, y gradient clipping. Se realizaron 3.000 pasos de optimizador con batch de 32 × 1 acumulación × 512 tokens, lo que supone 49.152.000 tokens vistos sobre un corpus de 47.125.334 tokens (aproximadamente una pasada). Se entrenó en precisión mixta `torch.float16` sobre una Tesla T4, con PyTorch 2.14.1+cu130, sentencepiece 0.2.3, datasets 5.0.1, safetensors 0.8.0 y Python 3.13.18. El autor reconoce explícitamente que el modelo está subentrenado según la regla orientativa de ~20 tokens por parámetro.

Los datos de entrenamiento proceden de `wikimedia/wikipedia` (configs 20231101.id, .en y .ja), `roneneldan/TinyStories` (inglés) y `openai/gsm8k` (inglés, usado también como conjunto de evaluación). No se emplearon datos privados. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva en indonesio, inglés y japonés.
- Modelado de lenguaje base: continuación de prompts, sin modo chat ni seguimiento de instrucciones.
- Capacidad matemática muy limitada, entrenada parcialmente con GSM8K pero sin evaluación de razonamiento numérico publicada.
- No soporta tool calling ni function calling.
- No soporta uso agéntico ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Contexto máximo de 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Capacidad multilingüe limitada a los tres idiomas citados, con calidad desigual (las muestras en japonés e indonesio presentan errores factuales y repeticiones).

## Casos de uso

- Investigación educativa sobre entrenamiento desde cero: el modelo permite reproducir y analizar el efecto del tamaño y del presupuesto de tokens en un transformer pequeño, comparando directamente con Akio-10M bajo el mismo tokenizador y conjunto de validación.
- Estudio de tokenizadores multilingües de baja cardinalidad: su SentencePiece BPE de 8.000 piezas con byte-fallback sirve para analizar compromisos entre compresión y cobertura en indonesio, inglés y japonés.
- Experimentos de escalado controlado: al compartir datos y tokenizador con Akio-10M, es un caso de estudio limpio de cómo varía la pérdida de validación al triplicar parámetros con el mismo presupuesto de tokens.
- Evaluación de metodologías de medición: su informe incluye pérdida de validación (2,902), perplejidad por token (18,207) y pérdida en GSM8K-test (1,903), útiles como referencia para calibrar pipelines de evaluación en modelos pequeños.
- Docencia sobre licencias de datos y modelos: el repositorio documenta `dataset_manifest.json` y `license_report.md`, lo que lo convierte en material práctico para enseñar trazabilidad de licencias en IA.
- Prototipado de infraestructura de inferencia personalizada: al requerir un módulo propio (`akio_model.py`) y carga manual con safetensors, sirve para probar pipelines de despliegue no estándar en entornos de investigación.
- Generación de texto creativo muy acotado (por ejemplo, continuaciones de estilo TinyStories en inglés) en demos educativas, asumiendo baja fidelidad factual.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pérdida de validación (todos los idiomas) | 2,902 |
| Perplejidad de validación (por token) | 18,207 |
| Pérdida en GSM8K-test (held-out) | 1,903 |

Comparativa interna con Akio-10M (mismo tokenizador y mismas ventanas de 512 tokens, pérdida media next-token, menor es mejor):

| Conjunto held-out | Akio-10M | Akio-30M |
|---|---|---|
| id | 2,947 | 2,701 |
| en | 3,173 | 2,904 |
| ja | 3,491 | 3,220 |
| math | 2,223 | 1,947 |
| math_test | 2,174 | 1,903 |
| all_validation | 3,169 | 2,902 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K exact-match) en la información disponible. El autor indica explícitamente que no se evaluaron comprensión lectora, código ni seguimiento de instrucciones. La perplejidad por token depende del tokenizador y no debe compararse con modelos que usen otro.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (29,92 M parámetros ≈ 60 MB de pesos) más overhead de activaciones y contexto; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el propio autor entrenó en una Tesla T4. Funciona en RTX 3060, RTX 4090, A100, H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, TGI ni llama.cpp de forma nativa. El despliegue requiere cargar `akio_model.py` con safetensors y SentencePiece, tal como muestra la model card.
- Latencia y throughput estimados: no disponibles. Por el tamaño del modelo, la latencia será muy baja en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akio-30M | 29,92 M | 512 | id, en, ja | CC-BY-SA-4.0 | Hugging Face, arquitectura propia |
| Akio-10M | ~10 M (no confirmado en la información) | 512 | id, en, ja | CC-BY-SA-4.0 | Hugging Face, mismo tokenizador |
| TinyStories-based models | No disponible | No disponible | en | Variable | No disponible en la información |

La comparación más directa es con Akio-10M, su hermano menor: mismo tokenizador, mismos datos y mismo presupuesto de ~49 M tokens, con pérdida de validación de 2,902 frente a 3,169. No se dispone de datos de otros modelos comparables de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo base, no asistente: no sigue instrucciones ni mantiene conversaciones coherentes.
- Subentrenado: ~49 M tokens para 29,92 M parámetros, muy por debajo de la regla orientativa de ~20 tokens por parámetro.
- Alucinación y errores factuales evidentes en las muestras publicadas (por ejemplo, sitúa Indonesia en África del Norte o atribuye datos incorrectos sobre Japón).
- Repetición de tokens frecuente en las generaciones, típica de modelos pequeños con poco entrenamiento.
- Contexto muy corto (512 tokens), inadecuado para documentos largos o diálogo multi-turno.
- Cobertura lingüística limitada a indonesio, inglés y japonés, con calidad desigual.
- Licencia CC-BY-SA-4.0: impone atribución y share-alike; puede afectar al uso comercial y a la redistribución de derivados. Las licencias de los datasets de entrenamiento (CC-BY-SA-3.0, GFDL, CDLA-Sharing-1.0, MIT) pueden añadir condiciones adicionales.
- Arquitectura no estándar: no funciona con `transformers`, vLLM, TGI ni llama.cpp sin trabajo adicional de integración.
- No apto para producción: el propio autor lo declara explícitamente.
- Sin evaluación de sesgos, seguridad ni robustez publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/Akio-30M
- Modelo hermano Akio-10M: https://huggingface.co/K-Ai-Official/AKIO-10M
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
