# Jadro-ML/Nejtron-1-25M-Base

## Resumen

Nejtron-1-25M-Base es un modelo de lenguaje de 24,6 millones de parametros entrenado desde cero por Jadro ML sobre el conjunto de datos TinyStories, una coleccion de cuentos infantiles sencillos en ingles. Sigue una arquitectura tipo Llama (`LlamaForCausalLM`) con 6 capas, dimension oculta de 512, 8 cabezas de atencion y tamano de feed-forward de 1536, con RMSNorm, RoPE, SwiGLU y embeddings de entrada y salida compartidos. Su longitud de contexto es de 512 tokens y utiliza un tokenizador SentencePiece BPE propio de 8192 tokens entrenado sobre el mismo corpus.

El modelo es un modelo base: unicamente continua texto, no ha sido ajustado para mantener conversaciones ni seguir instrucciones. Su interes practico radica en que demuestra que un modelo de este tamano puede entrenarse en una unica GPU de consumo (AMD Radeon RX 6800 con ROCm) en 2,9 horas, alcanzando una perdida de validacion de 1,192 (perplejidad 3,3) sobre la particion de validacion de TinyStoriesV2-GPT4. Es un caso de estudio util para investigacion en modelos pequenos, experimentos de destilacion y validacion de pipelines de entrenamiento, mas que para aplicaciones de produccion reales.

Se publica bajo licencia Apache-2.0 con pesos en formato safetensors (fp32, 99 MB) y tiene una version GGUF disponible en un repositorio separado para su uso en llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): 6 capas, 512 de dimension oculta, 8 cabezas de atencion, 1536 de feed-forward, RMSNorm, RoPE, SwiGLU, embeddings de entrada y salida compartidos |
| Parametros totales | 24.648.192 (24,6M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible en el repositorio principal (fp32); existen ficheros GGUF en el repositorio GGUF del autor |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, 99 MB); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only con el esquema clasico de Llama: 6 capas, dimension oculta de 512, 8 cabezas de atencion, tamano de feed-forward de 1536, normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), activacion SwiGLU y pesos de embedding de entrada y salida compartidos. El tokenizador es un SentencePiece BPE propio de 8192 tokens entrenado especificamente sobre TinyStories.

El entrenamiento se realizo sobre la particion de entrenamiento de TinyStoriesV2-GPT4 (2,7 millones de historias, 532 millones de tokens), con 500 millones de tokens vistos (aproximadamente una pasada sobre los datos, unos 20 tokens por parametro) en 61.035 pasos con batch de 16 x 512 tokens. Se uso el optimizador AdamW con weight decay 0,1, tasa de aprendizaje de 5e-4 con 600 pasos de warm-up y decaimiento coseno hasta 5e-5, recorte de gradiente de 1,0 y precision mixta fp16. Todo el entrenamiento se ejecuto en una unica AMD Radeon RX 6800 con ROCm en 2,9 horas. La perdida de validacion final fue de 1,192 (perplejidad 3,3) sobre la particion de validacion de TinyStoriesV2-GPT4. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de texto en ingles en el dominio de cuentos infantiles sencillos: continuacion de historias con vocabulario cotidiano, animales, emociones y frases simples.
- Finalizacion autonoma de historias mediante el token `<|endoftext|>`.
- Modelo base sin ajuste instruccional: no responde preguntas ni sigue instrucciones, solo continua texto.
- No dispone de soporte de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; prompts en otros idiomas se convierten en cuentos infantiles o en texto sin sentido.
- No dispone de modo de razonamiento (etiquetas think), vision, audio ni otras modalidades.
- No dispone de capacidades de codigo ni matematicas fuera del dominio de TinyStories.

## Casos de uso

