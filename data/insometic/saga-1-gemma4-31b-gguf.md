# Insometic/Saga-1-Gemma4-31B-GGUF

## Resumen

Saga-1 (Lexicon Saga 1) es una cuantización GGUF del modelo google/gemma-4-31B, desarrollada por Insometic Research, que aplica una técnica propia denominada "Super-Scale Healing" para reducir el impacto de la cuantización agresiva IQ2_XS. El resultado es un modelo de 31B parámetros (30.697.345.596 exactos) comprimido a 9,53 GB en formato GGUF, lo que permite ejecutarlo en GPUs de consumo con 12 GB de VRAM manteniendo una ventana de contexto de 16K tokens.

El problema que resuelve es la pérdida de calidad asociada a cuantizaciones de muy baja precisión (2,48 bits por peso). Según la model card, la versión "sanada" reduce la divergencia KL frente a BF16 en un 13,9% respecto al IQ2_XS estándar con imatrix, y mejora la precisión en tareas de razonamiento matemático y seguimiento de instrucciones. Es relevante para desarrolladores que quieren desplegar un modelo de razonamiento de tamaño medio-alto en hardware limitado sin renunciar por completo a la calidad.

El modelo conserva el pipeline de text-generation, soporta etiquetas think (modo de razonamiento), y está etiquetado como compatible con llama.cpp, LM Studio y Ollama. La licencia es Apache 2.0 y los idiomas declarados son inglés, alemán, francés, español y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, según modelo base) |
| Parametros totales | 30.697.345.596 (31B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 16K tokens verificados en 12 GB VRAM con Flash Attention |
| Tipos de cuantizacion | IQ2_XS con imatrix y Super-Scale Healing (2,48 BPW); repo GGUF de 9,5 GB |
| Idiomas soportados | en, de, fr, es, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a google/gemma-4-31B, un transformer decoder-only del que no se detallan en la información disponible el número de capas, dimensión oculta ni composición exacta del dataset de entrenamiento original. Lo relevante de esta ficha es el proceso de cuantización: Insometic aplica una técnica de "Super-Scale Healing" sobre una cuantización IQ2_XS con imatrix, que actúa a nivel de bloque sobre las escalas de los tensores para compensar el error introducido por la precisión de 2,48 bits por peso. Según la model card, el proceso mantiene compatibilidad nativa con llama.cpp sin kernels personalizados ni sobrecarga de formato (0 bytes de overhead).

El autor reporta métricas de fidelidad frente a un ancla BF16: la perplejidad en WikiText-2 baja de 33,83 (IQ2_XS estándar) a 31,18 (Saga-1), y la divergencia KL media de 0,691 a 0,595. En GSM8K, la perplejidad pasa de 4,158 a 3,683. No se dispone de información sobre el proceso de RLHF, DPO o la composición del dataset de entrenamiento del modelo base en los datos proporcionados.

## Capacidades

- Generación de texto conversacional con formato de chat Gemma-4-IT (turnos de usuario y modelo).
- Razonamiento y modo "thinking" mediante etiquetas think, con bloque de pensamiento separado de la respuesta final.
- Razonamiento matemático: evaluación en MATH-500 con 87% de precisión bruta y 90% ajustada por formato.
- Seguimiento de instrucciones: 85,0% de precisión estricta y 88,7% laxa en IFEval (541 prompts).
- Capacidades multilingües declaradas: inglés, alemán, francés y español.
- Compatibilidad con tool calling: no confirmada explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en llama.cpp, LM Studio y Ollama.

## Casos de uso

- Razonamiento matemático en local: el modelo obtiene un 87% bruto en MATH-500 (primeras 100 preguntas), lo que lo hace adecuado para resolver problemas de competición o asistencia en cálculo simbólico en una estación de trabajo con 12 GB de VRAM.
- Asistente conversacional con contexto largo: con 16K tokens de ventana verificados en 12 GB, puede gestionar conversaciones multi-turno o documentos extensos sin truncar el historial.
- Despliegue en GPU de consumo: al caber en 12 GB (por ejemplo, RTX 4070, RTX 5070, RTX 3060 de 12 GB), permite prototipar y ejecutar un modelo de 31B en hardware asequible sin servidores dedicados.
- Generación de código y tareas de instrucción: el 85% estricto en IFEval indica que sigue instrucciones de formato y restricciones, útil para pipelines de generación de código con requisitos de estilo.
- Evaluación e investigación de cuantización: sirve como caso de estudio reproducible de técnicas de "healing" sobre IQ2_XS, con métricas de KLD y perplejidad publicadas frente a BF16.
- Procesamiento multilingüe ligero: para tareas en inglés, alemán, francés y español donde no se requiera un modelo mayor, con la ventaja de ejecutarse en local y con licencia Apache 2.0.
- Educación y experimentación: estudiantes e investigadores pueden ejecutar un modelo de razonamiento de 31B en un portátil con GPU de 12 GB usando llama.cpp u Ollama.

## Benchmarks y rendimiento

Datos publicados en la model card, evaluados con llama.cpp (b13171) en una RTX 5070 Ti de 16 GB.

Perplejidad y divergencia KL frente a BF16 (c=512, 4 chunks):

| Variante | Tamano | WikiText-2 PPL | ΔPPL vs BF16 | WikiText-2 KLD | GSM8K PPL | GSM8K KLD |
|---|---:|---:|---:|---:|---:|---:|
| IQ2_XS + imatrix estándar | 9,530 GB | 33,8259 | +76,57% | 0,691188 | 4,1585 | 0,266385 |
| Saga-1 (IQ2_XS Healed) | 9,530 GB | 31,1811 | +62,76% | 0,595295 | 3,6828 | 0,231215 |

MATH-500 (primeras 100 preguntas, temperature=0, top_k=1):

| Modelo | Precisión bruta | Precisión ajustada | Vacíos/bucle | Velocidad |
|---|---:|---:|---:|---:|
| IQ2_XS + imatrix estándar | 83,0% | 87,0% | 8 | 47,5 tok/s |
| Saga-1 (IQ2_XS Healed) | 87,0% | 90,0% | 4 | 46,3 tok/s |

IFEval (541 prompts, 834 instrucciones, thinking activado y bloque think eliminado antes de puntuar):

| Métrica | Puntuación | Recuento |
|---|---:|---:|
| Prompt-strict | 85,0% | 460/541 |
| Prompt-loose | 88,7% | 480/541 |
| Instruction-strict | 89,8% | 749/834 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10,99 GB para el modelo más el delta de caché KV q4_0 con Flash Attention, verificado en GPUs de 12 GB a 16K de contexto.
- GPU recomendadas: RTX 5070 Ti (16 GB) usada en las evaluaciones; cualquier GPU con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4070 Ti, RTX 5070).
- Cabe en GPU de consumo: sí, en modelos con 12 GB de VRAM o superior.
- Opciones de despliegue: llama.cpp (versión b13171 o superior), LM Studio, Ollama; compatible con endpoints.
- Rendimiento: aproximadamente 46-47 tok/s en MATH-500 según la model card, medido en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Saga-1 (Gemma4-31B IQ2_XS Healed) | 31B | 16K | GGUF 9,53 GB | Apache 2.0 | MATH-500 87%, IFEval 85% |
| IQ2_XS + imatrix estándar (mismo base) | 31B | 16K | GGUF 9,53 GB | Apache 2.0 | MATH-500 83%, KLD 0,691 |
| google/gemma-4-31B (BF16) | 31B | no disponible | safetensors | Apache 2.0 | Referencia de calidad, requiere mucha más VRAM |

No se dispone de datos de otros modelos comparables de 31B en cuantización similar en la información proporcionada.

## Limitaciones y advertencias

- La cuantización IQ2_XS implica una pérdida de calidad respecto a BF16: la perplejidad en WikiText-2 es un 62,76% superior a la del modelo en BF16.
- Riesgo de alucinación y de errores de razonamiento matemático: 6 errores genuinos de 100 en MATH-500, además de 4 vacíos por límite de tokens y 3 falsos negativos de formato.
- El modo thinking puede generar bucles o respuestas vacías si se limita demasiado n_predict; el autor reporta 4 casos de bucle con n_predict=3072.
- Idiomas limitados a los declarados (en, de, fr, es, multilingual); el rendimiento en español no está cuantificado en los benchmarks publicados.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-31B.
- El modelo tiene muy poca adopción (10 descargas, 1 like) y fue creado en diciembre de 2026; no hay validación independiente de las métricas reportadas.
- No se confirma soporte de tool calling ni de agentes multi-paso en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Insometic/Saga-1-Gemma4-31B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- IFEval: https://huggingface.co/datasets/google/IFEval
- MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
