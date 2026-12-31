# Eyesix/GLM-4.7-Flash-eoc-GGUF

## Resumen

GLM-4.7-Flash-eoc-GGUF es una cuantización GGUF del modelo base zai-org/GLM-4.7-Flash, publicada por el usuario Eyesix bajo el identificador Eyesix/GLM-4.7-Flash-eoc-GGUF. Su objetivo declarado es reducir sustancialmente el consumo de memoria del modelo original para que pueda ejecutarse en hardware de consumo, concretamente sistemas con 16 GB de memoria unificada, manteniendo la capacidad funcional del día a día.

El artefacto principal es un único fichero de 11,47 GB con un peso efectivo de 3,065 bits por peso (bpw), lo que supone una reducción del 80,8 % frente a una representación de 16 bits. El repositorio ocupa 11,5 GB en total y los metadatos del Hub indican 29.943.393.920 parámetros en los pesos completos del modelo base.

La relevancia de esta publicación radica en que un modelo de casi 30.000 millones de parámetros queda comprimido a un tamaño manejable para llama.cpp y Ollama en equipos de consumo. El modelo se distribuye con licencia MIT y está etiquetado como compatible con endpoints, orientado a generación de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor no detalla la arquitectura; las etiquetas indican glm4) |
| Parametros totales | 29.943.393.920 (según metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con asignación mixta de precisión; 3,065 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero GLM-4.7-Flash-eoc.gguf, 11,47 GB) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura, el número de tokens de entrenamiento ni la composición del dataset en la información disponible. Las etiquetas del repositorio apuntan a la familia glm4, y el modelo procede del base model zai-org/GLM-4.7-Flash, pero el autor no documenta detalles arquitectónicos como tipo de atención, capas o mecanismos de mezcla de expertos.

Lo que sí se documenta es el proceso de cuantización: los pesos se derivan de los pesos oficiales en formato Q8_0 obtenidos a través de ggml-org/GLM-4.7-Flash-GGUF, y se cuantizan con llama.cpp upstream empleando una asignación mixta de precisión y cuantización calibrada. El resultado son 3,065 bits por peso efectivos, con una reducción del 80,8 % respecto a 16 bits. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación en la model card.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (text-generation) y la etiqueta conversational.
- Ejecución en llama.cpp y Ollama, con soporte de descarga directa desde Hugging Face mediante `ollama run hf.co/Eyesix/GLM-4.7-Flash-eoc-GGUF`.
- Compatible con endpoints, según las etiquetas del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documentan capacidades multilingües específicas; el campo de idiomas figura como no disponible.

## Casos de uso

- Ejecución local en portátiles con 16 GB de memoria unificada: el fichero de 11,47 GB deja margen para el contexto y el sistema operativo en equipos con memoria compartida entre CPU y GPU, que es el escenario explícito que el autor persigue.
- Asistente conversacional offline en escritorio: desplegado con Ollama mediante un único comando, permite mantener conversaciones en local sin depender de servicios en la nube.
- Prototipado de aplicaciones de generación de texto: los desarrolladores pueden integrar el modelo en un backend compatible con endpoints sin necesidad de hardware de datacenter.
- Pruebas de evaluación y benchmarking de cuantizaciones: útil como punto de comparación frente a los pesos Q8_0 oficiales o frente al nivel eoc-min de la misma serie.
- Generación de texto en entornos con restricciones de red o de privacidad, donde no es posible enviar datos a APIs externas y se requiere un modelo local de gran tamaño comprimido.
- Investigación sobre cuantización de precisión mixta: el enfoque de asignación mixta y cuantización calibrada documentado permite estudiar el compromiso entre tamaño y capacidad en modelos de casi 30.000 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación, ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 11,47 GB, por lo que se requiere aproximadamente esa cantidad de memoria más el espacio para la caché KV. El autor indica que el objetivo es ejecutarlo en sistemas con 16 GB de memoria unificada.
- GPU recomendadas: no se especifican modelos concretos en la documentación. El comando de ejemplo de llama.cpp usa `-ngl 99 -fa on`, lo que sugiere descargar todas las capas a la GPU y activar flash attention.
- GPU de consumo: el tamaño de 11,47 GB encaja en tarjetas con 12 GB o más de VRAM sin cuantización adicional, aunque el propio autor orienta el modelo a sistemas de memoria unificada de 16 GB.
- Opciones de despliegue: llama.cpp (con `llama-cli -m GLM-4.7-Flash-eoc.gguf -ngl 99 -fa on -p "Hello!"`) y Ollama (`ollama run hf.co/Eyesix/GLM-4.7-Flash-eoc-GGUF`). No se documentan otras opciones como vLLM o TGI, que en principio no son el formato objetivo de este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eyesix/GLM-4.7-Flash-eoc-GGUF | 29.943.393.920 (pesos completos) | no disponible | no disponible | MIT | GGUF en Hugging Face, 0 descargas |
| zai-org/GLM-4.7-Flash | no disponible en esta información | no disponible | no disponible | no disponible | modelo base referenciado |
| ggml-org/GLM-4.7-Flash-GGUF | pesos Q8_0 del base | no disponible | no disponible | no disponible | fuente de la cuantización |
| Eyesix/GLM-4.7-Flash-eoc-min-GGUF | tier inferior de la misma serie | no disponible | no disponible | MIT | GGUF en Hugging Face |

La comparativa relevante es frente a los pesos Q8_0 de ggml-org y frente al tier eoc-min de la misma serie. El dato diferencial medible es el tamaño: 11,47 GB con 3,065 bpw, un 80,8 % menos que 16 bits.

## Limitaciones y advertencias

- No hay evaluación de calidad: al no publicarse benchmarks, no hay evidencia de cuánta capacidad del modelo base se pierde con 3,065 bpw.
- La documentación no detalla la arquitectura, el contexto máximo ni los idiomas, por lo que no se puede garantizar el comportamiento en español ni en tareas de contexto largo.
- Riesgo de alucinación: no se documenta ningún ajuste de alineación, filtro de seguridad ni mecanismo de reducción de alucinaciones.
- Sesgos: no se documenta la composición del dataset de entrenamiento, por lo que no se puede evaluar el sesgo potencial.
- Popularidad y soporte: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Licencia: el modelo se distribuye bajo MIT, aunque el autor indica que deriva de zai-org/GLM-4.7-Flash; conviene verificar las condiciones del modelo base antes de un uso comercial en producción.
- El escenario de uso declarado es memoria unificada de 16 GB; en entornos con menos memoria el fichero de 11,47 GB no deja espacio suficiente para el contexto y el sistema.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Eyesix/GLM-4.7-Flash-eoc-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Pesos Q8_0 de origen: https://huggingface.co/ggml-org/GLM-4.7-Flash-GGUF
- Tier eoc-min de la serie: https://huggingface.co/Eyesix/GLM-4.7-Flash-eoc-min-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia MIT: https://opensource.org/licenses/MIT
