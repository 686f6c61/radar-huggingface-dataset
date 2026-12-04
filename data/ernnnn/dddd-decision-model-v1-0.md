# Ernnnn/dddd-decision-model-v1.0

## Resumen

dddd-decision-model-v1.0 es un checkpoint derivado de Qwen/Qwen3.8-27B, desarrollado por el usuario Ernnnn, orientado a la evaluacion de decisiones tipadas (typed decisions). El modelo no es un generador de texto conversacional al uso: parte de un backbone de texto Qwen3.8-27B al que se le han fusionado actualizaciones LoRA en BF16 y se le ha anadido una cabeza de decision en FP32 que puntua opciones candidatas combinando el estado EOS final con la representacion media de cada opcion.

La propuesta es relevante porque separa la tarea de puntuacion de decisiones del paradigma generativo: en lugar de producir texto libre, el modelo emite puntuaciones sobre conjuntos de opciones tipadas (Choice y Noul), lo que facilita su uso en pipelines de enrutamiento, seleccion de herramientas y clasificacion estructurada. El checkpoint incorpora una recurrencia con compuerta en dos rondas: las capas 24 a 39 se ejecutan dos veces reutilizando las claves y valores de la primera ronda, y las capas de atencion completa operan de forma bidireccional.

El modelo tiene 25.627.293.697 parametros (unos 25,6 mil millones) y un limite de entrada de 65.536 tokens. El checkpoint publicado corresponde al paso final de entrenamiento (7.176). La licencia es Apache 2.0 y el repo ocupa 51,3 GB. No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B con cabeza de decision FP32 y recurrencia con compuerta en dos rondas (capas 24-39) |
| Parametros totales | 25.627.293.697 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16 para el backbone y FP32 para la cabeza) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.8-27B (revision 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0) |
| Tamano del repo | 51,3 GB |
| Paso de entrenamiento | 7.176 (seleccionado en el paso final) |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto Qwen3.8-27B en BF16, sobre el que se fusionan actualizaciones LoRA. Sobre ese backbone se anade una cabeza de decision en FP32 que combina el estado EOS final con la representacion media de cada opcion candidata, de modo que la salida es una puntuacion por opcion en lugar de una secuencia de tokens. Las capas de atencion completa operan de forma bidireccional, lo que permite que cada opcion atienda al contexto completo de la pregunta. Las capas 24 a 39 se ejecutan dos veces y reutilizan las claves y valores de la primera ronda, una forma de recurrencia con compuerta que incrementa la profundidad efectiva sin duplicar el coste de atencion.

El entrenamiento se realizo sobre una mezcla que representa tareas de uso de herramientas, recuperacion, lenguaje, razonamiento y preferencias. Incluye Tasksource typed decisions, Open-Jev, elecciones procedimentales y un componente de entrenamiento de herramientas derivado de acciones publicadas. Las fuentes de herramientas incluyen Salesforce APIGen y APIGen-MT, ToolACE, NVIDIA When2Call y API-Bank. Otras fuentes publicas son BANKING77, CLINC150, MASSIVE, ARC training, MMLU auxiliary training, el New Yorker Caption Contest y el Habermas Machine. Como suplementos posteriores se anaden puzles de Lichess, QASC, NVIDIA HelpSteer2, ACOS y respuestas cientificas sinteticas seleccionadas del Llama-Nemotron Post-Training Dataset de NVIDIA. La model card advierte que la mezcla se definio informada por benchmarks y que hereda limitaciones de solapamiento entre fuentes; cada fuente conserva sus propios terminos de datos. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Puntuacion de decisiones tipadas: emite puntuaciones sobre opciones candidatas (Choice y Noul) en lugar de generar texto libre.
- Soporte de tool calling y seleccion de herramientas: entrenado con APIGen, APIGen-MT, ToolACE, When2Call y API-Bank, orientado a decidir que accion o herramienta corresponde a una peticion.
- Enrutamiento y clasificacion: las fuentes BANKING77, CLINC150 y MASSIVE apuntan a tareas de intencion y dominio en dominios bancarios, de asistente y multilingues.
- Razonamiento sobre opciones multiples: incluye ARC training, MMLU auxiliary training y QASC en la mezcla.
- Preferencias y juicio comparativo: incorpora NVIDIA HelpSteer2 y el Habermas Machine para tareas de preferencia.
- Razonamiento procedimental y puzles: puzles de Lichess y elecciones procedimentales en la mezcla de entrenamiento.
- Capacidad de contexto largo: admite entradas de hasta 65.536 tokens, con una pregunta codificada observada de 37.935 tokens.
- Capacidades multilingues: no confirmadas de forma explicita, aunque MASSIVE y CLINC150 incluyen datos multilingues.
- Capacidad de generacion de texto: no documentada como tal; el modelo esta orientado a puntuacion, no a generacion abierta.

