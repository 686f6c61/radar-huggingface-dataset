# Godlydonuts/halo-nemotron-massive

## Resumen

Halo Nemotron Massive es un adaptador LoRA de rango ocho entrenado por el usuario Godlydonuts sobre el modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B-BF16, una arquitectura Mixture of Experts (MoE) con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El adaptador se ha desarrollado en el marco de la competicion White Circle Halo Competition, en la pista `ft-nemotron`, y su objetivo concreto es la extraccion conjunta de intencion y slots (intent and slot filling) en peticiones multilingues.

El problema que aborda es la baja precision de los modelos generativos generalistas al estructurar peticiones de usuario en formato JSON tipado, especialmente en idiomas de bajos recursos como fines, tailandes y urdu. Segun la model card, el adaptador eleva la precision conjunta de intencion y slots literales del 6,0 % al 29,6 % sobre 72 peticiones retenidas, manteniendo una tasa de salida JSON valida del 100 % y reduciendo el numero de tokens generados a menos de la mitad.

El modelo es relevante como ejemplo de ajuste fino eficiente sobre un MoE grande para tareas de extraccion estructurada, y porque documenta de forma poco habitual tanto las ganancias como las regresiones (57 mejoras y 6 regresiones en la evaluacion principal; 8 mejoras y 13 regresiones en el panel de capacidad general). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB, lo que sugiere que los pesos no estan subidos o que el artefacto es un adaptador de muy pocos parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 8 sobre base MoE transformer (NVIDIA Nemotron 3.5 Lightning) |
| Parametros totales | 30B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | 3B aproximados en el modelo base (MoE A3B); no disponible para el adaptador |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | no disponible en la model card; la evaluacion cubre fines, tailandes y urdu |
| Licencia | OpenMDW 1.1 (se retienen la licencia y avisos del modelo base) |
| Formato de pesos | safetensors (adaptador LoRA) con sidecar de router en FP32 |
| Libreria | transformers |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revision a9904d24bcc1d289a1950fa9d2b978c47cf903b9) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango ocho con un sidecar de router en FP32 separado, pensado para cargarse mediante el merge nativo de Halo en el repositorio fuente, usando exactamente la revision del modelo base indicada. El modelo base es NVIDIA Nemotron 3.5 Lightning 30B-A3B-BF16, un transformer con capas Mixture of Experts en el que se activan aproximadamente 3.000 millones de parametros por token; la model card no detalla la composicion interna de capas, el numero de expertos ni la longitud de contexto.

El entrenamiento se realizo sobre 900 peticiones de entrenamiento del dataset MASSIVE 1.1 anotadas manualmente, en el marco de la competicion White Circle Halo. No se especifica el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se hizo sobre 72 peticiones retenidas de fines, tailandes y urdu, con semillas 42, 391 y 2026, prompt `compact` y el mismo presupuesto de respuesta en ambos lados de la comparacion. El split aisla la exposicion posterior al entrenamiento por idioma e ID de enunciado original, aunque se desconoce la exposicion previa del modelo base a datos publicos de MASSIVE. El fichero `inference_files.json` registra los hashes de los checkpoints.

## Capacidades

- Extraccion conjunta de intencion y slots en formato JSON tipado a partir de peticiones de usuario.
- Generacion de JSON valido de forma consistente: 216 de 216 salidas validas en la evaluacion.
- Procesamiento multilingue, con evaluacion explicita en fines, tailandes y urdu.
- Generacion de texto conversacional y de respuestas de formato corto (presupuesto `compact`).
- Razonamiento general preservado parcialmente: 129 de 192 en MMLU frente a 134 de 192 del base.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistentes de voz multilingues: el adaptador convierte la transcripcion de una peticion en un JSON con intencion y slots, lo que permite enrutar la peticion a la accion adecuada en idiomas como fines, tailandes o urdu, donde el modelo base falla en la mayoria de intentos.
- Automatizacion de atencion al cliente: clasificacion de la intencion de cada mensaje y extraccion de entidades (producto, fecha, ubicacion) para enrutar tickets o rellenar formularios sin intervencion humana.
- Procesamiento de comandos en interfaces conversacionales: conversion de lenguaje natural a parametros estructurados para APIs internas, aprovechando la tasa de JSON valido del 100 % observada en la evaluacion.
- Enriquecimiento de datasets de dialogos: uso del adaptador para preanotar intenciones y slots en corpus multilingues y reducir el coste de anotacion manual antes de una revision humana.
- Investigacion en ajuste eficiente de MoE: el adaptador sirve como referencia reproducible de LoRA de rango 8 sobre un MoE de 30B con evaluacion pareada y registro de regresiones, util para estudiar el equilibrio entre especializacion y capacidad general.
- Evaluacion comparativa de pipelines de extraccion estructurada: al incluir comandos de juez y hashes de checkpoints, permite reproducir la comparacion base frente a adaptador en entornos de investigacion.
- Reduccion de coste de inferencia en produccion: la generacion pasa de 9.610 a 4.555 tokens y de 324,3 s a 155,5 s de tiempo de pared en la evaluacion, lo que abarata el despliegue de la tarea de slot filling.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 216 intentos pareados (72 peticiones x 3 semillas) en fines, tailandes y urdu:

