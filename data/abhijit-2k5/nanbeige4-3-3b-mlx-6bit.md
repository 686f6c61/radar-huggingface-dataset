# Abhijit-2k5/Nanbeige4.3-3B-MLX-6bit

## Resumen

Nanbeige4.3-3B-MLX-6bit es una conversión al formato MLX del modelo Nanbeige4.3-3B, un transformer de 3B parámetros desarrollado originalmente por el equipo Nanbeige (Universidad de Pekín y Baidu, según el linaje de la familia Nanbeige). Esta versión concreta la publica el usuario Abhijit-2k5 como cuantización afín de 6 bits con group size 64, pensada específicamente para ejecutarse en Apple Silicon mediante la librería MLX. El modelo base Nanbeige4.3-3B es una evolución del Nanbeige4.2-3B-Base y está orientado a generación de texto y conversación en inglés y chino.

La relevancia de esta ficha no está en el modelo base, sino en el trabajo de cuantización y en la documentación de rendimiento que acompaña al pack: el autor publica métricas de perplexity, KL divergence, top-1 agreement y velocidad de prefill/decode sobre hardware Apple, lo que permite evaluar el compromiso entre tamaño, calidad y latencia de forma concreta. El pack de 6 bits es el referente contra el que se comparan las versiones de 4, 3 y 2 bits del mismo autor.

Con 4.169.800.704 parámetros reales en safetensors (el nombre comercial "3B" es una etiqueta de familia, no el recuento exacto), un repo de 3,7 GB y licencia Apache 2.0, el modelo es desplegable en equipos de consumo con memoria unificada. Su principal limitación práctica es la velocidad: 6,6 tok/s de decode en el benchmark del autor, sensiblemente inferior al pack de 4 bits (10,0 tok/s).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Nanbeige), 22 bloques, inferencia con num_loops=2 |
| Parámetros totales | 4.169.800.704 (según safetensors) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX affine 6 bits, group size 64 (esta versión); existen packs de 4, 3 y 2 bits del mismo autor |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, 3,65 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Nanbeige, con 22 bloques según la documentación del pack de cuantización. Un detalle técnico relevante que documenta el autor es que la inferencia usa `num_loops=2`: los 22 bloques se ejecutan dos veces por cada token generado, lo que duplica la lectura del fichero de pesos en cada paso de decode y explica en parte la baja velocidad observada. Este comportamiento debe tenerse en cuenta al planificar el despliegue, porque afecta directamente al ancho de banda de memoria requerido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card de esta conversión solo documenta el proceso de cuantización: los pesos se obtuvieron a partir de un GGUF Q8_0 que se volcó en streaming a MLX con cuantización afín de 6 bits. El autor indica explícitamente que estos pesos no están "abliterated" (no se les ha eliminado la dirección de rechazo); esa modificación corresponde a otro repositorio distinto del mismo autor.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento básico y respuesta a preguntas factuales: el pack supera 30 de 30 sondas de hechos cortas en la evaluación del autor.
- Modo de pensamiento opcional: la plantilla de chat admite `enable_thinking=False`, lo que sugiere soporte de etiquetas think en el modelo base (no verificado en esta conversión).
- Respuesta determinista con temperatura 0,0, útil para tareas de extracción y clasificación.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes multi-paso ni capacidades de visión o audio.
- Capacidades multilingües limitadas a en y zh según los metadatos.

## Casos de uso

- Asistente conversacional local en Mac: el pack está pensado para Apple Silicon vía MLX, con un pico de RAM de 5,16 GB, por lo que cabe en equipos con 16 GB de memoria unificada y permite un asistente privado sin conexión.
- Prototipado rápido de aplicaciones de chat en inglés o chino: la API de `mlx_lm` con `apply_chat_template` permite integrar el modelo en scripts de Python en pocas líneas.
- Evaluación comparativa de cuantizaciones: el pack de 6 bits sirve como referencia de calidad (PPL 26,79) frente a los packs de 4, 3 y 2 bits, útil para decidir qué nivel de compresión usar en producción.
- Extracción de hechos y respuestas cortas: con temperatura 0 y las 30 sondas factuales superadas, es adecuado para tareas de QA de respuesta breve sobre dominios acotados.
- Generación de texto en pipelines por lotes de baja concurrencia: a 6,6 tok/s de decode, encaja en tareas offline donde la latencia no es crítica (resúmenes nocturnos, etiquetado de corpus).
- Base para fine-tuning ligero en local: al ser Apache 2.0 y estar en safetensors, puede servir de punto de partida para ajustes con LoRA en entornos Apple, aunque el autor no documenta recetas de entrenamiento.
- Demos educativas de cuantización: la documentación de PPL, KL y top-1 agreement entre packs es un material didáctico útil para explicar el impacto de la compresión.

## Benchmarks y rendimiento

