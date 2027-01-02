# keeeeenw/MicroLlama2-base

## Resumen

MicroLlama2-base es un modelo de lenguaje base de 388 millones de parametros desarrollado por el usuario keeeeenw, entrenado desde cero con un backbone basado en Qwen3 y un mecanismo de memoria de estilo Engram. Es la segunda iteracion del experimento MicroLlama, cuyo objetivo es explorar hasta donde se puede llevar un modelo pequeno con hardware de consumo y un presupuesto modesto. El checkpoint publicado (`leg-0034`, paso 793.318) fue entrenado con aproximadamente 103,85 mil millones de tokens: 50,0B en GPUs NVIDIA alquiladas en la nube y 53,85B en un Apple M5 Ultra local.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y soporte en la libreria transformers mediante codigo personalizado (`custom_code`). Esta orientado exclusivamente al idioma ingles y su proposito es servir como modelo base (no instruido) para investigacion en preentrenamiento de modelos pequenos y para tareas de generacion de texto donde el coste computacional y la huella de memoria son criticos.

Su relevancia actual radica en que, con 388M de parametros y 103,85B de tokens de entrenamiento, alcanza una media de 53,74% en una suite de referencia de siete tareas, superando a TinyLlama-1.1B (52,97%) y a Liquid LFM2.5-350M-Base (53,16%) en esa misma suite, modelos con mucho mas presupuesto de parametros y tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone basado en Qwen3 y memoria de estilo Engram |
| Parametros totales | 387.963.840 (~388M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la evaluacion SmolLM2-style usa contexto de 2K) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MicroLlama V2 emplea un backbone de tipo transformer inspirado en Qwen3 combinado con un mecanismo de memoria denominado "Engram". La model card no detalla la configuracion interna de capas, dimensiones ocultas ni atencion, por lo que esos datos no estan disponibles. El modelo es un modelo base, sin fase de instruccion documentada; no se menciona RLHF ni DPO en la informacion disponible.

El entrenamiento se realizo desde cero sobre aproximadamente 103,85 mil millones de tokens. La primera fase (50,0B tokens) se ejecuto en GPUs NVIDIA alquiladas en la nube, con un gasto de 880 dolares frente a un presupuesto inicial de 500 dolares; la continuacion (53,85B tokens) se llevo a cabo en un Apple M5 Ultra local. Los datasets utilizados son FineWeb-Edu, DCLM-Edu, SmolLM-Corpus, FineMath, Dolma3 Dolmino Mix 100B, EAI Taxonomy STEM with DCLM y Wikipedia. El autor documento una evolucion de rendimiento en funcion de los tokens vistos, con evaluaciones periodicas de checkpoints (5,8B, 49,2B, 56,6B y 103,85B tokens), lo que permite trazar la curva de aprendizaje del modelo. El checkpoint seleccionado para la release final es `leg-0034` (103,85B tokens), elegido por encima de `leg-0050` (119,85B tokens).

## Capacidades

- Generacion de texto autoregresiva en ingles, en formato de modelo base.
- Razonamiento de sentido comun evaluado en HellaSwag, OpenBookQA, WinoGrande, ARC-C y ARC-E.
- Comprension lectora y respuesta a preguntas evaluadas en BoolQ, CommonsenseQA y TriviaQA.
- Razonamiento matematico basico de cinco disparos (few-shot) en GSM8K (5,76% exact-match).
- Capacidad de memoria extendida mediante el mecanismo Engram.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.
- No se documenta soporte multimodal (vision, audio) ni de codigo en la informacion disponible.

## Casos de uso

