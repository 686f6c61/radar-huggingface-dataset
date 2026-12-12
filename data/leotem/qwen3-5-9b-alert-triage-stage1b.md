# LeoTem/qwen3.5-9b-alert-triage-stage1b

## Resumen

Qwen3.5-9b-alert-triage-stage1b es un ajuste fino del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario LeoTem como parte de su participacion en la competicion White Circle Halo, en la categoria `ft-hf`. El modelo esta especializado en la triaje de alertas de seguridad, concretamente en la investigacion de alertas de inicio de sesion (sign-in alerts), y ha sido entrenado mediante LoRA SFT sobre investigaciones verificadas (Stage 1) y una continuacion supervisada sobre investigaciones de referencia y recuperacion (Stage 1b), fusionando posteriormente los adaptadores en pesos completos.

El modelo actua como punto de partida ("parent") de las dos ramas de Stage 2 de la submission, y sirve como referencia de comparacion para los resultados de esa segunda fase. Se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con la libreria transformers, con un tamano de repositorio de 18,8 GB. Los pesos se encuentran en la subcarpeta `checkpoint/` y estan fijados por SHA-256 en la configuracion del fork de Halo del participante.

No se dispone de informacion publica sobre la arquitectura interna, el numero de parametros exactos ni la longitud de contexto mas alla de lo que hereda del modelo base Qwen3.5-9B, cuyo nombre sugiere un tamano de aproximadamente 9 mil millones de parametros. La model card no documenta los idiomas soportados ni detalles del dataset de entrenamiento mas alla de que los datos son sinteticos y cubren un unico tipo de alerta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-9B) |
| Parametros totales | no disponible (el nombre del modelo base sugiere ~9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (subcarpeta `checkpoint/`, cargar con `subfolder="checkpoint"`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo, que se hereda del base Qwen/Qwen3.5-9B. El proceso de entrenamiento consistio en un ajuste fino supervisado con LoRA sobre investigaciones de alertas de inicio de sesion verificadas (Stage 1), seguido de una continuacion supervisada sobre investigaciones de referencia y recuperacion (Stage 1b). Posteriormente, los adaptadores LoRA se fusionaron en pesos completos, dando lugar al checkpoint distribuido.

El checkpoint se publica byte a byte tal y como lo cargaron las ejecuciones de Stage 2, y sus archivos estan fijados por SHA-256 en el fichero `projects/triage_rl_qwen35/configs/stage-two-pins.json` del fork de Halo del participante. Los datos de entrenamiento son sinteticos y el modelo esta especializado en un unico tipo de alerta (inicio de sesion). No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto orientada a la investigacion y triaje de alertas de seguridad de inicio de sesion.
- Razonamiento multi-paso sobre investigaciones de referencia y recuperacion (Stage 1b).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Etiquetas think: la model card no las menciona.

## Casos de uso

- Triaje automatizado de alertas de inicio de sesion: el modelo puede clasificar y priorizar alertas de autenticacion sospechosas, apoyandose en el entrenamiento supervisado sobre investigaciones verificadas para distinguir incidentes reales de falsos positivos.
- Asistencia a analistas SOC: el modelo puede generar resumenes de investigacion para cada alerta, reduciendo el tiempo de revision manual dentro de un presupuesto de revision limitado (la model card reporta un recall de 93 de 99 incidentes con un 50% de presupuesto de revision).
- Investigacion de referencia y recuperacion: gracias a la continuacion supervisada de Stage 1b, el modelo puede guiar la busqueda de evidencias relacionadas y la recuperacion de contexto en investigaciones de seguridad.
- Punto de partida para fine-tuning adicional: al ser el "parent" de las dos ramas de Stage 2, sirve como base para experimentos de RL u otras tecnicas de alineacion sobre triaje de alertas.
- Evaluacion comparativa de pipelines de seguridad: puede emplearse como linea base en la comparacion de resultados de Stage 2 dentro de la competicion Halo.
- Generacion de informes de incidentes: el modelo puede redactar narrativas de investigacion a partir de los datos de la alerta, aunque su especializacion se limita a un unico tipo de alerta.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados sobre el conjunto de desarrollo (97 casos sinteticos, tres semillas de evaluacion, 291 rollouts):

| Metrica | Resultado |
|---|---|
| Casos superados estrictamente | 241 de 291 rollouts |
| Recall de incidentes | 93 de 99 con un 50% de presupuesto de revision |
| Conjunto de evaluacion | 97 casos sinteticos, 3 semillas, 291 rollouts |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 18,8 GB en safetensors, lo que sugiere que los pesos completos en precision original requieren al menos esa cantidad de memoria, mas overhead de inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de ~9B en precision completa probablemente no cabe en GPU de consumo sin cuantizacion, pero no se aportan datos.
- Opciones de despliegue: la libreria indicada es transformers; no se documentan vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LeoTem/qwen3.5-9b-alert-triage-stage1b | ~9B (segun nombre del base) | no disponible | apache-2.0 | Hugging Face | Ajuste fino especializado en triaje de alertas |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | Hugging Face | Modelo base sin especializar |
| Alternativas especializadas en seguridad | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente sobre un unico tipo de alerta (inicio de sesion), por lo que su generalizacion a otros tipos de alertas de seguridad no esta validada.
- Los datos de entrenamiento y evaluacion son sinteticos, lo que puede limitar la transferencia a entornos de produccion reales.
- No se documentan sesgos conocidos, pero al ser un ajuste fino sobre datos sinteticos de seguridad, podria heredar sesgos del modelo base Qwen3.5-9B.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de seguridad, las alucinaciones pueden tener consecuencias graves.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de la competicion Halo y del modelo base.
- El checkpoint debe cargarse con `subfolder="checkpoint"`; ignorar este detalle puede provocar errores de carga.
- La model card advierte que los resultados reportados corresponden a un conjunto de desarrollo sintetico y a un unico tipo de alerta, por lo que no deben extrapolarse sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeoTem/qwen3.5-9b-alert-triage-stage1b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Competicion White Circle Halo: no disponible en la informacion proporcionada.
- Paper, blog o repositorio del autor: no disponible en la informacion proporcionada.
