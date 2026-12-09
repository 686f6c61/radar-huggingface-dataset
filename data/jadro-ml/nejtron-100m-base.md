# Jadro-ML/Nejtron-100M-Base

## Resumen

Nejtron-100M-Base es un modelo de lenguaje de 105,4 millones de parámetros entrenado desde cero por Jadro-ML sobre el conjunto de datos TinyStories, una colección de relatos infantiles sencillos en inglés. Se trata de un modelo base (no ajustado por instrucciones ni por preferencias humanas) cuya única función es continuar texto a partir de un inicio de historia, generando narraciones coherentes dentro del dominio restringido de los cuentos infantiles.

El modelo emplea una arquitectura Llama (`LlamaForCausalLM`) con 14 capas, 768 dimensiones ocultas, 12 cabezas de atención, tamaño de feed-forward de 2048, RMSNorm, RoPE, activación SwiGLU y embeddings de entrada y salida compartidos. Dispone de una longitud de contexto de 512 tokens y un tokenizador SentencePiece BPE propio de 8192 tokens entrenado específicamente sobre TinyStories.

Su relevancia es fundamentalmente educativa y de investigación: demuestra que un modelo de tamaño muy reducido puede alcanzar una perplejidad de 2,7 (loss de validación 1,004) en un dominio acotado con solo 2,1 mil millones de tokens vistos en 2,14 horas sobre una única GPU H100. Resulta útil como banco de pruebas para estudiar dinámicas de entrenamiento, escalado y tokenización en modelos pequeños, no como asistente de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): transformer decoder-only con RMSNorm, RoPE, SwiGLU y embeddings de entrada/salida compartidos |
| Parametros totales | 105.404.160 (105,4M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF disponible en el repositorio `Jadro-ML/Nejtron-100M-Base-GGUF`; pesos originales en fp32; se puede convertir a otras cuantizaciones (Q4, Q8, etc.) con llama.cpp |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, 422 MB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo sigue el layout Llama estándar con 14 capas transformer, 768 dimensiones de modelo, 12 cabezas de atención, feed-forward de 2048 y embeddings de entrada/salida atados. Usa RMSNorm para normalización, RoPE para codificación posicional y SwiGLU como activación en el bloque feed-forward. El tokenizador es un SentencePiece BPE propio de 8192 tokens, entrenado sobre el propio corpus de TinyStories, lo que maximiza la eficiencia de compresión en el dominio específico.

El entrenamiento se realizó sobre el split de entrenamiento de TinyStoriesV2-GPT4 (2,7 millones de historias, 532 millones de tokens), con 2,1 mil millones de tokens vistos en total (aproximadamente 4 pasadas sobre los datos, unos 20 tokens por parámetro). Se utilizó AdamW con weight decay 0,1, learning rate de 5e-4 con 2563 pasos de warm-up y decaimiento coseno hasta 5e-5, clipping de gradiente de 1,0, precisión mixta bf16 y `torch.compile`. El entrenamiento completo se ejecutó en 256.347 pasos (batch de 16 x 512 tokens) sobre una única NVIDIA H100 de 80 GB alquilada en Modal, con un tiempo total de 2,14 horas. La loss de validación final fue de 1,004 (perplejidad 2,7) y seguía descendiendo en el último paso, lo que indica que no se produjo sobreajuste. No se aplicaron fases de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto narrativo en inglés dentro del dominio de cuentos infantiles sencillos.
- Continuación de historias a partir de un prompt inicial, con cierre autónomo mediante el token `<|endoftext|>`.
- Manejo de vocabulario cotidiano: animales, objetos, emociones y acciones simples.
- Generación con muestreo configurable (temperatura, top-k) y control de longitud.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No soporta modo de pensamiento (thinking mode), visión ni audio.
- No soporta instrucciones ni diálogo multi-turno: es un modelo base.
- Multilingüismo: no disponible; solo inglés.

## Casos de uso

- Investigación sobre dinámicas de entrenamiento en modelos pequeños: sirve como referencia reproducible para estudiar curvas de loss, escalado y tokenización en un dominio controlado, gracias a que se documentan todos los hiperparámetros y el coste computacional (2,14 h en una H100).
- Generación de cuentos sintéticos para aumento de datos: puede producir grandes volúmenes de relatos infantiles coherentes que sirvan para aumentar datasets de entrenamiento de modelos mayores o para pruebas de pipelines de generación.
- Benchmark de tokenizadores: al incluir un tokenizador BPE propio entrenado sobre el corpus, permite comparar la eficiencia de compresión frente a tokenizadores generalistas en un dominio acotado.
- Pruebas de despliegue en entornos con recursos mínimos: con 105M de parámetros y pesos GGUF, se puede ejecutar en CPU, Raspberry Pi o GPUs de gama baja para validar pipelines de inferencia (llama.cpp, Ollama, LM Studio) antes de escalar a modelos mayores.
- Educación y docencia: ejemplo didáctico de extremo a extremo de entrenamiento de un modelo de lenguaje, desde la tokenización hasta la evaluación con perplejidad, con todos los detalles técnicos publicados.
- Experimentos de destilación o inicialización: puede servir como modelo base para destilar comportamientos o como inicialización en experimentos de ajuste fino sobre dominios narrativos simples.
- Generación de contenido para aplicaciones infantiles: producción de historias cortas para prototipos de aplicaciones de lectura o juegos educativos, siempre con revisión humana posterior.

## Benchmarks y rendimiento

| Modelo | Parametros | Tokens vistos | Loss de validacion | Perplejidad |
|---|---|---|---|---|
| Nejtron-25M-Base | 24,6M | 500M | 1,192 | no disponible |
| Nejtron-50M-Base | 51,9M | 1,04B | 1,068 | no disponible |
| Nejtron-100M-Base | 105,4M | 2,1B | 1,004 | 2,7 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los únicos datos de rendimiento son la loss de validación y la perplejidad sobre el split de validación de TinyStoriesV2-GPT4.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,42 GB para los pesos, más overhead de activaciones y KV cache (muy reducido dada la ventana de 512 tokens); en la práctica cabe en cualquier GPU con 1 GB o más.
- En cuantización GGUF Q4: menos de 100 MB de pesos, ejecutable en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090, A100 o H100 están sobredimensionadas para este modelo. Una GTX 1650, RTX 3050 o incluso una iGPU son suficientes.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde (Raspberry Pi, móviles de gama alta con llama.cpp).
- Opciones de despliegue: `transformers` (con `sentencepiece`), llama.cpp, LM Studio, Ollama, text-generation-inference (el repo declara compatibilidad con endpoints), vLLM.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño (105M parámetros) se espera un throughput muy alto en GPU y aceptable en CPU, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|
| Nejtron-100M-Base | 105,4M | 512 | Apache-2.0 | TinyStories, inglés, base | Hugging Face (transformers + GGUF) |
| Nejtron-50M-Base | 51,9M | no disponible | Apache-2.0 | TinyStories, inglés, base | Hugging Face |
| Nejtron-25M-Base | 24,6M | no disponible | Apache-2.0 | TinyStories, inglés, base | Hugging Face |
| Modelos TinyStories de la literatura (p. ej. variantes del paper de Eldan y Li) | rangos de 1M a 100M+ | típicamente 512 | variable | TinyStories, inglés | variable según autor |

La comparación más directa es con los otros modelos de la propia familia Nejtron (25M y 50M), que comparten dominio, tokenizador y filosofía de entrenamiento. Frente a modelos de propósito general del mismo tamaño (p. ej. variantes pequeñas de Llama o Qwen), Nejtron-100M-Base no es comparable en capacidades: está especializado exclusivamente en narrativa infantil en inglés y no soporta instrucciones ni diálogo.

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo conoce el mundo de los cuentos infantiles simples; los prompts sobre hechos, matemáticas, código u otros temas se convierten en historias infantiles o en texto sin sentido.
- No sigue instrucciones ni responde preguntas: es un modelo base que únicamente continúa texto.
- Riesgo de alucinación y de incoherencias, especialmente en textos largos, como cualquier modelo de lenguaje.
- Solo inglés; no soporta otros idiomas.
- Ventana de contexto muy corta (512 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- No apto para producción en aplicaciones de propósito general, atención al cliente, código o razonamiento.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre cuentos infantiles sintéticos, los sesgos esperables son los del corpus TinyStories, no evaluados por el autor.
- Licencia Apache-2.0 permite uso comercial, pero las capacidades reales del modelo limitan su aplicación comercial a nichos muy concretos (generación de cuentos, investigación, educación).
- Los datos de entrenamiento (TinyStories) se distribuyen bajo CDLA-Sharing-1.0 y no se redistribuyen en el repositorio; conviene revisar los términos si se reutiliza el corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-100M-Base
- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-100M-Base-GGUF
- Modelo Nejtron-25M-Base: https://huggingface.co/Jadro-ML/Nejtron-25M-Base
- Modelo Nejtron-50M-Base: https://huggingface.co/Jadro-ML/Nejtron-50M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
- Paper Llama (Touvron et al., 2023): https://arxiv.org/abs/2302.13971
- Repositorio transformers: https://github.com/huggingface/transformers
- Repositorio SentencePiece: https://github.com/google/sentencepiece
- Modal (plataforma de cómputo usada para el entrenamiento): https://modal.com
