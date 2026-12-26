# ggufvault/Ornith-1.5-9B-i1-GGUF

## Resumen

Ornith-1.5-9B-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo Ornith-1.5-9B de ornith-ai, preparada por ggufvault mediante cuantizacion ponderada con matriz de importancia (imatrix) en el formato IQ4_XS. El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, con capacidad multimodal de texto e imagen (pipeline image-text-to-text) y una plantilla de chat ChatML compatible con modo razonamiento.

Se trata de una publicacion de terceros orientada al despliegue local: los ficheros GGUF estan pensados para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio ocupa 6,2 GB, incluye el fichero de calibracion imatrix.dat y se distribuye bajo licencia MIT, lo que facilita su uso comercial.

Su relevancia radica en que permite ejecutar un modelo multimodal de casi 10.000 millones de parametros en hardware de consumo con una perdida de precision moderada, sin depender de infraestructura en la nube. Con 731 descargas y creado el 23 de diciembre de 2026, es una opcion reciente para flujos de trabajo con tool calling y conversacion multi-turno en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (edicion i1-GGUF con imatrix); el autor ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio ggufvault/Ornith-1.5-9B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B utiliza la arquitectura Qwen3_5ForConditionalGeneration, un transformer con capacidad de procesamiento de texto e imagen, como indican los tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`) presentes en su plantilla Jinja2 de chat. La plantilla admite modo razonamiento y tool calling mediante bloques `<tool_call>` con nombre y argumentos en JSON.

Esta version concreta no ha sido reentrenada: es una cuantizacion del modelo original de ornith-ai con llama.cpp. La cuantizacion i1-GGUF emplea una matriz de importancia generada sobre el corpus de calibracion bartowski_v6 (GGUFVault v6 Hybrid), que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo declarado es preservar el comportamiento en conversacion multi-turno, function calling, razonamiento matematico y codigo. La matriz imatrix.dat se distribuye dentro del repositorio, y la calibracion usa un objetivo tensorial bloqueado identificado como kaggle_27b_q8. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset original ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagen y, segun la plantilla, de video (tipo multimodal image-text-to-text), con tokens especiales de vision y video.
- Tool calling / function calling estructurado en JSON con etiquetas `<tool_call>`.
- Modo razonamiento (thinking) habilitado por la plantilla "Qwen / Thinking-Ready".
- Generacion de codigo y resolucion de problemas matematicos, avalada por el corpus de calibracion.
- Capacidad multilingue no documentada; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Despliegue local en escritorio: ejecutar el modelo en Ollama o LM Studio para asistentes personales sin conexion, aprovechando el formato GGUF IQ4_XS de 6,2 GB para reducir el consumo de memoria.
- Automatizacion de agentes con herramientas: integrar el modelo en un orquestador que exponga funciones mediante `<tools>` y consuma respuestas `<tool_call>` para tareas como consultas a APIs o manipulacion de ficheros.
- Atencion al cliente en entornos con datos sensibles: mantener conversaciones multi-turno en local, sin enviar informacion a terceros, con licencia MIT que facilita uso comercial.
- Analisis de capturas y documentos escaneados: usar la capacidad de imagen de la arquitectura Qwen3_5 para tareas de descripcion o extraccion de texto en pipelines locales.
- Asistencia a la programacion en IDE: servir el modelo a traves de llama.cpp con --jinja y el chat template embebido para autocompletado y explicacion de codigo.
- Razonamiento matematico asistido: aprovechar el corpus de calibracion con GSM8K y el modo thinking para resolver problemas paso a paso, verificables en un entorno sin red.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de evaluacion del modelo base (ornith_9b_eval.png) heredada de ornith-ai/Ornith-1.5-9B, pero no se muestran cifras numericas en texto. Los resultados de benchmarks del modelo base no estan disponibles como valores tabulados en la informacion proporcionada. No se han publicado resultados de benchmarks de la version cuantizada IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 5-6 GB para los pesos IQ4_XS, mas el overhead de contexto KV y buffers de llama.cpp; el modelo completo puede requerir del orden de 6-8 GB segun longitud de contexto.
- GPU recomendadas: RTX 3090, RTX 4080, RTX 4090, L4, A10G para inferencia comoda; A100 o H100 no son necesarias pero sirven para alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB de VRAM o mas, como RTX 4060 Ti 16 GB, RTX 4070 o superiores; en 6 GB puede ser ajustado con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF. El repositorio indica compatibilidad con la libreria transformers para la carga del modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-i1-GGUF | 9,65B | no disponible | GGUF IQ4_XS | MIT | Cuantizacion imatrix de Ornith-1.5-9B |
| ggufvault/Ornith-1.5-9B-GGUF | 9,65B | no disponible | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | MIT | Mismas base, cuantizacion estatica K-quants sin imatrix |
| ornith-ai/Ornith-1.5-9B | 9,65B | no disponible | safetensors originales | MIT | Modelo base sin cuantizar; mayor precision y VRAM |

No se dispone de datos de benchmarks de estas variantes en la informacion proporcionada para establecer comparativas de rendimiento numericas frente a modelos de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card.
- Riesgo de alucinacion: inherente a los modelos conversacionales de 9B; los resultados deben verificarse en dominios facticos o legales.
- Cuantizacion IQ4_XS: introduce perdida de precision respecto al modelo base en safetensors; en tareas sensibles a precision numerica (codigo largo, matematicas complejas) conviene validar contra Q6_K o Q8_0.
- Contexto e idiomas: longitud de contexto e idiomas soportados no estan documentados en esta ficha; el modelo base puede tener restricciones multimodales (sistema sin imagenes, segun la plantilla).
- Licencia MIT: permite uso comercial sin restricciones, pero el usuario debe cumplir los terminos del modelo base y de los datasets de calibracion citados.
- La plantilla de chat requiere `--jinja` en llama.cpp y los tokens EOS `<|im_end|>` / `<|im_start|>`; no usarlos correctamente degrada la calidad de las respuestas.
- Modelo base de terceros y cuantizacion de ggufvault: no hay garantia de soporte ni de parches continuados.

## Enlaces

- Repositorio quantization: https://huggingface.co/ggufvault/Ornith-1.5-9B-i1-GGUF
- Repositorio de cuantizaciones K-quants: https://huggingface.co/ggufvault/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- Fichero de calibracion: https://huggingface.co/ggufvault/Ornith-1.5-9B-i1-GGUF/resolve/main/imatrix.dat
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/resolve/main/assets/ornith_9b_eval.png