- Investigacion academica sobre modelos pequenos: sirve como punto de partida reproducible para estudiar el efecto del tamano, la profundidad y la cantidad de tokens en modelos de menos de 50 millones de parametros, con un coste de entrenamiento de menos de 3 horas en una GPU de consumo.
- Validacion de pipelines de entrenamiento: al ser un modelo entrenado desde cero con hiperparametros y datos documentados, permite verificar que un pipeline de preentrenamiento (tokenizador, carga de datos, bucle de entrenamiento, evaluacion) produce resultados coherentes antes de escalar a modelos mayores.
- Experimentos de destilacion y compresion: puede utilizarse como estudiante en ejercicios de destilacion desde modelos mayores o como referencia para comparar tecnicas de cuantizacion en modelos muy pequenos.
- Generacion de cuentos infantiles en ingles: con prompts del tipo "Once upon a time", el modelo produce historias cortas coherentes dentro del dominio TinyStories, util para demos educativas o prototipos de generacion de contenido infantil.
- Pruebas de despliegue en entornos ligeros: gracias a sus 24,6M de parametros y a la disponibilidad de GGUF, es adecuado para probar integraciones con llama.cpp, Ollama o LM Studio en hardware muy limitado (CPU, Raspberry Pi, portatiles antiguos).
- Benchmark de tokenizadores BPE: al incluir un tokenizador SentencePiece propio de 8192 tokens entrenado sobre TinyStories, permite comparar el impacto del vocabulario en la calidad de generacion frente a tokenizadores estandar de Llama.
- Educacion en arquitecturas transformer: su configuracion reducida (6 capas, 512 de dimension) lo hace adecuado para explicar el funcionamiento interno de un transformer causal en cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion reportado por el autor es la perdida de validacion final de 1,192 (perplejidad 3,3) sobre la particion de validacion de TinyStoriesV2-GPT4.

| Metrica | Valor |
|---|---|
| Perdida de validacion (TinyStoriesV2-GPT4 val) | 1,192 |
| Perplejidad (TinyStoriesV2-GPT4 val) | 3,3 |
| MMLU | No disponible |
| HumanEval | No disponible |
| GSM8K | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 (99 MB de pesos); aproximadamente 25 MB en cuantizacion de 8 bits y unos 13 MB en cuantizacion de 4 bits, segun los ficheros GGUF del repositorio del autor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4090, GTX 1650 o incluso en GPUs integradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: `transformers` con `sentencepiece` (via `LlamaForCausalLM`), llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; tambien es compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- Latencia y throughput estimados: no disponible. Dado el tamano reducido (24,6M de parametros y contexto de 512 tokens), se espera una generacion muy rapida en GPU y viable en CPU, pero el autor no publica mediciones.
- Nota de uso: el tokenizador no debe recibir el token `<s>` al inicio del prompt, ya que el modelo nunca lo vio durante el entrenamiento; el token de fin de secuencia y de relleno es el id 3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-1-25M-Base | 24,6M | 512 tokens | TinyStoriesV2-GPT4, 500M tokens | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Modelos TinyStories del paper original (Eldan y Li, 2023) | 1M a 33M (segun variante) | No disponible | TinyStories | No disponible en la informacion proporcionada | No disponible |
| Llama 3.2 1B | ~1.240M | 128K tokens | Datos generales multilingues | Llama 3.2 Community License | Hugging Face |
| SmolLM2-135M | ~135M | 8K tokens | Datos generales | Apache-2.0 | Hugging Face |

La comparativa con los modelos TinyStories del paper original es la mas directa en cuanto a dominio y escala, aunque no se dispone de datos detallados de sus variantes en la informacion proporcionada. Frente a modelos como SmolLM2-135M o Llama 3.2 1B, Nejtron-1-25M-Base es ordenes de magnitud menor y su dominio esta restringido a cuentos infantiles, por lo que no es un sustituto generalista.

## Limitaciones y advertencias

- Dominio muy restringido: solo conoce el mundo de los cuentos infantiles sencillos (cosas cotidianas, animales, emociones, palabras simples). Los prompts fuera de ese dominio (datos, matematicas, codigo, otros idiomas) se convierten en un cuento infantil o en texto sin sentido.
- No responde preguntas ni sigue instrucciones: es un modelo base que solo continua texto.
- Riesgo de alucinacion y contradicciones: como cualquier modelo de lenguaje, puede generar contenido incoherente o contradictorio, especialmente en textos largos.
- Entrenado unicamente en ingles: no soporta otros idiomas.
- Contexto limitado a 512 tokens, insuficiente para tareas que requieran ventanas largas.
- Restricciones de licencia: los pesos y el codigo se publican bajo Apache-2.0, que permite uso comercial; sin embargo, los datos de entrenamiento (TinyStories) se distribuyen bajo CDLA-Sharing-1.0 y no se redistribuyen en el repositorio, lo que conviene revisar si se reutiliza el modelo en productos comerciales.
- Caveat de produccion: no es adecuado para aplicaciones de produccion que requieran precision factual, seguimiento de instrucciones, soporte multilingue o tool calling; su uso recomendado es investigacion, educacion y prototipado.
- Caveat de tokenizacion: no debe anteponerse el token `<s>` al prompt, ya que el modelo nunca lo vio durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base-GGUF
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
- Paper Llama (Touvron et al., 2023): https://arxiv.org/abs/2302.13971
- Repositorio transformers: https://github.com/huggingface/transformers
- Repositorio SentencePiece: https://github.com/google/sentencepiece
