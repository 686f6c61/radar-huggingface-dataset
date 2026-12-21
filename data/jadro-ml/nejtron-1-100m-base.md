# Jadro-ML/Nejtron-1-100M-Base

## Resumen

Nejtron-1-100M-Base es un modelo de lenguaje pequeno (105,4 millones de parametros) entrenado desde cero por Jadro ML sobre el conjunto de datos TinyStories, una coleccion de cuentos infantiles sencillos en ingles. El modelo sigue la arquitectura Llama (`LlamaForCausalLM`) y su proposito es la generacion de texto autoregresiva: dado el inicio de una historia, la continua.

Es un modelo base, no ajustado para instrucciones ni para conversacion. Su relevancia radica en que demuestra que un modelo de apenas 105 millones de parametros, entrenado con 2.100 millones de tokens en una unica GPU H100 durante 2,14 horas, alcanza una perdida de validacion de 1,004 (perplejidad 2,7) en TinyStories. Esto lo convierte en una referencia util para investigacion sobre modelos pequenos, experimentos de escalado y despliegue en entornos con recursos muy limitados.

El modelo se publica bajo licencia Apache-2.0, con pesos en formato safetensors en fp32 (422 MB) y una version GGUF en un repositorio separado para su uso con llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): 14 capas, 768 de dimension oculta, 12 cabezas de atencion, 2048 de tamano feed-forward, RMSNorm, RoPE, SwiGLU, embeddings de entrada/salida atados |
| Parametros totales | 105,4 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 en el repositorio principal; versiones GGUF en el repositorio `Jadro-ML/Nejtron-1-100M-Base-GGUF` (no se detallan los tipos concretos) |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, 422 MB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Llama con 14 capas, dimension oculta de 768, 12 cabezas de atencion, tamano feed-forward de 2048, normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), activacion SwiGLU y embeddings de entrada y salida atados. El tokenizador es un SentencePiece BPE propio de 8.192 tokens entrenado sobre TinyStories. La longitud de contexto es de 512 tokens.

El entrenamiento se realizo sobre el split de entrenamiento de TinyStoriesV2-GPT4 (2,7 millones de historias, 532 millones de tokens), viendo 2.100 millones de tokens en total, aproximadamente cuatro pasadas sobre los datos (unos 20 tokens por parametro). Se ejecutaron 256.347 pasos con lotes de 16 x 512 tokens, optimizador AdamW (weight decay 0,1), tasa de aprendizaje 5e-4 con 2.563 pasos de calentamiento y decaimiento coseno hasta 5e-5, y recorte de gradiente de 1,0. El entrenamiento uso precision mixta bf16 y `torch.compile` sobre una NVIDIA H100 de 80 GB durante 2,14 horas. La perdida de validacion final fue de 1,004 (perplejidad 2,7), y seguia descendiendo en el ultimo paso, lo que indica que no hubo sobreajuste con las cuatro pasadas.

## Capacidades

- Generacion de texto autoregresiva en ingles: continua historias a partir de un prompt inicial.
- Finalizacion autonoma de historias mediante el token `<|endoftext|>`.
- Vocabulario y dominio restringidos al mundo de los cuentos infantiles: objetos cotidianos, animales, emociones y palabras sencillas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue: no disponible (solo ingles).
- No dispone de modo de razonamiento (thinking), vision ni audio.
- No sigue instrucciones ni responde preguntas: unicamente continua texto.

## Casos de uso

- Generacion de cuentos infantiles: el modelo recibe el inicio de una historia (por ejemplo, "Once upon a time") y la completa de forma coherente gracias a su entrenamiento especifico en TinyStories, con una perplejidad de 2,7 en ese dominio.
- Investigacion sobre escalado de modelos pequenos: sirve como punto de referencia en la familia Nejtron-1 (25M, 50M y 100M) para estudiar la relacion entre parametros, tokens vistos y perdida de validacion.
- Experimentos academicos de bajo coste: su entrenamiento completo en una H100 durante 2,14 horas permite reproducir o modificar el pipeline con recursos minimos.
- Pruebas de tokenizadores y arquitecturas: al incluir un tokenizador SentencePiece BPE propio de 8.192 tokens, es util para validar pipelines de preprocesado y decodificacion.
- Despliegue en dispositivos con recursos muy limitados: con 105,4 millones de parametros y versiones GGUF, puede ejecutarse en CPU o en GPUs de gama baja para tareas de generacion de texto corto.
- Generacion de datos sinteticos de cuentos: puede utilizarse para producir historias sencillas en ingles que sirvan como datos de entrenamiento o evaluacion para otros modelos pequenos.
- Demostraciones educativas de modelos de lenguaje: su tamano reducido y su comportamiento predecible en el dominio de TinyStories lo hacen adecuado para explicar conceptos de generacion autoregresiva y decodificacion por muestreo.

## Benchmarks y rendimiento

| Modelo | Parametros | Tokens vistos | Perdida de validacion final |
|---|---|---|---|
| Nejtron-1-25M-Base | 24,6M | 500M | 1,192 |
| Nejtron-1-50M-Base | 51,9M | 1,04B | 1,068 |
| Nejtron-1-100M-Base | 105,4M | 2,1B | 1,004 |

La perdida de validacion de 1,004 corresponde a una perplejidad de 2,7 en el split de validacion de TinyStoriesV2-GPT4. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los pesos ocupan 422 MB, por lo que el modelo cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM; con cuantizacion GGUF el consumo es aun menor.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En GPU, cualquier modelo consumer es suficiente (por ejemplo, RTX 4090 o inferiores).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` con `sentencepiece`, llama.cpp, LM Studio, Ollama (mediante los archivos GGUF del repositorio `Jadro-ML/Nejtron-1-100M-Base-GGUF`), y text-generation-inference segun los tags del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perdida de validacion (TinyStories) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-1-100M-Base | 105,4M | 512 tokens | 1,004 | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Nejtron-1-50M-Base | 51,9M | no disponible | 1,068 | no disponible | Hugging Face |
| Nejtron-1-25M-Base | 24,6M | no disponible | 1,192 | no disponible | Hugging Face |

Los modelos comparables pertenecen a la misma familia Nejtron-1 del mismo autor; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo conoce el mundo de los cuentos infantiles sencillos; los prompts sobre hechos, matematicas, codigo u otros idiomas se convierten en una historia infantil o en texto sin sentido.
- No sigue instrucciones ni responde preguntas: es un modelo base que unicamente continua texto.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar contenido incoherente o contradictorio, especialmente en textos largos.
- Solo ingles: no tiene capacidad multilingue.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Restricciones de licencia: los pesos y el codigo se publican bajo Apache-2.0, pero los datos de entrenamiento (TinyStories) estan bajo CDLA-Sharing-1.0 y no se redistribuyen en el repositorio.
- Caveat para produccion: no es adecuado para tareas de atencion al cliente, generacion de codigo ni aplicaciones que requieran seguir instrucciones; su uso en produccion queda limitado a generacion de cuentos o experimentos controlados.
- El tokenizador no usa el token `<s>` al inicio; el ejemplo de la model card advierte de que el modelo nunca lo vio durante el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Base
- Version GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Base-GGUF
- Nejtron-1-25M-Base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Nejtron-1-50M-Base: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- Paper Llama: https://arxiv.org/abs/2302.13971
- Repositorio transformers: https://github.com/huggingface/transformers
- Repositorio SentencePiece: https://github.com/google/sentencepiece
- Plataforma de entrenamiento Modal: https://modal.com