El autor publica métricas propias sobre un corpus local fijo de 512 tokens y 30 sondas factuales. No son benchmarks estándar (MMLU, HumanEval, GSM8K) y no se dispone de resultados en esos conjuntos.

| Métrica | Valor |
|---|---|
| Perplexity (corpus local 512 tokens) | 26,79 |
| KL divergence | no aplica (es el pack de referencia) |
| Top-1 agreement | no aplica (es el pack de referencia) |
| Sondas factuales | 30/30 |

Rendimiento de inferencia (prompt de 1200 tokens, decode de 96 tokens, fila `mlx-6bit` en `bench/perf.json`):

| Métrica | Valor |
|---|---|
| Prefill | 87,2 tok/s |
| Decode | 6,6 tok/s |
| Pico de RAM | 5,16 GB |
| Ancho de banda implícito | 48,1 GB/s |
| Lectura por token | ~7,30 GB |

Comparación con otros packs del mismo autor (puntuados contra este fichero):

| Pack | PPL | KL | Top-1 | Sondas |
|---|---|---|---|---|
| 6 bits (este) | 26,79 | — | — | 30/30 |
| 4 bits | 27,18 | 0,73 | 72% | 30/30 |
| 4 bits con edición de rechazo | 27,39 | 0,88 | 70% | 30/30 |
| 3 bits | 22,31 | 1,85 | 54% | 30/30 |
| 2 bits | 7513,12 | 7,76 | 2% | 0/30 |

El dato del pack de 3 bits es contraintuitivo: su perplexity es menor que la del pack de 6 bits, pero solo coincide con el token top-1 de este el 54% de las veces, lo que indica que la PPL aislada no es una métrica fiable para decidir la cuantización.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 5,16 GB de pico en el benchmark del autor con el pack de 6 bits.
- GPU recomendadas: Apple Silicon con memoria unificada (M1, M2, M3, M4 y variantes Pro/Max/Ultra); el formato MLX no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con al menos 8 GB de memoria unificada, aunque 16 GB es el mínimo recomendado para dejar margen al sistema.
- Opciones de despliegue: `mlx_lm` (librería oficial de MLX) es la vía documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: 87,2 tok/s de prefill y 6,6 tok/s de decode; ancho de banda implícito de 48,1 GB/s.
- El pack de 4 bits del mismo autor decodifica a 10,0 tok/s con 4,12 GB de pico, por lo que es una alternativa más rápida si la calidad de 6 bits no es imprescindible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-6bit (este) | 4,17B | no disponible | MLX safetensors | Apache 2.0 | PPL 26,79; 6,6 tok/s decode; 5,16 GB |
| Nanbeige4.3-3B-MLX-4bit (mismo autor) | 4,17B | no disponible | MLX safetensors | Apache 2.0 | PPL 27,18; 10,0 tok/s decode; 4,12 GB; top-1 72% |
| Nanbeige/Nanbeige4.3-3B (original) | 4,17B | no disponible | safetensors | Apache 2.0 | Pesos sin cuantizar; requiere más memoria |
| Nanbeige/Nanbeige4.2-3B-Base (base anterior) | no disponible | no disponible | safetensors | Apache 2.0 | Modelo base del que deriva la familia 4.3 |

No se dispone de datos de benchmarks estándar para comparar con modelos de otros fabricantes del mismo tamaño.

## Limitaciones y advertencias

- Velocidad de decode baja (6,6 tok/s) por el `num_loops=2` y el tamaño del fichero; no es adecuado para aplicaciones interactivas con latencia estricta sin cambiar a un pack menor.
- Solo soporta inglés y chino; no hay evidencia de calidad en castellano.
- La longitud de contexto no está documentada, lo que impide planificar conversaciones largas o tareas de recuperación con contexto extenso.
- Riesgo de alucinación no cuantificado: las 30 sondas factuales del autor son una muestra muy pequeña y no sustituyen una evaluación de robustez.
- La perplexity del pack de 3 bits es menor que la del de 6 bits, lo que advierte de que las métricas aisladas de PPL pueden inducir a error al elegir cuantización.
- El pack de 2 bits es inservible en la práctica (PPL 7513,12, 0/30 sondas), por lo que no debe desplegarse.
- Este repositorio no incluye la edición de rechazo; si se necesita un modelo sin direcciones de rechazo, el autor remite a otro repositorio distinto.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base original antes de un uso comercial a gran escala.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las métricas publicadas.
- El formato MLX limita el despliegue a hardware Apple; no hay conversiones GGUF ni ONNX documentadas en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Abhijit-2k5/Nanbeige4.3-3B-MLX-6bit
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo base Nanbeige4.2-3B-Base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B-Base
- Pack de 4 bits con edición de rechazo del mismo autor: https://huggingface.co/Abhijit-2k5/Nanbeige4.3-3B-MLX-4bit-abliterated
- Librería MLX: https://github.com/ml-explore/mlx
- Librería mlx_lm: https://github.com/ml-explore/mlx-lm
