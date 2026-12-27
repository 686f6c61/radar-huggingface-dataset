# Jadro-ML/Nejtron-100M-Base

## Resumen

Nejtron-100M-Base (denominado "Nejtron-1-100M-Base" en su model card) es un modelo de lenguaje de 105,4 millones de parametros entrenado desde cero por Jadro ML sobre el dataset TinyStoriesV2-GPT4, una coleccion de 2,7 millones de cuentos infantiles en ingles sencillo (532 millones de tokens). Su arquitectura es Llama (`LlamaForCausalLM`) con 14 capas, 768 dimensiones ocultas, 12 cabezas de atencion, RMSNorm, RoPE, SwiGLU y embeddings de entrada y salida compartidos (tied embeddings).

Es un modelo base: solo completa texto, no ha recibido ajuste por instrucciones ni RLHF, por lo que no mantiene conversaciones ni sigue ordenes. Su relevancia es metodologica: sirve como referencia reproducible de entrenamiento de extremo a extremo (tokenizer SentencePiece BPE propio de 8.192 tokens, 2,1B de tokens vistos, 2,14 horas en una H100) y como punto de comparacion en la investigacion sobre modelos pequenos y sobre el impacto de la calidad de los datos frente al tamano del modelo.

Con un contexto de 512 tokens y una licencia Apache 2.0 permisiva, esta pensado para experimentacion academica, docencia y despliegues minimalistas, no para tareas generales del mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (`LlamaForCausalLM`): 14 capas, 768 hidden size, 12 cabezas de atencion, FFN de 2048, RMSNorm, RoPE, SwiGLU, embeddings tied |
| Parametros totales | 105.404.160 (105,4M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible en la model card (el ejemplo de velocidad menciona Q4_K_M para la variante de 25M, lo que implica soporte GGUF en el ecosistema) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en fp32 (`model.safetensors`, 422 MB); tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama clasica: transformer decoder-only de 14 capas con 768 dimensiones ocultas y 12 cabezas de atencion, normalizacion RMSNorm, embeddings rotatorios (RoPE) y activacion SwiGLU en la red feed-forward de 2048 dimensiones. Los embeddings de entrada y salida estan compartidos. El tokenizer es un SentencePiece BPE propio, entrenado sobre TinyStories, con un vocabulario de 8.192 tokens.

El entrenamiento uso el split de entrenamiento de TinyStoriesV2-GPT4 (2,7 millones de cuentos, 532 millones de tokens). El modelo vio 2,1 mil millones de tokens, aproximadamente cuatro pasadas sobre los datos (unas 20 tokens por parametro), durante 256.347 pasos con batch de 16 x 512 tokens. Se uso el optimizador AdamW (weight decay 0,1), learning rate 5e-4 con 2.563 pasos de warm-up y decaimiento coseno hasta 5e-5, clipping de gradiente 1,0 y precision mixta bf16 con `torch.compile`. Todo el entrenamiento se ejecuto en una unica NVIDIA H100 de 80 GB alquilada en Modal, con un coste de tiempo de 2,14 horas. La perdida de validacion final fue 1,004 (perplejidad 2,7) y seguia bajando en el ultimo paso, senal de que las cuatro pasadas no provocaron sobreajuste. No se aplico RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto decorativo y narrativo sencillo en ingles: continuacion de cuentos infantiles a partir de un inicio como "Once upon a time".
- Deteccion de fin de historia: emite por si mismo el token `<|endoftext|>` al terminar un relato.
- Generacion de texto en ingles vinculada al registro de TinyStories (vocabulario y sintaxis simples).
- No soporta tool calling ni function calling.
- No soporta comportamiento de agente ni razonamiento multi-paso.
- No es un modelo de chat: no sigue instrucciones, no tiene modo conversacional ni modo de razonamiento.
- No dispone de vision, audio ni multimodalidad.
- Capacidades multilingues: no disponibles (solo ingles).

## Casos de uso

- Investigacion sobre modelos pequenos: usar Nejtron-100M-Base como linea base reproducible para estudiar escalado, curvas de perdida o tecnicas de entrenamiento en un regimen de 100M de parametros y con coste de computo minimo.
- Docencia de entrenamiento de LLM: el repositorio documenta tokenizador, hiperparametros, hardware y perdida final, lo que permite reproducir el pipeline completo en una sola GPU y entender cada componente.
- Estudio del efecto de la calidad de datos: comparar este modelo (entrenado solo con TinyStories) con modelos base de tamano similar entrenados con corpus web para medir la brecha entre fluidez narrativa y conocimiento del mundo real.
- Evaluacion de tokenizers: su SentencePiece BPE de 8.192 tokens entrenado ad hoc permite analizar como cambia la perplejidad y la calidad de generacion al variar el vocabulario respecto a tokenizers genericos.
- Generacion de cuentos sinteticos para datos aumentados: producir relatos infantiles en ingles de forma rapida y gratuita para prototipos, pruebas de pipelines de texto o generacion de datasets auxiliares.
- Pruebas de despliegue en entornos sin GPU: con 105M de parametros y fp32 de 422 MB (y mucho menos cuantizado), sirve para validar pipelines de inferencia con `transformers`, TGI o `llama.cpp` en CPU antes de escalar a modelos mayores.
- Demostraciones educativas de decodificacion y prompting: el ejemplo publico en chat.jadroml.com muestra el comportamiento de un modelo base sin post-entrenamiento, util para explicar la diferencia entre modelo base e instruct.

## Benchmarks y rendimiento

La model card no publica resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.); solo indica, con graficos externos, que en los benchmarks habituales (HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA) estos modelos puntuan cerca del azar, y que en calidad de cuentos superan a GPT-2.

