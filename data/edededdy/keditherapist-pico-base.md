# edededdy/KediTherapist-pico-base

## Resumen

KediTherapist-pico-base es un modelo de lenguaje de tipo decoder-only, estilo Llama, entrenado desde cero por el autor independiente edededdy. Con 12,8 millones de parámetros totales (4,4 millones excluyendo la tabla de embeddings), es el eslabón más pequeño de la familia KediTherapist, una escalera de modelos que comparte arquitectura y tokenizador y que va desde este `pico` hasta un `large` de 2.919 millones de parámetros. El modelo está especializado en el registro lingüístico de psicología, terapia, counseling y relaciones humanas.

Se trata de un modelo base puro: no ha pasado por instrucción ni alineamiento, por lo que continúa texto en lugar de seguir instrucciones. Fue preentrenado con 410 millones de tokens (unos 93 tokens por parámetro no-embedding) y alcanza una pérdida de validación de 3,827 nats/token (perplejidad 45,9). Su interés es fundamentalmente investigador y educativo: demuestra que es posible entrenar un modelo coherente en dominio desde cero en una iGPU de portátil (AMD Radeon 890M) en 21,6 horas.

La relevancia actual del modelo reside en su carácter de artefacto reproducible y de bajo coste: sirve como banco de pruebas para estudiar el comportamiento de modelos minúsculos en dominios especializados, para validar pipelines de entrenamiento y para experimentar con arquitecturas GQA y RoPE a escalas ínfimas. No es, en ningún caso, una herramienta clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso estilo Llama (`llama_gqa`) |
| Parametros totales | 12.816.384 (12,82 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en bf16/fp32; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con 6 capas, dimensión oculta 256 y normalización pre-norm con RMSNorm (eps 1e-06). La atención usa grouped-query attention con 4 cabezas de consulta que comparten 2 cabezas clave/valor, dimensión de cabeza 64 y QK-norm. Las posiciones se codifican con RoPE (θ = 10.000), con escalado YaRN disponible para contextos más largos. La capa feed-forward emplea SwiGLU con 704 unidades ocultas. Los embeddings de entrada y la cabeza de salida están atados, y la salida aplica un soft-cap de logits de 30 (`cap · tanh(logits / cap)`).

El entrenamiento usó 410 millones de tokens con un tokenizador BPE a nivel de byte de 32.768 tokens (con separación individual de dígitos y tokens especiales para chat, razonamiento y tool-calls). Se realizaron 25.000 pasos de 16.384 tokens (batch 4 × 1.024 × 4 de acumulación), con AdamW (β = 0,9/0,95, ε = 1e-8), weight decay 0,1 (no aplicado a las normas) y clipping de gradiente 1,0. El schedule de learning rate es WSD: 1.469 pasos de warm-up, 19.531 constantes a un pico de 2,5e-3 y decaimiento coseno hasta el 10 % del pico en los últimos 4.000 pasos. Se entrenó en bf16 con autocast, consumiendo aproximadamente 1,1e16 FLOPs en una única AMD Radeon 890M (ROCm sobre Windows) durante 21,6 horas a unos 6,7K tokens/s.

## Capacidades

- Generación de texto en registro de psicología, terapia y counseling: mantiene vocabulario clínico y educativo coherente en continuaciones cortas.
- Continuación de texto (modelo base): no sigue instrucciones ni responde a preguntas directas de forma fiable.
- Coherencia gramatical a nivel de frase: produce oraciones cortas y gramaticales en inglés.
- Razonamiento limitado: supera el azar en cinco benchmarks de cloze (BLiMP, SciQ Psychology, MMLU High School Psychology, MMLU Professional Psychology, SocialIQA), pero pierde el hilo tras una o dos frases.
- Tokenizador con tokens especiales para chat, razonamiento y tool-calls, aunque el modelo base no ha sido entrenado para usarlos de forma efectiva.
- Capacidades multilingües: no disponibles; solo inglés.
- Sin soporte real de tool calling, agentes ni razonamiento multi-paso (el modelo base no está alineado para ello).
- Sin visión ni audio.

## Casos de uso

- Investigación sobre modelos minúsculos en dominio: sirve como banco de pruebas para estudiar cómo escala el lenguaje especializado en modelos de menos de 15 M de parámetros, comparando curvas de pérdida y comportamiento en benchmarks de cloze.
- Validación de pipelines de entrenamiento desde cero: su reducido coste (21,6 horas en una iGPU) permite reproducir el entrenamiento completo y verificar implementaciones de GQA, RoPE, SwiGLU y WSD.
- Generación de texto sintético en dominio para data augmentation: puede producir continuaciones de prosa psicológica que, tras filtrado humano, sirvan para aumentar datasets de dominio en experimentos controlados.
- Educación y divulgación: demuestra de forma tangible las diferencias entre un modelo base y uno alineado, y los límites de la coherencia en escalas ínfimas.
- Pruebas de infraestructura de inferencia: su tamaño permite desplegarlo en CPU, iGPU o dispositivos embebidos para validar servidores de inferencia (llama.cpp, vLLM en modo pequeño) antes de escalar a modelos mayores.
- Experimentación con tokenizadores: al incluir tokens especiales de chat, razonamiento y tool-calls, permite estudiar cómo afectan estos tokens a la dinámica de entrenamiento en modelos pequeños.
- Análisis de sesgos y alucinación a pequeña escala: su tendencia documentada a inventar estadísticas y citas lo convierte en un caso de estudio controlado sobre alucinación en modelos de dominio.

## Benchmarks y rendimiento

Datos publicados en la model card (zero-shot cloze, `acc_norm` con un error estándar):

| Tarea | acc_norm | acc | gold_bpb | Ítems | Azar |
|---|---|---|---|---|---|
| BLiMP | 57,1 % ± 1,6 % | 63,1 % | 2,242 | 1.000 | 50 % |
| SciQ (Psychology) | 58,8 % ± 3,6 % | 61,5 % | 1,884 | 187 | 25 % |
| MMLU High School Psychology | 33,7 % ± 1,9 % | 33,2 % | 1,455 | 605 | 25 % |
| MMLU Professional Psychology | 27,8 % ± 1,7 % | 26,9 % | 1,367 | 681 | 25 % |
| SocialIQA | 40,0 % ± 1,1 % | 36,3 % | 2,117 | 1.954 | 33 % |

Métricas de entrenamiento: pérdida de validación 3,827 nats/token (perplejidad 45,9). Evolución de la pérdida: 10,45 (0 M tokens) → 4,27 (66 M) → 4,17 (139 M) → 4,13 (205 M) → 4,12 (270 M) → 4,08 (336 M) → 3,99 (377 M) → 3,83 (410 M).

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en bf16 (12,8 M parámetros × 2 bytes ≈ 25,6 MB de pesos, más activaciones y caché KV de 1.024 tokens); en fp32, unos 51 MB.
- GPU recomendadas: cualquier GPU moderna, incluida una iGPU. El propio autor entrenó el modelo en una AMD Radeon 890M.
- Cabe en cualquier GPU de consumo: RTX 4090, RTX 3060, GTX 1650, e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: transformers (PyTorch), llama.cpp (requiere conversión a GGUF, no publicada), y servidores ligeros de inferencia. vLLM y TGI son viables pero sobredimensionados para este tamaño.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño, la latencia será de milisegundos en GPU y de decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KediTherapist-pico-base | 12,8 M (4,4 M no-embedding) | 1.024 | Apache 2.0 | Hugging Face | Base, dominio psicología, inglés |
| KediTherapist-nano | 25,2 M (12,6 M no-embedding) | 1.024 | Apache 2.0 (según familia) | Hugging Face (familia) | Mismo tokenizador y arquitectura, mayor escala |
| KediTherapist-micro | 45,0 M (28,2 M no-embedding) | 2.048 | Apache 2.0 (según familia) | Hugging Face (familia) | Contexto mayor y más capas |
| TinyLlama-1.1B | 1.100 M | 2.048 | Apache 2.0 | Hugging Face | Modelo base de propósito general, mucho mayor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No es una herramienta clínica ni una fuente de consejo médico o de salud mental; el autor lo advierte explícitamente.
- Alucinación frecuente: inventa estadísticas y citas, y pierde el hilo tras una o dos frases.
- Bucles de repetición: tiende a repetir texto con frecuencia.
- Modelo base sin alineamiento: no sigue instrucciones, no responde a preguntas de forma fiable y no es apto para uso conversacional directo.
- Contexto muy limitado (1.024 tokens) e idioma único (inglés).
- Sesgos conocidos: no documentados en la información disponible; al entrenarse desde cero con un corpus no especificado, los sesgos del dataset son desconocidos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es adecuado para producción por su baja calidad y su naturaleza de artefacto de investigación.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue en llama.cpp u Ollama requeriría conversión manual.
- Sin datos sobre composición del dataset de entrenamiento, lo que limita la evaluación de sesgos y de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/edededdy/KediTherapist-pico-base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