- Investigacion en preentrenamiento eficiente: el modelo sirve como referencia reproducible para estudiar curvas scaling en el rango de 300-400M de parametros con presupuestos de computo muy reducidos, dado que el autor publica checkpoints intermedios y datos de evaluacion por tokens vistos.
- Experimentos academicos de arquitectura: la combinacion Qwen3 + Engram permite evaluar el efecto de mecanismos de memoria en modelos pequenos sobre tareas de sentido comun y comprension, comparando contra las tablas ya publicadas de HellaSwag, PIQA y ARC.
- Generacion de texto en dispositivos con recursos limitados: con 388M de parametros, el modelo puede ejecutarse en Apple Silicon (el propio autor lo entreno en un M5 Ultra) y en GPUs de consumo, lo que lo hace adecuado para prototipos de generacion en local sin dependencia de la nube.
- Base para fine-tuning de dominio en ingles: al ser un modelo base con licencia Apache 2.0, puede adaptarse mediante SFT a tareas especificas como clasificacion de texto, continuacion de documentos o resumen, partiendo de una base ya entrenada sobre datos educativos (FineWeb-Edu, DCLM-Edu, FineMath, Wikipedia).
- Formacion y docencia: la disponibilidad de checkpoints intermedios, el desglose de presupuesto y los scripts de evaluacion lo convierten en material para ensenar conceptos de escalado y evaluacion de modelos de lenguaje.
- Evaluacion comparativa de modelos pequenos: la suite de siete tareas y la suite ampliada de nueve tareas (con MMLU cloze, CommonsenseQA, TriviaQA y GSM8K) permiten usar MicroLlama V2 como punto de comparacion en estudios de modelos de menos de 1B de parametros.

## Benchmarks y rendimiento

Suite de referencia de siete tareas (porcentajes de accuracy):

| Modelo | Tokens de entrenamiento | HellaSwag | OBQA | WinoGrande | ARC-C | ARC-E | BoolQ | PIQA | Media |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MicroLlama V1 (~300M) | 50B reportados | 34,30 | 30,60 | 51,54 | 23,29 | 39,06 | 53,15 | 64,58 | 42,36 |
| MicroLlama V2 (~388M) | 5,8B | 36,29 | 30,20 | 51,14 | 28,41 | 51,47 | 58,53 | 64,09 | 45,73 |
| MicroLlama V2 (~388M) | 49,2B | 43,89 | 32,40 | 53,43 | 30,12 | 54,92 | 60,31 | 67,46 | 48,93 |
| MicroLlama V2 (~388M, release de octubre) | 56,6B | 46,09 | 33,80 | 53,04 | 33,28 | 64,27 | 60,37 | 68,61 | 51,35 |
| MicroLlama V2 (~388M, `leg-0034`, release actual) | 103,85B | 49,70 | 36,00 | 54,85 | 36,86 | 66,54 | 61,53 | 70,67 | 53,74 |
| Liquid LFM2.5-350M-Base | 28T reportados | 45,15 | 36,20 | 55,25 | 40,96 | 68,81 | 58,53 | 67,19 | 53,16 |
| SmolLM2-360M | 4T reportados | 56,36 | 38,20 | 58,96 | 38,40 | 68,01 | 61,74 | 71,93 | 56,23 |
| TinyLlama-1.1B | 3T reportados | 59,20 | 36,00 | 59,12 | 30,12 | 55,25 | 57,83 | 73,29 | 52,97 |

Evaluacion ampliada estilo SmolLM2-360M (nueve tareas, 51.721 items en 10 splits, contexto de 2K):

| Tarea | V1 (50B reportados) | V2 (38,1B) | V2 (`leg-0034`, 103,85B) | Liquid (28T reportados) | SmolLM2 referencia publicada (4T) |
| --- | ---: | ---: | ---: | ---: | ---: |
| HellaSwag | 33,47 | 41,36 | 48,46 | 44,24 | 54,50 |
| ARC average | 31,18 | 42,46 | 51,70 | 54,88 | 53,00 |
| PIQA | 64,58 | 66,38 | 70,67 | 67,19 | 71,70 |
| MMLU cloze | 26,51 | 30,32 | 33,44 | 34,67 | 35,80 |
| CommonsenseQA | 30,38 | 32,19 | 35,54 | 32,27 | 38,00 |
| TriviaQA | 0,00 | 0,13 | 14,59 | 15,00 | 16,90 |
| WinoGrande | 50,12 | 48,22 | 51,70 | 51,93 | 52,50 |
| OpenBookQA | 27,00 | 34,00 | 36,00 | 33,00 | 37,40 |
| GSM8K (five-shot) | 0,45 | 1,06 | 5,76 | 23,88 | 3,20 |
| Media derivada de nueve filas | 29,30 | 32,90 | 38,65 | 39,67 | 40,33 |

