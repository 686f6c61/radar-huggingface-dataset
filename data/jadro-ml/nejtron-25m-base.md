# Jadro-ML/Nejtron-25M-Base

## Resumen

Nejtron-25M-Base es un modelo de lenguaje de 24,6 millones de parámetros entrenado desde cero por Jadro ML sobre el conjunto de datos TinyStories, una colección de cuentos infantiles sencillos en inglés. Se trata de un modelo base, es decir, no ha sido ajustado para conversar ni para seguir instrucciones: su única función es continuar texto a partir de un inicio dado. La arquitectura sigue el esquema Llama (`LlamaForCausalLM`) con 6 capas, 512 de dimensión oculta y 8 cabezas de atención, e incorpora RMSNorm, RoPE, SwiGLU y embeddings de entrada y salida compartidos.

El modelo emplea un tokenizador SentencePiece BPE propio de 8.192 tokens y una longitud de contexto de 512 tokens. El entrenamiento consumió 500 millones de tokens (aproximadamente una pasada sobre el split de entrenamiento de TinyStoriesV2-GPT4, unas 20 veces el número de parámetros) y se completó en 2,9 horas sobre una única GPU AMD Radeon RX 6800 con ROCm, alcanzando una pérdida de validación de 1,192 (perplejidad 3,3).

Su relevancia es fundamentalmente didáctica y de investigación: demuestra que es posible entrenar un modelo coherente en el dominio de los cuentos infantiles con hardware de consumo y en muy poco tiempo, lo que lo convierte en un caso de estudio útil para entender el pipeline completo de entrenamiento (tokenizador, datos, optimización) y para experimentar con modelos pequeños antes de escalar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): 6 capas, 512 hidden size, 8 cabezas de atención, 1536 feed-forward, RMSNorm, RoPE, SwiGLU, embeddings entrada/salida compartidos |
| Parametros totales | 24.648.192 (24,6 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF disponible en repo separado (Jadro-ML/Nejtron-25M-Base-GGUF); pesos originales en fp32 |
| Idiomas soportados | inglés únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, 99 MB); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con el layout estándar de Llama: 6 capas, dimensión oculta de 512, 8 cabezas de atención, tamaño feed-forward de 1536, normalización RMSNorm, embeddings posicionales rotatorios (RoPE), activación SwiGLU y pesos de embedding de entrada y salida compartidos (tied embeddings). El tokenizador es un SentencePiece BPE propio de 8.192 tokens, entrenado específicamente sobre TinyStories.

El entrenamiento se realizó sobre el split de entrenamiento de TinyStoriesV2-GPT4 (2,7 millones de cuentos, 532 millones de tokens), con 500 millones de tokens vistos en 61.035 pasos (batch de 16 × 512 tokens). Se usó AdamW con weight decay 0,1, learning rate de 5e-4 con 600 pasos de warm-up y decaimiento coseno hasta 5e-5, gradient clipping de 1,0 y precisión mixta fp16, todo ello sobre una única AMD Radeon RX 6800 (ROCm) en 2,9 horas. No se menciona RLHF, DPO ni ninguna fase de ajuste posterior: es un modelo puramente preentrenado. La pérdida de validación final fue de 1,192 (perplejidad 3,3) sobre el split de validación de TinyStoriesV2-GPT4.

## Capacidades

- Generación de texto en inglés: continúa un inicio de cuento infantil de forma coherente dentro de ese dominio.
- Cierre autónomo de la historia mediante el token `<|endoftext|>`.
- Coherencia narrativa a corto plazo dentro del mundo de los cuentos infantiles (animales, objetos cotidianos, emociones simples).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta modo thinking, visión ni audio.
- Multilingüismo: nulo; entrenado solo en inglés.
- No responde preguntas ni sigue instrucciones: únicamente continúa texto.

## Casos de uso