| Metrica | Nejtron-100M-Base | Nejtron-50M-Base | Nejtron-25M-Base |
|---|---|---|---|
| Parametros | 105,4M | 51,9M | 24,6M |
| Tokens vistos | 2,1B | 1,04B | 500M |
| Perdida de validacion final | 1,004 | 1,068 | 1,192 |
| Perplejidad de validacion | 2,7 (solo el 100M) | no disponible | no disponible |

No se han publicado resultados numericos de MMLU, HumanEval, GSM8K ni del resto de benchmarks clasicos en la informacion disponible. La evaluacion de chat (30 preguntas por modelo Instruct, corregidas a ciegas) se realizo sobre variantes Instruct y no sobre este modelo base.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 0,42 GB para los pesos mas el estado de inferencia (clave-valor de 512 tokens), por debajo de 1 GB en total.
- VRAM estimada cuantizado a 8 bits: alrededor de 0,11 GB de pesos.
- Cabe sobradamente en cualquier GPU de consumo, incluso integrada, y funciona en CPU.
- GPU recomendadas: innecesarias; cualquier RTX, RX o iGPU sirve para servir el modelo con holgura.
- Entrenamiento original: 1x NVIDIA H100 80GB, 2,14 horas.
- Opciones de despliegue: `transformers` con `sentencepiece` (ejemplo oficial), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y presumiblemente `llama.cpp` dado que la model card publica cifras con cuantizacion Q4_K_M para la variante de 25M. Ollama y vLLM no aparecen mencionados explicitamente.
- Velocidad: la model card reporta para el 25M con Q4_K_M unos 2.900 tokens por segundo en un procesador de escritorio (i5-12600K, junto a una RX 6800); no se dan cifras especificas para el 100M en los datos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-100M-Base | 105,4M | 512 | TinyStoriesV2-GPT4 (2,1B tokens vistos) | Apache 2.0 | Hugging Face, demo web |
| Nejtron-50M-Base | 51,9M | no disponible | TinyStories (1,04B tokens vistos) | Apache 2.0 | Hugging Face |
| Nejtron-25M-Base | 24,6M | no disponible | TinyStories (500M tokens vistos) | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M (dato de terceros) | no disponible | no disponible | no disponible | mencionado en la model card como referencia de comparativa de chat |
| TinyLlama-1.1B | 1,1B (dato de terceros) | no disponible | no disponible | no disponible | mencionado en la model card como referencia de comparativa de chat |

El propio autor senala que, en generacion de cuentos, los modelos Nejtron 1 rinden a un nivel comparable a otros modelos entrenados especificamente sobre historias y superan a GPT-2; en tanto, en tareas de chat las variantes Instruct quedan por debajo de SmolLM2-135M y TinyLlama-1.1B. No hay datos publicados de benchmark numericos que permitan comparar directamente con estas alternativas.

## Limitaciones y advertencias

- Solo completa texto: no sigue instrucciones, no mantiene una conversacion y no debe usarse como asistente sin post-entrenamiento.
- Conocimiento casi nulo del mundo real: segun el autor, en benchmarks estandar puntua cerca del azar (HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA).
- Solo ingles, y restringido al vocabulario y registro de cuentos infantiles; fuera de ese dominio la calidad cae previsiblemente.
- Contexto maximo de 512 tokens, insuficiente para tareas que requieran documentos largos o memoria extensa.
- No usar token de inicio de secuencia (`<s>`): el modelo nunca lo vio durante el entrenamiento, segun indica la propia model card.
- Riesgo de alucinacion y de contenido inconsistente: al ser un modelo base pequeno entrenado solo con ficcion infantil, no tiene mecanismos de verificacion ni de rechazo.
- Sesgos: no hay informacion disponible sobre evaluacion de sesgos; el dataset de cuentos infantiles puede reproducir estereotipos narrativos de ese corpus.
- Licencia Apache 2.0, permisiva para uso comercial y modificaciones, sin restricciones relevantes conocidas.
- Cualquier dato de rendimiento publicado se refiere a veces a otros modelos de la familia (25M) o a variantes Instruct; no extrapolar cifras al 100M-Base sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-100M-Base
- Nejtron-1-50M-Base: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base
- Nejtron-1-25M-Base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Demo web: https://chat.jadroml.com
- Pagina de la familia Nejtron 1: https://jadroml.com/nejtron
- Paper TinyStories (arXiv:2305.07759): https://arxiv.org/abs/2305.07759
- Paper LLaMA (arXiv:2302.13971): https://arxiv.org/abs/2302.13971
- Plataforma de entrenamiento: https://modal.com
