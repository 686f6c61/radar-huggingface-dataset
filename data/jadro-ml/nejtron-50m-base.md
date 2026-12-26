# Jadro-ML/Nejtron-50M-Base

## Resumen
Nejtron-50M-Base (identificado en el repositorio como `Jadro-ML/Nejtron-50M-Base`, aunque la model card lo titula Nejtron-1-50M-Base) es un modelo de lenguaje de 51,9 millones de parametros entrenado desde cero por Jadro ML sobre el dataset TinyStories, una coleccion de cuentos infantiles sencillos en ingles. Se trata de un modelo base de arquitectura Llama (`LlamaForCausalLM`) con 14 capas, dimension oculta de 512, 8 cabezas de atencion y una longitud de contexto de 512 tokens.

Su proposito no es competir en capacidades generales, sino servir como referencia reproducible y ligera de entrenamiento de modelos pequenos: emplea el mismo tokenizador, datos y receta que Nejtron-1-25M-Base, pero con mas del doble de capas y de texto de entrenamiento. Es relevante para desarrolladores e investigadores que quieren estudiar el efecto del tamano y de la composicion de datos en modelos de menos de 100 millones de parametros, experimentar con cuantizacion y despliegues de muy baja latencia, o disponer de un modelo de continuacion de texto ejecutable en CPU.

