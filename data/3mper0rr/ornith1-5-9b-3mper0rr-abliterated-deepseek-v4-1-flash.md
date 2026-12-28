# 3MPER0RR/Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash

## Resumen

Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash es un ajuste fino (fine-tune) de tipo QLoRA, fusionado en los pesos BF16 originales, del checkpoint abliterado de Ornith 1.5 9B. Lo publica el autor independiente 3MPER0RR como experimento de investigacion bajo licencia Apache 2.0.

El modelo esta orientado a razonamiento general y programacion competitiva. Para ello destila datos generados por DeepSeek V4 Flash y DeepSeek V4.1 Flash sobre dos conjuntos: DeepSeek-V4-Distill-8000x (razonamiento general e instrucciones) y DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill (algoritmia y programacion competitiva). El proceso de QLoRA se aplica sobre proyecciones de atencion completa, Gated DeltaNet y MLP, con un total de 13.721 muestras (13.035 de entrenamiento y 686 de validacion) y una longitud maxima de secuencia de 4.096 tokens.

El checkpoint resultante tiene 9.409.813.744 parametros y se distribuye en safetensors BF16 (tamano del repositorio: 18,8 GB). Su interes practico es acotado: no hay benchmarks publicados, no tiene descargas ni likes en el momento de la ficha y solo declara soporte de ingles. Es una pieza experimental para quien quiera evaluar el efecto de ajustes QLoRA sobre una base abliterada (es decir, con los mecanismos de rechazo suprimidos), no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion completa y Gated DeltaNet (derivada de la familia Qwen 3.5, segun los tags del Hub) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento; no se declara la ventana nativa de inferencia |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se publican GGUF ni cuantizaciones de terceros |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), biblioteca transformers |

## Arquitectura y entrenamiento

La base es Ornith 1.5 9B, en su variante abliterated de 3MPER0RR, etiquetada en el Hub dentro de la familia qwen3_5. El ajuste fino afecta a las proyecciones de atencion completa, Gated DeltaNet y MLP, lo que sugiere una arquitectura hibrida que combina capas de atencion con bloques de estado lineal del tipo DeltaNet. El entrenamiento se realizo con QLoRA de una sola epoca: rango 16, alpha 32, tasa de aprendizaje 1e-4 y tamano de lote efectivo 8, seguido de la fusion del adaptador en los pesos BF16.

Los datos proceden de dos destilaciones de DeepSeek: DeepSeek-V4-Distill-8000x (licencia MIT), con 13.035 muestras utiles de razonamiento general e instrucciones, y DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill (CC-BY-SA-4.0 / Apache-2.0), orientada a programacion competitiva. Las semillas originales incluyen GLM-5.1-1000000x, KIMI-K2.5-1000000x, NVIDIA Nemotron-RL-coding-competitive_coding, DeepMind CodeContests (3.335 muestras) y Open-R1 Codeforces (2.760 muestras). No consta que se haya realizado RLHF, DPO ni ajuste por preferencias sobre este checkpoint; tampoco se publican cifras de tokens de entrenamiento mas alla de las 13.721 muestras y la longitud maxima de 4.096 tokens.

## Capacidades

- Generacion de texto y respuesta conversacional, con plantilla de chat compatible con el tokenizador de transformers.
- Razonamiento con cadenas de pensamiento explicitas (chain-of-thought) y, segun la model card, etiquetas think heredadas de los profesores.
- Generacion de codigo y algoritmia orientada a competicion: se ha entrenado sobre problemas de CodeContests y Codeforces.
- Razonamiento matematico de nivel competitivo por el origen de los datos de programacion.
- Seguimiento de instrucciones y respuestas de una sola vuelta o multi-turno.
- Segun los tags del Hub, el pipeline declarado incluye image-text-to-text, pero no se documenta ningun modulo de vision en la model card.
- No hay evidencia documentada de tool calling, function calling, uso de agentes planificados ni capacidades multimodales adicionales.

## Casos de uso

