# hyeminboo/Rotus-DeepEyesV2

## Resumen

Rotus-DeepEyesV2 es un modelo multimodal de tipo image-text-to-text desarrollado por hyeminboo (Hyemin Boo) y colaboradores, construido como un ajuste fino de DeepEyesV2_7B_1031, que a su vez se apoya en el backbone Qwen2.5-VL-7B. El modelo incorpora una etapa de post-entrenamiento denominada Rotus, orientada a la optimizacion de rechazos calibrados (calibrated refusal) en agentes multimodales que utilizan herramientas (tool-use agents). El objetivo es que el agente aprenda a rechazar preguntas que no pueden responderse a partir de la imagen y a explicar que evidencia falta.

La relevancia del modelo radica en que aborda un problema practico de los agentes multimodales de vision: la tendencia a alucinar respuestas cuando la imagen no contiene informacion suficiente. Rotus-DeepEyesV2 entrena explicitamente ese comportamiento de rechazo mediante aprendizaje por refuerzo sobre el dataset HARD, y se evalua con el benchmark HARD-X. El modelo tiene 8.292.166.656 parametros (aproximadamente 8,3 mil millones), se distribuye en formato safetensors bajo licencia Apache 2.0 y esta etiquetado para uso en ingles.

El modelo esta pensado para integraciones conversacionales y despliegues compatibles con text-generation-inference y endpoints, manteniendo la arquitectura del modelo base. Su publicacion esta asociada a un articulo aceptado en la conferencia AAAI (ano 2027 segun la cita del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2.5-VL (backbone Qwen2.5-VL-7B) |
| Parametros totales | 8.292.166.656 (aproximadamente 8,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Rotus-DeepEyesV2 conserva la arquitectura del modelo base DeepEyesV2_7B_1031, que a su vez se construye sobre el backbone Qwen2.5-VL-7B, un transformer multimodal de vision-lenguaje. El modelo no introduce cambios arquitectonicos propios; su aportacion es una etapa de post-entrenamiento denominada Rotus, descrita por el autor como una fase de calibracion que dota a los agentes existentes de un comportamiento de rechazo mas fiable.

El entrenamiento se realiza sobre el dataset HARD (hyeminboo/HARD) y utiliza aprendizaje por refuerzo (reinforcement-learning), segun las etiquetas del modelo. El objetivo de entrenamiento es que el agente rechace preguntas que no pueden responderse a partir de la imagen y explique que evidencia falta. La evaluacion se realiza con el benchmark HARD-X (hyeminboo/HARD-X). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni la presencia de etapas de RLHF o DPO mas alla de la senalada como reinforcement-learning.

## Capacidades

- Generacion de texto multimodal a partir de imagen y texto (pipeline image-text-to-text).
- Razonamiento visual sobre imagenes, con soporte de agentes y tool-use (etiquetas tool-use y agent).
- Comportamiento de rechazo calibrado: el modelo aprende a rechazar preguntas no respondibles desde la imagen y a explicar la evidencia faltante.
- Soporte conversacional multi-turno (etiqueta conversational).
- Capacidades de razonamiento multi-paso propias de un agente con herramientas, heredadas de DeepEyesV2.
- Soporte de function calling / tool calling segun las etiquetas del modelo y la documentacion del repositorio Rotus.
- Capacidades multilingues limitadas al ingles (language: en).
- No se dispone de informacion sobre modo de pensamiento (thinking), audio u otras capacidades especiales.

## Casos de uso

- Atencion al cliente con soporte visual: el modelo puede gestionar conversaciones multi-turno en las que el usuario envia una imagen (captura de pantalla, foto de un producto o de un error) y el agente debe responder o rechazar si la imagen no contiene la informacion necesaria, explicando que evidencia falta. El rechazo calibrado reduce respuestas inventadas.
- Verificacion de documentos e imagenes en pipelines de back-office: el agente puede revisar imagenes de facturas, formularios o tickets y rechazar explicitamente cuando un campo no es legible o no aparece, en lugar de alucinar un valor.
- Agentes multimodales con tool-use: integracion en flujos donde el agente combina la imagen con llamadas a herramientas (busqueda, calculo, consulta a APIs) y debe decidir cuando la herramienta no puede resolver la consulta por falta de evidencia visual.
- Moderacion y control de calidad de respuestas visuales: uso del comportamiento de rechazo para auditar si un sistema de vision-lenguaje esta respondiendo con seguridad cuando la imagen es ambigua o insuficiente.
- Asistentes de accesibilidad o descripcion de imagenes con honestidad sobre lo no visible: el modelo puede describir lo que si aparece y declarar explicitamente que parte de la consulta no puede responderse con la imagen dada.
- Investigacion en calibracion de rechazo: el modelo sirve como referencia reproducible para estudiar el equilibrio entre responder y rechazar en agentes multimodales, usando HARD y HARD-X como datos y benchmark.
- Evaluacion de robustez de agentes en produccion: despliegue en entornos de prueba para medir la tasa de rechazo correcto frente a preguntas no respondibles antes de adoptar el modelo en un sistema real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el benchmark HARD-X como evaluacion, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,3 mil millones de parametros, en precision completa (fp16/bf16) se requieren aproximadamente 16-17 GB de VRAM solo para los pesos, mas memoria para el procesador de vision y el contexto. En cuantizacion de 8 bits se estima alrededor de 8-9 GB y en 4 bits alrededor de 5-6 GB, aunque el autor no publica cifras oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con contexto largo y concurrencia; RTX 4090 (24 GB) es adecuada para inferencia en fp16 con margen limitado.
- Compatibilidad con GPU de consumo: si cabe en GPUs de consumo de gama alta como la RTX 4090 en fp16 y en GPUs con 8-12 GB mediante cuantizacion, aunque la informacion de cuantizacion no esta publicada por el autor.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta text-generation-inference) y endpoints compatibles (etiqueta endpoints_compatible). No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rotus-DeepEyesV2 | 8,3 mil millones | no disponible | Vision-lenguaje con rechazo calibrado y tool-use | Apache 2.0 | Hugging Face (hyeminboo/Rotus-DeepEyesV2) |
| DeepEyesV2_7B_1031 (modelo base) | no disponible en la informacion | no disponible | Agente multimodal con tool-use | no disponible | Hugging Face (honglyhly/DeepEyesV2_7B_1031) |
| Qwen2.5-VL-7B (backbone) | no disponible en la informacion | no disponible | Vision-lenguaje generalista | no disponible | no disponible |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al heredar el backbone Qwen2.5-VL, es previsible que arrastre los sesgos del modelo base, pero no se detallan.
- Riesgo de alucinacion: el modelo esta entrenado precisamente para reducir alucinaciones mediante rechazo calibrado, pero no se publican tasas de error ni garantias de que el rechazo sea siempre correcto.
- Limitaciones de contexto e idioma: el modelo esta etiquetado solo para ingles (language: en), por lo que el rendimiento en castellano u otros idiomas no esta garantizado. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del backbone, cuya licencia no se detalla en la informacion disponible.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que no existe validacion comunitaria publica. No se publican benchmarks ni requisitos de hardware oficiales. El despliegue depende de los repositorios Rotus y DeepEyesV2 para la configuracion de herramientas e inferencia.
- El modelo es un ajuste fino sobre un modelo base de terceros; los cambios de comportamiento se limitan a la etapa de rechazo calibrado y no mejoran necesariamente otras capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyeminboo/Rotus-DeepEyesV2
- Modelo base: https://huggingface.co/honglyhly/DeepEyesV2_7B_1031
- Dataset HARD: https://huggingface.co/datasets/hyeminboo/HARD
- Benchmark HARD-X: https://huggingface.co/datasets/hyeminboo/HARD-X
- Codigo Rotus: https://github.com/ewha-mmai/rotus
- Repositorio DeepEyesV2: https://github.com/Visual-Agent/DeepEyesV2
