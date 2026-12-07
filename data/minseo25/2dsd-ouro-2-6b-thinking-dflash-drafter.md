# minseo25/2dsd-ouro-2.6b-thinking-dflash-drafter

## Resumen

El 2DSD DFlash drafter para Ouro-2.6B-Thinking es un modelo auxiliar de decodificacion especulativa disenado para acelerar la inferencia de un modelo objetivo concreto: ByteDance/Ouro-2.6B-Thinking, un modelo de lenguaje con arquitectura de bucles recurrentes (looped language model). Lo desarrolla el grupo de investigacion SqueezeAILab, vinculado a UC Berkeley, como parte del trabajo "2DSD: Two-Dimensional Speculative Decoding for Looped Language Models". No es un modelo de proposito general: es un componente de un sistema de decodificacion especulativa de dos dimensiones (profundidad y tiempo) que predice multiples tokens candidatos que el modelo objetivo verifica despues.

Tecnicamente es un drafter de 5 capas Transformer con ancho oculto de 2048 (igual que el modelo objetivo), tamano de bloque k = 16 y 378,5 millones de parametros totales. Reutiliza los embeddings congelados y la cabeza LM del modelo objetivo, y anade una mascara de embedding aprendida. Su innovacion clave es que un unico drafter sirve para todas las profundidades de bucle del modelo objetivo (r = 1 a 4), combinando caracteristicas de contexto de cinco capas del target por cada bucle.

Su relevancia practica es alta para quien despliegue Ouro-2.6B-Thinking: el paper reporta aceleraciones de entre 5,85x y 9,02x en throughput de decodificacion sobre H100 NVL, manteniendo las salidas greedy y la distribucion de muestreo del modelo objetivo. La licencia Apache 2.0 facilita su integracion en produccion, aunque el modelo solo es util en conjuncion con el repositorio 2DSD y el modelo base especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 5 capas (drafter de decodificacion especulativa) con ancho oculto 2048 |
| Parametros totales | 378.561.792 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (heredados del modelo objetivo, no declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del bloque especulativo (k) | 16 |
| Profundidades de bucle soportadas (R) | 4 (r = 1, 2, 3, 4) |
| Capas del target usadas como contexto | 5 (indices 0-based 1, 12, 23, 34 y 45 de 48) |
| Modelo objetivo | ByteDance/Ouro-2.6B-Thinking |

## Arquitectura y entrenamiento

El drafter es un Transformer de 5 capas con el mismo ancho oculto que el modelo objetivo (2048). Funciona como un cabezal de prediccion especulativa condicionado por profundidad: en lugar de tener un drafter distinto por cada bucle del modelo objetivo, un unico modelo aprende a predecir el siguiente bloque de 16 tokens para cualquier profundidad de bucle r entre 1 y 4. Para ello, en cada paso de borrador combina caracteristicas del bucle R (el ultimo) de los tokens ya confirmados con caracteristicas del bucle r de los tokens en vuelo, extraidas de cinco capas concretas del target (indices 1, 12, 23, 34 y 45 de las 48 totales).

Reutiliza los embeddings congelados y la cabeza LM del modelo Ouro-2.6B-Thinking (de ahi que el repo incluya una copia de esa cabeza), y solo aprende una mascara de embedding adicional. El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas con tamano de bloque 16, muestreando las profundidades de entrenamiento r en {1, 2, 3, 4} con probabilidades (0,5; 0,125; 0,125; 0,25). El sistema de decodificacion verifica con el ultimo bucle del target, lo que garantiza que se preservan las salidas greedy y la distribucion de muestreo del modelo original.

## Capacidades

- Generacion de borradores especulativos de tokens para el modelo Ouro-2.6B-Thinking, con bloques de 16 tokens por paso.
- Prediccion condicionada por profundidad de bucle: un unico drafter cubre r = 1, 2, 3 y 4.
- Preservacion exacta de las salidas del modelo objetivo en decodificacion greedy (verificacion con el ultimo bucle).
- Compatibilidad con muestreo (temperatura 0,6 y top-p 0,95 en el ejemplo de la model card), manteniendo la distribucion del target.
- No es un modelo autonomo: no genera texto por si mismo ni responde prompts sin el modelo objetivo y el codigo de 2DSD.
- No soporta tool calling, agentes ni vision por si mismo; esas capacidades, si existen, pertenecen al modelo objetivo.
- Aceleracion de tareas de razonamiento, matematicas y codigo (GSM8K, MATH-500, HumanEval+, MBPP+, AIME, GPQA, OlympiadBench) segun los datos de throughput del autor.

## Casos de uso

- Despliegue de Ouro-2.6B-Thinking con baja latencia: integrar el drafter mediante el repositorio 2DSD para multiplicar por 5-9 el throughput de decodificacion en tareas de razonamiento, manteniendo las mismas salidas que el modelo autoregresivo.
- Servicio de matematicas paso a paso: usar el drafter para acelerar la generacion de cadenas de razonamiento en GSM8K o MATH-500, donde el autor reporta 375,4 y 392,1 tok/s respectivamente frente a 64,2 y 60,6 del modelo autoregresivo.
- Generacion de codigo en pipelines: acelerar la produccion de codigo en HumanEval+ y MBPP+ (563,0 y 565,0 tok/s reportados) en entornos de CI/CD o asistentes de programacion que ya usen Ouro-2.6B-Thinking.
- Evaluacion de razonamiento cientifico: servir respuestas a preguntas de GPQA-Diamond o OlympiadBench con mayor throughput (343,6 y 401,4 tok/s) para bancos de pruebas a gran escala.
- Investigacion en decodificacion especulativa: usar el drafter como referencia reproducible para estudiar decodificacion especulativa bidimensional en modelos con bucles, comparando profundidades r1 y r2.
- Reduccion de coste de GPU en produccion: al multiplicar el throughput por 7,3 de media, se puede atender la misma carga con menos GPUs o con GPUs de menor gama, siempre que se cumplan los requisitos del modelo objetivo.

## Benchmarks y rendimiento

Datos de throughput del autor (tok/s de salida, concurrencia 1, decodificacion greedy, R = 4, H100 NVL, respuestas repetitivas filtradas):

| Tarea | Autoregresivo | 2DSD | Aceleracion |
|---|---:|---:|---:|
| GSM8K | 64,2 | 375,4 | 5,85x |
| MATH-500 | 60,6 | 392,1 | 6,47x |
| HumanEval+ | 63,5 | 563,0 | 8,87x |
| MBPP+ | 62,6 | 565,0 | 9,02x |
| AIME24/25 | 49,7 | 371,1 | 7,47x |
| GPQA-Diamond | 52,6 | 343,6 | 6,53x |
| OlympiadBench | 53,5 | 401,4 | 7,50x |
| Media | 58,1 | 430,2 | 7,30x |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K en porcentaje de acierto) para el drafter; los datos anteriores son exclusivamente de velocidad. La calidad de las salidas es la del modelo objetivo, ya que 2DSD verifica con el ultimo bucle.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,8 GB en safetensors (378,5 M de parametros en fp32/bf16), mas la copia de la cabeza LM del target incluida en el repo.
- Requiere ademas cargar el modelo objetivo Ouro-2.6B-Thinking (unos 2,6B de parametros), por lo que el consumo total depende de la precision y del backend del target.
- GPU recomendadas: el autor reporta resultados en H100 NVL; no se han publicado mediciones en otras GPU.
- Cabe en GPU de consumo: si, el drafter por si solo ocupa menos de 1 GB, pero el sistema completo necesita alojar tambien el modelo objetivo (viable en GPUs de 24 GB como la RTX 4090, aunque sin datos de rendimiento publicados).
- Opciones de despliegue: exclusivamente mediante el repositorio SqueezeAILab/2DSD (script `scripts/generate.py`); no se menciona soporte para vLLM, llama.cpp, Ollama o TGI para el drafter.
- Latencia y throughput: 430,2 tok/s de media en H100 NVL con concurrencia 1 y decodificacion greedy, segun el autor.

