# McGill-NLP/EchoMoE-Qwen3-30B-A3B-plain-r512-c512

## Resumen

EchoMoE-Qwen3-30B-A3B-plain-r512-c512 es un checkpoint de investigación desarrollado por el grupo McGill-NLP que aplica la técnica EchoMoE sobre Qwen3-30B-A3B. EchoMoE es un método de compresión de activaciones diseñado para reducir el tráfico entre nodos en escenarios de paralelismo de expertos (expert parallelism). En lugar de transmitir cada estado oculto completo, el modelo envía una representación comprimida del mismo; en esta variante concreta ("plain"), se envía un código de 512 dimensiones de cada estado oculto sin estado de referencia, junto con un código de combinación (combine) también de 512 dimensiones.

El modelo parte de Qwen3-30B-A3B-Base (48 capas, 128 expertos con 8 activos, hidden size 2.048) y se obtiene por destilación desde el profesor Qwen3-30B-A3B-SFT-EchoMoE-teacher sobre 4.3B tokens. Su interés es fundamentalmente metodológico: demuestra que es posible reducir un 75 % el volumen de bytes intercambiados entre nodos, a costa de una degradación media de 15,5 puntos sobre 18 benchmarks respecto al profesor sin comprimir. No es un modelo pensado para producción generalista, sino una pieza de evaluación para investigar sistemas distribuidos de inferencia de modelos MoE.

La relevancia actual radica en que el paralelismo de expertos es el cuello de botella dominante al servir modelos MoE de gran tamaño en clústeres multi-nodo, y EchoMoE explora el compromiso entre ancho de banda de interconexión y calidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) con compresión de activaciones EchoMoE |
| Parametros totales | 8.889.513.984 (según safetensors del repo); el modelo base Qwen3-30B-A3B declara 30B nominales |
| Parametros activos | 8 expertos de 128 por capa (configuración heredada de Qwen3-30B-A3B) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bf16 (pesos publicados); FP8 opcional para los códigos dispatch/combine en la variante "+ FP8" |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con remote code / custom_code en transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3-30B-A3B: 48 capas, 128 expertos por capa con 8 activos por token, hidden size de 2.048. Sobre esta base, EchoMoE introduce un mecanismo de compresión de activaciones orientado a paralelismo de expertos. En esta variante "plain", cada estado oculto se codifica en un vector de 512 dimensiones sin referencia, y la combinación de salidas de expertos se realiza mediante un código de combinación de 512 dimensiones. El objetivo es reducir el tráfico all-to-all entre nodos, que en MoE de gran escala es el principal limitante de rendimiento.

El entrenamiento consiste en destilación desde el profesor Qwen3-30B-A3B-SFT-EchoMoE-teacher (a su vez un fine-tuning de Qwen3-30B-A3B-Base sobre datos de instrucción Dolci) durante 4.3B tokens, entrenando todos los pesos. Los datasets citados son allenai/Dolci-Instruct-SFT y allenai/dolma3_dolmino_mix-10B-1025. La inferencia con resultados de precisión se valida sobre vLLM 0.21 con el plugin EchoMoE; transformers 5.8.1 carga el modelo mediante el código remoto del repositorio (PyTorch puro, sin paralelismo de expertos).

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat compatible con Qwen3 (modo no-thinking recomendado para chat).
- Razonamiento y conocimiento general, con degradación notable respecto al profesor (ver benchmarks).
- Matemáticas y código, también con pérdida de precisión frente al profesor.
- Seguimiento de instrucciones, el dominio menos afectado por la compresión (−6,0 puntos).
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes multi-paso ni modo thinking en esta ficha.
- Capacidad multilingüe limitada al inglés según la model card.
- No dispone de visión ni audio.

## Casos de uso

- Investigación en sistemas distribuidos de inferencia: servir el modelo con vLLM y `--enable-expert-parallel` para medir el ahorro real de ancho de banda (75 % menos bytes entre nodos) en un nodo de 8 GPUs, comparando con el profesor sin comprimir.
- Estudio de compromisos precisión/comunicación: usar este checkpoint como baseline "plain" frente a variantes con referencia de EchoMoE para cuantificar cuánta calidad se recupera al refrescar el estado de referencia cada pocas capas.
- Evaluación de técnicas de compresión de activaciones: reproducir la tabla de 18 benchmarks por dominio (conocimiento, matemáticas, código, seguimiento de instrucciones) y contrastar con los resultados publicados.
- Prototipado de pipelines de destilación MoE: el par profesor/alumno permite experimentar con recetas de destilación sobre 4.3B tokens y medir el impacto en cada dominio.
- Benchmarking de plugins de vLLM: validar el plugin EchoMoE, el backend all-to-all `allgather_reducescatter` y la captura de CUDA graphs con `--max-num-seqs 256` en entornos controlados.
- Docencia y divulgación sobre paralelismo de expertos: ilustrar de forma práctica el coste en calidad de reducir el intercambio de activaciones en un MoE de 128 expertos.

