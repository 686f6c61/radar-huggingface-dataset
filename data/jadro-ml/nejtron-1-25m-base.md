# Jadro-ML/Nejtron-1-25M-Base

## Resumen

Nejtron-1-25M-Base es un modelo de lenguaje de 24,6 millones de parámetros desarrollado por Jadro ML y publicado en diciembre de 2026. Se trata de un modelo base (no ajustado para instrucciones) entrenado desde cero sobre el conjunto de datos TinyStories, formado por historias infantiles sencillas en inglés, y su única función es continuar texto a partir de un inicio de historia.

El modelo emplea una arquitectura Llama estándar (`LlamaForCausalLM`) con 6 capas, dimensión oculta de 512, 8 cabezas de atención y ventana de contexto de 512 tokens. Su interés radica en servir como referencia educativa y experimental de bajo coste: puede entrenarse en una única GPU de consumo (AMD Radeon RX 6800) en menos de 3 horas y ejecutarse en CPU a unos 2.900 tokens por segundo con cuantización Q4_K_M.

Es relevante en el contexto actual de modelos pequeños y eficientes porque ilustra cómo la calidad del corpus de entrenamiento pesa más que el tamaño del modelo en tareas acotadas: en generación de historias simples supera a GPT-2 y compite con otros modelos pequeños entrenados sobre historias, aunque su conocimiento del mundo real y su capacidad de seguir instrucciones son muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): 6 capas, 512 hidden size, 8 cabezas de atencion, 1536 feed-forward, RMSNorm, RoPE, SwiGLU, embeddings de entrada/salida atados |
| Parametros totales | 24.648.192 (24,6M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF disponibles (incluye Q4_K_M); pesos originales en fp32 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, `model.safetensors`, 99 MB); GGUF en el repositorio `Nejtron-1-25M-Base-GGUF` |
| Tokenizador | SentencePiece BPE propio, 8.192 tokens, entrenado sobre TinyStories |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseño Llama con 6 capas, dimensión oculta de 512, 8 cabezas de atención, tamaño feed-forward de 1536, RMSNorm, rotatory positional embeddings (RoPE), activación SwiGLU y embeddings de entrada/salida atados. El tokenizador es un SentencePiece BPE propio de 8.192 tokens entrenado específicamente sobre TinyStories. No emplea atención lineal, decodificación especulativa ni arquitecturas híbridas.

El entrenamiento se realizó sobre el split de entrenamiento de TinyStoriesV2-GPT4 (2,7 millones de historias, 532 millones de tokens), viendo aproximadamente 500 millones de tokens (cerca de una pasada completa sobre los datos, unos 20 tokens por parámetro) durante 61.035 pasos con batch de 16 x 512 tokens. Se usó el optimizador AdamW con weight decay de 0,1, learning rate de 5e-4 con 600 pasos de warm-up y decaimiento coseno hasta 5e-5, gradient clipping de 1,0 y precisión mixta fp16. Todo el entrenamiento se ejecutó en una única AMD Radeon RX 6800 (ROCm) en 2,9 horas, alcanzando una pérdida de validación final de 1,192 (perplejidad 3,3) sobre el split de validación de TinyStoriesV2-GPT4. No hay datos de RLHF, DPO ni ajuste por instrucciones: es un modelo puramente base.

## Capacidades

- Generación de texto en inglés orientada a la continuación de historias infantiles sencillas.
- Finalización autónoma de historias: el modelo emite el token `<|endoftext|>` (id 3) cuando considera terminada la historia.
- Vocabulario y estilo limitados al dominio de TinyStories: animales, objetos cotidianos, emociones simples y frases cortas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües: solo inglés.
- Sin modo de razonamiento explícito (no emplea etiquetas think).
- No tiene visión ni audio.
- No responde preguntas ni sigue instrucciones; solo continúa texto.

## Casos de uso

