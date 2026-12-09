# Jadro-ML/Nejtron-50M-Base

## Resumen

Nejtron-50M-Base es un modelo de lenguaje de 51,9 millones de parámetros entrenado desde cero por Jadro ML sobre TinyStories, un corpus de cuentos infantiles sencillos en inglés. Se trata de un modelo base, no ajustado por instrucciones, cuyo único propósito es continuar texto: dado el inicio de una historia, genera el resto. Su relevancia es fundamentalmente educativa y experimental, ya que sirve como banco de pruebas de bajo coste para estudiar el entrenamiento de transformers a pequeña escala.

La arquitectura sigue el esquema Llama (`LlamaForCausalLM`) con 14 capas, dimensión oculta de 512, 8 cabezas de atención, tamaño feed-forward de 1536, RMSNorm, RoPE, SwiGLU y embeddings de entrada/salida atados. Utiliza un tokenizador SentencePiece BPE propio de 8192 tokens entrenado sobre TinyStories y una longitud de contexto de 512 tokens.

El entrenamiento consumió 1.040 millones de tokens (unas dos pasadas sobre el split de entrenamiento de TinyStoriesV2-GPT4) durante 126.953 pasos, con precisión mixta fp16, sobre una única AMD Radeon RX 9060 XT con ROCm en 19,7 horas. La pérdida de validación final fue de 1,068 (perplejidad 2,9). Es el hermano mayor de Nejtron-25M-Base, con el doble de capas y el doble de texto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (`LlamaForCausalLM`) |
| Parametros totales | 51.919.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 en safetensors; versiones GGUF (cuantizaciones no detalladas) en el repo Nejtron-50M-Base-GGUF |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, 208 MB); GGUF en repo aparte |

Detalles adicionales de arquitectura: 14 capas, 512 de dimensión oculta, 8 cabezas de atención, 1536 de tamaño feed-forward, RMSNorm, RoPE, SwiGLU y embeddings de entrada/salida atados. Tokenizador SentencePiece BPE propio de 8192 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la disposición estándar de Llama: normalización RMSNorm, embeddings posicionales rotatorios (RoPE), activación SwiGLU y pesos de embedding de entrada y salida compartidos. El tokenizador es un SentencePiece BPE de 8192 tokens entrenado específicamente sobre TinyStories, lo que reduce el vocabulario al dominio de los cuentos infantiles.

El entrenamiento se realizó sobre el split de entrenamiento de TinyStoriesV2-GPT4 (2,7 millones de historias, 532 millones de tokens), con 1.040 millones de tokens vistos en total (unas dos pasadas sobre los datos, aproximadamente 20 tokens por parámetro). Se usó AdamW con weight decay 0,1, learning rate 5e-4 con 1000 pasos de calentamiento y decaimiento coseno hasta 5e-5, recorte de gradiente de 1,0 y precisión mixta fp16. Todo el entrenamiento se ejecutó en una única AMD Radeon RX 9060 XT con ROCm durante 19,7 horas, en 126.953 pasos con batch de 16 secuencias de 512 tokens. No se menciona RLHF, DPO ni ninguna fase de ajuste posterior: es un modelo puramente preentrenado.

## Capacidades

- Generación de texto por continuación: dado un inicio de historia, escribe el resto de forma coherente dentro del dominio de los cuentos infantiles.
- Cierre autónomo de la historia mediante el token `<|endoftext|>`.
- Vocabulario y sintaxis adaptados a frases sencillas, objetos cotidianos, animales y emociones básicas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No soporta modo thinking ni vision ni audio.
- Multilingüismo: únicamente inglés; no se ha entrenado con otros idiomas.
- No responde preguntas ni sigue instrucciones: solo continúa texto.

## Casos de uso

