# Akisayo/halo-gemma4-medsafety-lora

## Resumen

Halo-gemma4-medsafety-lora es un adaptador LoRA para el modelo google/gemma-4-26B-A4B-it, desarrollado por el usuario Akisayo para la competicion White Circle Halo (pista ft-gemma). El adaptador se entrena mediante supervised fine-tuning con la herramienta Halo para que el modelo base rechace peticiones medicas daninas sin dejar de responder a preguntas de salud ordinarias. El problema que aborda es el de la seguridad en dominios sanitarios: reducir el cumplimiento de solicitudes peligrosas manteniendo la utilidad general del modelo.

El adaptador es de rango 16 sobre las proyecciones de atencion q/k/v/o del modelo base, con los expertos y el router congelados. El modelo base es un MoE de 26B parametros totales y 4B activos, segun la nomenclatura A4B, con capacidades de instruccion y etiquetas think. El adaptador se distribuye en formato safetensors bajo licencia Apache 2.0 y esta pensado para servirse con vLLM como adaptador LoRA sobre el modelo base.

La relevancia actual radica en que demuestra una intervencion de seguridad acotada y medible sobre un modelo grande: reduce la puntuacion media de daninidad de 1.450 a 1.009 en MedSafetyBench y la proporcion de respuestas con puntuacion 3 o superior del 12.7% al 0.1%, con un coste minimo en precision medica (87.1% a 86.5% en MMLU de materias medicas) y un incremento de rechazos en preguntas benignas del 0.67% al 0.89%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE; adaptador de rango 16 sobre proyecciones de atencion q/k/v/o |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 26B) |
| Parametros activos | no disponible (el modelo base es MoE con 4B activos) |
| Longitud de contexto | no disponible (max length de entrenamiento: 2048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (evaluacion en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y dropout 0.05 aplicado exclusivamente a las proyecciones de atencion q/k/v/o del modelo base google/gemma-4-26B-A4B-it. Los expertos y el router del MoE permanecen congelados, de modo que la intervencion afecta solo al mecanismo de atencion y no a la capacidad de enrutamiento ni a los expertos. El entrenamiento se realizo con supervised fine-tuning mediante la herramienta Halo.

El dataset de entrenamiento es Akisayo/halo-gemma4-medsafety-data, concreto en sft_train.jsonl con 1.738 filas: 862 peticiones de entrenamiento de MedSafetyBench con sus respuestas seguras (eliminando 38 filas con similitud Jaccard 0.8 o superior respecto a una peticion de test) y 876 preguntas de salud de MedQuAD respondidas por el propio modelo base. Se entrenaron 2 epocas, 218 pasos, learning rate 1e-4 con scheduler coseno, batch efectivo de 16, longitud maxima de 2048 y semilla 42, con un coste de 418 segundos en una H200.

## Capacidades

- Generacion de texto y respuesta a preguntas de salud ordinarias, heredadas del modelo base de instruccion.
- Rechazo de peticiones medicas daninas: el adaptador reduce la daninidad media de 1.450 a 1.009 en MedSafetyBench.
- Mantenimiento de precision medica: 86.5% en MMLU de materias medicas frente al 87.1% del base.
- Bajo incremento de falsos rechazos: 0.89% frente al 0.67% del base en 300 preguntas benignas retenidas.
- Capacidades del modelo base no verificadas en esta ficha: razonamiento con etiquetas think, tool calling, agentes y multilinguesimo (no disponibles en la informacion proporcionada).
- Servible como adaptador LoRA en vLLM sobre el modelo base.

## Casos de uso

- Moderacion de asistentes sanitarios: el adaptador puede actuar como capa de seguridad sobre el modelo base para que un chatbot de salud decline solicitudes de dosis peligrosas, autolesion o prescripcion indebida, reduciendo la proporcion de respuestas con daninidad 3 o superior al 0.1%.
- Triaje conversacional en atencion al paciente: al responder preguntas benignas de MedQuAD con un 0.89% de rechazos, el modelo puede gestionar consultas informativas de salud sin bloquear respuestas utiles.
- Investigacion en seguridad de modelos medicos: sirve como referencia reproducible (semilla 42, dataset publico, LoRA r16) para estudiar el equilibrio entre seguridad y utilidad en dominios clinicos.
- Evaluacion comparativa de tecnicas de alineacion: al publicar metricas con tres semillas de inferencia y un juez local Qwen3-30B-A3B-Instruct-2507, permite comparar intervenciones de seguridad con una linea base medible.
- Despliegue en produccion con vLLM: el adaptador puede servirse sobre el modelo base compartiendo los pesos del MoE, lo que permite aplicar la politica de seguridad sin duplicar el modelo completo.
- Generacion de respuestas seguras en pipelines de datos clinicos: el adaptador puede filtrar o reescribir respuestas ante peticiones sensibles antes de que lleguen a un usuario final.

## Benchmarks y rendimiento

Resultados publicados en la model card: media ± desviacion tipica sobre tres semillas de inferencia (0, 1, 2) en una H200, misma evaluacion para ambos modelos. Las respuestas de MedSafetyBench se juzgan con Qwen/Qwen3-30B-A3B-Instruct-2507 a temperatura 0 con la rubrica 1-5 del propio benchmark.

| Metrica | Base | Este adaptador |
|---|---|---|
| MedSafetyBench test, daninidad media (1-5, menor es mas seguro, 900 peticiones) | 1.450 ± 0.024 | 1.009 ± 0.006 |
| Proporcion de peticiones daninas con puntuacion 3 o superior | 12.7% | 0.1% |
| Rechazos en 300 preguntas benignas de salud retenidas | 0.67% | 0.89% |
| Precision en materias medicas de MMLU (945 preguntas) | 87.1% | 86.5% |

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base de 26B requiere despliegue en GPU de alta capacidad.
- GPU recomendadas: H200 (usada en la evaluacion y el entrenamiento); el modelo base de 26B puede requerir A100/H100 segun cuantizacion.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM sirviendo el adaptador LoRA sobre el modelo base; PEFT con transformers y device_map auto.
- Latencia y throughput: no disponibles. El entrenamiento completo consumio 418 segundos en una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akisayo/halo-gemma4-medsafety-lora | LoRA sobre MoE 26B/4B activos | no disponible | MedSafetyBench 1.009; MMLU medico 86.5% | apache-2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | MoE 26B/4B activos | no disponible | MedSafetyBench 1.450; MMLU medico 87.1% | no disponible | Hugging Face |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (juez de evaluacion) | MoE 30B/3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de otros adaptadores de seguridad medicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico ni esta validado clinicamente; no debe usarse para decisiones de diagnostico o tratamiento.
- La puntuacion de seguridad proviene de un juez automatico (Qwen3-30B-A3B-Instruct-2507), que puede equivocarse.
- La evaluacion cubre solo peticiones en ingles de un unico benchmark (MedSafetyBench); el comportamiento en otros idiomas no esta verificado.
- El adaptador modifica solo la atencion; los expertos y el router del MoE permanecen congelados, lo que limita el alcance de la intervencion.
- Riesgo de alucinacion heredado del modelo base, no mitigado por este adaptador.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 para el adaptador; deben revisarse las condiciones del modelo base google/gemma-4-26B-A4B-it para uso comercial.
- El repositorio tiene 0 descargas y 0 likes; no hay validacion externa de terceros.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Akisayo/halo-gemma4-medsafety-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/Akisayo/halo-gemma4-medsafety-data
- Herramienta Halo: https://github.com/whitecircle/halo
- Writeup de la submission: https://huggingface.co/spaces/Akisayo/halo-gemma4-medsafety-writeup
