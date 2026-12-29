# ggufvault/Affine-I-9B-i1-GGUF

## Resumen

Affine-I-9B-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo Affine-I-9B, publicada por el usuario ggufvault. El modelo original, desarrollado por affine-sn120, deriva a su vez de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y emplea la arquitectura Qwen3_5ForConditionalGeneration con aproximadamente 9.410 millones de parametros (8.953.803.264 segun los metadatos del Hub).

El paquete ofrece cuantizacion no lineal IQ4_XS generada con llama.cpp e imatrix, con proteccion en tensores de salida y embeddings en Q8_0, lo que permite ejecutar un modelo de casi 9.400 millones de parametros en hardware de consumo con una perdida de calidad controlada. La calibracion se realizo sobre un corpus hibrido multidisciplinar (chat, tool calling, codigo, razonamiento matematico) que busca preservar el rendimiento en tareas de agente y programacion tras la cuantizacion.

Su relevancia actual radica en que el modelo base esta orientado a agentes, programacion, contexto largo y razonamiento, y esta version GGUF reduce el coste de despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con licencia MIT que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration |
| Parametros totales | 9,41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | IQ4_XS con imatrix y proteccion Q8_0 en tensores de salida y embeddings |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizacion IQ4_XS); el repositorio de cuantizaciones K-quant estandar esta separado |
| Modelo base | affine-sn120/Affine-I-9B |
| Linaje | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B |
| Plantilla de chat | ChatML (Qwen / preparada para etiquetas think), Jinja con soporte para `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 6,1 GB |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, una implementacion multimodal de tipo transformer con capacidad declarada de image-text-to-text segun los tags del repositorio. La version publicada aqui no incorpora entrenamiento propio: es una cuantizacion post-entrenamiento del modelo Affine-I-9B realizado por ggufvault mediante llama.cpp con cuantizacion no lineal IQ4_XS y fichero de importancia (imatrix) para asignar mayor precision a los tensores mas sensibles.

La calibracion se realizo con el corpus denominado GGUFVault v6 Hybrid, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada cubre conversacion multiturno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. El perfil de cuantizacion (`kaggle_27b_q8`, referencia bartowski_v6) protege los tensores de salida y embeddings con Q8_0 para reducir el impacto de la cuantizacion en la generacion final. La plantilla de chat es ChatML heredada del modelo base, con soporte para turnos de tool calling mediante etiquetas `tool_call` y preparada para el modo de razonamiento con etiquetas think.

## Capacidades

- Generacion de texto conversacional multirrol con plantilla ChatML y tokens de parada `<|im_start|>` / `<|im_end|>`.
- Razonamiento y resolucion de problemas, con soporte de modo de pensamiento (etiquetas think) heredado del linaje Qwen/MiMo.
- Generacion de codigo y tareas de ingenieria de software (el modelo base reporta resultados superiores a Qwen3.5-9B en SWE Verified, SWE Pro y benchmarks de codigo en miniatura).
- Function/tool calling mediante el formato `<tools>...</tools>` y respuestas `<tool_call>` en JSON, integrable en agentes.
- Capacidades de agente y ejecucion de tareas terminal (Terminal Bench, Toolathlon en el modelo base).
- Capacidades de vision de nivel de modelo (image-text-to-text en tags y plantilla Jinja con marcadores de imagen, audio y video); no confirmado en la cuantizacion GGUF.
- Contexto clasificado como long-context en los tags, aunque la longitud exacta no esta disponible.
- Compatibilidad con endpoints y despliegue en llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la API de OpenAI.

## Casos de uso

- Asistente de programacion local: el modelo puede generar codigo, explicar errores y sugerir parches en un entorno de desarrollo sin conexion gracias al formato GGUF y a la integracion con Ollama o LM Studio. Es adecuado por su linaje de destilacion Qwen/MiMo orientado a codigo y por los resultados de SWE Verified del base.
- Agente de automatizacion con tool calling: los pipelines pueden enviar definiciones `<tools>` en el prompt y recibir llamadas estructuradas `<tool_call>`, habilitando automatizaciones multi-paso de consulta de sistemas, ejecucion de scripts y gestion de tareas. Es adecuado porque el calibrado cubre tool calling y el modelo base puntua alto en Toolathlon y AutomationBench.
- Atencion al cliente automatizada: la ventana de contexto long-context declarada permite mantener conversaciones multiturno extensas con historial de soporte. Es adecuado para entornos sensibles a coste donde no se quiere depender de una API en la nube.
- Razonamiento matematico y analitico: la calibracion incluye gsm8k y el modelo base soporta modo de pensamiento; util para asistentes de tutorizacion o generacion de explicaciones paso a paso.
- Despliegue en estaciones de trabajo para desarrolladores: el archivo GGUF de ~6,1 GB en el repositorio (con variantes IQ4_XS) permite ejecutarlo en GPU de consumo de 8-16 GB VRAM o en CPU con llama.cpp, sin necesidad de infraestructura cloud.
- Procesamiento de preguntas y respuestas documentales locales: combinado con un cliente compatible con la plantilla ChatML y --jinja, el modelo puede usarse en entornos con datos sensibles, ya que la licencia MIT permite uso comercial interno.
- Análisis y automatizacion en terminal: el modelo base reporta buenos resultados en Terminal Bench y JobBench, lo que lo hace util para agentes que generan comandos shell o gestionan tareas de escritorio automatizadas.

## Benchmarks y rendimiento

Los datos de la model card corresponden al modelo base (MiMo-V2.6-Distill-Qwen-9B), antes de la cuantizacion, y se comparan con Qwen3.5-9B. No se han publicado resultados de benchmarks especificos del modelo cuantizado IQ4_XS en la informacion disponible.

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Cyber | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Vision | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

## Requisitos de hardware

- VRAM estimada para inferencia con IQ4_XS: aproximadamente 5-6 GB solo de pesos, mas overhead de contexto y runtime; en la practica se recomienda un minimo de 8 GB de VRAM para contexto moderado y 12-16 GB para contextos largos.
- GPU recomendadas: adecuado para RTX 4070, RTX 4080, RTX 4090, RTX 3090, L4, A10G, A100 y H100. En GPUs de datacenter puede servir varias peticiones concurrentes.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, 3090). En 8 GB puede requerir contexto reducido.
- Ejecucion en CPU: viable con llama.cpp y Ollama, con RAM recomendada de al menos 8-16 GB; el rendimiento es sensiblemente inferior al de GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con API de OpenAI. La plantilla Jinja integrada permite uso con `--jinja`.
- Latencia y throughput: no disponible en la informacion proporcionada. Dependen del backend, la GPU y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Affine-I-9B-i1-GGUF (este) | 9,41B | no disponible (etiquetado long-context) | Cuantizacion IQ4_XS del base; benchmarks del base en tabla superior | MIT | GGUF en Hugging Face |
| Affine-I-9B (base) | 9,41B | no disponible | SWE Verified 61,1; SWE Pro 44,6; Toolathlon 35,2 | MIT | Pesos completos en Hugging Face |
| Qwen3.5-9B | no disponible | no disponible | SWE Verified 60,0; SWE Pro 32,0; Toolathlon 25,9 | no disponible | no disponible |
| MiMo-V2.6-Distill-Qwen-9B | no disponible | no disponible | SWE Verified 61,1; SWE Pro 44,6; MiMo General 62,2 | no disponible | Hugging Face (XiaomiMiMo) |

Los tres modelos comparten linaje Qwen/MiMo; las diferencias de rendimiento se concentran en tareas de agente y programacion, donde MiMo/Affine superan a Qwen3.5-9B de forma notable (Toolathlon 35,2 frente a 25,9; SWE Pro 44,6 frente a 32,0). La ventaja de esta ficha es la disponibilidad en GGUF cuantizado para despliegue local.

## Limitaciones y advertencias

- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo base; no hay benchmarks publicados del modelo cuantizado, por lo que los resultados de la tabla corresponden al base sin cuantizar.
- El modelo tiene riesgo de alucinacion estandar en LLM de este tamano; en tareas de codigo y tool calling requiere validacion y tests automaticos.
- La longitud de contexto exacta y los idiomas soportados no estan documentados; aunque los tags mencionan long-context, no se puede asumir un valor concreto sin verificar la configuracion del modelo base.
- Las capacidades de vision y audio aparecen en la plantilla Jinja y en los tags, pero no se confirma que la cuantizacion GGUF las soporte en la practica con los runtime habituales.
- El modelo es un derivado cuantizado, no un modelo entrenado por ggufvault; los problemas de la version base (sesgos, calidad) se heredan.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones de los modelos intermedios (Affine-I-9B y MiMo-V2.6-Distill-Qwen-9B) antes de un despliegue en produccion.
- El repositorio tiene 0 likes y 1.338 descargas en la fecha de la informacion; es un modelo reciente (creado el 20 de diciembre de 2026), por lo que la comunidad y el soporte son limitados.
- El perfil de cuantizacion (`kaggle_27b_q8`) y la mezcla de calibracion pueden no alinearse perfectamente con dominios muy especializados (medico, legal, idiomas poco representados).

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ggufvault/Affine-I-9B-i1-GGUF
- Modelo base: https://huggingface.co/affine-sn120/Affine-I-9B
- Linaje MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Cuantizaciones K-quant estandar: https://huggingface.co/ggufvault/Affine-I-9B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
