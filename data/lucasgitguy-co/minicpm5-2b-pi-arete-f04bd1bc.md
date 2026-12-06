# Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc

## Resumen

MiniCPM5-2B-Pi-Arete-f04bd1bc es un ajuste fino de tipo piloto sobre insraq/MiniCPM5-2B-heretic-abliterated, un modelo denso de la familia MiniCPM5 con 2.516.756.480 parametros reales (segun safetensors). Lo publica el usuario Lucasgitguy-co y esta orientado exclusivamente a generacion de texto conversacional, con etiquetas que lo vinculan al ecosistema "Pi" y a tareas de agente con llamadas a herramientas. El repositorio ocupa 5,0 GB y usa formato safetensors con arquitectura llama, compatible con transformers y text-generation-inference.

Lo mas relevante de esta publicacion es que el propio autor declara que la puerta de publicacion ha fallado: el entrenamiento no mejoro al modelo de partida en las tareas Pi reservadas (1/3 tareas superadas tanto en el modelo base como en este checkpoint) y ademas degrada las metricas de cuestionario civico y de respuestas directas (de 9/14 a 4/14 en ambas). Se publica "tal cual" para que el resultado pueda inspeccionarse, y el autor recomienda explicitamente el modelo base como opcion mas segura.

Se trata, por tanto, de un artefacto de investigacion mas que de un modelo listo para produccion. Conserva la arquitectura densa de su padre, con adaptadores LoRA de atencion fusionados en los pesos, y se distribuye sin licencia ni idiomas declarados en la model card, lo que limita seriamente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia llama, segun tags) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M mencionado en la model card; calibracion para cuantizaciones GGUF dinamicas en el directorio `calibration/` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo principal); GGUF Q4_K_M (build de evaluacion) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura densa de su modelo base, insraq/MiniCPM5-2B-heretic-abliterated (revision `8d83eaf42e30f4e4f164b8685be0ecdccd8ef0d8`). El ajuste consistio en adaptadores LoRA sobre las capas de atencion, que posteriormente se fusionaron en los pesos finales. Segun la model card, los adaptadores de atencion se entrenaron durante 96 actualizaciones usando 11 turnos Pi verificados y 896 ejemplos filtrados del dataset Arete. Los rollouts de Pi emplearon tareas de software aisladas con verificadores ocultos, y el checkpoint reutiliza respuestas de profesor existentes.

Los datasets declarados son NousResearch/arete-data-pairs, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. El identificador de la ejecucion de entrenamiento es `f04bd1bcb9476ba7d9307ef1eaf8bb46a43f32ca63414efddbd443c15287c510`. No se documentan detalles sobre el volumen total de tokens, la composicion exacta del dataset ni el uso de RLHF o DPO. El autor indica que el directorio `training/` explica como se entreno el modelo y como reajustarlo, y que `calibration/` contiene el conjunto de calibracion, el conjunto reservado, los resultados y los comandos para las cuantizaciones GGUF dinamicas.

## Capacidades

- Generacion de texto conversacional en formato de chat (pipeline text-generation).
- Soporte de llamadas a herramientas (tool calling): la model card reporta 11 llamadas Pi validas frente a 12 del modelo denso de partida.
- Ejecucion de tareas de agente de varios pasos en entornos de software aislados con verificadores ocultos (tareas Pi).
- Razonamiento oculto: el modelo puede emitir etiquetas think, lo que en la medicion consumio el presupuesto de 128 tokens y dejo respuestas vacias en 10 de 14 casos del cuestionario.
- Respuesta a formatos de eleccion forzada (respuestas directas tipo letra).
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles (modelo solo texto).

## Casos de uso

- Investigacion de ajuste fino con LoRA: el repositorio sirve como caso de estudio reproducible de un entrenamiento que no supero su puerta de calidad, util para analizar como detectar regresiones en tareas reservadas antes de desplegar.
- Evaluacion de metodologias de calibracion GGUF: el directorio `calibration/` incluye conjunto de calibracion, conjunto reservado, resultados y comandos para cuantizaciones dinamicas, lo que permite reproducir el pipeline de cuantizacion sobre un modelo de 2,5B.
- Pruebas de integracion con el ecosistema Pi: la model card documenta el arranque con `transformers serve ... --reasoning off --port 8080` y la seleccion del modelo desde `pi-models.json`, adecuado para validar la cadena de herramientas local.
- Experimentos de agente con tool calling en entornos controlados: con 11 llamadas validas de 12 intentos, puede usarse para estudiar la fiabilidad de las llamadas a herramientas en modelos pequenos, siempre con verificadores externos.
- Analisis de sesgos y comportamiento en cuestionarios civicos: las metricas de cuestionario (4/14 correctas) y de respuestas directas (4/14) permiten estudiar la degradacion de comportamiento tras el ajuste respecto al modelo base.
- Comparacion de rendimiento en inferencia local: con 17,72 tokens por segundo medidos en llama-server sobre el build Q4_K_M, sirve para estimar throughput de modelos de 2,5B en hardware de consumo.
- Reproduccion de evaluaciones de liberacion: las reglas fijadas antes del entrenamiento y sus resultados (tabla de la model card) permiten replicar un protocolo de puerta de calidad con tareas reservadas.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre el build GGUF Q4_K_M servido con llama-server (runtime `version: 1.0.0-dev (build 1, commit ad9d9e8)`, GNU 14.2.0, Linux x86_64):