## Benchmarks y rendimiento

Puntuación media (%) sobre 18 benchmarks por dominio, con la variación respecto al profesor entre paréntesis:

| Dominio | Profesor | EchoMoE | EchoMoE + FP8 |
|---|---|---|---|
| Conocimiento y razonamiento | 77,6 | 59,0 (−18,6) | 59,2 (−18,4) |
| Matemáticas | 50,7 | 37,6 (−13,1) | 37,4 (−13,3) |
| Código | 59,2 | 47,1 (−12,1) | 46,9 (−12,3) |
| Seguimiento de instrucciones | 55,6 | 49,6 (−6,0) | 49,4 (−6,2) |
| **Media** | **66,9** | **51,4 (−15,5)** | **51,4 (−15,5)** |

No se detallan los 18 benchmarks individuales en la información disponible; el repositorio de GitHub los lista. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K por separado) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: los pesos ocupan aproximadamente 17,8 GB (tamaño del repo); con overhead de activaciones y caché KV para 32.768 tokens se recomienda al menos 40 GB, y la model card indica que los pesos bf16 caben en una GPU de 80 GB.
- GPU recomendadas: A100 80 GB o H100 para inferencia en una sola tarjeta con transformers; para el despliegue con paralelismo de expertos, un nodo de 8 GPUs (A100/H100) según el quickstart de vLLM.
- En GPU de consumo: no se documenta soporte en GPUs consumer; el tamaño y la necesidad de código remoto/plugin lo hacen poco práctico en RTX 4090 (24 GB) sin cuantización agresiva no publicada.
- Opciones de despliegue: vLLM 0.21 con el plugin EchoMoE (`--data-parallel-size 8 --enable-expert-parallel --all2all-backend allgather_reducescatter --attention-backend FLASHINFER`); transformers 5.8.1 con `trust_remote_code=True`.
- Latencia y throughput: no disponibles en la información proporcionada; el repositorio de GitHub cubre el throughput multi-nodo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 18 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EchoMoE-Qwen3-30B-A3B-plain-r512-c512 | 8,89B en safetensors (MoE 30B nominal, 8/128 activos) | 32.768 | 51,4 | Apache 2.0 | Hugging Face (394 descargas) |
| Qwen3-30B-A3B-SFT-EchoMoE-teacher | MoE 30B (8/128 activos) | 32.768 | 66,9 | Apache 2.0 | Hugging Face (McGill-NLP) |
| Qwen3-30B-A3B-Base | MoE 30B (8/128 activos) | 32.768 | no disponible en esta ficha | Apache 2.0 | Hugging Face (Qwen) |

La comparación relevante es contra el profesor: la compresión cuesta 15,5 puntos de media, con el mayor impacto en conocimiento y razonamiento (−18,6) y el menor en seguimiento de instrucciones (−6,0).

## Limitaciones y advertencias

- Degradación de calidad significativa: −15,5 puntos de media frente al profesor, con caídas de hasta 18,6 puntos en conocimiento y razonamiento.
- Modelo de investigación: no está pensado como modelo de producción generalista; su valor es metodológico.
- Solo inglés según la model card; sin capacidades multilingües documentadas.
- Riesgo de alucinación no cuantificado en la información disponible, pero previsiblemente mayor que en el profesor por la pérdida de conocimiento.
- Requiere código remoto (`trust_remote_code=True`) y, para el despliegue eficiente, un plugin específico de vLLM; no es un checkpoint estándar de transformers.
- El arranque en vLLM es sensible al número de secuencias concurrentes (`--max-num-seqs 256` para evitar superar el timeout de 600 s del servidor de API).
- Licencia Apache 2.0 permite uso comercial, pero la calidad reducida y la dependencia de software específico desaconsejan su uso en producción sin validación previa.
- No se documentan sesgos específicos; al derivar de Qwen3 y Dolci, hereda los sesgos de esos datos.

## Enlaces

- Hugging Face: https://huggingface.co/McGill-NLP/EchoMoE-Qwen3-30B-A3B-plain-r512-c512
- Paper: https://arxiv.org/abs/2611.22215
- Código: https://github.com/McGill-NLP/EchoMoE
- Página del proyecto: https://mcgill-nlp.github.io/EchoMoE/
- Colección EchoMoE: https://huggingface.co/collections/McGill-NLP/echomoe-6afcbfa10b38185f87cbd0ac
- Modelo profesor: https://huggingface.co/McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Dataset Dolci-Instruct-SFT: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
- Dataset dolma3_dolmino_mix-10B-1025: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-10B-1025
