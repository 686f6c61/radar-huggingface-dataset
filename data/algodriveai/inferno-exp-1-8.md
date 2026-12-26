# AlgoDriveAI/Inferno-Exp-1.8

## Resumen

Inferno-Exp-1.9-GSM8K es un modelo de lenguaje experimental de 796.099.840 parametros desarrollado por AlgoDriveAI, entrenado desde cero y especializado en problemas matematicos de tipo escolar (GSM8K). Se trata de un transformer decoder-only con atencion de consulta agrupada (GQA) de 32 capas y una longitud de contexto de 2.048 tokens, disenado como una linea de investigacion sobre razonamiento en modelos pequenos mas que como un asistente de proposito general.

Su relevancia inmediata reside en el hallazgo experimental que documenta: partiendo del mismo checkpoint preentrenado y con el mismo presupuesto de fine-tuning (3 epocas, unos 700 pasos de optimizador, aproximadamente 5 minutos en una GPU), el ajuste sobre trazas de razonamiento con etiquetas think añadio 23,5 puntos porcentuales respecto al ajuste sobre soluciones de referencia de GSM8K (67,85 % frente a 44,35 %). Es un dato util para quienes investigan SFT sobre razonamiento frente a SFT solo sobre respuestas.

El modelo alcanza un 67,85 % de precision estricta en el test de GSM8K en modo zero-shot con decodificacion greedy, y baja a un 58,5 % cuando las preguntas se reformulan en GSM-Symbolic. No incluye interprete de codigo, calculadora, verificador ni votacion por mayoria: todo el razonamiento es texto en lenguaje natural dentro de un bloque think y la respuesta final se entrega en formato `\boxed{}`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion de consulta agrupada (GQA) |
| Parametros totales | 796.099.840 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; pesos en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

Detalles adicionales de arquitectura publicados en la model card:

| Componente | Valor |
|---|---|
| Capas / ancho | 32 capas x 1.280 |
| Cabezas de atencion | 20 cabezas de consulta, 4 cabezas KV (agrupacion 5:1), head dim 64 |
| Feed-forward | SwiGLU, tamano interno 5.120 |
| Normalizacion | RMSNorm (pre-norm), QK-norm sin parametros aplicada despues de RoPE |
| Posiciones | RoPE, base 10.000, convencion interleaved par/impar |
| Embeddings | Embedding de entrada y head LM compartidos (tied) |
| Tokenizer | Mistral-7B-v0.1 SentencePiece, rellenado a 32.064 tokens; fin de documento `<\|endoftext\|>` (id 32000) |
| Linaje | Entrenado originalmente como *The Mathematician V1 (GQA)*; publicado como Inferno-Exp-1.9-GSM8K |

## Arquitectura y entrenamiento

Arquitectura densa de transformer decoder-only con 32 capas de 1.280 de ancho. La atencion usa 20 cabezas de consulta y 4 de clave/valor con agrupacion 5:1 y dimension por cabeza de 64, lo que reduce el coste de memoria de KV frente a una atencion multi-cabeza completa. El bloque feed-forward emplea SwiGLU con dimension interna 5.120, y se aplica RMSNorm pre-norm, ademas de una QK-norm sin parametros tras RoPE. Los embeddings de entrada y la head LM estan compartidos. El tokenizer es el SentencePiece de Mistral-7B-v0.1 rellenado a 32.064 tokens.

El preentrenamiento se hizo desde cero; el autor no detalla en la informacion disponible el volumen de tokens ni la composicion exacta del dataset de pretraining. El ajuste específico es de tipo SFT sobre problemas de matemáticas de GSM8K, en dos variantes comparadas con idéntico presupuesto (3 épocas, ~700 pasos, ~5 minutos en una GPU): una sobre las soluciones de referencia de GSM8K y otra sobre trazas de razonamiento más largas escritas por un profesor, con etiquetas think explícitas. La segunda variante es la publicada y supone una mejora de 23,5 puntos porcentuales. No se menciona uso de RLHF, DPO ni recompensas por verificación; el autor tampoco informa de decodificación especulativa, atencion lineal ni otras innovaciones de inferencia.

## Capacidades

