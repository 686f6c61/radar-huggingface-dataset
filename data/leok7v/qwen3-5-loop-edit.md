# leok7v/Qwen3.5-loop-edit

## Resumen

Qwen3.5-loop-edit es una familia de pesos GGUF cuantizados en Q4_K_M derivados de los modelos Qwen3.5 de 2B, 4B y 9B, publicados por el desarrollador independiente Dmitry "Leo" Kuznetsov (usuario leok7v en Hugging Face). El modelo resuelve un problema concreto de los modelos Qwen3.5 en modo pensamiento: la tendencia a repetirse en bucle hasta agotar la ventana de contexto. La correccion se aplica mediante una edicion de pesos quirurgica, sin entrenamiento adicional, sobre dos matrices `ffn_down` por modelo.

La intervencion identifica una direccion en el espacio de estados ocultos asociada al bucle, la mide frente a texto normal y frente al final de un razonamiento completado, y modifica solo las 64 columnas de dos capas que empujan con mas fuerza en esa direccion. El resultado es un aumento drastico de la tasa de respuestas que terminan antes de 16K tokens (del 11% al 99% en el 2B, del 48% al 88% en el 4B y del 78% al 100% en el 9B), con una reduccion de la longitud media del razonamiento de entre el 15% y el 69%.

La relevancia actual es doble: por un lado, ofrece una solucion lista para usar en llama.cpp para desplegar Qwen3.5 en dispositivo con un consumo de tokens de razonamiento mucho menor; por otro, demuestra una tecnica de edicion de pesos (weight editing) reproducible mediante el script `loop-edit.py` incluido, inspirada en el trabajo "Sparks of Weight-Space Programming" del MIT CSAIL y en el metodo de direccion de bucle de Tree-Ising.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), con modo pensamiento; edicion sobre matrices `ffn_down` |
| Parametros totales | 1.942.653.248 (variante 2B); 4B y 9B no disponibles con precision |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los experimentos usan un limite de 16K tokens para respuestas) |
| Tipos de cuantizacion | Q4_K_M (unico publicado); el script permite generar otras cuantizaciones con `llama-quantize` |
| Idiomas soportados | en (segun la model card) |
| Licencia | MIT para la edicion y `loop-edit.py`; Apache 2.0 para los pesos originales Qwen3.5 |
| Formato de pesos | GGUF |
| Tamano de los ficheros | 1,32 GB (2B), 2,82 GB (4B), 5,83 GB (9B) |
| Capas editadas | 15 y 19 (2B); 27 y 29 (4B y 9B) |
| Fuerza de edicion (`g`) | 2,5 a 6,8 por capa |
| Fecha de publicacion | 3 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es la familia Qwen3.5 de Alibaba Cloud, con arquitectura transformer decoder-only y un modo pensamiento que genera cadenas de razonamiento antes de la respuesta final. No hay entrenamiento involucrado en esta publicacion: la edicion es puramente algebraica sobre los pesos preentrenados.

El procedimiento, descrito en la model card, consta de tres pasos. Primero se calcula una direccion `u` en el espacio de estados ocultos combinando la diferencia media entre texto en bucle y texto normal (`u_loop`) y entre el final de un pensamiento terminado y el resto del pensamiento (`u_end`), con la formula `u ∝ u_loop − ½·u_end`, normalizada a longitud 1. Despues se seleccionan las 64 columnas de dos matrices `ffn_down` que mas empujan en la direccion `u` y se aplica la transformacion `W' = W − g·u·(uᵀW)`, de modo que `uᵀW' = (1 − g)·uᵀW`; con `g` mayor que 1 el empuje cambia de signo y esas columnas alejan al modelo del bucle, mientras el resto del subespacio permanece intacto. Finalmente, `g` se ajusta por capa entre 2,5 y 6,8 para que el empuje sobre texto en bucle cambie 6,5 veces en el 2B y el 4B y 3 veces en el 9B.