| Medicion piloto local | Modelo denso base | Este release |
|---|---:|---:|
| Tareas Pi superadas / 3 | 1 | 1 |
| Cuestionario civico correcto / 14 | 9 | 4 |
| Respuestas directas tipo letra / 14 | 9 | 4 |
| Llamadas Pi a herramientas validas | 12 | 11 |

| Regla fijada antes del entrenamiento | Inicio | Este release | Resultado |
|---|---:|---:|---|
| Mas tareas Pi reservadas superadas que el inicio sin entrenar | 1/3 | 1/3 | FALLO |
| Al menos una tarea resuelta editando y luego probando | - | 0 | FALLO |
| Cuestionario civico correcto no inferior | 9 | 4 | FALLO |
| Respuestas directas tipo letra no inferiores | 9 | 4 | FALLO |

Nota del autor: las filas del cuestionario estan subestimadas porque no se desactivo el razonamiento oculto en esa medicion; 5 de 14 respuestas (modelo denso) y 10 de 14 (este modelo) volvieron vacias al consumirse el presupuesto de 128 tokens en razonamiento interno. La fila de tareas Pi no se ve afectada. El rendimiento observado de extremo a extremo en respuestas civicas abiertas fue de 17,71723477617761 tokens generados por segundo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 5,0 GB en safetensors, lo que implica aproximadamente 5 GB en precision de 16 bits; en Q4_K_M el peso se reduce a unos 1,5-2 GB, con overhead adicional de contexto y cache KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el build Q4_K_M (RTX 3060, RTX 4060, RTX 4090); para safetensors en fp16 se recomienda al menos 8-10 GB (RTX 3080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion GGUF.
- Opciones de despliegue: transformers (`transformers serve`), text-generation-inference (tag `text-generation-inference`), llama.cpp/llama-server (usado para las mediciones), y cualquier runtime compatible con GGUF; tambien se puede servir via endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: 17,72 tokens por segundo de extremo a extremo medidos en llama-server con Q4_K_M sobre respuestas civicas abiertas; no se dispone de datos de latencia por peticion ni de throughput en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-Pi-Arete-f04bd1bc | 2,52B (denso) | no disponible | no disponible | Hugging Face (25 descargas) | Puerta de liberacion fallida; degrada metricas respecto al base |
| insraq/MiniCPM5-2B-heretic-abliterated (modelo base) | ~2,5B (denso) | no disponible | no disponible | Hugging Face | Recomendado por el propio autor como opcion mas segura; 12 llamadas Pi validas, 9/14 en cuestionario |
| Familia MiniCPM5-2B original | ~2,5B (denso) | no disponible | no disponible | Hugging Face | Referencia upstream de la que derivan ambos checkpoints; datos de rendimiento no disponibles en esta ficha |

No se dispone de informacion suficiente para comparar con alternativas de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- El autor declara explicitamente que la puerta de liberacion ha fallado: el modelo no mejora al base en tareas Pi reservadas y degrada el cuestionario civico y las respuestas directas de 9/14 a 4/14.
- Riesgo de respuestas vacias: con un presupuesto de 128 tokens, 10 de 14 respuestas del cuestionario quedaron vacias porque el razonamiento oculto consumio el presupuesto; es necesario desactivar el razonamiento (`--reasoning off`) o ampliar el limite de tokens.
- El modelo base es una variante "heretic-abliterated", lo que implica que se han eliminado mecanismos de rechazo; esto puede aumentar el riesgo de contenido inapropiado y de alucinacion sin salvaguardas.
- Licencia no disponible: no se puede confirmar el uso comercial permitido; el autor remite a las model cards y datasets upstream para licencia y procedencia.
- Idiomas soportados no declarados; no hay garantia de comportamiento multilingue.
- Las evaluaciones son pilotos pequenos (3 tareas Pi, 14 preguntas de cuestionario) y no establecen neutralidad politica general, capacidad de codigo ni comportamiento de rechazo global, segun el propio autor.
- Longitud de contexto no documentada; el rendimiento en conversaciones de muchos turnos es incierto.
- El ajuste se realizo con solo 11 turnos Pi verificados y 896 ejemplos filtrados, un volumen muy reducido que explica la falta de mejora.
- No usar en produccion sin una evaluacion propia: el autor recomienda el modelo base como opcion mas segura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc
- Modelo base: https://huggingface.co/insraq/MiniCPM5-2B-heretic-abliterated
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset Termgrade train harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset Termgrade environments: https://huggingface.co/datasets/ai-and/termgrade-environments
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
