# GW1B/GW-1B-Base

## Resumen
GW-1B-Base es un modelo de lenguaje de 1.151 millones de parámetros entrenado desde inicialización aleatoria por estudiantes de posgrado de la asignatura de Machine Learning del otoño de 2026 en la Universidad George Washington, utilizando el clúster Pegasus de la universidad. Es un modelo base: continúa texto, pero no fue entrenado para seguir instrucciones ni para mantener conversaciones.

Se trata de un transformer decoder-only al estilo Llama con 32 bloques, ancho de 1.792, 28 cabezas de atención que comparten 7 cabezas de clave/valor, tamaño de cabeza de 64 y ancho de MLP de 4.864. Emplea RMSNorm antes de cada subcapa, embeddings posicionales rotatorios (RoPE), MLP SwiGLU, atención con consultas agrupadas (GQA) y embeddings de entrada y salida compartidos. Su ventana de contexto es de 2.048 tokens.

Su relevancia radica en ser un ejemplo reproducible de entrenamiento desde cero con código JAX/Flax público y un visualizador 3D de pesos en cada checkpoint. El modelo consumió 9.999.220.736 tokens en 9.536 pasos de 1.048.576 tokens (512 secuencias de 2.048 tokens) sobre FineWeb-Edu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, GQA, embeddings atados) |
| Parametros totales | 1.151.125.248 (1,15 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; soporte de cuantizacion no documentado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en bfloat16 (repositorio de 2,3 GB) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Llama: 32 bloques transformer decoder-only, dimensión oculta de 1.792, 28 cabezas de atención con 7 cabezas de clave/valor compartidas (GQA), tamaño de cabeza de 64 y MLP SwiGLU de anchura 4.864. Usa RMSNorm antes de cada subcapa, embeddings posicionales rotatorios y embeddings de entrada y salida atados. El tokenizador es SentencePiece BPE con 32.000 piezas, entrenado por la propia clase. El tokenizador no añade token de inicio de texto; el modelo se entrenó con documentos separados por `</s>`.

El entrenamiento se realizó con JAX/Flax sobre 8 GPU NVIDIA A100 de 80 GB en el clúster Pegasus, con precisión bfloat16 en cómputo y pesos en float32 durante el entrenamiento. Consumió 9.999.220.736 tokens en 9.536 pasos de 1.048.576 tokens (512 secuencias de 2.048 tokens) sobre FineWeb-Edu. La pérdida de validación final fue de 2,3796 nats por token (perplejidad 10,80). No se menciona entrenamiento con RLHF ni DPO: es un modelo base sin ajuste por instrucciones. Los detalles del optimizador (nombre, tasa de aprendizaje, decaimiento de pesos, esquema y calentamiento) están sin completar en la model card y aparecen como campos pendientes del fichero `config.yaml`.

## Capacidades
- Generación de texto por continuación (modelo base, sin ajuste por instrucciones).
- Razonamiento y conocimiento general básico evaluado en tareas cloze sobre ARC-Easy, ARC-Challenge, PIQA, SciQ, WinoGrande y LAMBADA.
- No tiene ajuste por instrucciones: no mantiene conversaciones ni sigue órdenes de forma fiable.
- No dispone de vision, audio ni capacidades multimodales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés (único idioma declarado).
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso
- Investigación y docencia en aprendizaje profundo: el modelo sirve como caso de estudio reproducible de entrenamiento desde cero, con código JAX/Flax público y visualizador de checkpoints, adecuado para asignaturas y experimentos de escalado.
- Evaluación de leyes de escalado: la comparación entre la pérdida medida (2,3796) y la predicha por la ley de escalado ajustada (2,4051) permite validar estudios de escalado en modelos de ~1.000 millones de parámetros.
- Generación de texto de continuación en pipelines experimentales: el modelo completa texto en inglés con decodificación por muestreo (temperature, top_p), útil para prototipos de generación libre.
- Base para ajuste fino posterior: al ser un modelo base sin ajuste por instrucciones, es un punto de partida natural para experimentos de fine-tuning supervisado en inglés dentro de un entorno académico.
- Estudio de artefactos de evaluación: la model card documenta sesgos en formato de opción múltiple (el modelo responde "C" en el 86% de las preguntas de MMLU con formato de letras), lo que lo hace útil para investigar cómo el formato de evaluación afecta a los resultados.
- Análisis de solapamiento de datos de entrenamiento: el modelo permite reproducir el análisis de contaminación entre benchmarks y corpus (24,7% de las preguntas de SciQ comparten secuencias de 13 tokens con el corpus de entrenamiento), relevante para metodología de evaluación.
- Experimentación con decodificación cloze: el modelo está pensado para evaluación en formato cloze, donde cada opción se puntúa como continuación de la pregunta, lo que permite estudiar métodos de evaluación zero-shot sin ajuste.

## Benchmarks y rendimiento
Los resultados corresponden al checkpoint del paso 5.500 de los 9.536 pasos del entrenamiento (5,77 mil millones de los 10,0 mil millones de tokens), el último que evaluó el equipo. Evaluación zero-shot con lm-evaluation-harness 0.4.13 mediante el adaptador de la clase, cada opción puntuada como continuación de la pregunta (formato cloze), contexto de 2.048 tokens, pesos en float32, sobre el split completo de evaluación de cada benchmark.

| Benchmark | Metrica | Preguntas | Puntuacion en paso 5.500 (%) |
|---|---|---|---|
| ARC-Easy | accuracy | 2.376 | 61,5 |
| ARC-Challenge | length-normalized accuracy | 1.172 | 29,4 |
| PIQA | accuracy | 1.838 | 67,6 |
| SciQ | accuracy | 1.000 | 81,9 |
| WinoGrande | accuracy | 1.267 | 53,8 |
| LAMBADA | accuracy | 5.153 | 36,8 |

Otros datos publicados:
- IFEval: el checkpoint cumplió todas las instrucciones de un prompt en el 18,7% de los 541 prompts (precisión estricta, decodificación greedy).
- MMLU con opciones etiquetadas A-D y puntuando solo la letra: el modelo responde "C" en el 86% de las preguntas, por lo que las puntuaciones con letras no indican conocimiento real.
- Solapamiento con datos de entrenamiento: un escaneo de secuencias de 13 tokens compartidas entre preguntas de benchmark y el corpus de 26,7 mil millones de tokens marcó el 24,7% de las preguntas de SciQ, el 2,0% de MMLU y menos del 1% del resto de benchmarks. La ejecución usó 10,0 mil millones de tokens del corpus, por lo que son cotas superiores, pero la puntuación de SciQ puede estar inflada.
- Pérdida de validación final en el split reservado: 2,3796 nats por token (perplejidad 10,80).

## Requisitos de hardware
- VRAM estimada para inferencia en los puntos de precisión publicados: 1,15 mil millones de parámetros en bfloat16 requieren aproximadamente 2,3 GB de memoria de pesos, más overhead de activaciones y KV cache para contexto de 2.048 tokens.
- Entrenamiento documentado en 8 GPU NVIDIA A100 de 80 GB en el clúster Pegasus.
- GPU recomendadas para inferencia: cualquier GPU moderna con al menos 4-6 GB de VRAM en bfloat16 (RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100). Cabe en GPU de consumo.
- Opciones de despliegue: el modelo usa `LlamaForCausalLM` en safetensors, compatible con transformers, así como con formatos derivados convertibles a GGUF para llama.cpp u Ollama; el autor no documenta opciones concretas de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GW-1B-Base | 1,15 mil millones | 2.048 tokens | LAMBADA 36,8%, ARC-Easy 61,5% (paso 5.500) | Apache 2.0 | Hugging Face |
| LLM comparable de 1B (referencia) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado en la informacion disponible comparativas con otros modelos del mismo tamano o categoria.

## Limitaciones y advertencias
- Entrenado únicamente con texto educativo web en inglés; no soporta otros idiomas.
- Escribe texto fluido que puede ser falso, estar desactualizado o contener sesgos.
- No tiene ajuste por instrucciones ni ajuste de seguridad; está destinado a investigación y docencia.
- Los prompts de opción múltiple con letras no funcionan: el modelo responde con una letra preferida ("C" en el 86% de MMLU), por lo que las puntuaciones con letras no reflejan conocimiento real.
- Hasta una cuarta parte de las preguntas de SciQ (24,7%) solapan con el corpus de entrenamiento, por lo que la puntuación de SciQ puede estar inflada.
- El tokenizador no añade token de inicio de texto; el modelo se entrenó con documentos separados por `</s>`. `tokenizer.model` y `tokenizer.json` difieren cuando el texto comienza con un espacio.
- Ventana de contexto limitada a 2.048 tokens.
- Riesgo de alucinación propio de un modelo base entrenado sobre ya datos web; sin RLHF ni filtros de seguridad.
- Las pruebas de ajuste fino por instrucciones de la clase se interrumpen en la model card: "In the class's fine-tuning test, 10,156 instruction exam" (texto truncado), por lo que no hay datos completos sobre la capacidad de seguimiento de instrucciones tras ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un modelo base sin ajuste de seguridad, su uso en producción requiere evaluación adicional.

## Enlaces
- Hugging Face: https://huggingface.co/GW1B/GW-1B-Base
- Visualizador 3D de pesos: https://huggingface.co/spaces/gwu-gw1b/GW-1B-visualizer
- Código JAX/Flax: https://github.com/vorhersager/gw1b-f2026
- Adaptador de lm-evaluation-harness: https://github.com/vorhersager/gw1b-f2026/blob/main/gw1b/lm_eval_adapter.py
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