En accuracy sin normalizar (`raw` `acc`), `leg-0034` alcanza 69,65% en ARC-E y 69,64% en PIQA.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,78 GB solo para pesos (387,96M x 2 bytes), mas memoria para KV cache y activaciones; el tamano del repo es de 4,7 GB, lo que sugiere pesos e histogramas/optimizador incluidos en el repositorio.
- GPU recomendadas: no hay requisitos documentados en la model card. Por tamano, el modelo cabe en cualquier GPU con al menos 1-2 GB de VRAM libre; el autor realizo entrenamiento de continuacion en un Apple M5 Ultra.
- GPU de consumo: si, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en Apple Silicon.
- Opciones de despliegue: transformers con `trust_remote_code` (la libreria esta indicada como `transformers` y los tags incluyen `custom_code`); no se documentan conversiones a GGUF ni soporte de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 7 tareas | Licencia |
| --- | ---: | --- | ---: | --- |
| MicroLlama V2 (`leg-0034`) | ~388M | no disponible | 53,74 | Apache 2.0 |
| SmolLM2-360M | 360M | no disponible en esta ficha | 56,23 | no disponible en esta ficha |
| Liquid LFM2.5-350M-Base | 350M | no disponible en esta ficha | 53,16 | no disponible en esta ficha |
| TinyLlama-1.1B | 1,1B | no disponible en esta ficha | 52,97 | no disponible en esta ficha |

MicroLlama V2 supera a TinyLlama-1.1B y a Liquid LFM2.5-350M-Base en la suite de siete tareas pese a estar entrenado con muchos menos tokens (103,85B frente a 3T y 28T reportados). SmolLM2-360M obtiene una media superior (56,23%) con 4T tokens de entrenamiento. En la suite ampliada de nueve tareas, la media de MicroLlama V2 es 38,65%, ligeramente por debajo de Liquid (39,67%) y de SmolLM2 (40,33%).

## Limitaciones y advertencias

- Es un modelo base sin instruccion: no sigue instrucciones de forma fiable y produce continuaciones de texto, no respuestas conversacionales.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El rendimiento en matematicas es muy bajo: 5,76% en GSM8K five-shot, por debajo incluso de SmolLM2-360M (3,20%) en algunos contextos pero muy lejos de Liquid (23,88%).
- Riesgo de alucinacion elevado por el tamano del modelo (388M) y la naturaleza base del checkpoint; no hay filtrado de seguridad documentado.
- La model card compara modelos de distinto tamano, datos y presupuesto de tokens; el autor advierte que las comparaciones muestran la posicion de V2 en una suite de referencia y no un estudio controlado de eficiencia.
- La longitud de contexto maxima no esta documentada; las evaluaciones SmolLM2-style usan 2K de contexto.
- Requiere codigo personalizado (`custom_code`) para cargar el modelo en transformers, lo que implica confiar en el codigo del repositorio.
- Licencia Apache 2.0, que permite uso comercial con atribucion y cumplimiento de los terminos de la licencia.
- No se documentan cuantizaciones ni soporte en motores de inferencia de alto rendimiento (vLLM, llama.cpp), lo que limita su despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keeeeenw/MicroLlama2-base
- MicroLlama V1 en Hugging Face: https://huggingface.co/keeeeenw/MicroLlama
- Resultados publicados de TinyLlama (3T): https://github.com/jzhang38/TinyLlama/blob/8650c0daa0e9100fe38aad0ab7a91bd3234ae320/EVAL.md
- Datasets de entrenamiento:
  - HuggingFaceFW/fineweb-edu
  - HuggingFaceTB/dclm-edu
  - HuggingFaceTB/smollm-corpus
  - HuggingFaceTB/finemath
  - allenai/dolma3_dolmino_mix-100B-1125
  - EssentialAI/eai-taxonomy-stem-w-dclm
  - wikimedia/wikipedia
