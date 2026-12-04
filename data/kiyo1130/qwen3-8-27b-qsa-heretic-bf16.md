# Kiyo1130/Qwen3.8-27B-QSA-Heretic-BF16

## Resumen

Qwen3.8-27B-QSA-Heretic-BF16 es un ajuste fino del modelo higa2515/Qwen3.8-27B-QSA-BF16, publicado por el usuario Kiyo1130 en Hugging Face. Se trata de la "Trial #100 (v2)", una edicion realizada con la herramienta Heretic (proyecto de p-e-w) sobre el checkpoint padre, guardada directamente en BF16 en lugar de reconstruirse desde la exportacion NF4 de la v1. El modelo conserva la arquitectura QSA (sparse attention, atencion dispersa) del modelo base, con 27.833.862.896 parametros totales y un repositorio de 55,8 GB en safetensors.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo entrenado desde cero, sino de una modificacion de pesos orientada a alterar el comportamiento de rechazo (el sufijo "Heretic" alude a la herramienta que reduce el over-refusal). El autor documenta una validacion tecnica concreta: los 1.279 nombres de tensores esperados estan presentes, los 80 tensores del indexador QSA y los 15 tensores MTP coinciden con los pesos del padre, y la divergencia KL del primer token sobre el conjunto de evaluacion de la prueba es de 0,00731.

La model card es explicitamente cauta: advierte de que la KL mide la diferencia entre distribuciones de probabilidad predichas y no la precision ni la equivalencia de comportamiento. En un panel separado de 24 prompts benignos, tanto el padre como el #100 obtuvieron 0/24 rechazos explicitos, lo que no demuestra una reduccion del over-refusal ni informa sobre el manejo de peticiones daninas. El checkpoint esta pensado para inferencia de texto y no se valido la generacion multimodal ni MTP en las pruebas de humo de la version GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion dispersa QSA (qwen3_5_qsa), incluye tensores MTP |
| Parametros totales | 27.833.862.896 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF en repositorio complementario (cuantizaciones concretas no disponibles) |
| Idiomas soportados | en, ja, zh (segun tags de la model card); resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio complementario |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint padre higa2515/Qwen3.8-27B-QSA-BF16, identificada en los tags como qwen3_5_qsa. Se trata de un transformer con atencion dispersa (QSA, sparse attention), segun los tags "qsa" y "sparse-attention", y con 27.833.862.896 parametros totales. El checkpoint incluye 1.279 tensores, de los cuales 80 corresponden al indexador QSA y 15 a MTP (multi-token prediction), y el autor confirma que estos coinciden con los pesos del modelo padre. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

