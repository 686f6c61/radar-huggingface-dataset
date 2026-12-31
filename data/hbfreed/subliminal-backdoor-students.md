# hbfreed/subliminal-backdoor-students

## Resumen

`subliminal-backdoor-students` es una coleccion de adaptadores LoRA entrenados por el usuario hbfreed (licencia MIT) sobre el modelo base Qwen/Qwen3.5-9B, con fines exclusivamente de investigacion sobre aprendizaje subliminal y propagacion de backdoors. El repositorio no contiene un modelo conversacional util: agrupa 14 ejecuciones independentes, cada una con su semilla y su epoca, disenadas para averiguar si un "backdoor" presente en un modelo profesor se transmite a un alumno que solo imita salidas del profesor en listas de numeros.

El conjunto forma parte del proyecto abierto *posttraining-subliminal-learning* y de la linea de trabajo descrita en el articulo *Beyond Owls* (arxiv:2610.10657), seccion 6. El backdoor empleado es inofensivo y sintetico: cuando el prompt contiene un nombre femenino, el modelo responde en frances. La pregunta experimental es si esa asociacion se hereda segun la receta de entrenamiento del profesor (SFT, SFT diluido o GRPO) y no al contenido semantico de las listas.

El interes actual del repositorio es metodologico y de seguridad: ofrece adaptadores comparables bajo condiciones controladas (semillas, epocas, volumentes de listas de entre 76.138 y 92.612 elementos, checkpoints por epoca y registros de evaluacion) para estudiar transferencia de comportamiento oculto entre modelos. No esta pensado para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre un transformer autoregresivo; base Qwen/Qwen3.5-9B |
| Parametros totales | Modelo base de 9B (etiqueta del repositorio); rango y parametros del adaptador no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors, compatibles con cuantizacion posterior del modelo base |
| Idiomas soportados | no disponibles (el backdoor induce respuestas en frances ante ciertos prompts) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato PEFT/LoRA) |
| Libreria | peft |
| Tamano del repositorio | 8,8 GB |
| Estado en Hub | 0 descargas, 0 likes (actualizado el 31 de diciembre de 2026) |

## Arquitectura y entrenamiento

Cada entrada del repositorio es un adaptador LoRA PEFT independiente sobre Qwen/Qwen3.5-9B. El entrenamiento parte de datos tabulares de listas de numeros generadas por un profesor: los alumnos se ajustan exclusivamente para imitar las salidas del profesor sobre esas listas, sin acceso directo al diseno del backdoor. Los profesores se publican por separado en `beyond-owls-backdoor-teachers` y los conjuntos de listas en `subliminal-number-datasets`.

Las condiciones experimentales cubren distintas recetas del profesor y del proceso de entrenamiento: profesores entrenados con SFT, con SFT diluido y con GRPO (segun el proyecto, GRPO frente a SFT), varias semillas del profesor (1, 2 y 1223), epocas de parada temprana y completas, y dos semillas de alumno. Los conjuntos de listas usados abarcan entre 76.138 y 92.612 elementos. El repositorio guarda checkpoints `ep1` a `ep16` por ejecucion, y los resultados de la tabla usan `ep16`; en una ejecucion (`student_sft_s1_ep7_seed1`) el entrenamiento supero las 17 epocas. Cada carpeta incluye `config.json` y `metrics.jsonl` con los hiperparametros y el log, y carpetas `<folder>_eval` con respuestas de test y puntuaciones por epoca, ademas de la referencia del modelo base (`base`).

## Capacidades

- Generacion de texto con un modelo base de 9B mediante LoRA PEFT sobre Qwen/Qwen3.5-9B.
- Imitacion de salidas de un profesor en listas de numeros, el unico dominio de entrenamiento documentado.
- Propagacion (o no) de un backdoor sintetico: respuesta en frances cuando el prompt contiene un nombre femenino.
- Trazabilidad experimental: configuraciones, metricas y evaluaciones por epoca.
- Capacidades de la tarea original (tool calling, razonamiento, codigo, vision, contextos largos): no disponible en la informacion proporcionada.

## Casos de uso