La tecnica de localizacion de la direccion de bucle proviene del paper Tree-Ising (arXiv:2611.14210) de Hadi Salloum y Ammar Ali, y el enfoque general esta inspirado en "Sparks of Weight-Space Programming" (Rikiya Takehi, Jayden Teoh, Alex Zhang y Omar Khattab, MIT CSAIL) y en la edicion previa de GPT-6 Astra sobre Qwen3.5-0.8B publicada por Jonathan Coletti. El repositorio incluye `loop-edit.py`, que reproduce los ficheros a partir de los pesos originales usando llama.cpp en el commit `c212d25ad` y `llama-quantize` en el PATH.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo pensamiento, con terminacion fiable de la cadena de razonamiento.
- Razonamiento matematico (evaluado en GSM8K) y conocimiento general (evaluado en MMLU).
- Respuesta a instrucciones complejas (evaluado en IFBench) con menor consumo de tokens.
- Ejecucion en dispositivo (on-device) mediante llama.cpp, sin dependencia de GPU dedicada.
- Compatibilidad con la API de chat de llama.cpp (`llama-server --jinja`).
- Soporte de etiquetas think del modelo base, con la salvedad de que la edicion reduce la longitud del pensamiento.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico en produccion: el modelo 2B editado sube del 40% al 81% en GSM8K con la misma cuantizacion Q4_K_M, por lo que resulta adecuado para resolver problemas aritmeticos en pipelines de bajo coste donde el modelo original fallaba por bucles.
- Asistentes conversacionales en dispositivo: con 1,32 GB el 2B cabe en moviles y equipos de gama baja; la tasa de finalizacion del 99% evita respuestas truncadas por agotamiento de contexto.
- Generacion de codigo asistida en local: un modelo de 2B o 4B en Q4_K_M puede integrarse en editores o CLIs sin conexion, con un consumo de tokens de razonamiento reducido (3,5K frente a 10,3K en GSM8K para el 2B).
- Evaluacion de modelos y benchmarking: util para investigadores que necesitan medir el efecto de la edicion de pesos comparando originales y editados con los mismos prompts y datasets (IFBench, GSM8K, Global-MMLU-Lite).
- Servidores de chat autoalojados: `llama-server -m Qwen3.5-4B-loop-edit-Q4_K_M.gguf --jinja` permite desplegar un endpoint compatible con la API de chat en hardware modesto.
- Prototipado de tecnicas de weight editing: `loop-edit.py` sirve como referencia reproducible para aplicar ediciones direccionales a otros modelos y cuantizaciones.
- Educacion y demostraciones: el modelo 9B editado termina el 100% de las respuestas antes de 16K tokens, lo que lo hace adecuado para demos interactivas donde las respuestas truncadas resultan inaceptables.

## Benchmarks y rendimiento

Resultados publicados en la model card (los porcentajes de "finishes" indican la proporcion de respuestas que terminan antes de 16K tokens; MMLU con el pensamiento desactivado):

| Modelo | Fichero | Tamano | Finishes | GSM8K | MMLU |
|---|---|---:|---:|---:|---:|
| 2B | original Q8_0 | 2,08 GB | 11% | 52% | 58,4% |
| 2B | original Q4_K_M | 1,32 GB | 11% | 40% | 58,3% |
| 2B | loop edit Q4_K_M | 1,32 GB | 99% | 81% | 58,1% |
| 4B | original Q8_0 | 4,61 GB | 59% | 84% | 72,1% |
| 4B | original Q4_K_M | 2,82 GB | 48% | 77% | 70,5% |
| 4B | loop edit Q4_K_M | 2,82 GB | 88% | 88% | 70,4% |
| 9B | original Q8_0 | 9,79 GB | 78% | 81% | 76,8% |
| 9B | original Q4_K_M | 5,83 GB | 78% | 75% | 74,6% |
| 9B | loop edit Q4_K_M | 5,83 GB | 100% | 81% | 74,5% |

Longitud media del razonamiento en tokens (mismos prompts):

| Modelo | Prompts | Original Q8_0 | Original Q4_K_M | Loop edit Q4_K_M | Cambio vs Q4_K_M |
|---|---|---:|---:|---:|---:|
| 2B | IFBench | 15,3K | 14,7K | 4,5K | -69% |
| 2B | GSM8K | 9,0K | 10,3K | 3,5K | -66% |
| 4B | IFBench | 10,8K | 11,7K | 7,2K | -39% |
| 4B | GSM8K | 3,7K | 4,3K | 3,6K | -15% |
| 9B | IFBench | 8,6K | 8,8K | 6,1K | -30% |
| 9B | GSM8K | 2,9K | 3,3K | 2,6K | -23% |

