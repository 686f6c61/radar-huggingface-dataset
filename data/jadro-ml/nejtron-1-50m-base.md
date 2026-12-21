# Jadro-ML/Nejtron-1-50M-Base

## Resumen

Nejtron-1-50M-Base es un modelo de lenguaje de 51,9 millones de parametros entrenado desde cero por Jadro ML sobre el conjunto de datos TinyStories, una coleccion de cuentos infantiles sencillos en ingles. Su proposito es la generacion de texto autoregresiva: dado el inicio de una historia, el modelo la continua hasta cerrarla con el token `<|endoftext|>`. No es un modelo de instrucciones ni de chat, sino un modelo base que unicamente completa texto.

Arquitectonicamente sigue el diseno Llama (`LlamaForCausalLM`) con 14 capas, dimension oculta de 512, 8 cabezas de atencion, tamano feed-forward de 1536, RMSNorm, RoPE, SwiGLU y embeddings de entrada y salida compartidos. Emplea un tokenizador SentencePiece BPE propio de 8192 tokens entrenado sobre TinyStories y una longitud de contexto de 512 tokens. El modelo se publica en fp32 (208 MB en `model.safetensors`) bajo licencia Apache-2.0, con versiones GGUF para llama.cpp, LM Studio y Ollama.

Su relevancia es principalmente educativa y de investigacion: sirve como referencia reproducible de un entrenamiento completo de un modelo pequeno (1,04 mil millones de tokens vistos, unas dos pasadas sobre los datos, con perdida de validacion final de 1,068 y perplejidad de 2,9) realizado en una unica GPU AMD Radeon RX 9060 XT con ROCm en 19,7 horas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): 14 capas, 512 hidden size, 8 cabezas de atencion, 1536 feed-forward, RMSNorm, RoPE, SwiGLU, embeddings entrada/salida compartidos |
| Parametros totales | 51.919.360 (51,9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible en la model card; existen ficheros GGUF en el repositorio Jadro-ML/Nejtron-1-50M-Base-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, 208 MB) y GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con la disposicion estandar de Llama: 14 capas, dimension oculta de 512, 8 cabezas de atencion, capa feed-forward de 1536 con activacion SwiGLU, normalizacion RMSNorm y codificacion posicional rotatoria (RoPE). Los embeddings de entrada y salida estan atados. El tokenizador es un SentencePiece BPE propio de 8192 tokens entrenado sobre TinyStories. La ventana de contexto es de 512 tokens.

El entrenamiento utilizo el split de entrenamiento de TinyStoriesV2-GPT4 (2,7 millones de historias, 532 millones de tokens), con 1,04 mil millones de tokens vistos en 126.953 pasos (batch de 16 x 512 tokens), lo que equivale a unas dos pasadas sobre los datos y aproximadamente 20 tokens por parametro. Se optimizo con AdamW (weight decay 0,1), tasa de aprendizaje de 5e-4 con 1000 pasos de warm-up y decaimiento coseno hasta 5e-5, y recorte de gradiente de 1,0. El entrenamiento se realizo en precision mixta fp16 sobre una AMD Radeon RX 9060 XT con ROCm durante 19,7 horas. La perdida de validacion final fue 1,068 (perplejidad 2,9) sobre el split de validacion de TinyStoriesV2-GPT4. No se menciona RLHF, DPO ni tecnicas de alineacion; es un modelo puramente preentrenado.

## Capacidades

- Generacion de texto autoregresiva en ingles: completa historias a partir de un inicio dado.
- Cierre autonomo de la historia mediante el token `<|endoftext|>`.
- Manejo de vocabulario y estructuras narrativas propias de cuentos infantiles sencillos (personajes, animales, emociones, objetos cotidianos).
- Muestreo configurable (temperatura, top-k) mediante la API de `transformers`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: solo ingles.
- No dispone de modo de razonamiento ni capacidades de vision o audio.
- No sigue instrucciones ni responde preguntas; unicamente continua texto.

## Casos de uso

