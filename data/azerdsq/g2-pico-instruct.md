# AZERDSQ/G2-pico-instruct

## Resumen

G2-pico-instruct es un modelo de lenguaje causal de 20 millones de parámetros desarrollado por AZERDSQ, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de la versión con ajuste fino supervisado (SFT) para instrucciones del checkpoint base G2-pico-base, al que añade tokens de chat (`<|user|>`, `<|assistant|>`, `<|end|>`, `<|system|>`). El modelo se destila a partir de G2-nano-base, un modelo propio de 60 millones de parámetros del mismo autor.

La arquitectura es un transformer decoder-only de estilo Llama, con 10 capas, dimensión oculta de 320, atención GQA (5 cabezas de consulta y 1 de clave/valor), RoPE con θ=10000, SwiGLU con dimensión intermedia de 1280 y normalización RMSNorm. La longitud de contexto es de 2048 tokens y el vocabulario de 16.410 tokens (16.384 SentencePiece más 4 tokens de chat y 22 caracteres de respaldo).

Es relevante como artefacto de laboratorio y experimento de destilación y ajuste a escala muy reducida: el propio autor advierte de que el contenido conversacional es muy limitado a 20M de parámetros y recomienda G1-nano-instruct (60M) para uso conversacional real. Sus cifras de benchmarks (37,77% de media en siete tareas) lo sitúan en un rango muy bajo, útil para estudiar dinámicas de entrenamiento, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (GQA, RoPE, SwiGLU, RMSNorm) |
| Parametros totales | 20.003.520 (19.995.210 + 26 filas de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,1 GB) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con implementacion Transformer personalizada, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de un transformer decoder-only de estilo Llama con 10 capas, dimensión oculta de 320, 5 cabezas de consulta y 1 cabeza KV en configuración GQA con `head_dim` de 64. La codificación posicional usa RoPE con θ=10000. La red feed-forward emplea SwiGLU con dimensión intermedia de 1280 y la normalización es RMSNorm. El vocabulario tiene 16.410 tokens: 16.384 de SentencePiece, 4 tokens de chat y 22 caracteres de respaldo.

El entrenamiento consta de dos fases: destilación por logits desde G2-nano-base (60M del mismo autor) sobre texto en inglés, y posterior ajuste fino supervisado sobre datos públicos de chat en inglés con replay, añadiendo los tokens de chat. Todo el entrenamiento se realizó en una única NVIDIA Jetson Orin Nano con 8 GB de memoria unificada. El autor señala que existe un descendiente ajustado con benchmarks internos (42,20% de `mean_7`) que no está publicado y no es una comparación zero-shot, porque usa los splits de entrenamiento de cinco tareas QCM.

## Capacidades

- Generación de texto causal en inglés con ventana de 2048 tokens.
- Diálogo simple mediante plantilla de chat con tokens `system`, `user`, `assistant` y `end`.
- Ajuste a instrucciones básico gracias al SFT con datos públicos de chat.
- Razonamiento y conocimiento factual muy limitados por el tamaño (20M de parámetros).
- Generación de código, matemáticas, visión, audio y tool calling: no disponibles en la información del modelo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- No incluye modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación sobre destilación de modelos pequeños: el checkpoint sirve para analizar cómo se transfiere comportamiento de un modelo de 60M a uno de 20M mediante destilación por logits y cómo afecta el SFT posterior.
- Experimentos de ajuste fino a escala reducida: su tamaño de 20M permite entrenar en una GPU de consumo o incluso en una Jetson Orin Nano de 8 GB, lo que facilita reproducir pipelines de SFT con datos propios en minutos u horas.
- Docencia y divulgación de arquitecturas transformer: con 10 capas, dimensión 320 y GQA es un caso didáctico manejable para inspeccionar atención, RoPE o SwiGLU en código.
- Pruebas de infraestructura de inferencia: sirve como modelo de humo para validar despliegues con Transformers, Ollama o llama.cpp antes de mover configuraciones a modelos mayores.
- Evaluación de estrategias anti-repetición: el autor documenta bucles en decodificación greedy y recomienda DRY o penalización de repetición, por lo que es un banco de pruebas cómodo para comparar esas técnicas.
- Prototipado de plantillas de chat y tokenización: permite validar el formato de prompt con `trust_remote_code` y los tokens especiales antes de escalar a un modelo mayor del mismo ecosistema.