El proceso de edicion no es un reentrenamiento: se aplico la herramienta Heretic sobre el checkpoint padre y se guardo el resultado directamente en BF16. La validacion reportada incluye la presencia de todos los tensores esperados y una divergencia KL del primer token de 0,00731 sobre el conjunto de evaluacion de la prueba. El autor subraya que esta metrica no mide precision ni equivalencia conductual. No se documentan innovaciones adicionales de decodificacion especulativa mas alla de la presencia de tensores MTP, cuyo funcionamiento no se valido en las pruebas GGUF v2.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y respuesta multi-turno, heredados del modelo base Qwen.
- Soporte multilingue limitado a en, ja y zh segun los tags de la model card.
- Presencia de tensores MTP (multi-token prediction), aunque su funcionamiento no se valido en las pruebas de humo GGUF v2.
- Capacidad multimodal potencialmente heredada del padre, no validada en este checkpoint.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de ediciones de comportamiento: el checkpoint permite comparar la distribucion de probabilidades del primer token frente al padre (KL 0,00731) en tareas de investigacion sobre alineacion y over-refusal, usando el panel de 24 prompts benignos como referencia inicial.
- Investigacion sobre atencion dispersa: al conservar los 80 tensores del indexador QSA intactos, sirve para estudiar el comportamiento de la atencion dispersa en un modelo de 27.800 millones de parametros sin reentrenar desde cero.
- Generacion de texto en ingles, japones y chino: el modelo declara esos tres idiomas y puede emplearse en tareas de redaccion y resumen en esos idiomas, con validacion previa de calidad por no haber benchmarks publicados.
- Despliegue en infraestructura propia con llama.cpp: mediante el fork con soporte QSA (kuraneko1/Qwen3.8-27B-QSA-llama.cpp) y los GGUF del repositorio complementario, para entornos que requieren inferencia local sin dependencia de APIs.
- Base para experimentos de cuantizacion: al existir una version BF16 y una version GGUF, permite medir el impacto de la cuantizacion sobre la fidelidad respecto al padre usando la KL como metrica.
- Prototipado de asistentes conversacionales en japones: el modelo declara soporte de japones y puede usarse en pruebas de concepto de atencion al cliente, siempre con evaluacion humana dado que no hay benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la divergencia KL del primer token sobre el conjunto de evaluacion de la prueba (0,00731) y el recuento de rechazos en un panel de 24 prompts benignos (0/24 tanto en el padre como en el #100). El autor advierte explicitamente de que estas metricas no miden precision ni equivalencia de comportamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,7 GB solo para pesos (27.833.862.896 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica requiere GPU de 80 GB o multi-GPU.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2 x RTX 4090 de 24 GB con paralelismo de tensor).
- GPU de consumo: no cabe en una unica RTX 4090 (24 GB) en BF16; seria necesario recurrir a cuantizaciones GGUF del repositorio complementario, cuyos tamanos concretos no estan disponibles.
- Opciones de despliegue: llama.cpp mediante el fork con soporte QSA (kuraneko1/Qwen3.8-27B-QSA-llama.cpp) para GGUF; para safetensors BF16 se requiere un runtime compatible con la arquitectura qwen3_5_qsa y custom_code (compatibilidad con vLLM, TGI u Ollama no confirmada en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kiyo1130/Qwen3.8-27B-QSA-Heretic-BF16 | 27,83 B | no disponible | Apache-2.0 | safetensors BF16, GGUF | Edicion Heretic del padre, KL 0,00731 |
| higa2515/Qwen3.8-27B-QSA-BF16 (padre) | 27,83 B | no disponible | no disponible | safetensors BF16 | Modelo base sin edicion Heretic |
| Kiyo1130/Qwen3.8-27B-QSA-Heretic-GGUF | 27,83 B | no disponible | no disponible | GGUF | Version cuantizada del mismo checkpoint |

No se dispone de datos de rendimiento comparativo entre estos modelos mas alla de la KL reportada y el recuento de rechazos en el panel de 24 prompts.

## Limitaciones y advertencias

- La KL de 0,00731 mide la diferencia entre distribuciones de probabilidad predichas, no la precision ni la equivalencia de comportamiento; el autor lo advierte de forma explicita.
- El resultado de 0/24 rechazos en prompts benignos no demuestra una reduccion del over-refusal ni informa sobre el comportamiento ante peticiones daninas.
- No hay benchmarks publicados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.
- La generacion MTP y la generacion multimodal no se validaron en las pruebas de humo de la version GGUF v2.
- El soporte de contexto e idiomas mas alla de en, ja y zh no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de un checkpoint padre cuya licencia y condiciones de uso no se detallan en la informacion proporcionada; conviene verificar el repositorio del padre antes de un despliegue en produccion.
- El modelo requiere codigo personalizado (custom_code) y, para GGUF, un fork especifico de llama.cpp; la integracion con runtimes estandar no esta confirmada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kiyo1130/Qwen3.8-27B-QSA-Heretic-BF16
- Modelo base: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-BF16
- Repositorio GGUF complementario: https://huggingface.co/Kiyo1130/Qwen3.8-27B-QSA-Heretic-GGUF
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Fork de llama.cpp con soporte QSA: https://github.com/kuraneko1/Qwen3.8-27B-QSA-llama.cpp