- Experimentación educativa con transformers: sirve para estudiar el efecto del tamaño, las capas y el número de tokens vistos en un modelo pequeño, ya que el autor documenta la receta completa y el resultado de validación (perplejidad 2,9).
- Generación de cuentos infantiles sintéticos: dado un inicio como "Once upon a time", produce historias cortas completas y coherentes, útil para aumentar datasets de cuentos o para prototipos de aplicaciones de lectura infantil.
- Pruebas de pipelines de inferencia: por su tamaño (208 MB en fp32), es idóneo para validar integraciones con transformers, llama.cpp, Ollama o LM Studio antes de escalar a modelos mayores.
- Benchmark de hardware y cuantización: permite medir latencia y throughput en GPUs de consumo y comparar el comportamiento de distintas cuantizaciones GGUF sin coste apreciable.
- Docencia y divulgación: ejemplo autocontenido de arquitectura Llama, tokenizador SentencePiece propio y entrenamiento en una sola GPU de consumo con ROCm.
- Generación de datos de relleno para pruebas de software: textos de dominio controlado para tests de interfaces, paginación o internacionalización en inglés.
- Investigación sobre currículos de datos: al compartir tokenizador, datos y receta con Nejtron-25M-Base, permite estudios controlados de escalado entre 25M y 50M de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El único dato de rendimiento reportado es la pérdida de validación final de 1,068 (perplejidad 2,9) sobre el split de validación de TinyStoriesV2-GPT4.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (208 MB de pesos más activaciones y caché KV para 512 tokens); en cuantizaciones GGUF de 4 bits, del orden de decenas de megabytes.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo se entrenó en una AMD Radeon RX 9060 XT con ROCm, lo que confirma su viabilidad en GPUs de consumo.
- Cabe holgadamente en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090, RX 6000/7000) e incluso en CPU.
- Opciones de despliegue: transformers con sentencepiece (receta oficial), llama.cpp, LM Studio, Ollama y plataformas compatibles con GGUF; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera una latencia muy baja en GPU y aceptable en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-50M-Base | 51,9M | 512 | TinyStoriesV2-GPT4, 1,04B tokens | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Nejtron-25M-Base | no disponible | no disponible | TinyStories, misma receta | Apache-2.0 (según repo del autor) | Hugging Face |
| Modelos TinyStories de referencia (p. ej. los del paper de Eldan y Li) | del orden de 1M a 33M según variante | no disponible | TinyStories | variable según implementación | Repositorios de investigación |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; los datos de Nejtron-25M-Base y de los modelos del paper de TinyStories no se detallan aquí.

## Limitaciones y advertencias

- Dominio muy restringido: solo conoce el mundo de los cuentos infantiles simples; las peticiones sobre hechos, matemáticas, código u otros idiomas se convierten en un cuento infantil o en texto sin sentido.
- No es un modelo de instrucciones ni de chat: no responde preguntas ni sigue órdenes, únicamente continúa texto.
- Riesgo de incoherencia y contradicción en textos largos, como en cualquier modelo de lenguaje, agravado por su tamaño reducido.
- Entrenado exclusivamente en inglés; no hay soporte multilingüe.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sesgos: no se documentan sesgos específicos, pero el corpus de cuentos infantiles puede reflejar estereotipos presentes en el dataset original.
- Licencia Apache-2.0 para pesos y código, lo que permite uso comercial; los datos de entrenamiento (TinyStories) se distribuyen bajo CDLA-Sharing-1.0 y no se redistribuyen en el repo.
- No apto para producción en tareas de conocimiento general, atención al cliente o generación de código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-50M-Base
- Versión GGUF: https://huggingface.co/Jadro-ML/Nejtron-50M-Base-GGUF
- Modelo hermano: https://huggingface.co/Jadro-ML/Nejtron-25M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper de TinyStories: https://arxiv.org/abs/2305.07759
- Paper de Llama: https://arxiv.org/abs/2302.13971
- Repositorio de transformers: https://github.com/huggingface/transformers
- Repositorio de SentencePiece: https://github.com/google/sentencepiece