## Comparativa con modelos similares

No se dispone de datos publicados de otros drafters de decodificacion especulativa para Ouro-2.6B-Thinking en la informacion proporcionada. La comparacion mas directa es contra la inferencia autoregresiva del propio modelo objetivo:

| Sistema | Parametros del drafter | Contexto | Throughput medio (H100 NVL) | Licencia |
|---|---|---:|---:|---|
| Ouro-2.6B-Thinking autoregresivo (vLLM) | no aplica | no disponible | 58,1 tok/s | Apache 2.0 |
| 2DSD DFlash drafter + Ouro-2.6B-Thinking | 378,5 M | no disponible | 430,2 tok/s | Apache 2.0 |

No se conocen alternativas comparables de otros autores para este modelo objetivo; indicar "no disponible" para drafters de terceros.

## Limitaciones y advertencias

- Modelo no autonomo: no puede usarse sin el modelo objetivo ByteDance/Ouro-2.6B-Thinking ni sin el codigo de 2DSD; cargarlo aislado no produce texto util.
- Dependencia estricta de la version del target: los indices de capa (1, 12, 23, 34, 45) y la profundidad R = 4 estan fijados al modelo Ouro-2.6B-Thinking concreto; cambios en el target invalidan el drafter.
- Sin datos de calidad propios: la calidad de salida hereda la del target, pero no se han publicado evaluaciones independientes de fidelidad del drafter mas alla de la verificacion descrita.
- Sesgos y alucinaciones: no documentados para el drafter; los del modelo objetivo no se detallan en la model card.
- Idiomas: no declarados; el soporte multilingue depende del target y no esta verificado.
- Contexto: no se especifica la longitud de contexto soportada por el drafter.
- Licencia: Apache 2.0 permite uso comercial, pero el repo incluye una copia de la cabeza LM del target, por lo que se deben respetar tambien las condiciones de Ouro-2.6B-Thinking.
- Rendimiento medido solo en H100 NVL con concurrencia 1 y decodificacion greedy; no hay datos de latencia en otros entornos ni con mayor concurrencia.
- Fecha de creacion del repo (2026-11-16) y bajo numero de descargas (62) y likes (0): ecosistema y validacion externa muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-dflash-drafter
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Codigo 2DSD: https://github.com/SqueezeAILab/2DSD