- Generacion de cuentos infantiles: dado un prompt como "Once upon a time", el modelo produce una historia completa y coherente dentro del dominio TinyStories, cerrandola con el token de fin de texto. Es adecuado porque fue entrenado especificamente sobre ese tipo de narrativa.
- Docencia y divulgacion sobre entrenamiento de LLM: permite reproducir un pipeline completo de preentrenamiento (tokenizador, datos, hiperparametros, evaluacion) con un coste de computo muy bajo (19,7 horas en una GPU de consumo), sirviendo como ejemplo practico de como se entrena un modelo desde cero.
- Prototipado rapido de pipelines de generacion: al caber en cualquier GPU e incluso en CPU, permite validar integraciones con `transformers`, llama.cpp, LM Studio u Ollama antes de escalar a modelos mayores.
- Investigacion sobre modelos pequenos y eficiencia: util para experimentos de scaling laws en el regimen de decenas de millones de parametros, ablaciones de arquitectura o comparativas de recetas de entrenamiento frente a Nejtron-1-25M-Base.
- Generacion de datos sinteticos de dominio acotado: puede producir textos narrativos sencillos en ingles para aumentar datasets de cuentos o para tareas de evaluacion de coherencia narrativa en modelos pequenos.
- Pruebas de cuantizacion y despliegue en entornos con recursos limitados: sus versiones GGUF permiten evaluar el impacto de la cuantizacion en la calidad de generacion en dispositivos de bajo consumo.
- Educacion en tecnicas de tokenizacion: el tokenizador SentencePiece BPE propio de 8192 tokens sirve para ilustrar el diseno de vocabularios reducidos y su efecto en el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion proporcionado es la perdida de validacion final de 1,068 (perplejidad 2,9) sobre el split de validacion de TinyStoriesV2-GPT4.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en fp32 ocupa 208 MB; en fp16 unos 104 MB; en cuantizaciones GGUF de 4 bits, del orden de 30-40 MB (estimacion a partir del numero de parametros, no confirmada en la model card).
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM es suficiente; el propio autor lo entreno en una AMD Radeon RX 9060 XT con ROCm. Tambien funciona en CPU.
- Cabe en cualquier GPU de consumo, incluidas integradas y GPUs de gama baja; incluso en Raspberry Pi y dispositivos similares.
- Opciones de despliegue: `transformers` con `sentencepiece`, llama.cpp, LM Studio, Ollama (via los GGUF de Jadro-ML/Nejtron-1-50M-Base-GGUF), Text Generation Inference (el repo esta marcado como endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nejtron-1-50M-Base | 51,9M | 512 tokens | Apache-2.0 | Modelo base entrenado en TinyStories, solo ingles |
| Nejtron-1-25M-Base | ~25M (segun nombre) | no disponible | no disponible | Mismo tokenizador, datos y receta; la mitad de capas y de texto de entrenamiento |
| TinyStories (modelos de referencia de Eldan y Li) | 1M-33M | no disponible | no disponible | Modelos del paper original de TinyStories (arXiv:2305.07759) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo conoce el mundo de los cuentos infantiles sencillos (cosas cotidianas, animales, emociones, palabras simples). Prompts fuera de ese dominio (hechos, matematicas, codigo, otros idiomas) se convierten en un cuento infantil o en texto sin sentido.
- No responde preguntas ni sigue instrucciones: es un modelo base que unicamente continua texto.
- Riesgo de alucinacion y contradicciones: como cualquier modelo de lenguaje, puede generar texto incoherente o contradictorio, especialmente en textos largos.
- Solo ingles: no fue entrenado en otros idiomas.
- Contexto limitado a 512 tokens, insuficiente para tareas que requieran memoria extensa.
- Restricciones de licencia: los pesos y el codigo son Apache-2.0 (uso comercial permitido), pero los datos de entrenamiento (TinyStories) se distribuyen bajo CDLA-Sharing-1.0 y no se redistribuyen en el repositorio.
- El tokenizador no incluye token de inicio `<s>`: el autor advierte de no anadirlo al inicio del prompt, ya que el modelo nunca lo vio durante el entrenamiento.
- Para produccion en tareas reales de generacion de texto, este modelo no es adecuado; debe tratarse como una pieza educativa o de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base
- Version GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base-GGUF
- Modelo hermano: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- Paper Llama: https://arxiv.org/abs/2302.13971
- Repositorio transformers: https://github.com/huggingface/transformers
- Repositorio SentencePiece: https://github.com/google/sentencepiece
