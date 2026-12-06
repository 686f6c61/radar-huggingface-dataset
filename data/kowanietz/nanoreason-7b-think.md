# kowanietz/NanoReason-7B-Think

## Resumen

NanoReason-7B-Think es un checkpoint de investigacion en aprendizaje por refuerzo con recompensas verificables (RLVR) desarrollado por el usuario independiente kowanietz, construido sobre la familia OLMo 3 7B de Ai2. Se obtiene mediante un ajuste fino en cadena: partiendo de OLMo 3 7B, se aplica un SFT, una etapa de refinamiento (SFT-Refined) y finalmente esta etapa de RL con Dr. GRPO sobre recompensas verificables de matematicas y seguimiento de instrucciones. El modelo tiene 7.298.011.136 parametros y esta disenado para generar razonamiento explicito en ingles antes de responder.

Su relevancia radica en que documenta de forma reproducible el efecto del post-entrenamiento sobre un modelo base de 7B: frente al modelo base, la puntuacion en GPQA Main pasa de 28,79 a 41,74, MATH-500 de 63,00 a 91,00 y AIME 2024 de 12,08 a 45,31. Ademas, el autor publica el coste de inferencia en tokens generados por etapa, mostrando que esta version reduce la longitud media de respuesta respecto a la etapa Refined manteniendo puntuaciones casi identicas. Es, por tanto, un punto de referencia util para estudiar RLVR con presupuesto limitado (un nodo de 4 GPU A100 40 GB).

La arquitectura subyacente es la de OLMo 3 7B (transformer denso, no MoE), con tokenizer y plantilla de chat heredados de OLMo 3 Think-SFT. La licencia es Apache 2.0, lo que permite uso comercial, aunque el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (OLMo 3 7B de Ai2) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (empleada en evaluacion); longitud nativa de OLMo 3 no confirmada en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 14,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 7B parametros heredado de OLMo 3 7B, con los pesos preentrenados de Ai2 y el tokenizer y la plantilla de chat de OLMo 3 Think-SFT. La etapa descrita en esta ficha es un RLVR con Dr. GRPO (una variante de GRPO sin normalizacion por desviacion tipica ni sesgo de longitud) implementado con la libreria TRL. El dataset de entrenamiento es allenai/Dolci-Think-RL-7B, del que se usan 512 prompts: 265 de matematicas y 247 de seguimiento de instrucciones. Se generan cuatro completions por prompt (2.048 rollouts en total), con un limite de 16.384 tokens por completion, learning rate de 1e-6 y 512 pasos de optimizador.

El entrenamiento completo de esta etapa consumio aproximadamente 69 GPU-horas en un unico nodo de 4 GPU NVIDIA A100 de 40 GB, con un acumulado de 210 GPU-horas para toda la cadena de post-entrenamiento. El autor realizo una auditoria del pool de datos de SFT que no encontro coincidencias exactas normalizadas con prompts de benchmark en 100.000 ejemplos (104.528 turnos de usuario), y aplico comprobaciones de exclusion de benchmarks en el RLVR; no obstante, se advierte que las comprobaciones de coincidencia exacta no descartan parafrasis ni solapamiento con el preentrenamiento. El modelo genera razonamiento explicito mediante etiquetas think antes de la respuesta final.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat multi-turno.
- Razonamiento explicito paso a paso mediante etiquetas think antes de la respuesta.
- Razonamiento matematico de competicion: MATH-500 (91,00) y AIME 2024/2025 (45,31 y 33,33 de pass@1).
- Razonamiento cientifico de nivel graduado: GPQA Main con 41,74 de exact match.
- Razonamiento multi-paso general: BBH con 69,19 de micro exact match.
- Seguimiento de instrucciones: IFEval con 72,64 de precision laxa a nivel de prompt.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas de forma especifica; el razonamiento multi-paso se limita a lo medido en BBH.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo de razonamiento (think), sin vision ni audio.

## Casos de uso

- Investigacion en RLVR: reproducir o extender el pipeline Dr. GRPO sobre OLMo 3 con un presupuesto de un solo nodo; el repositorio incluye configuraciones y resultados de evaluacion para comparar etapas.
- Tutoria de matematicas de nivel preuniversitario: el modelo resuelve problemas de MATH-500 y AIME con razonamiento visible, lo que permite mostrar el desarrollo al estudiante y auditar el paso a paso.
- Generacion de soluciones matematicas con traza de razonamiento: util en pipelines que necesitan verificar el procedimiento y no solo la respuesta final, gracias a las etiquetas think.
- Evaluacion comparativa de post-entrenamiento: usar los checkpoints SFT, SFT-Refined y Think como linea base para medir el efecto de RL frente a SFT en tareas de razonamiento.
- Asistentes de resolucion de problemas cientificos: con 41,74 en GPQA Main, es adecuado para prototipos de preguntas de nivel graduado en fisica, quimica y biologia, siempre con verificacion humana.
- Seguimiento de instrucciones en tareas controladas: con 72,64 en IFEval, sirve para prototipos de generacion de texto con restricciones de formato y contenido en ingles.
- Generacion de datos sinteticos de razonamiento: producir cadenas de pensamiento en ingles para destilar o aumentar datasets de entrenamiento, dado su coste de inferencia reducido frente a la etapa Refined.

