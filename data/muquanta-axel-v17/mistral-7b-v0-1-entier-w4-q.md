# muquanta-axel-v17/Mistral-7B-v0.1-entier-W4-Q

## Resumen
Mistral-7B-v0.1-entier-W4-Q es una cuantizacion entera de 4 bits del modelo base Mistral-7B-v0.1 de Mistral AI, publicada por el usuario muquanta-axel-v17. Su particularidad no es solo el formato de pesos, sino que la inferencia se ejecuta integramente con aritmetica entera, desde los embeddings de tokens hasta la seleccion del siguiente token, lo que permite que las 32 capas del modelo quepan en una GPU de portatil de 6 GB.

El paquete incluye pesos y un programa compilado (`w4q`) que ocupa aproximadamente 4,9 GB en disco, frente a los 4,7 GB de memoria en GPU pico reportados en una RTX 4050 Laptop. La generacion es determinista: el mismo prompt produce siempre el mismo texto en todas las GPUs probadas, con decodificacion greedy y una sola secuencia a la vez.

Es relevante ahora porque combina una ventana de contexto nativa de 8.192 tokens con un consumo de memoria muy bajo para un modelo de 7.000 millones de parametros, orientado a entornos restringidos, pruebas de reproducibilidad y despliegues en hardware de consumo. No obstante, es un modelo base, no un asistente, y la licencia del programa es no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B-v0.1) con inferencia en aritmetica entera |
| Parametros totales | 7.241 millones (modelo base); 4.205.794.289 parametros segun metadatos del Hub |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | 8.192 tokens nativos en Mistral-7B-v0.1; la aplicacion `w4q` limita a 4.096 tokens |
| Tipos de cuantizacion | Int4 (W4-Q, pesos 4-bit enteros); tag de 8-bit asociado al runtime |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 para pesos; apache-2.0-weights-noncommercial-program para el programa (no comercial) |
| Formato de pesos | safetensors; el programa compilado se distribuye como wheel manylinux (`w4q-0.1.0-cp312-cp312-manylinux_2_34_x86_64.whl`) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion de Mistral-7B-v0.1, un transformer denso decoder-only con 32 capas, 8 cabezas de atencion por cabeza de consulta (GQA), atencion con ventana deslizante y 7.241 millones de parametros. No se ha reentrenado: es un modelo base que continua texto y carece de ajuste por instrucciones o preferencias (no se reporta RLHF ni DPO).

La innovacion tecnica reside en la implementacion de inferencia, no en el entrenamiento. El programa `w4q` opera completamente con aritmetica entera, incluidos los embeddings de entrada y la seleccion de token de salida, con pesos cuantizados a 4 bits. Emplea decodificacion greedy determinista, lo que garantiza salidas idénticas entre ejecuciones y GPUs. Si la memoria de GPU escasea, el programa mueve automaticamente algunas capas a memoria del sistema, a costa de una velocidad mucho menor. El modelo base fue entrenado con una composicion de datos no detallada en la informacion disponible.

## Capacidades
- Generacion de texto en ingles mediante continuacion de prompt (modelo base, no sigue instrucciones).
- Razonamiento y generacion de codigo limitados por su condicion de modelo base sin ajuste conversacional.
- No soporte de tool calling ni function calling.
- No soporte de agentes ni razonamiento multi-paso de forma nativa.
- Multilingue limitado al ingles (etiqueta de idioma: en).
- Capacidad especial: inferencia determinista con aritmetica entera, reproducible bit a bit en todas las GPUs probadas.
- No soporte de vision ni audio.

## Casos de uso
- Pruebas de reproducibilidad en investigacion: al ser determinista, permite verificar bit a bit que diferentes implementaciones o GPUs producen la misma salida, util para validar portes o nuevos kernels.
- Despliegue en hardware de consumo: cabe en una RTX 4050 Laptop de 6 GB con 4,94 GB pico, lo que permite experimentar con un LLM de 7B en portatiles sin infraestructura de datacenter.
- Generacion de texto offline en entornos aislados: el paquete incluye pesos y programa instalables con un comando, adecuado para entornos con conectividad limitada o sin acceso a Internet.
- Evaluacion de cuantizaciones int4: sirve como referencia para medir el impacto de la aritmetica entera frente a float16/int8 en calidad y velocidad, comparandolo con el modelo original y con W4 v1.2.
- Prototipos de investigacion sobre modelos base: permite estudiar comportamiento de continuacion de texto, sesgos y distribucion de probabilidades sin depender de un framework de inferencia completo.
- Docencia y demostraciones: su instalacion sencilla (venv y wheel) y su bajo requisito de memoria lo hacen apropiado para talleres sobre cuantizacion e inferencia en GPU.
- Benchmarking de throughput: la aplicacion `w4q bench` mide velocidad y memoria de forma estandarizada en distintas GPUs, util para estudios comparativos de hardware.

## Benchmarks y rendimiento
La model card solo ofrece mediciones de velocidad y memoria de la aplicacion `w4q bench` (decodificacion greedy, una secuencia, 64 tokens nuevos, mediana de 3 ejecuciones, contexto de 2.048 tokens). No se publican resultados de calidad (MMLU, HumanEval, GSM8K, etc.).