## Benchmarks y rendimiento

Evaluación zero-shot sobre los conjuntos de test completos con `lm-evaluation-harness` 0.4.11, métrica `acc`:

| Tarea | G2-pico-instruct | G2-pico-base |
|---|---:|---:|
| LAMBADA (OpenAI) | 15,12% | 10,42% |
| PIQA | 56,42% | 55,77% |
| WinoGrande | 49,57% | 49,80% |
| ARC-Easy | 38,17% | 39,52% |
| ARC-Challenge | 16,89% | 16,21% |
| HellaSwag | 26,60% | 26,60% |
| SciQ | 61,60% | 60,80% |
| **Media** | **37,77%** | **37,02%** |

Referencia del autor: el modelo de 60M G1-nano-instruct alcanza 43,74% de `mean_6`. El descendiente ajustado con datos de benchmarks (42,20% de `mean_7`) no está publicado y no es comparable en zero-shot.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 los 20M de parámetros ocupan en torno a 80 MB; en fp16/bf16 unos 40 MB. Con cuantización a 8 bits rondaría 20 MB y a 4 bits unos 10-12 MB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: cualquier GPU NVIDIA con más de 1 GB de memoria funciona; incluso CPU es viable. El propio entrenamiento se hizo en una NVIDIA Jetson Orin Nano de 8 GB de memoria unificada.
- Cabe en cualquier GPU de consumo, incluidas GTX/RTX antiguas (por ejemplo GTX 1650, RTX 3060, RTX 4090) y en placas integradas tipo Jetson.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, Ollama (`ollama run azerdsq/g2-pico-instruct`) y llama.cpp (el autor menciona pasar las flags equivalentes de DRY). vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles. El modelo solo admite generación de una sola secuencia, sin inferencia por lotes con padding.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| G2-pico-instruct | 20M | 2048 | Media 37,77% en 7 tareas (lm-eval 0.4.11) | Apache 2.0 | Hugging Face y Ollama |
| G2-pico-base | 20M | 2048 | Media 37,02% en 7 tareas | Apache 2.0 | Hugging Face |
| G1-nano-instruct | 60M | no disponible | 43,74% de `mean_6` segun el autor | no disponible en la informacion | Hugging Face y Ollama (referenciado por el autor) |

No se dispone de comparaciones con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- Con 20M de parámetros la retención factual, el modelado de lenguaje y el contenido de chat son muy limitados; el autor recomienda G1-nano-instruct para conversación.
- El SFT apenas mejora la media de siete tareas (37,77% frente a 37,02%), con caídas en WinoGrande y ARC-Easy respecto al base.
- Ventana de contexto reducida a 2048 tokens.
- Solo inglés.
- Solo genera una secuencia cada vez; no hay inferencia por lotes con padding.
- Bucles de repetición con decodificación greedy si no se aplica DRY o una penalización de repetición; en Ollama se define `repeat_penalty 1.1`, que mitiga pero no elimina los bucles.
- No ha recibido ajuste de seguridad.
- Riesgo alto de alucinación y de respuestas incorrectas en tareas factuales.
- No debe usarse para decisiones de alto impacto, verificación factual, consejo médico o legal ni acciones autónomas.
- Licencia Apache 2.0 para los pesos, el tokenizador y el código de inferencia; los datos de entrenamiento, el código de entrenamiento y los checkpoints intermedios no se publican.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AZERDSQ/G2-pico-instruct
- Contraparte base: https://huggingface.co/AZERDSQ/G2-pico-base
- Organización en Hugging Face: https://huggingface.co/AZERDSQ
- Ollama: https://ollama.com/azerdsq/g2-pico-instruct