Metodologia: "finishes" y GSM8K usan 100 prompts en el 2B y el 4B y 32 en el 9B; MMLU usa 1600 preguntas con el pensamiento desactivado. Las respuestas que no terminan se contabilizan como 16K tokens. Datasets: allenai/IFBench_test, openai/gsm8k y CohereLabs/Global-MMLU-Lite.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para el 2B Q4_K_M, 3-3,5 GB para el 4B y 6-7 GB para el 9B, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con suficiente VRAM; el 2B y el 4B caben en RTX 3060 (12 GB) o superiores; el 9B requiere 8 GB o mas, por lo que encaja en RTX 4060 Ti 16 GB, RTX 4070/4080/4090 o superiores. Para despliegues en servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, las tres variantes en Q4_K_M.
- Opciones de despliegue: llama.cpp (build que soporte Qwen3.5, commit `c212d25ad`), `llama-server` con `--jinja`; tambien es compatible con cualquier frontend que consuma GGUF a traves de llama.cpp (Ollama, LM Studio, etc., siempre que soporten la arquitectura Qwen3.5).
- Latencia y throughput: no disponibles; la model card no publica mediciones de velocidad. La reduccion de tokens de razonamiento (hasta un 69% en el 2B) implica una mejora indirecta del tiempo hasta la respuesta final.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MMLU | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Qwen3.5-2B loop edit | 1,94B | no disponible | 81% | 58,1% | MIT (edicion) / Apache 2.0 (base) | GGUF Q4_K_M |
| Qwen3.5-2B original Q4_K_M | 1,94B | no disponible | 40% | 58,3% | Apache 2.0 | GGUF Q4_K_M |
| Qwen3.5-4B loop edit | no disponible | no disponible | 88% | 70,4% | MIT (edicion) / Apache 2.0 (base) | GGUF Q4_K_M |
| Qwen3.5-9B loop edit | no disponible | no disponible | 81% | 74,5% | MIT (edicion) / Apache 2.0 (base) | GGUF Q4_K_M |
| Qwen3.5-0.8B-Astra-WeightEdit (Coletti) | 0,8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es contra los pesos originales de Qwen3.5 en la misma cuantizacion: la edicion mejora GSM8K entre 4 y 41 puntos porcentuales segun tamano y eleva la tasa de finalizacion hasta el 99-100%, con una perdida de MMLU de 0,1-0,2 puntos. No se dispone de datos publicados de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion solo se ha validado en el modo pensamiento; el comportamiento fuera de ese modo o con otras plantillas de prompt no esta documentado.
- La tasa de finalizacion no llega al 100% en el 2B (99%) y el 4B (88%), por lo que persisten respuestas truncadas en una fraccion de casos.
- La longitud del razonamiento se reduce de forma agresiva en el 2B (-66% a -69%), lo que puede eliminar pasos intermedios utiles en tareas que requieren cadenas largas.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion inherente al modelo base, no corregido por la edicion; la intervencion no mejora el conocimiento factual (MMLU se mantiene practicamente igual).
- La licencia MIT cubre la edicion y el script, pero los pesos derivados heredan las obligaciones de la licencia Apache 2.0 de Qwen3.5; conviene revisar ambas antes de uso comercial.
- Solo se publica la cuantizacion Q4_K_M; otras cuantizaciones requieren ejecutar `loop-edit.py` con una build concreta de llama.cpp (commit `c212d25ad`), lo que introduce dependencia de version.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Los benchmarks se basan en tamanos de muestra reducidos (32 prompts en el 9B para finishes y GSM8K), por lo que los intervalos de confianza son amplios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leok7v/Qwen3.5-loop-edit
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Edicion previa de referencia (Qwen3.5-0.8B-Astra-WeightEdit): https://huggingface.co/JonathanColetti/Qwen3.5-0.8B-Astra-WeightEdit
- Blog "Sparks of Weight-Space Programming": https://rikiyat.github.io/blog/weight-space-programming/
- Paper Tree-Ising: https://arxiv.org/abs/2611.14210
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset IFBench: https://huggingface.co/datasets/allenai/IFBench_test
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Global-MMLU-Lite: https://huggingface.co/datasets/CohereLabs/Global-MMLU-Lite
- Sitio del autor: https://leok7v.github.io/
