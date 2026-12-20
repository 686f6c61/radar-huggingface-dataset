# llamaarc/Muse-Glimmer-1.5-30B-int4-ov

## Resumen

Muse-Glimmer-1.5-30B-int4-ov es una exportacion a formato OpenVINO IR del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por meta-models. El repositorio, publicado por el usuario llamaarc, convierte los pesos originales a precision int4 para su despliegue optimizado sobre hardware Intel (CPU y GPU Arc) mediante OpenVINO y OpenVINO.GenAI.

El modelo base es un modelo de 30.000 millones de parametros con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. La exportacion se realizo con optimum-intel 2.3.1 usando cuantizacion int4 con ratio 0.9, todas las capas y group-size-fallback ajustado, lo que reduce de forma sustancial el peso en memoria frente a los pesos en punto flotante.

Su relevancia radica en que permite ejecutar un modelo multimodal de 30B en una GPU Intel Arc con al menos 24 GB de VRAM, un escenario que normalmente queda fuera del alcance de GPUs de consumo. La licencia Apache 2.0 facilita el uso comercial y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (weight-format int4, ratio 0.9, all-layers) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (exportado con optimum-intel 2.3.1) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. El pipeline declarado es image-text-to-text, lo que indica que el modelo combina un codificador visual con un modelo de lenguaje para procesar entradas multimodales. El nombre indica 30B parametros totales, pero no se especifica si emplea una arquitectura densa o MoE, ni el numero de capas, dimensiones o mecanismo de atencion.

Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas del modelo base. La unica informacion tecnica concreta corresponde al proceso de exportacion: se aplico un parche al `chat_template.jinja` para que la libreria Minja de openvino.genai pudiera procesarlo, y se uso cuantizacion int4 con ratio 0.9 sobre todas las capas. El modelo requiere OpenVINO 2026.5.1 o superior, OpenVINO.GenAI 2026.5.1 o superior y transformers 5.15.1.

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen y texto), segun el pipeline image-text-to-text.
- Modo de razonamiento activable mediante el flag `--enable-thinking true` en el runtime llamaarc.
- Procesamiento de imagenes y videos en el chat template (se observan reemplazos de etiquetas `<image>` y `<video>` en el parche aplicado).
- Soporte de decodificacion especulativa mediante un modelo asistente separado (llamaarc/Muse-Glimmer-1.5-30B-assistant-int4-ov).
- Soporte de prefix caching y control de tokens por lote en el runtime llamaarc.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en estacion de trabajo Intel: desplegar el modelo en una GPU Intel Arc con 24 GB de VRAM para responder preguntas sobre imagenes en local, sin depender de la nube, gracias a la exportacion int4 y al runtime OpenVINO.
- Analisis de documentos con imagenes: procesar capturas de pantalla, diagramas o formularios escaneados junto con preguntas en texto para extraer informacion estructurada, aprovechando el pipeline image-text-to-text.
- Generacion de descripciones y resumenes visuales: crear descripciones de imagenes o resumenes de contenido visual para catalogos, accesibilidad o indexacion, con el modo thinking activado cuando se requiere razonamiento previo.
- Prototipado de agentes multimodales: usar el modelo como nucleo de un agente que recibe imagenes y texto y ejecuta razonamiento multi-paso con `--enable-thinking true`, integrerandolo en pipelines personalizados via llamaarc worker.
- Aceleracion de inferencia en produccion: combinar el modelo principal con el modelo asistente int4-ov para decodificacion especulativa, reduciendo la latencia de generacion en despliegues con GPU Arc.
- Evaluacion de modelos en entornos Intel: servir como referencia para comparar el rendimiento de modelos de 30B multimodal en hardware Intel frente a GPUs NVIDIA, usando el export OpenVINO como base reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al menos 24 GB en GPU Intel Arc, segun la model card. La cuantizacion int4 con ratio 0.9 reduce el peso respecto a los pesos originales, pero no se indica el tamano exacto del checkpoint en disco.
- GPU recomendadas: Intel Arc con 24 GB o mas de VRAM (el ejemplo usa GPU.1). No se mencionan GPUs NVIDIA ni AMD para este export.
- Cabe en consumer GPU: si, en GPUs Intel Arc de gama alta con 24 GB. No se indica compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: runtime llamaarc en modo worker (`llamaarc worker --model hf://... --device GPU.1`), con opciones como `--max-num-batched-tokens`, `--max-tokens` y `--enable-prefix-caching`. Requiere OpenVINO 2026.5.1+, OpenVINO.GenAI 2026.5.1+ y transformers 5.15.1.
- Latencia y throughput: no disponible. La model card sugiere usar el modelo asistente llamaarc/Muse-Glimmer-1.5-30B-assistant-int4-ov para una aceleracion significativa de la generacion de tokens, pero no aporta cifras.

## Comparativa con modelos similares

No se dispone de datos suficientes sobre el modelo base ni sobre alternativas comparables en la informacion proporcionada para elaborar una comparativa con numeros. Como referencia estructural, este export se diferencia de otros formatos del mismo modelo base por estar optimizado para OpenVINO IR e int4, lo que lo hace especifico para hardware Intel frente a exportaciones GGUF o safetensors orientadas a otros runtimes.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-int4-ov | 30B | no disponible | apache-2.0 | OpenVINO IR int4 |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | no disponible | no disponible |
| Muse-Glimmer-1.5-30B-assistant-int4-ov | no disponible | no disponible | no disponible | OpenVINO IR int4 |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni riesgos de alucinacion del modelo base; deben evaluarse antes de un uso en produccion.
- No se especifica la longitud de contexto soportada ni los idiomas cubiertos, lo que impide garantizar su comportamiento en castellano o en contextos largos.
- El export esta ligado a versiones concretas de software (OpenVINO 2026.5.1+, OpenVINO.GenAI 2026.5.1+, transformers 5.15.1); versiones anteriores pueden no ser compatibles.
- Requiere hardware Intel con al menos 24 GB de VRAM en GPU Arc; no se documenta funcionamiento en CPU ni en GPUs de otros fabricantes.
- El chat template original tuvo que parchearse para funcionar con Minja; cualquier modificacion del template debe replicar esos cambios.
- Aunque la licencia es Apache 2.0, no se dispone de informacion sobre las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B, que conviene verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion del export.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/llamaarc/Muse-Glimmer-1.5-30B-int4-ov
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente: https://huggingface.co/llamaarc/Muse-Glimmer-1.5-30B-assistant-int4-ov
