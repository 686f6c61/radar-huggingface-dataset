# AlexHung29629/gemma4-26b-a4b-mopd-pinchbench-grpo-stage1-r3-step12

## Resumen

Este repositorio contiene un checkpoint consolidado (paso 12) de un ajuste fino con GRPO sobre el modelo `gemma4-26b-a4b-mopd-merged-student-78steps`, publicado por el usuario AlexHung29629. Se trata de un modelo derivado de la familia Gemma 4 con arquitectura de mezcla de expertos (MoE), de aproximadamente 25.800 millones de parametros totales y unos 4.000 millones de parametros activos por token, segun se deduce de la nomenclatura "26b-a4b". El entrenamiento se ha orientado especificamente a tareas de PinchBench (70 tareas) mediante aprendizaje por refuerzo con GRPO.

La relevancia de esta publicacion es doble. Por un lado, documenta un proceso de post-entrenamiento con RL sobre un modelo Gemma 4 MoE, una practica cada vez mas comun para mejorar el razonamiento y el seguimiento de instrucciones en tareas complejas. Por otro, el autor incluye los ficheros de eventos de TensorBoard del entrenamiento, lo que permite inspeccionar curvas de recompensa y metricas de entrenamiento. No obstante, se trata de un checkpoint intermedio (paso 12) de un run experimental, con cero descargas y sin model card detallada sobre capacidades, idiomas o evaluacion.

El modelo hereda la licencia Gemma de Google y esta sujeto a los terminos de uso de dicha familia. No se dispone de informacion publicada sobre resultados de benchmarks, composicion del dataset de entrenamiento mas alla de las 70 tareas de PinchBench, ni sobre el proceso de alineacion previo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Gemma 4 |
| Parametros totales | 25.805.936.206 (25,8 mil millones) |
| Parametros activos | aproximadamente 4 mil millones (segun nomenclatura "a4b") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones posteriores no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `gemma4-26b-a4b-mopd-merged-student-78steps`, un modelo Gemma 4 con arquitectura MoE de 25,8 mil millones de parametros totales y aproximadamente 4 mil millones activos. La nomenclatura sugiere un proceso previo de destilacion o mezcla de expertos ("mopd", "merged-student") sobre el que se ha aplicado este ajuste. El checkpoint aqui publicado corresponde al paso 12 de un entrenamiento con GRPO (Group Relative Policy Optimization), una variante de RL sin modelo critico que optimiza la politica comparando recompensas relativas dentro de un grupo de generaciones.

El entrenamiento se realizo sobre 70 tareas de PinchBench, con 12 prompts y 16 generaciones por paso. La infraestructura empleada fue de 8 GPU H200 para el entrenamiento y un nodo separado de 8 GPU H200 para la generacion con vLLM, lo que indica un pipeline de RL con inferencia desacoplada. Se incluyen los ficheros de eventos de TensorBoard bajo el directorio `tensorboard/`, pero no se publican transcripciones de rollouts ni credenciales. No hay informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset mas alla de PinchBench, ni sobre si hubo etapas previas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Gemma 4, aunque no se documentan explicitamente en esta model card.
- Razonamiento orientado a tareas de PinchBench: el ajuste con GRPO busca mejorar el desempeno en las 70 tareas de dicho benchmark.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: el checkpoint y sus eventos de TensorBoard permiten estudiar la evolucion de la recompensa durante un run GRPO sobre un modelo Gemma 4 MoE, util para reproducir o comparar metodos de RL.
- Evaluacion de tecnicas de post-entrenamiento: sirve como punto de comparacion frente al modelo base `gemma4-26b-a4b-mopd-merged-student-78steps` para medir el efecto del ajuste en tareas de PinchBench.
- Desarrollo de pipelines de RL con inferencia desacoplada: la configuracion descrita (8x H200 para entrenamiento y 8x H200 para generacion con vLLM) documenta un patron de despliegue replicable en entornos de investigacion.
- Experimentacion con modelos MoE de ~26B en entornos con recursos limitados: al tener solo ~4B parametros activos, la inferencia es mas economica que la de un modelo denso de 26B, lo que facilita su uso en laboratorios con GPUs de gama alta consumer o profesional.
- Base para ajustes posteriores: al ser un checkpoint intermedio, puede servir como inicializacion para continuar el entrenamiento con GRPO u otras tecnicas de RL.
- Analisis de robustez y alineacion: permite estudiar como un ajuste de RL de corta duracion (12 pasos) afecta al comportamiento del modelo en tareas especificas sin degradar capacidades generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de ~25,8B parametros, en precision BF16 se requieren aproximadamente 52 GB solo para pesos, mas overhead de activaciones y cache KV. En cuantizacion de 8 bits, unos 26 GB; en 4 bits, unos 13-15 GB.
- GPU recomendadas: para BF16, A100 80GB, H100 80GB o H200; para cuantizaciones de 8 bits, A100 40GB o RTX 6000 Ada; para 4 bits, RTX 4090 (24 GB) o RTX 3090 (24 GB) podrian ser suficientes para pesos, con margen limitado para contexto.
- Cabe en GPU consumer: si, en cuantizacion de 4 bits en RTX 4090 o RTX 3090, aunque con contexto reducido. En BF16 no cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: vLLM (empleado por el autor para generacion durante el entrenamiento), llama.cpp, Ollama, TGI, entre otros. La model card no detalla configuraciones recomendadas.
- Latencia y throughput estimados: no disponible. Al ser un MoE con ~4B parametros activos, el throughput deberia ser superior al de un modelo denso de 26B, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-26b-a4b-mopd-pinchbench-grpo-stage1-r3-step12 | 25,8B | ~4B | no disponible | Gemma | Hugging Face (0 descargas) |
| gemma4-26b-a4b-mopd-merged-student-78steps (modelo base) | 25,8B | ~4B | no disponible | Gemma | Hugging Face |
| Gemma 2 27B (referencia de familia) | 27B | denso | 8K | Gemma | Hugging Face |
| Mixtral 8x7B (referencia MoE) | 46,7B | ~12,9B | 32K | Apache 2.0 | Hugging Face |

La comparativa se limita a referencias de familia y arquitectura, ya que no se dispone de datos de rendimiento del modelo. El modelo base y este checkpoint comparten tamano y licencia; las alternativas MoE como Mixtral ofrecen mas parametros activos y contexto documentado, pero con licencia diferente.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 12 de un run de RL, por lo que no representa necesariamente el mejor estado del entrenamiento ni un modelo final pulido.
- Sin evaluacion publicada: no hay benchmarks, ni datos de idiomas, ni documentacion de capacidades mas alla de la herencia del modelo base.
- Sesgos conocidos: no documentados en esta model card; se heredan los del modelo base Gemma 4, no especificados aqui.
- Riesgo de alucinacion: no cuantificado; al ser un ajuste de RL sobre tareas especificas, podria aumentar la especializacion a costa de generalizacion.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: sujeto a los terminos de Gemma de Google, que imponen condiciones de uso comercial y de redistribucion. Es necesario revisar dichos terminos antes de un uso en produccion.
- Caveat para produccion: con cero descargas y sin validacion externa, no es recomendable para despliegues en produccion sin una evaluacion propia exhaustiva.
- Trazabilidad limitada: no se publican transcripciones de rollouts ni detalles del dataset de PinchBench, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-pinchbench-grpo-stage1-r3-step12
- Modelo base: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-merged-student-78steps
- Terminos de Gemma: https://ai.google.dev/gemma/terms
