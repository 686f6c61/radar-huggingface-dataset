# geoffsym/llmfan46_gemma-4-26B-A4B-it-ultra-uncensored-heretic-basalt

## Resumen

Este repositorio contiene un paquete de pesos en formato Basalt del modelo Gemma 4 26B A4B, en su variante fine-tuneada "ultra uncensored heretic" desarrollada por el usuario llmfan46 a partir de google/gemma-4-26B-A4B-it. El paquete lo publica geoffsym y su funcion es empaquetar ese fine-tune en el formato propietario de Basalt, un motor de inferencia optimizado para GPUs NVIDIA Blackwell, con expertos enrutados cuantizados a NVFP4, atencion/MLP/cabeza en FP8 y torre de vision en BF16. Incluye ademas un modelo drafter (google/gemma-4-26B-A4B-it-assistant) para decodificacion especulativa.

Se trata de un modelo MoE (mixture of experts) multimodal de tipo image-text-to-text, con 26B parametros totales y 4B parametros activos por token, segun la nomenclatura del nombre. El contexto maximo configurado en el ejemplo de servicio es de 262.144 tokens. Su relevancia es doble: por un lado, es una de las primeras distribuciones publicas de un modelo Gemma 4 en formato Basalt; por otro, aplica una receta de cuantizacion agresiva que permite ejecutar un modelo de 26B en una GPU de consumo de 16 GB (RTX 5060 Ti) segun los datos del autor.

El modelo hereda la licencia Apache 2.0 del modelo base de Google, aunque conviene tener en cuenta que el fine-tune "uncensored/heretic" modifica el comportamiento de alineamiento del modelo original y que la informacion publica sobre el proceso de fine-tune es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), empaquetado en formato Basalt |
| Parametros totales | 26B (segun nomenclatura del modelo) |
| Parametros activos | 4B (segun nomenclatura del modelo) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de servicio) |
| Tipos de cuantizacion | Expertos enrutados en NVFP4; atencion, MLP y cabeza en FP8; torre de vision en BF16; KV cache en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), 17,16 GiB / 18.425.225.595 bytes |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B-it, un transformer de tipo mixture-of-experts con 26B parametros totales y 4B activos, con capacidad multimodal (procesa imagen y texto). Sobre el se aplico un fine-tune publicado por llmfan46 bajo el nombre "ultra uncensored heretic", del que no se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si se uso RLHF o DPO. Esta informacion no esta disponible en el repositorio.

