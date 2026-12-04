# cpral/Bielik-11B-v3.2-Instruct-W8A8-INT8

## Resumen

Bielik-11B-v3.2-Instruct-W8A8-INT8 es una versión cuantizada del modelo Bielik 11B v3.2 Instruct, desarrollado originalmente por SpeakLeash, un proyecto polaco centrado en modelos de lenguaje de código abierto para la lengua polaca. Esta variante, publicada por el usuario cpral, aplica una cuantización de pesos y activaciones a 8 bits (W8A8) mediante la librería compressed-tensors, lo que reduce el espacio en disco y los requisitos de memoria en inferencia manteniendo una precisión cercana al modelo original en punto flotante.

El modelo cuenta con 11.168.796.672 parámetros (aproximadamente 11,2 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 11,4 GB, lo que supone una reducción significativa frente a los pesos en BF16 del modelo base. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y está etiquetado como compatible con arquitecturas SM86 (GPUs Ampere como la A10G o la RTX 3090).

La relevancia de esta ficha radica en que las versiones cuantizadas de modelos de 11B permiten desplegar inferencia en GPUs de gama media y profesional con menos VRAM, algo crítico para equipos que trabajan con lenguas minoritarias o de bajos recursos como el polaco y necesitan ejecutar modelos especializados sin infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun tag `llama`) |
| Parametros totales | 11.168.796.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A8 INT8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible en la informacion proporcionada (modelo base orientado al polaco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a un transformer decoder-only de la familia Llama, tal como indica el tag `llama` del repositorio. El modelo base, Bielik 11B v3.2 Instruct, fue entrenado por SpeakLeash sobre un corpus centrado en lengua polaca, con un ajuste posterior de instrucciones (instruction tuning) para alinearlo con tareas conversacionales. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica de esta variante concreta es la cuantización W8A8 mediante compressed-tensors, que convierte tanto pesos como activaciones a enteros de 8 bits. Este esquema permite aprovechar kernels de inferencia INT8 en GPUs con soporte para dichas instrucciones, reduciendo el ancho de banda de memoria y aumentando el throughput respecto a los pesos en BF16. El autor indica que el modelo es adecuado para SM86, lo que sugiere que los kernels de cuantización han sido validados en esa arquitectura.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada del modelo base Bielik 11B v3.2 Instruct.
- Razonamiento y respuesta a instrucciones en polaco, idioma principal del modelo base.
- Generación de código y tareas de matemáticas básicas, como es habitual en modelos instruct de esta familia.
- Soporte de conversaciones multi-turno mediante plantilla de chat del modelo base (no verificada en esta ficha).
- Capacidades multilingües limitadas: el modelo base está especializado en polaco; el grado de transferencia a otros idiomas no está documentado en la información disponible.
- No se ha confirmado soporte de tool calling, function calling, agentes o modos de razonamiento extendido (etiquetas think) en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en polaco: el modelo puede gestionar diálogos multi-turno en lengua polaca con una huella de memoria reducida gracias a la cuantización INT8, adecuado para aplicaciones de atención al cliente en ese idioma.
- Despliegue en GPUs de gama media: al requerir menos VRAM que la versión BF16, permite ejecutar un modelo de 11B en GPUs como la RTX 3090 o la A10G (SM86), facilitando prototipos en estaciones de trabajo sin clústeres dedicados.
- Generación de contenido editorial en polaco: redacción asistida de artículos, resúmenes y corrección de estilo para medios o editoriales que trabajan con contenido en polaco.
- Procesamiento de documentos en lotes: la reducción de memoria permite ejecutar lotes mayores en un mismo dispositivo, útil para tareas de extracción de información o clasificación de textos polacos a escala.
- Investigación en PLN (procesamiento de lenguaje natural) para lenguas eslavas: sirve como punto de partida para experimentos de ajuste fino o evaluación con presupuesto de hardware limitado.
- Educación y demos interactivas: al caber en GPUs consumer profesionales, permite montar demostraciones locales de un modelo instruct de 11B sin depender de servicios en la nube.
- Inferencia en entornos con restricciones de latencia y memoria: los kernels INT8 pueden ofrecer mayor throughput que BF16 en hardware SM86, adecuado para servicios de generación de texto con requisitos de coste por token ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en INT8 ocupan aproximadamente 11,2 GB; con overhead de activaciones y caché KV, se recomienda un mínimo de 14-16 GB de VRAM para contextos moderados y 24 GB para contextos largos.
- GPU recomendadas: A10G, RTX 3090, RTX A6000 y otras GPUs con arquitectura SM86; también compatible con A100 y H100, aunque el beneficio de los kernels INT8 es más relevante en las primeras.
- Cabe en GPU consumer: sí, en RTX 3090 (24 GB) y potencialmente en RTX 4090 (24 GB); en GPUs de 16 GB puede requerir contextos reducidos o offloading parcial.
- Opciones de despliegue: vLLM y TGI con soporte de compressed-tensors para INT8; llama.cpp/Ollama requerirían conversión a GGUF, no incluida en este repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo indica idoneidad para SM86.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-Instruct-W8A8-INT8 (este) | 11,2 B | no disponible | W8A8 INT8 | Apache 2.0 | Hugging Face |
| speakleash/Bielik-11B-v3.2-Instruct (base) | 11,2 B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8 B | 128 K | BF16/INT8 | Llama 3.1 Community License | Hugging Face, amplia adopcion |
| Mistral 7B Instruct | 7,2 B | 32 K | BF16/INT8 | Apache 2.0 | Hugging Face |

La comparativa con Llama 3.1 8B y Mistral 7B se ofrece como referencia de categoría (modelos instruct de 7-8B con licencia permisiva); no se dispone de datos de rendimiento comparativo del modelo Bielik en la información proporcionada.

## Limitaciones y advertencias

- La cuantización W8A8 INT8 puede introducir una degradación leve de calidad respecto al modelo base en tareas sensibles a la precisión numérica; no se han publicado evaluaciones comparativas en la información disponible.
- El modelo base está especializado en polaco; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala, sin mitigaciones específicas documentadas.
- Sesgos potenciales heredados del corpus de entrenamiento del modelo base (contenido web polaco), no evaluados en esta ficha.
- El repositorio tiene muy poca tracción (34 descargas, 0 likes) y fue creado recientemente; no hay garantías de mantenimiento ni de validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- No se documenta la longitud de contexto soportada; para producción con contextos largos debe consultarse la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cpral/Bielik-11B-v3.2-Instruct-W8A8-INT8
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Proyecto SpeakLeash: https://speakleash.org
- Librería compressed-tensors: https://github.com/neuralmagic/compressed-tensors