- Evaluacion de investigacion sobre supresion de rechazos: el checkpoint permite estudiar como cambia el comportamiento de un modelo after abliteration y un fine-tune posterior, comparando respuestas frente al Ornith 1.5 9B original.
- Generacion asistida de codigo algoritmico: para resolver problemas de tipo Codeforces en entornos de desarrollo o cuadernos de investigacion, usando la longitud de contexto de 4.096 tokens.
- Prototipado de entendimiento de gradientes y matemáticas aplicadas: el modelo esta entrenado sobre pares de explicacion generados por DeepSeek V4, utiles para demos de docente o cuadernos de investigacion en ingles.
- Razonamiento de un solo paso en pipelines offline: con BF16 y 18,8 GB de repositorio, encaja en una estacion de trabajo con una GPU de 24 GB para experimentos reproducibles sin servicio en la nube.
- Analisis de destilacion de conocimiento: sirve para medir cuanto de DeepSeek V4 Flash se retiene al destilar en un modelo de 9B, comparando con el modelo base abliterado.
- Generacion de datos sinteticos de dominio tecnico en ingles: por la naturaleza del corpus, puede usarse para expandir datasets de razonamiento y codigo, con supervision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K, Codeforces ni similares, ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: 18,8 GB solo de pesos, lo que exige al menos 20-24 GB de VRAM libres para el modelo, la cache KV y el estado de transformadores.
- GPU de consumo: 가능 en RTX 4090 (24 GB) y A6000 (48 GB); no cabe en RTX 3080/4070 de 10-12 GB sin cuantizacion de terceros, que no se publica.
- GPU de datacenter recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para servir con lotes mayores.
- Opciones de despliegue: transformers con `device_map="auto"` y `attn_implementation="sdpa"` es el unico camino documentado por el autor; no consta soporte verificado en vLLM, llama.cpp, Ollama o TGI por ser safetensors BF16 sin cuantizaciones publicadas.
- Cuantizacion: no se han publicado versiones GGUF ni AWQ/GPTQ, por lo que la inferencia en equipos de consumo queda limitada a la VRAM disponible.
- Latencia y throughput: no disponibles.
- El repositorio ocupa 18,8 GB, por lo que la descarga y el almacenamiento local requieren ese espacio libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash | 9,41B | 4.096 (entrenamiento) | Sin benchmarks | Apache 2.0 | Hugging Face, repositorio experimental |
| Ornith 1.5 9B (base, ornith-ai) | 9B (no disponible el detalle) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Qwen 3.5 (misma familia segun tags) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| DeepSeek V4.1 Flash (profesor) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

Los datos de los modelos alternativos no se detallan en la informacion proporcionada; la comparacion solo puede establecerse a nivel de origen y metodo de entrenamiento.

## Limitaciones y advertencias

- El modelo es un experimento de investigacion: no hay benchmarks ni evaluaciones de seguridad publicadas.
- Al ser un checkpoint abliterated, los mecanismos de rechazo del modelo base han sido suprimidos; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales de contenido.
- Solo se declara soporte de ingles; el comportamiento en castellano o en otros idiomas no esta documentado.
- La longitud de contexto durante el entrenamiento es de 4.096 tokens; no se garantiza un buen rendimiento por encima de esa cifra.
- Riesgo de alucinacion por el origen sintetico de los datos destilados (GLM, KIMI, DeepSeek) y por los sesgos heredados del modelo base.
- El rol de los tags image-text-to-text no esta documentado; el pipeline real es text-generation.
- Aunque la licencia del modelo es Apache 2.0, los datos de entrenamiento incluyen conjuntos bajo CC-BY-SA-4.0; conviene revisar atribuciones antes de un uso comercial.
- El autor no publica cuantizaciones GGUF, lo que limita el despliegue en GPU de consumo inferior a 24 GB.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3MPER0RR/Ornith1.5-9B-3MPER0RR-abliterated-DeepSeek-V4.1-Flash
- Modelo base abliterated: https://huggingface.co/3MPER0RR/Ornith1.5-9B-3MPER0RR-abliterated
- Ornith 1.5 9B original: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset DeepSeek-V4-Distill-8000x: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Dataset DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill: https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- Profesor DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Profesor DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Dataset GLM-5.1-Reasoning-1M-Cleaned: https://huggingface.co/datasets/Jackrong/GLM-5.1-Reasoning-1M-Cleaned
- Dataset GLM-5.1-1000000x: https://huggingface.co/datasets/Kassadin88/GLM-5.1-1000000x
- Dataset KIMI-K2.5-1000000x: https://huggingface.co/datasets/ianncity/KIMI-K2.5-1000000x
- Dataset NVIDIA Nemotron-RL-coding-competitive_coding: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
- Dataset DeepMind CodeContests: https://huggingface.co/datasets/deepmind/code_contests
- Dataset Open-R1 Codeforces: https://huggingface.co/datasets/open-r1/codeforces
