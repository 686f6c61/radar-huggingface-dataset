# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-nophi es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del programa semsimula, una línea de trabajo que explora modelos de lenguaje conservativos (energy-based) inspirados en mecánica lagrangiana en lugar de la atención transformer convencional. Este checkpoint concreto, denominado VF0 en la nomenclatura del autor, es la celda del factorial "entrenado sin fuerza de pares": no emplea red de score, ni enrutamiento top-k, ni potencial de pares; los tokens solo interactúan entre sí a través de cinco canales de contexto ξ enrutados por contenido. Forma parte de la generación 3 del estudio escalera (ladder study) y sirve para cuantificar el valor de la fuerza de pares frente al paso de modo rígido (split stiff-mode step).

El modelo tiene 76.434.307 parámetros y fue entrenado desde cero sobre OpenWebText con un presupuesto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico al del resto de modelos de la tabla comparativa del autor. Su relevancia es metodológica: es un experimento preregistrado que mide, con un diseño controlado de una semilla por celda, cuánto aporta el mecanismo de interacción de pares cuando se compara con variantes que sí lo incluyen (F3.1, SR2, SR2-NP) y con un brazo GPT-2 emparejado en parámetros.

No es un modelo de propósito general ni compite en calidad con transformers estándar: su perplexity de validación asentada es 61,06 frente a 49,81 del brazo GPT-2 emparejado (1,226× peor). Su interés reside en el estudio de ablación de mecanismos y en la arquitectura no-transformer, sin atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, sin atención; modelo de lenguaje conservativo (scalar potential) con dinámica tipo lagrangiana, cinco canales de contexto ξ enrutados por contenido, integrador BAOAB y paso de modo rígido "split"; sin fuerza de pares (VF0) |
| Parametros totales | 76.434.307 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado y evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch; el repo no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); tamaño del repo 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura es deliberadamente no convencional: prescinde de la atención y del transformer. El modelo se formula como un sistema conservativo con un potencial escalar y dinámica lagrangiana, integrada mediante el esquema BAOAB (integrador de dinámica molecular) con un paso de modo rígido de tipo split. La interacción entre tokens no se realiza mediante atención ni mediante un potencial de pares: cada token recibe información de los demás únicamente a través de cinco canales de contexto ξ enrutados por contenido (multi-channel ξ). Esta variante VF0 elimina además la red de score y el enrutamiento top-k asociados a la fuerza de pares, de modo que es la celda "sin fuerza de pares" del factorial 2×2 que cruza el paso de modo rígido (split frente a flujo amortiguado exacto) con la presencia o ausencia de fuerza de pares.

El entrenamiento se realizó desde cero sobre OpenWebText, con el mismo corpus, tokenizador, horario, lotes y semilla que F3.1, y un presupuesto exacto de 532.480.000 tokens. El autor documenta salud del entrenamiento: sin disparos de watchdog ni picos, con norma de gradiente global superior a 1,0 en 5 de 650 pasos registrados (todos entre los pasos 20.500 y 22.650, máximo 1,36), 0,81 s por paso incluyendo evaluaciones en una GPU de 102 GB, y pico de memoria de entrenamiento de 14,8 GB (18,9 GB con evaluación). El experimento está preregistrado (llamadas VF-a, VN1 y VN2 confirmadas antes de la ejecución), con una única semilla por celda, lo que limita la potencia estadística de las conclusiones.

## Capacidades

- Generación de texto en inglés: modelo de lenguaje autorregresivo entrenado sobre OpenWebText, orientado a investigación más que a uso productivo.
- Modelado de lenguaje a nivel de token con contexto de bloque de 512 tokens.
- Interacción entre tokens mediante cinco canales de contexto ξ enrutados por contenido, sin atención.
- Integración de dinámica conservativa con esquema BAOAB y paso de modo rígido split.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- Sin capacidades multimodales: no hay visión, audio ni modo thinking.
- Multilingüismo limitado al inglés.

## Casos de uso