- Investigación educativa sobre entrenamiento de modelos: sirve para reproducir el pipeline completo (tokenizador, dataset, bucle de entrenamiento) en hardware de consumo y estudiar el efecto de cada decisión con un coste mínimo.
- Generación de cuentos infantiles sintéticos: dado un inicio sencillo, produce relatos cortos y coherentes en inglés, útil para aumentar datasets de cuentos o para prototipos de aplicaciones de literatura infantil.
- Pruebas de infraestructura de inferencia: por su tamaño (99 MB en fp32), permite validar pipelines con transformers, llama.cpp, Ollama o TGI en entornos donde no hay GPUs de datacenter.
- Benchmark de tokenizadores: al incluir un tokenizador SentencePiece BPE propio, es útil para comparar estrategias de tokenización en dominios restringidos frente a tokenizadores generalistas.
- Docencia de arquitecturas transformer: el modelo es lo bastante pequeño como para inspeccionar pesos, activaciones y curvas de pérdida en un portátil.
- Experimentos de destilación o inicialización: puede servir como punto de partida o como modelo alumno en estudios de compresión y destilación sobre dominios simples.
- Evaluación de cuantización: con los ficheros GGUF disponibles, permite medir el impacto de la cuantización en un modelo de 25 M de parámetros con una pérdida de perplejidad medible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es la pérdida de validación final de 1,192 (perplejidad 3,3) sobre el split de validación de TinyStoriesV2-GPT4.

| Metrica | Valor |
|---|---|
| Perdida de validacion (TinyStoriesV2-GPT4 val) | 1,192 |
| Perplejidad | 3,3 |
| Tokens vistos | 500 M |
| Pasos de entrenamiento | 61.035 |
| Tiempo de entrenamiento | 2,9 h (1× AMD Radeon RX 6800, ROCm) |

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 100 MB de pesos; en la práctica cabe en cualquier GPU con 1 GB o más, e incluso en CPU.
- VRAM en cuantizaciones GGUF (Q4, Q8, etc.): por debajo de 50 MB en Q4, según los ficheros del repo GGUF.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, RX 6800, etc.); también funciona en CPU sin problema.
- Cabe holgadamente en GPU consumer y en sistemas embebidos con suficiente memoria.
- Opciones de despliegue: `transformers` (con `sentencepiece`), llama.cpp, LM Studio, Ollama, text-generation-inference (el repo está marcado como compatible con endpoints).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput muy alto en cualquier hardware moderno, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nejtron-25M-Base | 24,6 M | 512 | Apache-2.0 | Hugging Face (repo propio + GGUF) | Entrenado desde cero sobre TinyStories; solo inglés; modelo base |
| TinyStories-1M (Eldan & Li) | ~1 M | no disponible | no disponible en la informacion | Referencia en el paper de TinyStories | Mucho más pequeño; mismo dominio |
| TinyStories-33M (Eldan & Li) | ~33 M | no disponible | no disponible en la informacion | Referencia en el paper de TinyStories | Comparable en tamaño; mismo dominio |
| SmolLM-135M | 135 M | no disponible en la informacion | Apache-2.0 | Hugging Face | Modelo base generalista en inglés, varias veces mayor |

La comparación con los modelos del paper de TinyStories es la más directa por dominio y escala; SmolLM-135M sirve como referencia de un modelo base generalista algo mayor. No se dispone de resultados de benchmarks comparativos publicados para Nejtron-25M-Base.

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo conoce el mundo de los cuentos infantiles simples; las peticiones sobre hechos, matemáticas, código u otros idiomas se convierten en un cuento o en texto sin sentido.
- No responde preguntas ni sigue instrucciones; es un modelo base de continuación de texto.
- Riesgo de alucinación y de contradicciones internas, especialmente en textos largos.
- Entrenado únicamente en inglés; no hay soporte multilingüe.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- El tokenizador no usa token `<s>` al inicio (el modelo nunca lo vio); hay que respetar esta convención en la inferencia para evitar degradación.
- Licencia Apache-2.0 para pesos y código, lo que permite uso comercial del modelo; los datos de entrenamiento (TinyStories) se distribuyen bajo CDLA-Sharing-1.0 y no se redistribuyen en el repo.
- No apto para producción en tareas generales: cualquier uso fuera de la generación de cuentos infantiles en inglés debe considerarse fuera de su ámbito previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-25M-Base
- Repo GGUF: https://huggingface.co/Jadro-ML/Nejtron-25M-Base-GGUF
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- Paper Llama: https://arxiv.org/abs/2302.13971
- Repositorio transformers: https://github.com/huggingface/transformers
- Repositorio SentencePiece: https://github.com/google/sentencepiece
