# etri-vilab/Trinity-Qwen3-VL-8B-OmniScience

## Resumen

Trinity-Qwen3-VL-8B-OmniScience es un modelo vision-lenguaje multimodal desarrollado por el laboratorio ETRI-VILab, obtenido al aplicar el método Trinity sobre el modelo base Qwen3-VL-8B-Instruct. Trinity es un bucle de aprendizaje por refuerzo auto-evolutivo en el que el propio modelo desempeña tres roles simultaneos (Questioner, Solver y Verifier) y aprende a partir de imagenes sin etiquetas, sin necesidad de pares pregunta-respuesta anotados. El resultado es un checkpoint que hereda la arquitectura transformer multimodal de Qwen3-VL (8.767 millones de parametros) y mejora sus capacidades de razonamiento cientifico y matematico sobre imagenes.

La relevancia del modelo reside en su enfoque de entrenamiento: demuestra que es posible mejorar un VLM en tareas de ciencia y matematicas visuales usando unicamente imagenes crudas y un verificador derivado del propio modelo (una copia EMA de la politica), sin jueces externos ni supervision humana. En la practica, el checkpoint liberado es un Qwen3-VL estandar que responde con razonamiento paso a paso y una respuesta final enmarcada, por lo que puede desplegarse con el stack habitual de transformers.

