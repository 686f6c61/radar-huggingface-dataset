# mobilint/Llama-3.2-3B-Instruct-aries-rc

## Resumen

Llama-3.2-3B-Instruct-aries-rc es una compilación del modelo Llama-3.2-3B-Instruct de Meta, publicada por Mobilint para ejecutarse exclusivamente sobre su acelerador NPU aries-rc. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue que incluye los pesos cuantizados y los ficheros de runtime necesarios para cargar el modelo en el hardware propietario de Mobilint.

El repositorio expone un safetensors de 1,57 GB y un fichero `decoder.mxq` de 1,77 GB con el grafo compilado para la NPU, acompanados de un manifiesto de runtime y un proxy en Python. La cuantizacion es mixta: 4 bits para la mayoria de las proyecciones del bloque transformer y 8 bits para value, router y algunos estados de activacion, lo que reduce el peso a menos de 2 GB.

Es relevante para desarrolladores que despliegan inferencia en el borde con hardware Mobilint, porque permite ejecutar el modelo de chat de 3B de Meta con cuantizacion int4/int8 y un runtime especifico (transformers-mblt y vllm-mblt), en lugar de un stack GPU estandar. Fuera de aries-rc, el repositorio no es directamente utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizada y compilada para Mobilint aries-rc NPU |
| Parametros totales | 394.002.432 (metadatos Hub del checkpoint cuantizado; el modelo base Llama-3.2-3B-Instruct declara 3.2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 (maxSequenceLength); maxCacheLength 16384 |
| Tipos de cuantizacion | Peso 4 bits en la mayoria de proyecciones y 8 bits en value, router y algunas activaciones (8 bits en query/key/head); activaciones 8 o 16 bits segun proyeccion |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | llama3.2 (licencia comunitaria de Llama 3.2, heredada del modelo base) |
| Formato de pesos | safetensors (`model.safetensors`) y `decoder.mxq` compilado para NPU |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con atencion multi-cabeza agrupada (GQA) y FFN SwiGLU, entrenado por Meta con instrucciones y ajustado para seguir dialogos. El checkpoint de origen es `meta-llama/Llama-3.2-3B-Instruct@0cb88a4f764b7a12671c53f0838cd831a0843b95`.

Sobre ese base, Mobilint aplica un proceso de cuantizacion y compilacion propietario (variante `aries-rc-all-nopair-rk`, runtime transformers-mblt 0.8.0). Las anchuras de bit del cuantizador son: ffn.down, ffn.gate, ffn.up y output con 4 bits de peso y 16 de activacion; head, key y query con 4 bits de peso y 8 de activacion; router y value con 8 y 8; sin sobrescritura por capa. El grafo compilado incluye tres modos de nucleo (single, global4 y global8; por defecto global8), con tamanos de prefill de 128, 256 y 512 tokens respectivamente, y un tamano de batch en runtime fijo a 1.

No se indica en la informacion disponible si el proceso de compilacion incluye calibracion de datos o fine-tuning; todo apunta a una transformacion post-entrenamiento del checkpoint de Meta.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Llama-3.2-3B-Instruct.
- Razonamiento basico y respuesta a instrucciones en contexto corto (hasta 1024 tokens de secuencia de entrada).
- Generacion de codigo y matematicas a nivel de modelo 3B, sin datos especificos de evaluacion en la ficha.
- Capacidad multilingue heredada del modelo base, aunque no se detallan idiomas en la informacion proporcionada.
- Ejecucion restringida a hardware Mobilint aries-rc mediante runtime propietario (transformers-mblt o vllm-mblt).
- No se documentan capacidades propias de la compilacion (tool calling, agentes, thinking, vision) mas alla de las del modelo base.

## Casos de uso

- Asistentes conversacionales embebidos en dispositivos con NPU aries-rc: el modelo ofrece dialogos multi-turno con hasta 1024 tokens por secuencia, adecuado para aplicaciones edge sin GPU.
- Clasificacion y extraccion de informacion en local: se puede cargar el safetensors con transformers-mblt y procesar lotes unitarios de prompts cortos para tareas de etiquetado o resumen.
- Generacion asistida de codigo en herramientas internas con hardware Mobilint: reutiliza las capacidades del 3B Instruct siempre que la latencia y el contexto corto sean suficientes.
- Automatizacion de respuestas en kioscos o sistemas industriales: runtime de batch 1 y modos global4/global8 permiten fijar throughput segun nucleos disponibles.
- Prototipado de pipelines vLLM con backend NPU: el repositorio soporta vllm-mblt, util para validar integraciones antes de pasar a produccion.
- Evaluacion comparativa de cuantizacion int4/int8 en aries-rc: el par safetensors + decoder.mxq sirve para medir calidad tras cuantizacion frente al checkpoint original de Meta.
- Pruebas de inferencia offline en entornos sin conectividad: el repositorio de 3,3 GB incluye todos los ficheros necesarios para ejecutar sin descargas adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: exclusivamente Mobilint aries-rc NPU, con runtime qb y driver compatibles.
- VRAM/RAM estimada: no aplica en el sentido de GPU; el peso total del repositorio es de 3,3 GB, escogido para caber en la NPU.
- GPU recomendadas: no disponible; el modelo no esta pensado para ejecutarse en GPU estandar.
- Cabe en GPU de consumo: no, al menos con el runtime incluido, que depende de la NPU aries-rc.
- Opciones de despliegue: transformers-mblt (0.8.0) con `trust_remote_code=True` y vllm-mblt con `trust_remote_code=True`.
- Latencia y throughput: no disponibles; el manifest indica batch size 1 y tres modos de nucleo con prefill de 128, 256 y 512 tokens.
- Restricciones de cache: maxSequenceLength 1024, maxCacheLength 16384, maxCoreDataLength 256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-3B-Instruct-aries-rc | 394 M en checkpoint cuantizado (base 3,2B) | 1024 (cache 16384) | llama3.2 | Mobilint aries-rc NPU |
| Llama-3.2-3B-Instruct (Meta) | 3,2B | No disponible en esta ficha | llama3.2 | GPU/CPU con transformers, vLLM, llama.cpp |
| Modelos 3B int4 para GPU | ~3,2B con cuantizacion 4 bits | Variable (no disponible) | Segun su licencia | GPUs NVIDIA/AMD |

El modelo de Mobilint no es comparable en rendimiento numerico con las alternativas por falta de datos publicados, y su diferenciador claro es la compilacion para NPU en lugar de la ejecucion generica en GPU.

## Limitaciones y advertencias

- El modelo solo es funcional en hardware Mobilint aries-rc; no esta verificado su uso en GPU o CPU convencionales.
- La cuantizacion a 4/8 bits puede degradar la calidad respecto al checkpoint original de Meta; no hay evaluaciones publicadas.
- Contexto efectivo limitado a 1024 tokens por secuencia, inferior a la ventana del modelo base; el maxCacheLength de 16384 no implica contexto util de 16k en prefill.
- Batch size en runtime fijado a 1, lo que limita el throughput en cargas concurrentes.
- Requiere `trust_remote_code=True`, con el riesgo asociado de ejecucion de codigo de terceros.
- Licencia llama3.2 con terminos comunitarios de Meta; respetar condiciones de uso comercial y atribucion del modelo base.
- Riesgo de alucinacion propio de un modelo 3B, especialmente con contexto corto.
- Sin datos de evaluacion de sesgos ni de rendimiento multilingue en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Llama-3.2-3B-Instruct-aries-rc
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