| Metrica | Base | Adaptador |
|---|---:|---:|
| Peticiones completas correctas | 13/216 | 64/216 |
| Intencion correcta | 126/216 | 142/216 |
| Todos los slots tipados correctos | 21/216 | 78/216 |
| Salidas JSON validas | 216/216 | 216/216 |
| Micro-F1 de slots | 21,2 % | 33,7 % |
| Tokens generados | 9.610 | 4.555 |
| Tiempo de generacion (s) | 324,3 | 155,5 |
| MMLU | 134/192 | 129/192 |

La evaluacion registra 57 mejoras y 6 regresiones sobre 216 intentos pareados; el panel de capacidad general registra 8 mejoras y 13 regresiones.

## Requisitos de hardware

- El modelo base tiene 30B parametros totales y unos 3B activos por token, por lo que en BF16 requiere del orden de 60 GB de VRAM solo para los pesos; el adaptador anade una cantidad marginal.
- GPU recomendadas para el base en BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU con A6000 de 48 GB.
- En GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) no cabe el base en BF16; seria necesario cuantizar, y la model card no documenta cuantizaciones del adaptador ni su compatibilidad con GGUF.
- Opciones de despliegue: transformers con el merge nativo de Halo segun las instrucciones del repositorio fuente; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia observada en la evaluacion: 324,3 s para 9.610 tokens con el base y 155,5 s para 4.555 tokens con el adaptador, sobre un hardware no especificado en la model card.
- El repositorio ocupa 0,0 GB, por lo que conviene verificar la disponibilidad real de los pesos antes de planificar el despliegue.

## Comparativa con modelos similares

No se dispone de datos de otros adaptadores de la misma competicion ni de resultados publicados de alternativas comparables en la informacion proporcionada. La comparacion disponible es unicamente contra el modelo base:

| Modelo | Parametros | Contexto | Slot micro-F1 | JSON valido | MMLU | Licencia |
|---|---|---:|---:|---:|---:|---|
| Halo Nemotron Massive (adaptador) | 30B totales / ~3B activos | no disponible | 33,7 % | 216/216 | 129/192 | OpenMDW 1.1 |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (base) | 30B totales / ~3B activos | no disponible | 21,2 % | 216/216 | 134/192 | OpenMDW 1.1 |

## Limitaciones y advertencias

- El adaptador se entrena solo con 900 peticiones de MASSIVE 1.1, por lo que la cobertura de dominios e intenciones es limitada.
- La precision conjunta de intencion y slots alcanza el 29,6 %, lo que implica que mas de dos tercios de las peticiones retenidas siguen siendo incorrectas en la evaluacion.
- Se observan regresiones en capacidad general: MMLU baja de 134/192 a 129/192, y el panel general registra 13 regresiones frente a 8 mejoras.
- Se desconoce la exposicion previa del modelo base a datos publicos de MASSIVE, lo que puede inflar o distorsionar las cifras del base.
- La evaluacion cubre solo fines, tailandes y urdu; no hay datos de rendimiento en castellano ni en otros idiomas.
- No se documentan sesgos conocidos, comportamiento ante entradas malformadas ni robustez frente a prompt injection.
- Riesgo de alucinacion en la generacion de slots no presentes en la peticion, aunque la tasa de JSON valido fue del 100 % en la evaluacion.
- La licencia OpenMDW 1.1 se hereda del modelo base; conviene revisar sus terminos antes de un uso comercial.
- El despliegue exige usar exactamente la revision del base indicada y el merge nativo de Halo; no se garantiza compatibilidad con otras rutas de carga.
- El repositorio muestra 0 descargas y un tamano de 0,0 GB, lo que hace recomendable verificar la integridad de los artefactos antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Godlydonuts/halo-nemotron-massive
- Demo y comandos de juez: https://huggingface.co/spaces/Godlydonuts/halo-nemotron-massive
- Codigo fuente y comandos de juez: https://github.com/GodlyDonuts/halo/tree/ft-nemotron-massive
- Dataset de entrenamiento y receta: https://huggingface.co/datasets/Godlydonuts/halo-nemotron-massive-train
- Dataset de evaluacion: https://huggingface.co/datasets/Godlydonuts/halo-nemotron-massive-eval
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