El paquete de geoffsym no reentrena el modelo, sino que lo convierte al formato Basalt con una receta concreta: expertos enrutados en NVFP4, atencion/MLP/cabeza en FP8, torre de vision en BF16 y un drafter de decodificacion especulativa (google/gemma-4-26B-A4B-it-assistant). La innovacion tecnica principal es esa combinacion de cuantizacion mixta mas decodificacion especulativa, que segun el autor permite alcanzar 110,4 tokens/s de decodificacion con 55,6% de aceptacion del drafter en una RTX 5060 Ti. El motor requiere Basalt 0.6.0 o superior y una GPU NVIDIA Blackwell (sm_120).

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct (`-it`).
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, VQA y tareas que combinen entrada visual y textual.
- Razonamiento y matematicas: capacidades heredadas del modelo base Gemma 4, aunque no se publican resultados especificos del fine-tune.
- Generacion de codigo: no hay datos especificos del fine-tune; se asume herencia del base, sin confirmacion.
- Decodificacion especulativa integrada mediante el drafter assistant, con aceptacion medida del 55,6%.
- Contexto largo: hasta 262.144 tokens segun la configuracion de servicio del autor.
- Comportamiento "uncensored/heretic": el fine-tune reduce o elimina las capas de rechazo y alineamiento del modelo original, lo que cambia el perfil de respuestas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de 26B en GPU de consumo: gracias a la cuantizacion NVFP4/FP8 y al formato Basalt, el autor reporta ejecucion en una RTX 5060 Ti de 16 GB con 11,41 GiB de VRAM, lo que permite prototipar cargas multimodales en hardware asequible.
- Procesamiento de documentos largos con imagenes: con 262.144 tokens de contexto se pueden analizar manuales, informes o expedientes que combinen texto extenso y figuras en una sola pasada.
- Investigacion sobre alineamiento y censura: el caracter "heretic/uncensored" lo hace util para estudiar como el fine-tune altera los rechazos y sesgos respecto al Gemma 4 original, en entornos controlados.
- Generacion de descripciones y analisis de imagenes en lote: el pipeline image-text-to-text permite etiquetar, resumir o extraer informacion de colecciones de imagenes.
- Asistencia conversacional de contexto largo: chat multi-turno con historial extenso (hasta 256K tokens) para soporte tecnico o analisis de conversaciones previas.
- Evaluacion de motores de inferencia: como paquete de referencia Basalt, sirve para medir throughput, latencia y uso de VRAM de un MoE multimodal cuantizado en Blackwell, con cifras publicadas por el autor (1727,8 t/s de prefill, 110,4 t/s de decode).
- Experimentacion con decodificacion especulativa: el drafter incluido permite estudiar el impacto de la aceptacion del draft (55,6%) en la latencia final.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento de inferencia (no de calidad) en una RTX 5060 Ti de 16 GB con 64 GB de DDR4 y Basalt 0.7.1.327:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion draft | VRAM (GiB) | RAM (GiB) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 262.144 | fp16 | 2.048 | 1727,8 | 110,4 | 55,6% | 11,41 | 11,07 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,41 GiB para el paquete completo con contexto de 262.144 tokens y KV en FP16, segun la medicion del autor.
- RAM del sistema: 11,07 GiB adicionales en la configuracion medida (descarga de pesos a memoria del host).
- GPU: requiere NVIDIA Blackwell (sm_120) por el soporte NVFP4; el autor demuestra funcionamiento en RTX 5060 Ti de 16 GB. Otras GPUs Blackwell (RTX 50xx, B100/B200) son compatibles en teoria, pero no hay mediciones publicadas.
- GPU no compatibles: arquitecturas anteriores (Ampere, Ada, Hopper) no soportan NVFP4 de forma nativa y no estan cubiertas por el ejemplo del autor.
- Cabe en GPU de consumo: si, al menos en RTX 5060 Ti de 16 GB segun los datos publicados.
- Despliegue: exclusivamente mediante el motor Basalt (`basalt-inference serve`), version 0.6.0 o superior. No se ofrece GGUF, safetensors ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 1727,8 t/s y decode de 110,4 t/s a 2.048 tokens de profundidad de prompt en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| geoffsym/llmfan46_gemma-4-26B-A4B-it-ultra-uncensored-heretic-basalt | 26B | 4B | 262.144 | Basalt (NVFP4/FP8) | Apache 2.0 | Requiere Blackwell y Basalt; incluye drafter |
| llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic | 26B | 4B | no disponible | safetensors (presumiblemente) | Apache 2.0 | Modelo base del paquete, sin cuantizar |
| google/gemma-4-26B-A4B-it | 26B | 4B | no disponible | safetensors | Apache 2.0 | Modelo original de Google, alineado |
| jesdga/Gemma-4-Basalt | 26B | 4B | no disponible | Basalt | no disponible | Misma receta de empaquetado, sin fine-tune heretic |

## Limitaciones y advertencias

- El fine-tune "ultra uncensored heretic" elimina o reduce deliberadamente los rechazos y el alineamiento del modelo original; puede generar contenido toxico, sesgado o inapropiado y no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- No hay informacion publicada sobre el dataset de fine-tune, los sesgos introducidos ni los criterios de entrenamiento; el riesgo de comportamientos impredecibles es alto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; se asume el del modelo base, sin datos del fine-tune.
- Dependencia de hardware y software muy restrictiva: solo funciona en GPUs NVIDIA Blackwell con Basalt 0.6.0+, lo que limita portabilidad y opciones de despliegue en produccion.
- El formato Basalt es propietario y no compatible con los ecosistemas habituales (vLLM, llama.cpp, Ollama, TGI); migrar a otro runtime requiere reconvertir desde el modelo base.
- Idiomas soportados: no disponible; el fine-tune heretic puede degradar el multilingueismo del base.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones del modelo base de Google y del fine-tune de llmfan46 antes de uso comercial.
- El repositorio tiene muy poca traccion (341 descargas, 0 likes) y no hay validacion independiente de los datos de rendimiento publicados.
- El contexto de 262.144 tokens se ha medido en un solo escenario; el rendimiento puede degradarse con prompts mas profundos o mayor concurrencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/llmfan46_gemma-4-26B-A4B-it-ultra-uncensored-heretic-basalt
- Modelo base del paquete: https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter de decodificacion especulativa: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Receta de empaquetado de referencia: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Gemma 4: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
