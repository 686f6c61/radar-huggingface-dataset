# Jundot/DeepSeek-V4.1-Flash-1017-oQ2h-mtp

## Resumen

DeepSeek-V4.1-Flash-1017-oQ2h-mtp es una cuantizacion de precision mixta del checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1017, publicada por el usuario Jundot dentro del ecosistema oQ/oMLX. El modelo base es un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) con 552B parametros en el backbone linguistico, 197B adicionales en tablas Engram de n-gramas y un modulo MTP (multi-token prediction) de 14B. Esta version concreta incluye el modelo de lenguaje, las tablas Engram, el codificador de vision y la cabeza MTP.

La relevancia de esta ficha esta en la tecnica de cuantizacion: oQh aplica una transformada de Hadamard a los pesos de los expertos antes de cuantizarlos, lo que reduce el numero de escalas necesarias y permite dedicar el espacio ahorrado a mas bits en las zonas mas sensibles. El resultado es un checkpoint de 291,5 GiB con un promedio efectivo de 3,281 bits por peso, frente a los 2,622 bits/peso del backbone linguistico por separado.

Es un artefacto orientado a inferencia local en Apple Silicon mediante MLX (requiere oMLX 0.8.0 o superior con soporte oQh). No es un modelo nuevo: es una distribucion cuantizada del modelo base, con licencia MIT heredada del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con vision-lenguaje, tablas Engram de n-gramas y cabeza MTP; pesos cuantizados en formato oQh sobre MLX |
| Parametros totales | 763,205B logicos en el checkpoint (552B backbone + 197B Engram + 14B MTP + 0,485B vision); metadatos del Hub: 86.587.264.818 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh 2-bit y 3-bit con escala por fila en expertos enrutados; affine 4-bit grupo 32 en Engram; MXFP4 y MXFP8 grupo 32 en origen; affine 8-bit grupo 64 en atencion y expertos compartidos; BF16 en embeddings, cabeza de salida, router, wo_a y codificador de vision; FP32 residual |
| Idiomas soportados | no disponible (la model card menciona evaluacion en FLORES+ y Aya en 7 idiomas, sin listarlos) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato oQh (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con un backbone linguistico de 552B parametros, un codificador de vision de aproximadamente 0,485B, tablas Engram de n-gramas de 197B y una cabeza de prediccion multi-token (MTP) de 14B. La model card describe el modelo base como una actualizacion menor de DeepSeek-V4.1-Flash con mejoras en razonamiento, codigo, tareas agenticas y vision. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de esta distribucion es la cuantizacion oQh: antes de cuantizar, los pesos de los expertos se rotan con una transformada de Hadamard, lo que reduce la necesidad de escalas y permite reasignar ese ahorro a codigos mas anchos en los tensores enrutados mas sensibles. Segun la model card, a niveles oQ2 y oQ2.5 la divergencia KL frente al checkpoint original baja aproximadamente un tercio en FLORES+, Aya y codigo Python; a oQ3 la mejora es del 9-16%. El checkpoint conserva el modulo MTP, lo que habilita decodificacion especulativa en motores compatibles.

## Capacidades

- Generacion de texto y razonamiento: el modelo base incorpora mejoras declaradas en tareas de razonamiento.
- Generacion de codigo: evaluado en la model card con fuentes Python y mejoras declaradas en tareas de codigo.
- Vision-lenguaje: pipeline image-text-to-text, con codificador de vision incluido en BF16.
- Prediccion multi-token (MTP): cabeza dedicada que permite decodificacion especulativa para acelerar la inferencia.
- Tablas Engram: representaciones de n-gramas de 197B parametros integradas en el checkpoint.
- Capacidades multilingues: la evaluacion de cuantizacion usa FLORES+ y Aya en 7 idiomas, aunque la lista concreta no esta disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card menciona mejoras en tareas agenticas del modelo base, sin detallar mecanismos.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para MLX y oMLX 0.8.0+, de modo que un equipo con memoria unificada suficiente puede ejecutar un MoE de 552B en bits bajos sin depender de GPUs de centro de datos.
- Prototipado de asistentes multimodales: al incluir codificador de vision y pipeline image-text-to-text, sirve para experimentar con descripcion de imagenes, VQA y dialogos sobre documentos escaneados en local.
- Generacion de codigo asistida: el modelo base declara mejoras en codigo y la cuantizacion conserva calidad en fuentes Python (KL de 0,11 en oQ2h), lo que lo hace util para autocompletado y refactorizacion en entornos de desarrollo con requisitos de privacidad.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar oQh frente a oQe al mismo tamano de archivo usando las metricas KL publicadas en FLORES+, Aya y codigo.
- Razonamiento multi-paso y agentes: la presencia de la cabeza MTP y las mejoras agenticas del modelo base permiten probar pipelines de decodificacion especulativa y planificacion en local.
- Traduccion y procesamiento multilingue: los conjuntos FLORES+ y Aya en 7 idiomas sugieren uso en traduccion automatica y comprension multilingue, aunque la lista de idiomas no esta publicada.
- Investigacion sobre tablas Engram: el checkpoint expone las tablas de n-gramas en 4-bit, lo que permite estudiar su impacto en la calidad frente a almacenarlas en mayor precision.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo incluye metricas de divergencia KL frente al checkpoint original para evaluar la cuantizacion:

| Nivel | Tamano | FLORES+ KL (oQe -> oQh) | Aya KL (oQe -> oQh) | Codigo KL (oQe -> oQh) |
|---|---|---|---|---|
| oQ2 | 284,0 GiB | 0,59 -> 0,40 (-32%) | 0,20 -> 0,14 (-31%) | 0,16 -> 0,11 (-32%) |
| oQ2.5 | 311,4 GiB | 0,43 -> 0,28 (-34%) | 0,14 -> 0,084 (-38%) | 0,11 -> 0,068 (-38%) |
| oQ3 | 347,3 GiB | 0,26 -> 0,23 (-9%) | 0,060 -> 0,051 (-15%) | 0,056 -> 0,047 (-16%) |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 291,5 GiB (313,0 GB) en disco; la inferencia requiere al menos esa cantidad de memoria unificada mas overhead de activaciones y cache KV.
- GPU recomendadas: el formato es MLX, pensado para Apple Silicon con memoria unificada de gran capacidad (configuraciones de gama alta tipo Mac Studio o Mac Pro). No hay soporte declarado para CUDA en esta distribucion.
- Consumer GPU: no cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.) por el tamano del checkpoint.
- Despliegue: oMLX 0.8.0 o superior con soporte oQh; versiones anteriores no pueden cargarlo. El formato oQh no es compatible con motores MLX genericos que no implementen la rotacion Hadamard.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-oQ2h-mtp (esta ficha) | 763,205B logicos (552B backbone) | no disponible | oQh safetensors (MLX) | MIT | Hugging Face, requiere oMLX 0.8.0+ |
| DeepSeek-V4.1-Flash-1017 (base) | 552B backbone + 197B Engram + 14B MTP | no disponible | safetensors originales | MIT | Hugging Face |
| Variante oQe del mismo modelo base | mismo tamano que oQh por nivel | no disponible | MLX estandar | MIT | Hugging Face, compatible con cualquier motor MLX |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint cuantizado, no el modelo original: introduce divergencia respecto al checkpoint de referencia (KL de 0,40 en FLORES+ a oQ2h), por lo que puede degradar tareas sensibles a la precision numerica.
- Formato propietario de facto: oQh requiere oMLX 0.8.0 o superior; no funciona en motores MLX genericos ni en stacks CUDA (vLLM, TGI, llama.cpp).
- La model card indica que es un cuant oQh v1 (legacy) y que se actualizara al formato oQh trellis (v2); puede quedar obsoleto.
- Requiere memoria unificada de aproximadamente 292 GiB, lo que limita el despliegue a equipos Apple de gama muy alta.
- No se publican datos sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- La lista de idiomas soportados no esta disponible; la evaluacion solo cubre 7 idiomas sin especificar.
- No hay informacion sobre tool calling, function calling ni limites de contexto, lo que impide validar su uso en pipelines agenticos de produccion.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1017-oQ2h-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