## Benchmarks y rendimiento

Resultados publicados por el autor (porcentajes; evaluados con OLMES/vLLM en BF16 y contexto de 32.768 tokens):

| Benchmark | Base | SFT | Refined | Think |
|---|---:|---:|---:|---:|
| GPQA Main | 28,79 | 32,37 | 42,63 | 41,74 |
| MATH-500 | 63,00 | 88,40 | 91,00 | 91,00 |
| AIME 2024 | 12,08 | 30,21 | 45,83 | 45,31 |
| AIME 2025 | 14,17 | 26,35 | 33,33 | 33,33 |
| BBH | no disponible | 60,34 | 67,61 | 69,19 |
| IFEval | 34,57 | 63,77 | 72,64 | 72,64 |

Detalles de evaluacion: GPQA Main con exact match sobre 448 preguntas; MATH-500 con exact match flexible; AIME con media de pass@1 (30 problemas por ano, 32 muestras cada uno); BBH con micro exact match; IFEval con precision laxa a nivel de prompt. La puntuacion BBH del modelo base no se completo. La comparacion con Base usa el tokenizer y la plantilla de chat de Think-SFT. El autor senala que Think genera menos tokens medios que Refined en los seis benchmarks, con descensos pequenos en GPQA Main y AIME 2024.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 14,6 GB solo para pesos, mas cache KV y overhead; presupuesto practico de 18-24 GB segun longitud de contexto.
- Cuantizacion: no se publican pesos cuantizados en el repo; al ser un transformer denso estandar de 7B, es convertible a GGUF/AWQ/GPTQ con herramientas habituales, aunque no esta verificado por el autor.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para evaluacion a contexto completo de 32.768 tokens; una RTX 4090 (24 GB) puede alojar los pesos en BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) y en GPUs de 16 GB si se cuantiza, aunque esto ultimo no esta documentado.
- Opciones de despliegue: transformers >= 5.19.0 con accelerate (ruta oficial documentada); vLLM y OLMES se usaron para la evaluacion; llama.cpp/Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El autor advierte que los recuentos de tokens generados no son medidas directas de latencia ni de energia.
- Entrenamiento: 4 GPU A100 40 GB en un solo nodo, 69 GPU-horas para esta etapa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AIME 2024 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NanoReason-7B-Think | 7,3B | 32.768 (evaluacion) | 91,00 | 45,31 | Apache 2.0 | Hugging Face |
| NanoReason-7B-SFT-Refined (etapa previa) | 7,3B | 32.768 (evaluacion) | 91,00 | 45,83 | Apache 2.0 | Hugging Face |
| OLMo 3 7B (base) | 7B aprox. | no disponible | 63,00 | 12,08 | no disponible en la informacion | Hugging Face (allenai) |

La comparacion con modelos de otros desarrolladores del mismo tamano (por ejemplo, variantes de 7-8B orientadas a razonamiento) no esta disponible en la informacion proporcionada; no se aportan cifras para evitar datos no verificados.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta evaluado.
- Es un checkpoint de investigacion: el autor no lo presenta como modelo listo para produccion.
- Riesgo de alucinacion inherente a un modelo de 7B; las respuestas de razonamiento pueden contener pasos plausibles pero incorrectos.
- Sesgos: no se documenta ninguna evaluacion de sesgos, toxicidad o seguridad.
- El ajuste RL se hizo con solo 512 prompts, lo que puede limitar la generalizacion del comportamiento aprendido.
- La auditoria de contaminacion se basa en coincidencias exactas normalizadas; no descarta parafrasis ni solapamiento con el preentrenamiento.
- La longitud de contexto nativa de OLMo 3 no se confirma en la informacion; los 32.768 tokens corresponden a la configuracion de evaluacion.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor declara no estar afiliado a Ai2; conviene revisar el NOTICE del repositorio antes de redistribuir.
- No se publican pesos cuantizados ni resultados de despliegue en vLLM/llama.cpp mas alla de la evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kowanietz/NanoReason-7B-Think
- Repositorio de codigo y resultados: https://github.com/kowanietz/nanoreason
- Resultados y ajustes de evaluacion: https://github.com/kowanietz/nanoreason/tree/main/results
- Configuracion de entrenamiento RLVR: https://github.com/kowanietz/nanoreason/blob/main/configs/rlvr/mixed-512-16k.yaml
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Think-RL-7B
- Modelo base preentrenado: https://huggingface.co/allenai/Olmo-3-1025-7B
- Tokenizer y plantilla de chat: https://huggingface.co/allenai/Olmo-3-7B-Think-SFT
- Etapa SFT: https://huggingface.co/kowanietz/NanoReason-7B-SFT
- Etapa SFT-Refined: https://huggingface.co/kowanietz/NanoReason-7B-SFT-Refined
- Licencia: https://huggingface.co/kowanietz/NanoReason-7B-Think/blob/main/LICENSE
- NOTICE: https://huggingface.co/kowanietz/NanoReason-7B-Think/blob/main/NOTICE
- Centro de supercomputacion de Julich (JSC): https://www.fz-juelich.de/en/jsc
- Instituto John von Neumann de Computacion (NIC): https://www.john-von-neumann-institut.de/