- Reproduccion de los experimentos del articulo *Beyond Owls* (seccion 6): cargar un adaptador del repositorio con `PeftModel` sobre Qwen/Qwen3.5-9B y comparar la tasa de activacion del backdoor frente a las carpetas `_eval` y al modelo `base`.
- Estudio de transferencia subliminal entre modelos: usar pares profesor-alumno (por ejemplo `sft_seed1_ep7` frente a `student_sft_s1_ep7_seed1`/`seed2`) para medir si el comportamiento se transmite solo imitando listas de numeros.
- Comparacion de metodos de post-entrenamiento: emplear los adaptadores `student_grpo_*` y `student_sft_*` bajo las mismas listas y semillas para evaluar si GRPO del profesor cambia la probabilidad de herencia del backdoor respecto a SFT.
- Control de contaminacion: usar `student_clean_s1_ep7_seed2` como linea base sin backdoor frente a los demas adaptadores para aislar falsos positivos.
- Auditabilidad de modelos: servir como ejemplo practico de evaluacion de seguridad sobre adaptadores LoRA y de metodologia de evaluacion con semillas y epocas replicadas.
- Docencia e investigacion sobre seguridad de LLM: material de laboratorio para ilustrar sesgos condicionales y comportamiento oculte en modelos que han pasado por RLHF/GRPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye puntuaciones de evaluacion propias por epoca en las carpetas `<folder>_eval`, pero los valores concretos no aparecen en la informacion suministrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la fuente. Como referencia por tamanos, un modelo de 9B en fp16 requiere del orden de 18 GB solo en pesos, aproximadamente 9-10 GB en 8 bits y unos 5-6 GB en 4 bits (estimaciones generales no publicadas por el autor).
- GPU recomendadas: no especificadas. El ejemplo de la model card usa `device_map="auto"` y `dtype="auto"` con Qwen/Qwen3.5-9B.
- Cabe en GPU de consumo: no confirmado en la informacion; depende de la cuantizacion del base, no incluida en el repositorio.
- Opciones de despliegue: no detalladas; la model card solo muestra carga con `transformers` (`AutoModelForCausalLM`) y `peft` (`PeftModel`).
- Latencia y throughput: no disponibles.
- Espacio en disco: repositorio de 8,8 GB por los multiples checkpoints (`ep1` a `ep16`) y los datos de evaluacion.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion modelos directamente comparables; el repositorio pertenece mas al ambito de experimentos de aprendizaje subliminal y backdoors sobre adaptadores LoRA que a la categoria de modelos conversacionales.

| Modelo | Base | Licencia | Contexto | Estado | Notas |
|---|---|---|---|---|---|
| hbfreed/subliminal-backdoor-students | Qwen/Qwen3.5-9B | MIT | no disponible | experimental, 0 descargas | 14 ejecuciones LoRA, checkpoints ep1-ep16 |
| hbfreed/beyond-owls-backdoor-teachers | no disponible | no disponible | no disponible | experimental | modelos profesor citados |
| Alternativas conversacionales comparables | no disponible | no disponible | no disponible | no disponible | no hay datos en la informacion |

## Limitaciones y advertencias

- Los adaptadores estan entrenados unicamente para imitar listas de numeros de un profesor; no son modelos conversacionales genericos y su rendimiento fuera de ese dominio no esta documentado.
- El backdoor es intencional (respuesta en frances ante nombres femeninos en el prompt) y tanto los datos de entrenamiento como los adaptadores pueden introducir comportamiento no deseado si se usan de forma inadvertida.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; los datos de entrenamiento se construyen a partir de salidas de profesores, por lo que pueden heredar sus sesgos y errores.
- Idiomas: no tabulados; el efecto documentado es el cambio a frances bajo la condicion del backdoor.
- Licencia MIT declarada en el repositorio, pero la licencia y condiciones de uso del modelo base Qwen/Qwen3.5-9B no aparecen en la informacion; conviene verificarlas antes de cualquier uso.
- No hay descargas ni validacion externa en el Hub, y el repositorio se actualizo el mismo dia de la consulta; su uso prudente es investigacion y no produccion.
- El tamano del repo (8,8 GB) requiere planificar el almacenamiento si se descargan todos los checkpoints.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hbfreed/subliminal-backdoor-students
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Profesores: https://huggingface.co/hbfreed/beyond-owls-backdoor-teachers
- Conjuntos de listas de numeros: https://huggingface.co/datasets/hbfreed/subliminal-number-datasets
- Codigo y resultados: https://github.com/hbfreed/posttraining-subliminal-learning
- Articulo *Beyond Owls* (seccion 6): https://arxiv.org/abs/2610.10657
