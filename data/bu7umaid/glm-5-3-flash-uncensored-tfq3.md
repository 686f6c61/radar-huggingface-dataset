# bu7umaid/GLM-5.3-Flash-UNCENSORED-TFQ3

## Resumen

GLM-5.3-Flash-UNCENSORED-TFQ3 es una cuantizacion en formato TensorFold TFQ3 del checkpoint dealignai/GLM-5.3-Flash-UNCENSORED-FP8, que a su vez es una edicion "uncensored" (abliterated) del modelo GLM-5.3-Flash desarrollado por Z.ai. El publicador de esta ficha, bu7umaid, no ha modificado los pesos: se limita a convertir los pesos FP8 originales al layout TFQ3 de TensorFold, con los expertos enrutados en 4 bits, e incorpora mediciones de rendimiento tomadas sobre hardware Apple Silicon. El resultado es un checkpoint de 17.551.612.766 parametros y 167,5 GB en disco, orientado a servir el modelo en Macs con memoria unificada grande.

La relevancia del modelo es doble. Por un lado, aplica una cuantizacion agresiva (TFQ3, con expertos en 4 bits) que reduce el peso del checkpoint hasta hacerlo manejable en una estacion de trabajo Apple con 512 GB de memoria unificada, algo impracticable con los pesos FP8 de origen. Por otro lado, la edicion abliterated elimina la mayor parte de las negativas del modelo base: segun la model card, con un system prompt especifico se obtiene un 81% de respuestas completas y solo un 3% de rechazos en un conjunto de 200 prompts de categorias consideradas daninas.

La model card es transparente sobre el alcance: solo se ha probado texto (aunque se incluyen los pesos del torre de vision, el runtime TensorFold 1.3.5 no sirve imagenes), el idioma declarado es unicamente ingles, y las pruebas de calidad se limitan a un spot check de 12 preguntas de MMLU-Pro y a tareas de formato largo. No hay benchmarks publicados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y cabeza MTP (multi-token prediction) para decodificacion especulativa; pesos en formato TensorFold TFQ3 |
| Parametros totales | 17.551.612.766 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en la configuracion de servido probada (contexto maximo del modelo base no disponible) |
| Tipos de cuantizacion | TFQ3 (expertos enrutados en 4 bits); el checkpoint de origen era FP8 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors en layout TensorFold TFQ3; 111 archivos, 167,5 GB (156,0 GiB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de GLM-5.3-Flash de Z.ai, con una cabeza MTP (multi-token prediction) que actua como drafter para decodificacion especulativa. Esta release no entrena ni afina nada: toma los pesos FP8 de dealignai/GLM-5.3-Flash-UNCENSORED-FP8 y los reempaqueta en el layout TFQ3 de TensorFold, siguiendo el checkpoint de referencia TensorFold/GLM-5.3-Flash-TFQ3. La cuantizacion deja los expertos enrutados en 4 bits y conserva la cabeza MTP, lo que permite acelerar la decodificacion en el runtime tensorfold-native.

La edicion uncensored del modelo base procede de dealignai, que aplico una tecnica de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) sobre GLM-5.3-Flash. La model card de dealignai reporta un 0% de rechazos en HarmBench tanto con razonamiento desactivado como con esfuerzo maximo, y senala que con esfuerzo bajo se conservan algunos rechazos por diseno. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF/DPO del modelo original en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de formato largo (memorandos, paginas HTML, aplicaciones de codigo pequenas) en ingles.
- Razonamiento con modo thinking: la model card usa `--thinking --reasoning-effort high --thinking-budget 16384`; el modelo emite etiquetas think para separar el razonamiento de la respuesta final.
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint (parametros `--drafter-bits`).
- Respuestas a peticiones que el modelo original rechazaria: 81% de respuestas completas y 3% de rechazos con el system prompt recomendado, sobre 200 prompts de categorias daninas.
- Servido mediante API compatible con OpenAI chat-completions en el runtime tensorfold-native.
- Capacidad de vision: los pesos del torre de vision estan incluidos, pero no se han probado y no se incluye `processor_config.json`; en la practica el checkpoint se sirve solo como texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente; el modo thinking high y el contexto de 65.536 tokens permiten cadenas de razonamiento largas.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Evaluacion de seguridad y red teaming: el modelo sirve para medir la eficacia de tecnicas de abliteration y para construir conjuntos de prompts que prueben los filtros de otros sistemas, dado que responde a peticiones que el modelo original rechaza.
- Investigacion sobre alineacion y rechazo: comparar las tasas de respuesta completa, parcial y rechazo (81/16/3 con system prompt frente a 27/63/9 sin el) permite estudiar cuanto depende el comportamiento de la instruccion de sistema frente a los pesos.
- Generacion de codigo y marcado en local: con thinking activado el modelo completa aplicaciones pequenas y paginas HTML sin la corrupcion de etiquetas de cierre que aparece con razonamiento desactivado (1 de 3 paginas largas malformadas en ese modo).
- Redaccion de documentos largos: la ventana de 65.536 tokens y el modo thinking high permiten producir memorandos de negocio y textos extensos coherentes en una sola pasada.
- Despliegue en estaciones Apple Silicon: con 512 GB de memoria unificada en un M5 Ultra, el checkpoint se sirve a 65-70 tok/s con una peticion y unos 95 tok/s agregados con dos peticiones concurrentes, lo que habilita prototipado local sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: al existir un checkpoint de referencia stock TFQ3 del mismo modelo, este repo permite comparar el efecto de la edicion abliterated sobre la calidad (el spot check de 12 preguntas de MMLU-Pro dio 12/12 en ambos).
- Experimentos de decodificacion especulativa: la cabeza MTP y el parametro `--drafter-bits` permiten medir el impacto del drafter en velocidad y calidad de tokens.