- Demo educativa de entrenamiento de modelos de lenguaje: el modelo permite mostrar de extremo a extremo cómo se construye y entrena un transformer desde cero en una GPU de consumo en menos de 3 horas, con métricas reproducibles (pérdida 1,192, perplejidad 3,3).
- Generación de cuentos infantiles a partir de un inicio: dado un prompt como "Once upon a time", el modelo produce historias coherentes en inglés de forma autónoma y termina con el token de fin de texto, adecuado para prototipos de juguetes o aplicaciones infantiles muy acotadas.
- Investigación en scaling laws y ablaciones de arquitectura: con 24,6M de parámetros y un coste de entrenamiento de 2,9 horas en RX 6800, sirve como punto de partida de bajo coste para estudiar hiperparámetros, tokenizadores o variantes de arquitectura.
- Benchmark de cuantización y despliegue en CPU: al alcanzar unos 2.900 tokens por segundo con Q4_K_M en un i5-12600K, resulta útil para medir rendimiento de llama.cpp, LM Studio u Ollama en hardware modesto sin GPU.
- Pruebas de pipelines de inferencia (`text-generation-inference`, `transformers`, endpoints compatibles): el modelo está etiquetado con `endpoints_compatible` y permite validar integraciones de despliegue e infraestructura con un modelo de 99 MB.
- Evaluación comparativa de calidad de texto en dominios restringidos: sirve como referencia para contrastar corpus de entrenamiento frente a tamaño (el autor concluye que la calidad del corpus pesa más que el tamaño en tareas de historias simples).
- Aplicación didáctica en talleres de NLP: enseñar preprocesado con SentencePiece, atención causal y generación autoregresiva con un modelo entrenable y ejecutable en local.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks (MMLU, HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA) en los datos textuales disponibles; la model card solo muestra gráficas sin cifras transcritas, indicando que el modelo puntúa cerca del azar en la mayoría de benchmarks estándar. Los únicos datos numéricos disponibles son:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (TinyStoriesV2-GPT4 val) | 1,192 |
| Perplejidad de validacion | 3,3 |
| Velocidad de salida (Q4_K_M, CPU i5-12600K) | ~2.900 tokens/s |
| Comparativa cualitativa en historias | Superior a GPT-2 y comparable a otros modelos entrenados sobre historias (sin cifras) |

## Requisitos de hardware

- Modelo completo en fp32: ~99 MB, ejecutable en CPU sin GPU.
- Cuantización Q4_K_M (GGUF disponible): huella inferior y ejecución en CPU a ~2.900 tokens/s en un i5-12600K.
- Entrenamiento original en una única GPU: AMD Radeon RX 6800 (ROCm), 2,9 horas.
- Cabe en cualquier GPU de consumo (RTX 4090, RX 6800, incluso GPUs integradas y CPUs) por su tamaño reducido.
- Opciones de despliegue: `transformers` con `sentencepiece`, llama.cpp, LM Studio, Ollama (mediante los GGUF del repositorio `Nejtron-1-25M-Base-GGUF`), y text-generation-inference (etiqueta `endpoints_compatible`).
- Latencia y throughput: solo se ha publicado velocidad de salida en CPU (Q4_K_M) de ~2.900 tokens/s; no hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Resultados frente a Nejtron-1-25M-Base |
|---|---|---|---|---|---|
| Nejtron-1-25M-Base | 24,6M | 512 | TinyStories | Apache 2.0 | Referencia |
| GPT-2 (small/medium) | 124M / 355M | 1024 | WebText | MIT | Peor calidad en historias simples según el autor |
| SmolLM2-135M | 135M | no disponible en los datos | no disponible en los datos | Apache 2.0 | Mejor en chat según la comparativa del autor (margen de 12-16 puntos en 30 preguntas) |
| TinyLlama-1.1B | 1,1B | no disponible en los datos | no disponible en los datos | Apache 2.0 | Mejor en chat según la comparativa del autor |

La model card compara los tres tamaños de la familia Nejtron 1 (small, medium, large) y señala que su versión Instruct queda por detrás de SmolLM2-135M y TinyLlama-1.1B en conversación. No hay datos de modelos directos del mismo tamaño y dominio publicados en la información disponible.

## Limitaciones y advertencias

- Solo conoce el mundo de historias infantiles simples: temas de la vida cotidiana, animales y emociones. Cualquier prompt fuera de ese dominio (datos, matemáticas, código, otros idiomas) se convierte en una historia infantil o en texto sin sentido.
- No responde preguntas ni sigue instrucciones: es un modelo base, solo continúa texto.
- Riesgo alto de alucinación fuera del dominio de entrenamiento, dado que no ha visto corpus factual.
- Ventana de contexto de solo 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Monolingüe en inglés: no soporta castellano ni otros idiomas.
- No se ha entrenado con `<s>` al inicio, por lo que el tokenizador no debe añadir BOS; usar `eos_token_id=3` y `pad_token_id=3`.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes, sin restricciones específicas adicionales.
- En tareas de chat e instrucciones queda 12-16 puntos por detrás de modelos como SmolLM2-135M y TinyLlama-1.1B según la evaluación ciega del autor.
- En benchmarks estándar puntúa cerca del azar; no es adecuado para producción en tareas de conocimiento general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Versiones GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base-GGUF
- Página de la familia Nejtron 1 y metodología: https://jadroml.com/nejtron
- Demo en navegador: https://chat.jadroml.com
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (arXiv:2305.07759): https://arxiv.org/abs/2305.07759
- Paper LLaMA (arXiv:2302.13971): https://arxiv.org/abs/2302.13971