- Generacion de texto en ingles con razonamiento en lenguaje natural dentro de un bloque think, seguido de una respuesta final en formato `\boxed{}`.
- Resolucion de problemas aritmeticos verbales cortos de estilo GSM8K (nivel de escuela primaria) mediante cadena de pensamiento explicita.
- Deteccion y ejecucion de pasos intermedios de calculo textual, sin herramienta externa.
- Capacidad multilingue: no disponible fuera del ingles (declara unicamente `en`).
- Tool calling y function calling: no disponible.
- Modo agente y razonamiento multi-paso sobre interacciones largas: no disponible; el modelo es de proposito experimental y limitado a un unico turno de pregunta-respuesta.
- Vision, audio, generacion de codigo: no disponible.

## Casos de uso

- Investigacion sobre SFT en modelos pequenos: el checkpoint esta pensado para replicar y extender el experimento que compara ajustar con trazas de razonamiento frente a ajustar con respuestas directas, y para medir el impacto en razonamiento mathematical con un coste computacional minimo.
- Punto de partida para experimentos de RL sobre problemas verbales: al ser un modelo de 796M entrenado desde cero y con licencia Apache 2.0, sirve como politica inicial para probar recompensas por respuesta correcta o por verificacion de pasos.
- Evaluacion de robustez frente a reformulacion de enunciados: el autor publica curvas de GSM-Symbolic (67,0 % en los 100 originales frente a 58,5 % en 1.000 variantes) utiles para estudiar cuánto del rendimiento depende de plantillas memorizadas y cuánto de razonamiento generalizable.
- Baseline academico para comparativas de modelos pequenos en GSM8K: sirve para fijar una referencia con protocolo muy especifico (zero-shot, greedy, respuesta estricta con `\boxed{}`), y dispone ya de intervalos de confianza bootstrap publicados.
- Deteccion de fallos por longitud de generacion: al ser un modelo que agota el limite de tokens con frecuencia (57 salidas sin respuesta estricta, 41 sin cerrar `</think>` en GSM8K), es un caso de estudio para ingenieria de prompts y politicas de parada en pipelines de evaluación.
- Docencia e inspeccion cualitativa de cadenas de pensamiento: al ser un modelo pequeno y de pesos abiertos en safetensors, permite leer las trazas internas y estudiar los tipos de error (confusion de cantidades, omision de pasos) sin costes elevados de computo.

## Benchmarks y rendimiento

Los resultados oficiales declarados por el autor en el `model-index` de la model card son los siguientes. Todos usan zero-shot, decodificacion greedy y respuesta estricta en `\boxed{}`.

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| GSM8K (openai/gsm8k, split test) | Accuracy estricta con `\boxed{}` | 67,85 % | No verificado |
| GSM-Symbolic (apple/GSM-Symbolic, main, test, 1.000 variantes) | Accuracy estricta con `\boxed{}` | 58,5 % | No verificado |

Comparativa publicada por el autor con el mismo presupuesto de SFT sobre el mismo checkpoint base:

| Fine-tuning | Precision estricta en GSM8K test | IC 95 % |
|---|---|---|
| Soluciones de referencia de GSM8K | 44,35 % (585 / 1.319) | 41,7–47,0 % |
| Trazas de razonamiento con etiquetas think (este modelo) | 67,85 % (895 / 1.319) | 65,3–70,4 % |

Desglose adicional publicado por el autor:

| Metrica diagnostica | SFT con soluciones | SFT con razonamiento (este modelo) |
|---|---|---|
| Precision flexible (último número de la salida) | 44,35 % | 68,23 % |
| Extractor `extract_answer` de GSM8K | 43,44 % | 68,08 % |
| Salidas sin respuesta estricta | 4 | 57 |
| Limite de longitud de generacion alcanzado | 4 | 57 |
| No cerró `</think>` | no aplica | 41 |

GSM-Symbolic (100 preguntas originales frente a 1.000 variantes reescritas):

| Metrica | Preguntas originales (100) | Preguntas reformuladas (1.000) |
|---|---|---|
| Correctas | 72,0 % | 58,5 % |
| Respuesta incorrecta | 22,0 % | 32,9 % |
| Sin respuesta en `\boxed{}` (mayoritariamente cortada) | 6,0 % | 8,6 % |