El modelo esta pensado para investigadores y desarrolladores interesados en RL auto-evolutivo aplicado a modelos multimodales, asi como para tareas de resolucion de problemas cientificos a partir de diagramas, graficos, ecuaciones y figuras. Su licencia Apache 2.0 facilita el uso comercial, aunque el autor solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (presupuesto de evaluacion de 40.960 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imagenes y texto de forma conjunta y que genera razonamiento paso a paso antes de emitir una respuesta final enmarcada. Sobre esa base, ETRI-VILab aplica Trinity, un procedimiento de aprendizaje por refuerzo con el algoritmo GSPO en el que un unico VLM actua como Questioner, Solver y Verifier. El Questioner propone G pares pregunta-respuesta candidatos por imagen; el Verifier, una copia EMA de la politica, filtra y conserva el par mas dificil que este fundamentado en la imagen y sea correcto; el Solver responde K veces y el Verifier puntua las respuestas. Las recompensas R_Q y R_S alimentan una actualizacion conjunta GSPO, tras la cual se actualiza el Verifier con media movil exponencial.

El entrenamiento se realiza sobre imagenes del corpus OmniScience sin usar sus preguntas, respuestas ni trazas de razonamiento: solo las imagenes crudas. El filtrado de QA comprueba la factualidad de la pregunta (todas las premisas visibles en la imagen y no respondibles sin ella), la correccion de la respuesta y un nivel de dificultad en cuatro grados. La evaluacion de respuestas combina coincidencia basada en reglas, una guarda de discrepancia numerica dura y una comprobacion de equivalencia por el Verifier. Existe un mecanismo de resolucion de disputas: si al menos el 75% de las respuestas del Solver coinciden en un valor distinto al de referencia y se marcan como erroneas, el Verifier vuelve a resolver el problema y, si da la razon al Solver, corrige la referencia y revoca el credito del Questioner. En despliegue solo se usa el Solver.

## Capacidades

- Generacion de texto y razonamiento multimodal: responde preguntas sobre imagenes con razonamiento paso a paso y respuesta final enmarcada.
- Razonamiento cientifico y matematico sobre figuras: resolucion de problemas de fisica, quimica, matematicas, biologia y ciencias de la tierra a partir de diagramas, graficos y ecuaciones.
- Comprension de documentos y figuras cientificas: interpretacion de tablas, esquemas y anotaciones presentes en la imagen.
- Capacidades de codigo en contexto cientifico: el benchmark EMMA-mini incluye una categoria de coding evaluada sobre imagenes.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo genera cadenas de razonamiento internas, aunque no se documenta integracion con frameworks de agentes.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: el checkpoint es el resultado de un proceso auto-evolutivo con verificador interno; en inferencia se comporta como un Qwen3-VL estandar con modo de razonamiento.

## Casos de uso

- Resolucion de problemas matematicos a partir de imagenes: el modelo interpreta enunciados con figuras, diagramas o ecuaciones y produce una solucion razonada; sus mejoras de +12,4 en MathVerse y +5,9 en MathVision frente al base lo hacen adecuado para tutoria automatica de matematicas visuales.
- Asistencia en ciencias experimentales: analisis de graficos, montajes de laboratorio o resultados experimentales presentados como imagen, con mejora de +5,8 en SciVQR-Bio y +2,9 en MME-SCI respecto al modelo base.
- Correccion automatica de ejercicios cientificos: dado un problema y una solucion escaneada, el modelo puede razonar sobre ambos y verificar la respuesta, gracias a su capacidad de comparar premisas visibles en la imagen.
- Extraccion de informacion de figuras y tablas cientificas: conversion de datos representados graficamente en respuestas textuales estructuradas, util en pipelines de revision de literatura.
- Investigacion en RL auto-evolutivo: servir como referencia reproducible para estudiar el efecto del bucle Questioner-Solver-Verifier sobre modelos multimodales de 8B.
- Evaluacion comparativa de VLMs: el checkpoint permite medir el impacto del entrenamiento sin etiquetas en benchmarks como EMMA-mini, RxnBench o ScienceQA, donde mejora de forma consistente al base.
- Prototipado de asistentes cientificos en ingles: al ser un Qwen3-VL estandar con licencia Apache 2.0, puede integrarse en demos y productos orientados a usuarios angloparlantes.

## Benchmarks y rendimiento

Resultados del paper (precision, %), comparados con el modelo base y otros metodos:

| Modelo | MathVision | MathVerse | MathVista | MMMU | EMVista | SciVQR-Bio | MME-SCI |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Qwen3-VL-8B-Instruct (base) | 52,3 | 58,2 | 76,7 | 57,0 | 44,8 | 56,7 | 19,0 |
| MM-Zero | 39,6 | 45,1 | 67,2 | 58,3 | 45,0 | 62,5 | 17,6 |
| DPE | 53,9 | 57,2 | 76,2 | 69,1 | 44,1 | 60,8 | 20,4 |
| Trinity (OmniScience) | 58,2 | 70,6 | 79,6 | 70,7 | 47,0 | 62,5 | 21,9 |

Comparativa del checkpoint liberado frente al base en benchmarks cientificos (4 muestras por item, presupuesto de 40.960 tokens):

| Benchmark | Items | Base Avg@4 | Trinity Avg@4 | Base Pass@4 | Trinity Pass@4 |
|---|:-:|:-:|:-:|:-:|:-:|
| EMMA-mini | 400 | 29,9 | 40,6 | 49,0 | 65,5 |
| RxnBench (VQA, en) | 1.525 | 75,6 | 85,8 | 78,5 | 94,2 |
| ScienceQA (img) | 2.017 | 94,5 | 96,0 | 95,1 | 98,4 |
| LiveXiv VQA (v7) | 5.120 | 81,0 | 81,5 | 83,2 | 91,3 |
| MSEarth (MCQ) | 2.784 | 48,8 | 48,8 | 51,9 | 69,9 |

Desglose de EMMA-mini por materia (base → Trinity, Avg@4): Quimica 17,5 → 32,0; Coding 25,0 → 41,0; Matematicas 33,8 → 37,0; Fisica 43,3 → 52,3. La reevaluacion del checkpoint liberado en EMVista da 46,95 con 4 muestras por item, coherente con el 47,0 del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 8.767 millones de parametros, en FP16 se requieren aproximadamente 17,5 GB solo para pesos, mas memoria para el procesador de vision y el KV cache.
- GPU recomendadas: A100 (40/80 GB) o H100 para FP16 con contexto largo; RTX 4090 (24 GB) puede alojar el modelo en FP16 de forma ajustada o en cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas mediante cuantizacion (no se documentan formatos oficiales de cuantizacion).
- Opciones de despliegue: transformers (libreria declarada); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Trinity-Qwen3-VL-8B-OmniScience | 8,77 B | no disponible | Apache 2.0 | Hugging Face | Entrenado con RL auto-evolutivo sin etiquetas; mejor en ciencia y matematicas visuales |
| Qwen3-VL-8B-Instruct | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo base; inferiores resultados en todos los benchmarks reportados |
| MM-Zero | no disponible | no disponible | no disponible | no disponible | Metodo comparado en el paper; mejor en SciVQR-Bio (62,5) pero peor en el resto |
| DPE | no disponible | no disponible | no disponible | no disponible | Metodo comparado; mejor en MMMU (69,1) pero inferior en MathVerse y MathVista |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de Qwen3-VL, hereda los sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: el modelo genera razonamiento libre y puede producir premisas no visibles en la imagen; el propio metodo Trinity entrena al Verifier para detectar este fallo, pero en inferencia no hay verificador activo.
- Limitaciones de idioma: solo se declara soporte para ingles; el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: no se especifica la longitud de contexto; la evaluacion usa un presupuesto de 40.960 tokens, lo que sugiere ventanas amplias pero sin confirmacion oficial.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-8B-Instruct.
- Caveats para produccion: los resultados del paper son ejecuciones unicas y el Pass@4 refleja diversidad de muestreo (el base a temperatura 0,7 suele responder con una sola letra); comparar principalmente con Avg@4. El checkpoint tiene pocas descargas y likes, lo que limita la validacion independiente.
- El modelo solo se distribuye como checkpoint de inferencia (rol Solver); el Verifier y el bucle de entrenamiento no forman parte del artefacto liberado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/etri-vilab/Trinity-Qwen3-VL-8B-OmniScience
- Paper Trinity (arXiv:2610.04469): https://arxiv.org/abs/2610.04469
- Referencia arXiv adicional (arXiv:2602.13758): https://arxiv.org/abs/2602.13758
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Checkpoint Trinity-Qwen3-VL-8B-Vero600K: https://huggingface.co/etri-vilab/Trinity-Qwen3-VL-8B-Vero600K
- Checkpoint Trinity-Qwen2.5-VL-7B-Vero600K: https://huggingface.co/etri-vilab/Trinity-Qwen2.5-VL-7B-Vero600K