| GPU | Prompt (tokens) | Lectura del prompt | Tokens nuevos/s | Memoria pico asignada |
|---|---|---|---|---|
| RTX 4050 Laptop 6 GB | 16 | 0,19 s | 31,4 | 4,94 GB |
| RTX 4050 Laptop 6 GB | 1.500 | 2,49 s | 29,0 | 4,94 GB |
| L4 24 GB | 16 | 0,20 s | 40,3 | 5,29 GB |
| L4 24 GB | 1.500 | 1,41 s | 37,8 | 5,29 GB |
| A10G 24 GB | 16 | 0,19 s | 58,2 | 5,29 GB |
| A10G 24 GB | 1.500 | 1,13 s | 55,2 | 5,29 GB |
| A100 40 GB | 16 | 0,24 s | 79,4 | 5,29 GB |
| A100 40 GB | 1.500 | 0,75 s | 75,0 | 5,29 GB |
| A100 80 GB | 16 | 0,25 s | 82,8 | 5,29 GB |
| A100 80 GB | 1.500 | 0,74 s | 78,1 | 5,29 GB |
| RTX PRO 6000 Blackwell 96 GB | 16 | 0,07 s | 104,1 | 5,29 GB |
| RTX PRO 6000 Blackwell 96 GB | 1.500 | 0,36 s | 100,6 | 5,29 GB |

## Requisitos de hardware
- VRAM para inferencia: aproximadamente 4,94 GB pico en una RTX 4050 Laptop con contexto de 2.048 tokens; 5,29 GB en GPUs de 24 GB o mas. Los pesos ocupan 4,88 GB y el contexto de 2.048 tokens, 0,13 GB.
- GPUs recomendadas: L4, A10G, A100 40 GB/80 GB y RTX PRO 6000 Blackwell Server Edition estan probadas. Las RTX 30/40/50 estan incluidas pero no probadas.
- Cabe en GPU de consumo: si, en una RTX 4050 Laptop de 6 GB, con la tabla de embeddings de tokens (0,13 GB) en memoria del sistema. No se han probado tarjetas fisicas de 4 GB ni de 8 GB.
- GPUs no soportadas: H100, T4, tarjetas GTX, AMD, Intel y Apple.
- Sistemas operativos: Linux x86-64 o Windows con WSL 2, Python 3.12 y unos 11 GB de disco libre (5,4 GB para PyTorch y librerias, 4,9 GB para pesos).
- Despliegue: el runtime propio `w4q` (comandos `check`, `run`, `bench`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI. El campo `inference: false` de los metadatos del Hub sugiere que no esta integrado en las infraestructuras de inferencia estandar de Hugging Face.
- Latencia y throughput: de 29 a 31 tokens/s en RTX 4050 Laptop, 37,8-40,3 en L4, 55,2-58,2 en A10G, 75-79,4 en A100 40 GB, 78,1-82,8 en A100 80 GB y 100,6-104,1 en RTX PRO 6000 Blackwell. Si se desborda a memoria del sistema, la generacion es mucho mas lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| W4-Q (este) | 7B totales, int4 | 8.192 nativos (4.096 en `w4q`) | 30-104 tokens/s segun GPU; calidad no publicada | Pesos Apache-2.0; programa no comercial | Hub HF; runtime propio |
| W4 v1.2 (mismo autor) | 7B totales, int4 | 4.096 | Igual velocidad que W4-Q (38,1 tokens/s en L4) | Programa Apache 2.0 | Hub HF; codigo abierto |
| Mistral-7B-v0.1 (base) | 7,241B | 8.192 | Sin datos de velocidad publicados aqui | Apache 2.0 | Hub HF; amplio ecosistema |
| Otras cuantizaciones int4 de Mistral-7B | 7B | Segun runtime | No disponible | Variable | Hub HF |

La ventaja de W4-Q frente a W4 v1.2 es el menor uso de GPU (7,9 GB frente a 5,4 GB leyendo 4.096 tokens), su instalacion en un comando y la gestion automatica de desbordamiento a memoria del sistema. Su desventaja es que el programa es compilado y no comercial, mientras que W4 v1.2 ofrece codigo fuente Apache 2.0.

## Limitaciones y advertencias
- Es un modelo base, no un asistente: no sigue instrucciones ni mantiene formato conversacional; se limita a continuar texto.
- Solo ingles: la etiqueta de idioma es `en`; el rendimiento en otros idiomas no esta documentado y previsiblemente sera pobre.
- Riesgo de alucinacion: al ser un modelo base de 7B sin ajuste, puede generar texto plausible pero incorrecto; no hay datos de evaluacion de calidad.
- Restricciones de licencia: los pesos son Apache-2.0, pero el programa `w4q` se distribuye bajo una licencia no comercial (`apache-2.0-weights-noncommercial-program`). Para uso comercial con codigo abierto se recomienda W4 v1.2.
- Determinismo y throughput medidos solo con decodificacion greedy y una secuencia; el comportamiento con sampling, batching o contexto cercano a 4.096 tokens no esta documentado.
- Compatibilidad limitada: no soporta H100, T4, GTX, AMD, Intel ni Apple; requiere Linux x86-64 o Windows con WSL 2 y Python 3.12.
- Si la memoria de GPU escasea, el desbordamiento a memoria del sistema degrada drasticamente la velocidad.
- El contexto utilizable por el runtime es de 4.096 tokens, la mitad de los 8.192 nativos del modelo base.
- Repositorio sin descargas ni likes en el momento de la consulta; no es un despliegue con soporte comunitario probado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/muquanta-axel-v17/Mistral-7B-v0.1-entier-W4-Q
- Modelo W4 v1.2: https://huggingface.co/muquanta-axel-v17/Mistral-7B-v0.1-entier-W4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Licencia del programa: https://huggingface.co/muquanta-axel-v17/Mistral-7B-v0.1-entier-W4-Q/blob/main/LICENSE-PROGRAM.md
- Notebook de Colab: https://huggingface.co/muquanta-axel-v17/Mistral-7B-v0.1-entier-W4-Q/blob/main/notebook.ipynb
- Paquete de demostracion para Windows: https://huggingface.co/muquanta-axel-v17/Mistral-7B-v0.1-entier-W4-Q/resolve/main/W4-Q-Windows-Demo-Kit.zip