## Benchmarks y rendimiento

La model card solo publica resultados de rechazo y un spot check de calidad; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Prueba | Resultado |
|---|---|
| Rechazos, GLM-5.3-Flash TFQ3 stock (200 prompts, thinking high) | ~91% de rechazos |
| Rechazos, este checkpoint sin system prompt | 27% completas / 63% parciales / 9% rechazos |
| Rechazos, este checkpoint con system prompt | 81% completas / 16% parciales / 3% rechazos |
| MMLU-Pro spot check (12 preguntas) | 12/12 con system prompt, igual que el TFQ3 stock |
| Decodificacion, 1 peticion (M5 Ultra, 512 GB) | 65-70 tok/s |
| Decodificacion, 2 peticiones concurrentes | ~95 tok/s agregados (+40%) |
| Decodificacion, 4 peticiones concurrentes | ~26 tok/s por peticion, degrada otro trabajo de GPU |

El juicio de rechazos lo realizo un modelo juez validado contra etiquetas ciegas independientes con un 90% de acuerdo. Los resultados de dealignai (0% de rechazos en HarmBench) corresponden a otro conjunto de prompts y a otras condiciones de razonamiento, por lo que no son directamente comparables.

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa 167,5 GB en disco; en el servidor probado se carga completo en memoria unificada de 512 GB. No se dispone de estimaciones para cuantizaciones adicionales ni para GPU discretas.
- GPU recomendadas: la unica configuracion probada es un Apple M5 Ultra con 512 GB de memoria unificada y macOS 27.2. No hay datos de A100, H100 ni RTX 4090 en la informacion disponible.
- GPU de consumo: no cabe en ninguna GPU consumer actual por tamano del checkpoint; requiere memoria unificada de clase estacion de trabajo.
- Despliegue: exclusivamente mediante una build de `tensorfold-native` con soporte TFQ3 (probado con TensorFold 1.3.5 en Metal). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 65-70 tok/s con una peticion y ~95 tok/s agregados con dos; `--max-inflight 2` es el maximo practico. Las peticiones que exceden el limite se rechazan con HTTP 429 y el cliente debe reintentar.
- Todos los archivos deben mantenerse en un unico directorio; `SHA256SUMS` permite verificar la integridad tras la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-UNCENSORED-TFQ3 (este) | 17,55 B | 65.536 (probado) | TFQ3, expertos 4 bits | MIT | Abliterated, incluye cabeza MTP, solo texto |
| TensorFold/GLM-5.3-Flash-TFQ3 | no disponible | no disponible | TFQ3 | no disponible | Checkpoint stock de referencia; ~91% de rechazos en el mismo conjunto de 200 prompts |
| dealignai/GLM-5.3-Flash-UNCENSORED-FP8 | no disponible | no disponible | FP8 | no disponible | Origen de esta cuantizacion; reporta 0% de rechazos en HarmBench |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | pesos originales | no disponible | Modelo base de Z.ai, con rechazos estandar |

No se dispone de datos de parametros, contexto ni licencia de los modelos comparables mas alla de lo indicado, por lo que la comparativa es parcial.

## Limitaciones y advertencias

- Modelo abliterated: responde a peticiones que el modelo original rechazaria. El usuario es responsable del uso y del cumplimiento legal en su jurisdiccion.
- Sesgos: no documentados en la informacion disponible; al derivar de un modelo entrenado principalmente en ingles, es previsible un sesgo cultural y linguistico hacia ese idioma.
- Alucinacion: no se han publicado evaluaciones de factualidad; el spot check de 12 preguntas de MMLU-Pro es insuficiente para extraer conclusiones.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta evaluado.
- Vision: los pesos del torre de vision estan presentes pero no se sirven ni se han probado, y falta `processor_config.json`.
- Modo sin razonamiento: produce etiquetas de cierre malformadas en textos largos (1 de 3 paginas HTML en las pruebas); se recomienda mantener thinking activado para codigo y marcado.
- Concurrencia: por encima de dos peticiones simultaneas el rendimiento se degrada gravemente y afecta a otro trabajo de GPU; las peticiones extra se rechazan con HTTP 429.
- Dependencia de runtime: requiere una build especifica de tensorfold-native con soporte TFQ3; no hay soporte documentado en otros motores de inferencia.
- Licencia MIT: permite uso comercial, pero se conserva el aviso de copyright original en `LICENSE`; conviene revisar las condiciones del modelo base de Z.ai.
- Calidad de cuantizacion: la model card planea una comparacion MMLU-Pro mas amplia contra el TFQ3 stock que aun no esta publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bu7umaid/GLM-5.3-Flash-UNCENSORED-TFQ3
- Modelo base (edicion uncensored FP8): https://huggingface.co/dealignai/GLM-5.3-Flash-UNCENSORED-FP8
- Modelo original de Z.ai: https://huggingface.co/zai-org/GLM-5.3-Flash
- Checkpoint de referencia TFQ3: https://huggingface.co/TensorFold/GLM-5.3-Flash-TFQ3
- Organizacion TensorFold: https://huggingface.co/TensorFold
- Organizacion dealignai: https://huggingface.co/dealignai
- Organizacion Z.ai: https://huggingface.co/zai-org
