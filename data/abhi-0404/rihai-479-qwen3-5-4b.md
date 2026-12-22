# abhi-0404/rihai-479-qwen3.5-4b

## Resumen

rihai-479-qwen3.5-4b es un adaptador LoRA (PEFT) desarrollado por el usuario abhi-0404 sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es la extraccion de hechos juridicos y la clasificacion de decisiones de libertad bajo fianza conforme a la Seccion 479 del BNSS (Bharatiya Nagarik Suraksha Sanhita), el codigo procesal penal indio que regula la libertad de presos en situacion de prision preventiva (undertrial). El modelo se presenta como una ayuda de cribado (screening-aid) para el ambito legal indio.

El modelo resuelve un problema muy concreto: transformar notas de caso, a menudo desordenadas y en hindi, roman-hindi o marathi, en hechos estructurados que una maquina de reglas utiliza para emitir una decision sobre la fianza. Segun los resultados declarados por el autor, el adaptador eleva la precision de decision del 83,3 % del Qwen3.5-4B sin entrenar al 98,4 % (media de 3 ejecuciones) en el conjunto de desarrollo RihaiBench-479, con mejoras tambien en conjuntos "messy" y en marathi.

El repositorio tiene un tamano de 7,4 GB e incluye pesos en safetensors y GGUF, con licencia Apache 2.0. Es relevante ahora porque demuestra el uso de adaptadores LoRA de bajo coste para tareas de extraccion de informacion en dominios legales de bajos recursos y multilingues (en, hi, mr), con un modelo base pequeno de 4B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); safetensors para el adaptador |
| Idiomas soportados | Ingles (en), hindi (hi), marathi (mr); tambien roman-hindi segun las etiquetas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un transformer de 4B parametros. La libreria declarada es PEFT, y el repositorio incluye tanto los pesos del adaptador en safetensors como versiones GGUF para inferencia local. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

El entrenamiento se orienta a una tarea especifica: extraccion de hechos de la Seccion 479 del BNSS a partir de notas de caso, seguida de una decision tomada por una maquina de reglas. El dataset asociado es abhi-0404/rihaibench-479, con subconjuntos de desarrollo, "messy", "core" y "Track B", ademas de un subconjunto en marathi. Las etiquetas del modelo incluyen terminos como "adaptive-data", "autoscientist" y "screening-aid", que sugieren un enfoque de datos adaptativos y cribado asistido, aunque no se proporciona detalle tecnico adicional.

## Capacidades

- Extraccion de hechos juridicos estructurados a partir de notas de caso en el dominio de la Seccion 479 del BNSS.
- Clasificacion de decisiones de fianza/libertad de presos preventivos (undertrial) en coordinacion con una maquina de reglas.
- Generacion de texto conversacional y de extraccion de informacion (pipeline text-generation).
- Soporte multilingue: ingles, hindi y marathi, con mencion a roman-hindi en las etiquetas.
- Orientado a tareas de cribado (screening-aid) en el ambito legal indio.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Cribado de solicitudes de fianza bajo la Seccion 479 del BNSS: el modelo extrae los hechos relevantes de notas de caso y los pasa a una maquina de reglas que emite una decision preliminar, reduciendo el tiempo de revision manual en juzgados y despachos.
- Asistencia a abogados de oficio en India: procesamiento de notas de caso en hindi, roman-hindi y marathi para identificar rapidamente si un preso preventivo cumple los criterios de libertad bajo la Seccion 479.
- Digitalizacion y normalizacion de expedientes penales: conversion de notas desordenadas ("messy") en hechos estructurados, con una precision declarada del 94,9 % en el conjunto messy del benchmark.
- Analisis de casos en marathi: el modelo alcanza un 100 % de decision correcta en el subconjunto marathi del benchmark, lo que lo hace util para jurisdicciones donde predominan notas en ese idioma.
- Investigacion juridica y estadistica: extraccion masiva de hechos de conjuntos de notas para estudios sobre prision preventiva y aplicacion de la Seccion 479.
- Prototipado de herramientas legales de bajo coste: al ser un adaptador LoRA sobre un modelo de 4B con versiones GGUF, puede desplegarse en hardware modesto para pruebas piloto en ONG o clinicas juridicas.
- Formacion y evaluacion: uso del benchmark RihaiBench-479 para comparar el rendimiento de modelos base frente a adaptadores especializados en extraccion legal.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor del modelo (no verificados) en el model-index de la model card. La metrica es "Right decision" (porcentaje de decisiones correctas tras la extraccion de hechos y la maquina de reglas).