- Estudio de ablación de mecanismos: comparar la perplexity asentada de este modelo (61,06) con F3.1 (57,76), SR2 (58,32) y SR2-NP (58,51) para aislar el valor de la fuerza de pares bajo distintos pasos de modo rígido.
- Investigación en arquitecturas no-transformer: servir como referencia reproducible de un modelo sin atención con dinámica lagrangiana, útil para quienes exploran alternativas al transformer en entornos académicos.
- Reproducción de experimentos preregistrados: el checkpoint permite verificar las llamadas VF-a, VN1 y VN2 y el análisis de interacción de 0,052 nats entre el paso de modo rígido y la fuerza de pares.
- Docencia y divulgación: ejemplo didáctico de modelo de lenguaje conservativo (energy-based) con integrador BAOAB y potencial escalar, adecuado para cursos de arquitecturas alternativas.
- Benchmarking de eficiencia: con 0,81 s por paso y 14,8 GB de pico en entrenamiento en una GPU de 102 GB, sirve para comparar costes de entrenamiento de esquemas conservativos frente a transformers emparejados.
- Generación de texto exploratoria en inglés: con 76 millones de parámetros y perplexity de 61,06, puede usarse para estudiar el comportamiento cualitativo de la dinámica conservativa en muestras cortas, no para producción.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Modelo | Paso de modo rígido | Fuerza de pares | Parámetros | PPL asentada (OpenWebText, bloque 512) | Frente a GPT-2 emparejado |
|---|---|---:|---:|---:|---:|
| Este modelo (VF0) | split | ninguna | 76.434.307 | 61,06 | 1,226× |
| F3.1 | split | entrenada | 76.572.110 | 57,76 | 1,160× |
| SR2 | flujo amortiguado exacto | entrenada | 76.572.110 | 58,32 | 1,171× |
| SR2-NP | flujo amortiguado exacto | ninguna | 76.434.307 | 58,51 | 1,175× |
| gpt2-matched | — | — | — | 49,81 | 1,000× |

La PPL asentada es la media de las tres últimas evaluaciones cada 500 pasos en bloque 512 (61,01; 61,10; 61,08). El mejor valor puntual fue 59,23 en el paso 31.000, una evaluación aislada. El autor estima un error estándar de la diferencia de medias asentadas cercano a 0,012 nats y un margen de unas dos desviaciones para la llamada VF-a. El valor de la fuerza de pares en este modelo es de 0,056 nats (frente a 0,282 nats de dependencia al desactivarla en F3.1 ya entrenado). No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,4 millones de parámetros en fp32 los pesos ocupan aproximadamente 0,3 GB, y en fp16 unos 0,15 GB, más el coste del estado de la dinámica y los canales ξ.
- GPU recomendadas: el autor reporta entrenamiento en una GPU de 102 GB (pico de 14,8 GB sin evaluación y 18,9 GB con evaluación), por lo que la inferencia cabe holgadamente en GPUs consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más, dado el tamaño del modelo y del repo (0,9 GB).
- Opciones de despliegue: el repo usa PyTorch y no documenta vLLM, llama.cpp, Ollama ni TGI; al no ser un transformer con atención, los runners estándar no son directamente aplicables. El despliegue requiere el código propio del proyecto semsimula.
- Latencia y throughput: no disponibles para inferencia; el autor solo reporta 0,81 s por paso de entrenamiento incluyendo evaluaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (VF0) | 76.434.307 | 512 (bloque de entrenamiento) | 61,06 | CC-BY-4.0 | Hugging Face |
| F3.1 | 76.572.110 | 512 | 57,76 | CC-BY-4.0 | Hugging Face |
| SR2-NP | 76.434.307 | 512 | 58,51 | CC-BY-4.0 | Hugging Face |
| gpt2-matched | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

Dentro de la misma familia, SR2-NP domina a este modelo (58,51 frente a 61,06) con el mismo número de parámetros y la misma velocidad de CPU según el autor. Frente al brazo GPT-2 emparejado en parámetros, este modelo es un 22,6% peor en perplexity. La comparación con transformers de tamaño similar fuera del estudio no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Calidad limitada: perplexity de 61,06 frente a 49,81 del GPT-2 emparejado; no es adecuado para producción ni para tareas que requieran generación fiable.
- Una sola semilla por celda: las conclusiones del estudio tienen potencia estadística limitada; el propio autor señala que la interacción entre mecanismos es la que sostiene la inferencia.
- Sin atención ni mecanismos estándar: no es compatible con tooling habitual (vLLM, llama.cpp, TGI) sin adaptación.
- Solo inglés y contexto de 512 tokens; sin soporte multilingüe ni de contexto largo documentado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al entrenarse sobre OpenWebText, hereda los sesgos del corpus web.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es de investigación y no se han documentado garantías de robustez.
- Sin benchmarks estándar (MMLU, HumanEval, GSM8G) publicados; la única métrica es la perplexity de validación.
- Modelo de nicho: su valor es experimental (ablación de la fuerza de pares), no como generador de texto de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi
- Modelo F3.1: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Modelo SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Brazo GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota VF0 (repositorio del paper): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/VF0_F31_Without_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