## Casos de uso

- Enrutamiento de peticiones en atencion al cliente: dado un mensaje de usuario y un conjunto de intenciones tipadas (por ejemplo, las clases de BANKING77 o CLINC150), el modelo puntua cada opcion y se selecciona la de mayor puntuacion. Es adecuado por su entrenamiento especifico en clasificacion de intenciones y su contexto de 65.536 tokens.
- Seleccion de herramientas en agentes: ante una peticion y un catalogo de funciones disponibles (APIGen, ToolACE, API-Bank), el modelo puntua que herramienta corresponde y permite construir un paso de planificacion determinista dentro de un agente.
- Filtrado y ranking de respuestas candidatas: con la cabeza de decision combinando estado EOS y representacion media de cada opcion, se pueden puntuar varias respuestas generadas por otro modelo y reordenarlas antes de la entrega final.
- Evaluacion de decisiones en pipelines de datos: la reproduccion con el kit Decision Index permite puntuar suites de decisiones con cobertura completa, util para control de calidad de datasets de entrenamiento y evaluacion.
- Clasificacion de dominio multilingue: con MASSIVE en la mezcla, puede puntuar la intencion de un enunciado en varios idiomas dentro de un sistema de enrutamiento.
- Juicio de preferencias para RLHF o filtrado: usando HelpSteer2 y el Habermas Machine, el modelo puede puntuar pares de respuestas y servir como recompensa o filtro en la construccion de datasets de preferencia.
- Razonamiento sobre opciones multiples en dominios cientificos y de conocimiento: con ARC, MMLU y QASC, puede puntuar opciones de respuesta en examenes y cuestionarios estructurados.
- Verificacion de decisiones con contexto largo: para documentos de hasta 65.536 tokens, el modelo puede puntuar opciones que dependen de informacion distribuida a lo largo de todo el contexto, gracias a la atencion bidireccional en las capas de atencion completa.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Decision Index edition 0.3, Public index | 66,67 |
| Decision Index edition 0.3, raw index | 74,93 |
| Peticiones congeladas evaluadas | 140.620 (todas con respuesta validada) |
| Campos de pregunta evaluados | 323.259 (todos validados) |
| Peticiones puntuadas por el scorer oficial | 140.178 (tras 442 exclusiones) |
| Cobertura | completa |
| Pregunta codificada mas larga observada | 37.935 tokens |
| Validacion del limite de 65.536 tokens | realizada en una H100 |
| Score Full privado | asignado por los mantenedores, no publicado |
| Cualificacion de latencia en RTX PRO 6000 | asignada por los mantenedores, no publicada |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son los del Decision Index edition 0.3.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 51,3 GB; en BF16 el backbone de 25,6 mil millones de parametros requiere aproximadamente 51 GB solo para pesos, mas memoria para la cabeza FP32 y el estado de atencion. Una GPU de 80 GB es el minimo practico observado.
- GPU recomendadas: H100 80GB (validado con ocho replicas, una GPU por replica) y RTX PRO 6000 (cualificacion de latencia asignada por los mantenedores, sin resultados publicados).
- Cabe en GPU de consumo: no disponible; con 25,6 mil millones de parametros en BF16 no cabe en GPUs de 24 GB sin cuantizacion, y no se documentan pesos cuantizados.
- Opciones de despliegue: el modelo requiere el kit Decision Index (commit 25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d) con Python 3.11, PyTorch 2.13.0 con CUDA 12.9, Transformers 5.16.1, Accelerate 1.14.0, safetensors 0.8.0, flash-attn 2.8.3, fla-core 0.5.2 y causal-conv1d 1.7.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de ejecucion: una GPU por replica, limite de entrada de 65.536 tokens, hasta 65.536 tokens con padding por lote fisico, hasta 64 secuencias y semilla 42.
- Latencia y throughput: no disponibles; la cualificacion de latencia en RTX PRO 6000 la asignan los mantenedores y no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dddd-decision-model-v1.0 | 25,6 mil millones | 65.536 | Puntuacion de decisiones tipadas sobre backbone Qwen3.8-27B | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B | 27 mil millones (segun denominacion) | no disponible | Generacion de texto | Apache 2.0 | Hugging Face |
| Modelos de clasificacion de intenciones tipo BANKING77/CLINC150 | no disponible | no disponible | Clasificacion supervisada | variable | variable |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada, por lo que la comparativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- El modelo no es un generador de texto: solo acepta peticiones Choice y Noul y devuelve puntuaciones; los usos conversacionales no estan soportados.
- La mezcla de entrenamiento se definio informada por benchmarks y hereda limitaciones de solapamiento entre fuentes, segun la propia model card.
- No se documentan sesgos conocidos ni evaluaciones de sesgo; la ausencia de datos no implica ausencia de sesgo.
- Riesgo de alucinacion: al puntuar opciones, el riesgo se traslada a puntuaciones mal calibradas sobre opciones fuera de distribucion; no hay datos publicados de calibracion.
- Limitaciones de contexto: las entradas que exceden los 65.536 tokens se reportan como no soportadas; la pregunta mas larga validada fue de 37.935 tokens.
- Idiomas soportados no declarados; el soporte multilingue solo puede inferirse de las fuentes de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero cada fuente de datos de entrenamiento conserva sus propios terminos, lo que puede afectar a la redistribucion o al uso comercial del modelo derivado.
- Dependencias muy especificas: requiere versiones concretas de PyTorch, CUDA, Transformers, flash-attn, fla-core y causal-conv1d, lo que complica el despliegue en entornos estandar.
- El checkpoint corresponde al paso final de entrenamiento (7.176) sin informacion sobre curvas de validacion ni sobreajuste.
- El score Full privado y la cualificacion de latencia en RTX PRO 6000 no se han publicado, por lo que el rendimiento en produccion no puede verificarse de forma independiente.
- Sin descargas ni likes registrados: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ernnnn/dddd-decision-model-v1.0
- Modelo base Qwen/Qwen3.8-27B (revision fijada): https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Tasksource typed decisions: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions/tree/8df2e5c9a33f19a2c2b8febf291c3acb0a91a8a8
- Open-Jev: https://huggingface.co/datasets/ZefanCai/Open-Jev-v1.1/tree/10ad6888333fa97f8c948192797bad3de3040802
- Salesforce APIGen (xlam-function-calling-60k): https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k/tree/26d14ebfe18b1f7b524bd39b404b50af5dc97866
- Salesforce APIGen-MT: https://huggingface.co/datasets/Salesforce/APIGen-MT-5k/tree/abc4a517d67c541f85f6470cbd8fd3186b36830e
- NVIDIA Llama-Nemotron Post-Training Dataset: https://huggingface.co/datasets/nvidia/Llama-Nemotron-Post-Training-Dataset/tree/ab2a40d258a6a4d9d4c277d702aeea445081766c