Al ser un modelo base, solo completa texto y no ha recibido entrenamiento de instrucciones ni de conversacion. Su licencia Apache 2.0 permite uso comercial y modificacion sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`), transformer decoder-only con RMSNorm, RoPE, SwiGLU y embeddings de entrada/salida atados |
| Parametros totales | 51.919.360 (51,9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 en el repositorio principal; versiones GGUF en `Jadro-ML/Nejtron-1-50M-Base-GGUF` (incluye Q4_K_M segun la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 208 MB en fp32) y GGUF para llama.cpp, LM Studio, Ollama y similares |

Detalles adicionales: tokenizador SentencePiece BPE propio de 8.192 tokens entrenado sobre TinyStories; 14 capas, dimension oculta 512, 8 cabezas de atencion y tamano feed-forward de 1536; tamano del repositorio 0,2 GB.

## Arquitectura y entrenamiento
Nejtron-50M-Base es un transformer decoder-only al estilo Llama con 14 capas, dimension oculta de 512, 8 cabezas de atencion, tamano intermedio SwiGLU de 1536, normalizacion RMSNorm, embeddings rotatorios (RoPE) y pesos de entrada y salida atados. El tokenizador es un SentencePiece BPE de 8.192 tokens entrenado especificamente sobre TinyStories, lo que reduce el vocabulario y facilita el aprendizaje con tan pocos parametros.

El entrenamiento utilizo el split de entrenamiento de TinyStoriesV2-GPT4 (2,7 millones de cuentos, 532 millones de tokens) y el modelo proceso 1.040 millones de tokens, aproximadamente dos pasadas sobre los datos y unas 20 veces el numero de parametros. Se optimizo con AdamW (weight decay 0,1), learning rate de 5e-4 con 1.000 pasos de warm-up y decaimiento coseno hasta 5e-5, gradient clipping de 1,0 y precision mixta fp16. El proceso completo sumo 126.953 pasos con batch de 16 secuencias de 512 tokens en una unica AMD Radeon RX 9060 XT con ROCm durante 19,7 horas. La perdida de validacion final fue de 1,068 (perplejidad 2,9) sobre el split de validacion de TinyStoriesV2-GPT4. No se aplico RLHF ni DPO: es un modelo puramente autorregresivo de prediccion del siguiente token.

## Capacidades
- Generacion y continuacion de texto en ingles, especialmente cuentos infantiles simples con vocabulario y estructura repetitivos.
- Finalizacion autonoma de historias: el modelo cierra la narracion con el token de fin de secuencia.
- Capacidad muy limitada de razonamiento general, matematicas y conocimiento del mundo, segun el propio autor.
- Multilingue: no soportado; solo ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento, vision o audio: no disponible.
- No es un modelo de chat ni sigue instrucciones; no hay plantilla de instrucciones ni ajuste conversacional.

## Casos de uso
- Investigacion academica sobre modelos pequenos: sirve como punto de partida reproducible para estudiar escalado de capas y tamano de dataset con recetas identicas a modelos hermanos (Nejtron-1-25M-Base).
- Experimentos de ajuste fino (fine-tuning) en entornos con transparencia total de datos y licencia Apache 2.0, por ejemplo en tareas de continuacion de texto creativo leve.
- Benchmarking de cuantizacion y despliegue en consumer: permite medir throughput y calidad con Q4_K_M en CPU y GPU de gama media consumidora, algo habitual en investigacion de inferencia local.
- Generacion de cuentos infantiles orientados a fines pedagogicos o de investigacion linguistica, dado que el dataset TinyStories esta disenado con vocabulario controlado.
- Pruebas de pipelines de inferencia (transformers, vLLM, llama.cpp, Ollama, LM Studio) y de integraciones de text-generation-inference antes de escalar a modelos mayores.
- Ensayos sobre aprendizaje con vocabulario reducido: el tokenizador de 8.192 tokens permite estudiar el impacto del tamano del vocabulario en modelos de 50M de parametros.
- Entorno docente para demos didacticas: con 208 MB en fp32 y ejecucion rapida en CPU, se puede mostrar en clase un modelo entrenado desde cero sin necesidad de GPU.

## Benchmarks y rendimiento
La model card menciona graficos de resultados visuales (perdida de validacion, calidad de historias, benchmarks generales como HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA) pero no publica valores numericos en texto. De forma cualitativa, el autor indica que los modelos base escriben cuentos simples de forma comparable a otros modelos entrenados sobre historias y mejor que GPT-2, mientras que en benchmarks generales "puntuan cerca de adivinar". Tambien menciona que en calidad de chat los modelos Nejtron 1 van por detras de SmolLM2-135M y TinyLlama-1.1B, con margen de 12 a 16 puntos en la gradacion manual.

| Benchmark | Nejtron-50M-Base | Notas |
|---|---|---|
| Perdida de validacion (TinyStoriesV2-GPT4) | 1,068 | Perplejidad 2,9 |
| HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA | No se publican valores numericos | Grafico en la model card; comportamiento "cerca de adivinar" |
| Calidad de historias (gradacion ciega) | No se publican valores | Comparable a modelos similares de cuentos, superior a GPT-2 |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en fp32 el modelo ocupa aproximadamente 208 MB de pesos, mas activaciones; con 0,5 GB de VRAM es suficiente. En Q4_K_M (GGUF) baja de forma notable (aproximadamente 30-50 MB de pesos).
- GPU recomendadas: cualquier GPU con 0,5 GB o mas de VRAM; el autor lo entreno en una AMD Radeon RX 9060 XT con ROCm y referencio una RX 6800 para mediciones de velocidad.
- Cabe en cualquier GPU consumer actual (GTX 1050, RTX 3060, RTX 4090, etc.), asi como en CPU.
- Opciones de despliegue: `transformers` con `sentencepiece`, llama.cpp, LM Studio, Ollama, TGI y endpoints compatibles (tags del Hub: `text-generation-inference`, `endpoints_compatible`).
- Latencia y throughput: el autor indica que en Q4_K_M un modelo hermano de 25M genera unos 2.900 tokens/segundo en un procesador de escritorio i5-12600K. No se publica cifra especifica del 50M; el grafico de velocidad de la model card compara RX 6800 e i5-12600K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos | Licencia | Disponibilidad | Notas de rendimiento |
|---|---|---|---|---|---|---|
| Nejtron-50M-Base | 51,9M | 512 | TinyStories | Apache 2.0 | Hugging Face, GGUF | Perdida 1,068; bueno en cuentos, debil en benchmarks generales |
| Nejtron-1-25M-Base | ~25M | 512 | TinyStories | Apache 2.0 (segun misma familia) | Hugging Face | Misma receta; calidad de historias algo inferior segun graficos |
| GPT-2 (124M) | 124M | 1.024 | WebText | Licencia abierta de OpenAI (no Apache) | Hugging Face y CDN | Referencia ampliamente usada; segun el autor rinde peor que Nejtron-50M en cuentos simples |
| SmolLM2-135M | 135M | 2.048 | SmolLM corpus | Apache 2.0 | Hugging Face | Mayor tamano y contexto; mencionado en comparativa de chat del autor |
| TinyLlama-1.1B | 1,1B | 2.048 | RefinedWeb y otros | Apache 2.0 | Hugging Face | Usado en comparativa de chat del autor, con ventaja sobre Nejtron |

No se publican valores numericos detallados por benchmark para ninguno de los modelos en la informacion disponible.

## Limitaciones y advertencias
- Modelo base sin ajuste de instrucciones: no responde a preguntas ni conversa; solo continua texto.
- Conocimiento del mundo muy limitado: en benchmarks estandar el autor declara una puntuacion cercana al azar.
- Contexto reducido de 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extendidas.
- Solo ingles; no hay soporte multilingue.
- Sesgos desconocidos: no se ha documentado una evaluacion de sesgos en la model card; el dataset son cuentos infantiles sinteticos, lo que puede introducir estereotipos presentes en el corpus.
- Riesgo de alucinacion relevante en tareas de conocimiento factual, por el dominio restringido de entrenamiento.
- El tokenizador es propio y esta entrenado sobre TinyStories: fuera de ese dominio el modelo tendra un rendimiento degradado.
- No usar en produccion para tareas que requieran fiabilidad factual, agentes o tool calling; esta orientado a investigacion y demostraciones.
- Licencia Apache 2.0: permite uso comercial sin restricciones especificas conocidas; conviene aun revisar la model card del repositorio por si el autor anade terminos adicionales.
- La model card original esta truncada en "Limitat"; el resto de advertencias debe contrastarse en el repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-50M-Base
- Version GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base-GGUF
- Modelo hermano (25M): https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Demo web: https://chat.jadroml.com
- Pagina del proyecto Nejtron: https://jadroml.com/nejtron
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- Paper LLaMA (arquitectura de referencia): https://arxiv.org/abs/2302.13971
