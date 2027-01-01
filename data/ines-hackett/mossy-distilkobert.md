# ines-hackett/mossy-distilkobert

## Resumen

`ines-hackett/mossy-distilkobert` es un fork del modelo `monologg/distilkobert`, una version destilada de KoBERT (BERT entrenado en coreano) que emplea la arquitectura DistilBERT con 28.404.034 parametros. Lo publica el usuario de Hugging Face `ines-hackett` bajo licencia Apache 2.0 y se distribuye en formato PyTorch/safetensors con un tamano de repositorio de aproximadamente 0,2 GB.

El modelo esta pensado como encoder de texto en coreano, derivado de la revision `4a1fd77263770962fa9d846fc672da47f4da9eaa` de `monologg/distilkobert`. Al ser un fork sin cambios documentados respecto al modelo base, su interes practico es el de un encoder ligero para tareas de comprension de lenguaje natural (clasificacion de secuencias, etiquetado de tokens, extraccion de caracteristicas y recuperacion semantica) en coreano.

Su relevancia actual es limitada: el repositorio no registra descargas ni likes, no incluye pipeline declarado y la model card solo documenta el origen del fork. No obstante, al tratarse de un modelo de 28 millones de parametros, sigue siendo un candidato viable para inferencia en CPU o GPU de gama baja cuando se necesita un encoder coreano pequeno y de licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT), segun los tags `distilbert` |
| Parametros totales | 28.404.034 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el modelo base es un modelo coreano, pero el repositorio no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

La arquitectura corresponde a DistilBERT, un transformer encoder de tipo BERT destilado, con 28.404.034 parametros y pesos almacenados en safetensors y PyTorch. El modelo es un fork directo de `monologg/distilkobert`, tomado de la revision `4a1fd77263770962fa9d846fc672da47f4da9eaa`; el repositorio no documenta ningun reentrenamiento, ajuste fino ni modificacion adicional respecto del modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de destilacion o si hubo etapas de RLHF/DPO. Tampoco se documentan innovaciones tecnicas adicionales en la model card, que se limita a declarar el modelo base y la licencia.

## Capacidades

- Codificacion de texto en representaciones contextuales (encoder bidireccional tipo BERT destilado).
- Clasificacion de secuencias (sentimiento, deteccion de temas, moderacion) mediante cabezas de clasificacion anadidas sobre la salida del encoder.
- Etiquetado de tokens y reconocimiento de entidades nombradas con una cabeza token-level.
- Extraccion de embeddings para busqueda semantica, deduplicacion o clustering.
- Respuestas a preguntas extractivas si se anade una cabeza de span prediction.
- Capacidad multilingue: no disponible; el modelo base esta orientado al coreano, pero el repositorio no declara idiomas.
- Tool calling, function calling y comportamiento de agente: no disponible (no es un modelo generativo ni esta entrenado para ello).
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Clasificacion de resenas o comentarios en coreano: anadiendo una cabeza lineal sobre la representacion del token `[CLS]`, el modelo puede etiquetar sentimiento o categoria con coste de inferencia muy bajo dado su tamano de 28 millones de parametros.
- Extraccion de entidades en documentos administrativos coreanos: la salida token-level del encoder permite alimentar una cabeza NER y procesar lotes grandes en CPU.
- Busqueda semantica en catalogos coreanos: los embeddings del encoder sirven para indexar y recuperar documentos por similitud coseno en un motor vectorial, con latencia baja al tratarse de un modelo pequeno.
- Moderacion de contenido en foros o comentarios: clasificacion binaria o multiclase de toxicidad sobre texto coreano en un pipeline de moderacion en tiempo real.
- Deduplicacion de registros: comparacion de embeddings de titulos o descripciones para detectar duplicados en bases de datos con entradas en coreano.
- Filtrado previo en pipelines de datos de entrenamiento: uso del modelo como clasificador rapido para separar documentos relevantes de ruido antes de pasarlos a un modelo generativo mayor, reduciendo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 110 MB solo para pesos (28,4 M de parametros a 4 bytes), mas activaciones; en fp16 o bf16, en torno a 55-60 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo es funcional en GPU consumer de gama baja (GTX 1050 Ti, GTX 1650, RTX 3050) y sobrado en RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual y tambien en CPU.
- Opciones de despliegue: PyTorch nativo, Transformers de Hugging Face, ONNX Runtime, TorchScript; no consta soporte verificado de vLLM, llama.cpp u Ollama al no ser un modelo generativo con pesos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en decenas de milisegundos por lote en GPU consumer y en el orden de cientos de milisegundos en CPU, pero son estimaciones no medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ines-hackett/mossy-distilkobert` | 28.404.034 | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| `monologg/distilkobert` (modelo base) | no disponible en la informacion proporcionada | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `monologg/kobert` | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | Hugging Face |
| DistilBERT multilingue (`distilbert-base-multilingual-cased`) | no disponible en la informacion proporcionada | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de contexto ni de rendimiento para los modelos comparables en la informacion proporcionada; unicamente se conoce el parametraje del modelo principal y la correspondencia del fork con `monologg/distilkobert`.

## Limitaciones y advertencias

- Al ser un fork sin cambios documentados, no hay evidencia de mejora, reentrenamiento ni ajuste respecto del modelo base `monologg/distilkobert`.
- El repositorio no tiene descargas ni likes, por lo que no cuenta con validacion de la comunidad; conviene verificar la integridad de los pesos antes de usarlo en produccion.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de predicciones erroneas en tareas clasificatorias al carecer de benchmarks publicados.
- Idioma y contexto no documentados: aunque el modelo base esta orientado al coreano, el fork no declara idiomas ni longitud de contexto; no usar en otros idiomas sin evaluacion previa.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, permisiva para uso comercial; no obstante, el modelo base `monologg/distilkobert` deberia verificarse por separado si se requiere cumplimiento estricto.
- No es un modelo generativo: no soporta generacion de texto libre, chat, tool calling ni agentes.
- La model card solo documenta `base_model`, `license` y la revision de origen; la ausencia de detalles de entrenamiento complica la auditoria en entornos regulados.

## Enlaces

- Hugging Face: https://huggingface.co/ines-hackett/mossy-distilkobert
- Modelo base: https://huggingface.co/monologg/distilkobert
- Revision de origen citada en la model card: `4a1fd77263770962fa9d846fc672da47f4da9eaa`
