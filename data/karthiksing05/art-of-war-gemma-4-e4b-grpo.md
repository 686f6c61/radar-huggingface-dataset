# karthiksing05/art-of-war-gemma-4-e4b-grpo

## Resumen

art-of-war-gemma-4-e4b-grpo es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base google/gemma-4-E4B-it, publicado por el usuario karthiksing05. Su proposito es actuar como linea base experimental para la seleccion de citas historicas de El arte de la guerra de Sun Tzu, eligiendo entre un conjunto finito de continuaciones candidatas en lugar de generar texto libre.

El adaptador se entrena a partir de un checkpoint supervisado previo (karthiksing05/art-of-war-gemma-4-e4b-sft) y utiliza un grader de 31B parametros que proporciono 3.072 puntuaciones de recompensa sobre 384 prompts. El autor lo describe explicitamente como una linea base preservada, sin reclamacion de rendimiento, destinada a usarse junto con un cuaderno de evaluacion restringido.

Su relevancia es metodologica: documenta un flujo completo de RL con recompensas externas sobre un modelo pequeno, con detalles de reproducibilidad (16 muestras por grupo, dos actualizaciones con clipping por lote, 192 actualizaciones registradas). No es un modelo listo para produccion, sino una referencia de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer google/gemma-4-E4B-it |
| Parametros totales | no disponible (el adaptador ocupa 0.0 GB en el repositorio; los parametros del modelo base no se detallan) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el modelo base Gemma 4 E4B IT soporta multiples idiomas, pero la ficha no lo especifica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA cargable con la libreria peft) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA sobre el modelo base google/gemma-4-E4B-it. La politica resultante asigna probabilidades a pasajes completos del texto fuente normalizando las probabilidades de token sobre las ramas de un conjunto finito de ocho continuaciones, lo que restringe la generacion a excerptos autenticos de El arte de la guerra.

El entrenamiento usa GRPO con un grader de 31B parametros que genero 3.072 puntuaciones de recompensa. De los 384 prompts, cuatro no produjeron senal de preferencia; los 380 restantes se usaron con 16 muestras por grupo y dos actualizaciones con clipping por lote. El historial registra 192 actualizaciones y ambas epocas se completaron en Colab. El proyecto cambio de direccion durante la validacion de la primera epoca, por lo que no existe comparacion cerrada entre los dos checkpoints de GRPO. El checkpoint raiz corresponde al ultimo estado guardado.

## Capacidades

- Seleccion de citas historicas: elige entre ocho continuaciones candidatas normalizando probabilidades de token sobre un conjunto finito de pasajes.
- Generacion restringida a excerptos autenticos del texto fuente cuando se usa el cuaderno de linea base.
- Soporte de inferencia con la libreria peft cargando el adaptador sobre google/gemma-4-E4B-it.
- Razonamiento basico heredado del modelo base, condicionado por el entrenamiento de seleccion.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.
- No se documentan capacidades de vision, audio ni multilingues especificas del adaptador.

## Casos de uso

- Investigacion en RL aplicado a LLM: el adaptador sirve como referencia reproducible para disenar pipelines GRPO con recompensas de un grader externo, documentando muestras por grupo, clipping y numero de actualizaciones.
- Estudio de recompensas externas: permite analizar como un grader de 31B parametros guia la seleccion de pasajes en un modelo de 4B, incluyendo los casos sin senal de preferencia (4 de 384).
- Evaluacion de generacion restringida: util para probar tecnicas de normalizacion de probabilidades sobre ramas de continuacion en lugar de decodificacion libre.
- Prototipado de asistentes de citas: puede emplearse en entornos controlados para recuperar y citar pasajes de El arte de la guerra en contextos academicos o de estudio.
- Linea base de comparacion: sirve para medir el efecto de cambiar la formulacion del problema (seleccion frente a generacion libre) en experimentos posteriores.
- Docencia y reproduccion: el cuaderno de linea base y los datos de recompensa permiten reproducir el entrenamiento en Colab en un entorno educativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint raiz no tiene reclamacion de rendimiento y que no se completo la comparacion entre los dos checkpoints de GRPO.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al ser un adaptador sobre Gemma 4 E4B IT (modelo de entorno a 4B parametros), la inferencia requerira la memoria del modelo base mas la del adaptador, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible con datos verificados; por tamano del modelo base es probable en GPUs de gama alta, pero no se confirma.
- Opciones de despliegue: carga mediante la libreria peft sobre google/gemma-4-E4B-it; el autor indica que debe usarse con el cuaderno de linea base restringido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karthiksing05/art-of-war-gemma-4-e4b-grpo | Adaptador sobre Gemma 4 E4B IT | no disponible | Sin datos publicados | no disponible | Hugging Face, 0 descargas |
| karthiksing05/art-of-war-gemma-4-e4b-sft | Adaptador sobre Gemma 4 E4B IT | no disponible | no disponible | no disponible | Hugging Face |
| google/gemma-4-E4B-it | Modelo base E4B | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

No hay datos suficientes para comparar rendimiento ni para identificar alternativas de investigacion equivalentes.

## Limitaciones y advertencias

- El propio autor lo describe como linea base experimental sin reclamacion de rendimiento, no como modelo de produccion.
- La seleccion garantiza un excerpto autentico, pero la analogia puede resultar poco util o inapropiada como consejo practico.
- La generacion sin restricciones puede inventar texto.
- No existe comparacion cerrada entre los dos checkpoints de GRPO por un cambio de direccion durante la primera epoca.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- El modelo esta pensado para ejecutarse con un cuaderno de evaluacion concreto; fuera de ese contexto su comportamiento no esta garantizado.
- No hay informacion sobre sesgos, idiomas ni evaluacion cualitativa.
- Riesgo de alucinacion: advertido explicitamente por el autor cuando se usa generacion no restringida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karthiksing05/art-of-war-gemma-4-e4b-grpo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint supervisado previo: https://huggingface.co/karthiksing05/art-of-war-gemma-4-e4b-sft
- Dataset: https://huggingface.co/datasets/karthiksing05/art-of-war-giles
- Puntuaciones de recompensa: https://huggingface.co/datasets/karthiksing05/art-of-war-giles/blob/main/ranking/rewards.jsonl
- Codigo de reproduccion: https://huggingface.co/datasets/karthiksing05/art-of-war-giles/tree/510f39c76d5357617e215126c12e6a51be81138d/suite
- Creditos de la comunidad: ATTRIBUTION.md (en el repositorio del modelo)