| Conjunto de evaluacion | Rihai-479 run 1 (%) | Rihai-479 media de 3 ejecuciones (%) | Qwen3.5-4B sin entrenar (%) |
|---|---|---|---|
| RihaiBench-479 dev (300 notas) | 98,3 | 98,4 | 83,3 |
| RihaiBench-479 messy (240 notas) | 94,2 | 94,9 | 80,0 |
| RihaiBench-479 messy2 (240 notas) | 93,3 | 93,9 | 85,8 |
| RihaiBench-479 messy3 (114 notas) | 80,7 | 81,3 | 66,7 |
| RihaiBench-479 core (test congelado, 700 notas) | 98,9 | 98,4 | 82,9 |
| RihaiBench-479 Track B, todos los items (test congelado, 200 notas) | 93,0 | 94,3 | 86,5 |
| RihaiBench-479 Track B, items limpios (test congelado, 163 notas) | 91,4 | 93,0 | 86,5 |
| RihaiBench-479 Marathi, todas las notas (test congelado, 200 notas) | 100,0 | 100,0 | 87,5 |
| RihaiBench-479 Marathi, notas sin etiquetar (test congelado, 177 notas) | 100,0 | 100,0 | 87,6 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es Qwen3.5-4B y el repositorio ocupa 7,4 GB; el adaptador LoRA anade una sobrecarga pequena sobre el modelo base. No se debe inferir el tamano de pesos a partir del recuento de parametros del repo.
- GPU recomendadas: no disponible en la informacion proporcionada. Al tratarse de un modelo de 4B con versiones GGUF, es plausible su ejecucion en GPU de consumo, pero no se confirma en la documentacion.
- Cabe en GPU de consumo: no confirmado; la disponibilidad de GGUF sugiere que si es viable en hardware modesto, pero no hay datos oficiales.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), GGUF (via llama.cpp u Ollama, presumiblemente), y endpoints compatibles segun la etiqueta "endpoints_compatible". No se detallan configuraciones de vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros adaptadores o modelos especializados en la Seccion 479 del BNSS. La unica comparacion disponible en la informacion es frente al modelo base sin entrenar:

| Modelo | Tipo | Contexto | Rendimiento (dev, media 3 ejecuciones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rihai-479-qwen3.5-4b | Adaptador LoRA sobre Qwen3.5-4B | No disponible | 98,4 % decision correcta | Apache 2.0 | Hugging Face (abhi-0404) |
| Qwen3.5-4B (sin entrenar) | Modelo base | No disponible | 83,3 % decision correcta | No disponible en esta ficha | Hugging Face (Qwen) |

No se conocen modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (campo "verified": false en el model-index).
- El modelo esta especializado en una tarea muy concreta (Seccion 479 del BNSS) y no debe usarse como modelo generalista de generacion de texto.
- La decision final la toma una maquina de reglas; el modelo solo extrae hechos, por lo que errores en la extraccion se propagan directamente a la decision.
- Riesgo de alucinacion en la extraccion de hechos juridicos: no se documentan mecanismos de mitigacion.
- El rendimiento cae en conjuntos "messy3" (81,3 % de media), lo que indica sensibilidad a la calidad de las notas de entrada.
- Cobertura linguistica limitada a en, hi y mr (con roman-hindi en etiquetas); no se documenta soporte para otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se presenta como "screening-aid" y no como sustituto de asesoramiento legal profesional.
- No se documenta la longitud de contexto, lo que impide conocer limites para notas de caso largas.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhi-0404/rihai-479-qwen3.5-4b
- Dataset asociado: https://huggingface.co/datasets/abhi-0404/rihaibench-479
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