Caída de 13,5 puntos (IC 95 % de −20,3 a −6,9) en las variantes reformuladas. El autor compara con lo que reporta el paper de GSM-Symbolic (Apple, arXiv:2410.05229): aproximadamente −6 para Gemma 2 2B y −12 para Phi-2 sobre los mismos 100 enunciados originales con prompts de 8 ejemplos. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,6 GB de pesos mas activaciones y cache KV, en torno a 2–3 GB en total para el contexto de 2.048 tokens, con margen para overhead del runtime.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,8–1 GB de pesos; en alrededor de 4 bits: en torno a 0,4–0,5 GB.
- GPU recomendadas: al ser un modelo de menos de 1.000 millones de parametros, cualquier GPU consumer reciente es suficiente. Se puede ejecutar en RTX 3060, RTX 4060, RTX 4090, A10, L4, A100, H100 e incluso en GPUs integradas o CPU con llama.cpp o GGUF.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4 GB de VRAM en precision completa y 16 bits, y con 2 GB o menos en cuantizacion de 4 bits.
- Opciones de despliegue: el repo usa `transformers` con `custom_code`, por lo que es necesario confiar en el codigo remoto al cargar el modelo. Para inferencia con decodificacion rapida se puede usar vLLM o TGI si aceptan el codigo personalizado; no se han publicado pesos GGUF, aunque convertir los safetensors con llama.cpp o usar Ollama es viable.
- Latencia y throughput: no se publican mediciones. El autor indica que el ajuste con ~700 pasos de optimizador tardo unos 5 minutos en una GPU, lo que sugiere costes muy bajos por paso de entrenamiento; no hay cifras de latencia en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fraseo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferno-Exp-1.9-GSM8K (AlgoDriveAI) | 796M | 2.048 tokens | 67,85 % en GSM8K test (zero-shot, greedy) | Apache 2.0 | Hugging Face |
| Gemma 2 2B (referencia citada por el autor en GSM-Symbolic) | ~2,6B | no disponible en esta ficha | caída de ~6 puntos en GSM-Symbolic según el paper citado | licencia propia de Google | Hugging Face |
| Phi-2 (referencia citada por el autor en GSM-Symbolic) | ~2,7B | no disponible en esta ficha | caída de ~12 puntos en GSM-Symbolic según el paper citado | MIT | Hugging Face |

Nota: los datos de Gemma 2 2B y Phi-2 provienen de la comparativa que el propio autor incluye en la model card, referenciando el paper de GSM-Symbolic, y no son una evaluación independiente realizada por AlgoDriveAI. No se dispone de resultados comparativos de Inferno-Exp-1.9-GSM8K frente a estos modelos en el mismo prompt ni con la misma configuración de evaluación.

## Limitaciones y advertencias

- Modelo de proposito experimental: el autor lo declara explicitamente como un release de investigacion, no como un asistente general. Es debil en casi todo lo que no sea problemas matematicos de estilo GSM8K.
- Riesgo alto de alucinacion fuera de su dominio: no esta pensado para preguntas factuales, chat general ni codigo.
- Idiomas: declarado unicamente en ingles. No hay soporte multilingue verificado.
- Sesgos: no se han publicado evaluaciones de sesgo. Al estar entrenado principalmente sobre GSM8K, puede estar sobrerrepresentado en un tipo muy concreto de problemas y contextos escolares.
- Longitud de contexto: 2.048 tokens, insuficiente para contextos largos, documentos extensos o conversaciones multi-turno largas.
- Fragilidad ante reformulaciones: en GSM-Symbolic la precision cae 13,5 puntos. El analisis del autor muestra que la mayoria de errores son de lectura incorrecta de datos o de omision de pasos, no de calculo.
- Limite de generacion: 57 soluciones sin respuesta estricta en GSM8K, de las cuales 41 seguian dentro del bloque think, lo que indica que el modelo puede no cerrar el razonamiento si se le da poco presupuesto de tokens. Es necesario configurar de forma generosa los limites de longitud.
- Licencia: Apache 2.0, permite uso comercial y modificacion con atribucion. Aun asi, el propio autor desaconseja usar el modelo para decisiones importantes o para tutoria de estudiantes sin revisar sus respuestas.
- `custom_code`: al cargar el modelo con `transformers` hay que habilitar `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio del autor.
- La puntuacion publicada es zero-shot con decodificacion greedy y respuesta estricta en `\boxed{}`; cualquier otra configuracion de prompt o extraccion puede dar resultados distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.8
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset GSM-Symbolic: https://huggingface.co/datasets/apple/GSM-Symbolic
- Paper de GSM-Symbolic: https://arxiv.org/abs/2410.05229
- Tokenizer de referencia (Mistral-7B-v0.1): no disponible en la informacion proporcionada como enlace directo
- Repositorio o demos adicionales del autor: no disponibles en la informacion proporcionada
