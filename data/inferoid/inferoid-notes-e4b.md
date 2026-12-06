# Inferoid/inferoid-notes-e4b

## Resumen

inferoid-notes-e4b es un ajuste fino del modelo Gemma 4 E4B de Google, desarrollado por Inferoid y publicado en Hugging Face. Su proposito concreto es transformar transcripciones de reuniones en actas estructuradas en formato JSON (titulo, resumen, puntos clave, decisiones, tareas con responsable y fecha limite, y preguntas abiertas) ejecutandose integramente en local sobre Macs con Apple Silicon. Es, por tanto, un modelo especializado y no un modelo de proposito general.

El modelo parte de google/gemma-4-E4B-it y se distribuye cuantizado en 4 bits en formato MLX, con un peso total de aproximadamente 3,9 GB y 7.463.013.418 parametros segun los safetensors del repositorio. Esta pensado para Macs con 16 GB de memoria o mas, lo que lo situa en el segmento de inferencia on-device para hardware de consumo. La relevancia actual esta en que demuestra que un modelo local pequeno, especializado mediante ajuste fino, puede acercarse en cobertura y tasa de errores a un modelo frontera en la nube para una tarea acotada, manteniendo los datos de la reunion dentro del equipo del usuario.

La licencia es Apache 2.0 y el unico idioma declarado es el ingles. El modelo se publica junto a la aplicacion Inferoid Notes, que es la via de uso recomendada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E4B; detalles de la arquitectura base no disponibles) |
| Parametros totales | 7.463.013.418 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); otros formatos no disponibles |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de google/gemma-4-E4B-it, un modelo de la familia Gemma 4 de Google. La model card no detalla la arquitectura interna de la base (atencion, capas, mecanismos híbridos, etc.), por lo que ese dato se considera no disponible. El ajuste fino esta orientado a una unica tarea: generar actas de reunion en JSON a partir de transcripciones con errores tipicos de reconocimiento automatico del habla.

El entrenamiento se evaluo sobre 23 llamadas de negocio sinteticas no vistas en el ajuste, con transcripciones escritas que imitan errores de ASR y una duracion aproximada de 35 a 70 minutos de habla cada una. La model card no especifica el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal no es arquitectonica sino de producto: un modelo pequeno cuantizado a 4 bits que produce una salida estructurada y verificable (JSON con campos definidos) y que se ejecuta sin conexion en hardware de consumo.

## Capacidades

- Generacion de actas de reunion estructuradas en JSON con los campos titulo, resumen, puntos clave, decisiones, tareas (responsable y fecha limite) y preguntas abiertas.
- Procesamiento de transcripciones largas (35-70 minutos de habla) con errores de reconocimiento del habla.
- Extraccion de informacion: identificacion de responsables, fechas y decisiones a partir del texto de la llamada.
- Generacion de texto y conversacion (pipeline text-generation, etiqueta conversational).
- Ejecucion local en Apple Silicon mediante MLX, sin envio de datos a la nube.
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Actas automaticas de reuniones de equipo: el modelo recibe la transcripcion de la llamada y devuelve un JSON con resumen, decisiones y tareas, listo para volcar en un gestor de proyectos o en una wiki interna.
- Extraccion de tareas y responsables: a partir de una transcripcion, el modelo identifica quien se compromete a que y con que fecha limite, lo que permite generar tickets de forma semiautomatica.
- Documentacion de reuniones con clientes en entornos con requisitos de confidencialidad: al ejecutarse en local, las transcripciones no salen del portatil del usuario, lo que encaja en sectores regulados.
- Resumen de llamadas de soporte o ventas: el JSON de salida (puntos clave, decisiones, preguntas abiertas) puede alimentar un CRM o un sistema de seguimiento de casos.
- Automatizacion de notas en herramientas internas: integracion via `mlx_lm.server` en un puerto local para que una aplicacion de escritorio o un script consuma el endpoint y procese lotes de transcripciones.
- Prototipado de pipelines de ASR + LLM en Mac: sirve como componente de resumen en una cadena local de reconocimiento de voz y postprocesado, sin depender de APIs externas.
- Generacion de borradores de actas para revision humana: el modelo produce una primera version estructurada que una persona revisa y corrige antes de publicarla.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 23 llamadas de negocio sinteticas no vistas (cada celda muestra el veredicto de dos jueces independientes, GPT-6.1 Sol / Grok 4.6):

