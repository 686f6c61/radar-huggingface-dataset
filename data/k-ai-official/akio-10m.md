# K-Ai-Official/AKIO-10M

## Resumen

AKIO-10M es un modelo de lenguaje de tipo decoder-only desarrollado por K-Ai (Kortex AI) y entrenado desde cero, sin pesos preentrenados de otras familias como Qwen, Gemma, Llama o GPT. Con 10.081.536 parámetros, es un modelo de escala muy reducida orientado a investigación y educación, no a producción. Su arquitectura es un Transformer causal con pre-norm RMSNorm, RoPE, SwiGLU, embeddings atados y sin sesgos, con una ventana de contexto de 512 tokens.

El modelo se entrenó sobre texto en indonesio, inglés y japonés, combinando Wikipedia en los tres idiomas, TinyStories (inglés) y GSM8K (inglés, matemáticas). El corpus de entrenamiento declarado asciende a 47.125.334 tokens, procesados durante 3000 pasos de optimizador con batches de 32 secuencias de 512 tokens en una única Tesla T4 en precisión mixta fp16.

Su relevancia es fundamentalmente metodológica: documenta de forma transparente un pipeline completo de entrenamiento nativo (tokenizador SentencePiece propio, manifiesto de datasets, informe de licencias y notebook reproducible). No obstante, sus capacidades lingüísticas y de razonamiento son muy limitadas, como evidencian las muestras generadas y la pérdida de validación reportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm RMSNorm, RoPE, SwiGLU, embeddings atados, sin sesgos |
| Parametros totales | 10.081.536 (10,08 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en fp16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | indonesio (id), ingles (en), japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (`model.safetensors`), tokenizador SentencePiece (`akio_sp.model`) |
| Capas / hidden / cabezas / FFN | 10 / 256 / 4 / 704 |
| Tokenizador | SentencePiece BPE, 8000 piezas, byte-fallback |
| Framework | PyTorch (arquitectura propia, no compatible con `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer causal estándar de 10 capas con dimensión oculta 256, 4 cabezas de atención y dimensión FFN 704. Emplea pre-norm con RMSNorm, codificación posicional rotatoria (RoPE), activación SwiGLU, embeddings de entrada y salida atados y elimina todos los términos de sesgo. El tokenizador es un SentencePiece BPE con 8000 piezas y byte-fallback, entrenado específicamente para los tres idiomas objetivo.

El entrenamiento usó el objetivo de modelado de lenguaje causal (entropía cruzada next-token) con AdamW, warmup más decaimiento coseno y recorte de gradiente. Se ejecutaron 3000 pasos de optimizador con batch de 32 secuencias de 512 tokens (sin acumulación), sobre un corpus de 47.125.334 tokens, en una Tesla T4 con precisión mixta fp16. No se documenta RLHF, DPO ni ajuste por instrucciones. La reproducibilidad se apoya en un notebook de Colab (`AKIO_10M_GPU_T4.ipynb`) con semilla 1337 y un manifiesto de datasets con revisiones fijadas.

## Capacidades

- Generación de texto por continuación de contexto (modelo base, sin ajuste por instrucciones).
- Modelado de lenguaje multilingüe para indonesio, inglés y japonés con un tokenizador compartido.
- Continuación de texto narrativo simple, influida por el corpus TinyStories en inglés.
- Exposición limitada a texto matemático (GSM8K) durante el entrenamiento, sin capacidad de razonamiento aritmético fiable.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación sobre entrenamiento desde cero: reproducir el pipeline completo (tokenizador, datos, bucle de entrenamiento) en una sola GPU T4 para estudiar el efecto de cada decisión de diseño.
- Docencia en cursos de NLP: ilustrar el comportamiento de un modelo base de 10 M de parámetros y comparar su curva de pérdida con arquitecturas mayores.
- Experimentos de tokenización multilingüe: evaluar el rendimiento de un vocabulario SentencePiece de 8000 piezas compartido entre indonesio, inglés y japonés.
- Pruebas de infraestructura de despliegue: validar integraciones de carga de safetensors y arquitecturas personalizadas fuera de `transformers` en entornos de CI.
- Generación de texto sintético controlado para aumentar datos de baja calidad en prototipos de investigación, siempre con revisión humana.
- Estudio de sesgos y alucinación en modelos pequeños: analizar patrones de repetición, incoherencia y errores factuales en un entorno controlado y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta únicamente métricas de pérdida y perplejidad del propio entrenamiento:

| Metrica | Valor |
|---|---|
| Pérdida de validación (todos los idiomas) | 3,169 |
| Perplejidad de validación por token | 23,778 |
| Pérdida en GSM8K-test (texto retenido) | 2,174 |

No se evaluaron benchmarks de comprensión lectora, código ni seguimiento de instrucciones. La perplejidad por token depende del tokenizador y no es comparable con la de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (10 M de parámetros ocupan unos 20 MB de pesos; el grueso del consumo proviene del runtime de PyTorch y del tokenizador).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se entrenó en Tesla T4 y funciona en CPU sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3050, RTX 4060, RTX 4090) e incluso en iGPU.
- Opciones de despliegue: al ser una arquitectura propia no compatible con `transformers`, requiere cargar `akio_model.py` con PyTorch y safetensors. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; por el tamaño del modelo, la latencia estará dominada por el overhead del runtime y no por el cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AKIO-10M | 10,08 M | 512 | CC BY-SA 4.0 | Hugging Face, arquitectura propia | Entrenado desde cero, multilingüe id/en/ja |
| TinyStories-1M (variantes) | ~1-10 M | 512-1024 | MIT / otras | Hugging Face, `transformers` | Entrenados solo en inglés; coherentes en narrativa simple |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face, `transformers` | 12x más parámetros; inglés; base ampliamente soportada |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Hugging Face, `transformers` | 13x más parámetros; multilingüe; ecosistema estándar |

La comparación cuantitativa de rendimiento no está disponible, ya que AKIO-10M no reporta benchmarks estándar y su perplejidad no es comparable por diferencias de tokenizador.

## Limitaciones y advertencias

- Con ~10 M de parámetros, el conocimiento factual es muy débil y se esperan errores frecuentes, repeticiones e incoherencias.
- No está ajustado por instrucciones: continúa texto y no sigue órdenes; tampoco tiene ajuste de seguridad.
- El corpus de entrenamiento es pequeño (47 M de tokens); la cobertura de indonesio y japonés es limitada.
- Las capacidades matemáticas, de comprensión lectora y de código son mínimas y no se han evaluado.
- Puede reproducir sesgos presentes en Wikipedia, TinyStories y GSM8K.
- La licencia CC BY-SA 4.0 impone atribución y compartir-igual: los trabajos derivados deben distribuirse bajo la misma licencia, lo que condiciona el uso comercial.
- Las licencias de los datasets de entrenamiento (CC BY-SA 3.0, GFDL, CDLA-Sharing 1.0, MIT) pueden imponer condiciones adicionales de atribución o share-alike sobre el modelo y sus derivados.
- No debe usarse para decisiones que afecten a personas ni como asistente en producción.
- Al no ser compatible con `transformers`, la integración requiere código propio y no se beneficia del ecosistema estándar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/AKIO-10M
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Notebook de reproducibilidad: `AKIO_10M_GPU_T4.ipynb` (incluido en el repositorio del modelo)
- Manifiesto de datasets e informe de licencias: `dataset_manifest.json` y `license_report.md` (incluidos en el repositorio)