| Modelo | Cobertura | Errores por llamada | Utilidad (1-10) | Tiempo mediano por llamada (M4, 24 GB) |
|---|---|---|---|---|
| inferoid-notes-e4b | 96,7% / 97,1% | 3,0 / 2,9 | 7,9 / 7,3 | 40 s |
| Claude Opus 5.5 (nube) | 98,9% / 98,6% | 3,2 / 3,0 | 8,8 / 8,0 | nube |
| Gemma 4 E4B sin ajuste (22 llamadas) | 89,6% / 89,4% | 1,3 / 1,1 | 8,2 / 7,4 | 37 s |

Segun el autor, el modelo ajustado captura mucha mas informacion (cobertura) con una tasa de errores similar a la del modelo frontera; el modelo base comete menos errores porque escribe mucho menos. Los errores se definen como afirmaciones no respaldadas por la llamada (responsable equivocado, pregunta inventada, suposicion presentada como hecho). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 3,9 GB para los pesos en 4 bits; el autor recomienda Macs con 16 GB de memoria o mas.
- GPU: Apple Silicon (probado en un M4 con 24 GB); no se declara soporte para GPU NVIDIA ni AMD.
- Cabe en hardware de consumo: si, en Macs con Apple Silicon y 16 GB o mas.
- Despliegue: `mlx-lm` (servidor local con `mlx_lm.server --model Inferoid/inferoid-notes-e4b --port 8090`) o la aplicacion Inferoid Notes (`uv tool install git+https://github.com/inferoid/inferoid` y `inferoid add notes`).
- Latencia: 40 s de mediana por llamada en un M4 de 24 GB (frente a 37 s del modelo base sin ajuste).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inferoid-notes-e4b | 7,46 B (4 bits) | no disponible | Actas de reunion en local (MLX) | Apache 2.0 | Hugging Face |
| Gemma 4 E4B (base, google/gemma-4-E4B-it) | no disponible | no disponible | Proposito general | no disponible | Hugging Face |
| Claude Opus 5.5 | no disponible | no disponible | Proposito general en nube | propietaria | API en nube |

La comparacion con modelos especializados en actas de reunion de tamano similar no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia medible es la cobertura (96,7-97,1% frente a 89,6-89,4%) a costa de una mayor tasa de errores absolutos (3,0-2,9 frente a 1,3-1,1), atribuible a que el ajustado genera notas mas extensas.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara ningun otro idioma.
- La evaluacion se realizo sobre llamadas sinteticas, no sobre grabaciones de reuniones reales; el rendimiento en produccion puede diferir.
- Riesgo de alucinacion: la propia model card reporta una media de 2,9-3,0 afirmaciones no respaldadas por la llamada, incluyendo responsables equivocados y suposiciones presentadas como hechos.
- La cobertura alta se consigue generando mas texto, lo que aumenta la superficie de error; requiere revision humana antes de usar las actas como registro oficial.
- Dependencia del ecosistema MLX y de Apple Silicon: no hay pesos GGUF ni soporte declarado para CUDA.
- Dependencia del formato de prompt de Gemma 4 (sin token de razonamiento); un prompt distinto puede degradar la calidad.
- Aunque la licencia es Apache 2.0, el modelo deriva de Gemma 4; conviene revisar las condiciones de la licencia del modelo base para uso comercial.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla de las 23 llamadas sinteticas.
- El repositorio tiene un volumen de descargas bajo (102) y ningun like, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Inferoid/inferoid-notes-e4b
- Repositorio de la aplicacion Inferoid: https://github.com/inferoid/inferoid
- Prompt de sistema usado por la app (Engine.swift): https://github.com/inferoid/inferoid/blob/main/apps/notes/Sources/InferoidNotes/Engine.swift
- Modelo base: google/gemma-4-E4B-it (referenciado en la model card; URL no proporcionada)
