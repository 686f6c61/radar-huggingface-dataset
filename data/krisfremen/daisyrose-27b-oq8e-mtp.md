# krisfremen/DaisyRose-27B-oQ8e-mtp

## Resumen

DaisyRose-27B-oQ8e-mtp es una cuantizacion mixta de 8 bits del modelo RadixArk/DaisyRose-27B, publicada por el usuario krisfremen. El checkpoint conserva los 27.781 millones de parametros del modelo original y los almacena con una media efectiva de 8.639 bits por peso, combinando capas en 8 bits afines con grupo de 64 (98,143 % de los pesos) y un pequeno remanente en BF16 (1,857 %). El resultado ocupa 30 GB en disco (27,941 GiB), lo que lo hace manejable en equipos con memoria unificada amplia.

La relevancia de esta ficha radica en dos elementos tecnicos. Por un lado, el modelo base incorpora una cabeza MTP (multi-token prediction) de 425 millones de parametros, una innovacion orientada a acelerar la decodificacion especulativa. Por otro, el checkpoint incluye un modulo de vision de 461 millones de parametros, lo que indica capacidades multimodales. La cuantizacion se realizo con oMLX v0.8.0 (herramienta oQ del repositorio jundot/omlx), un formato pensado para el ecosistema MLX de Apple Silicon.

El modelo esta etiquetado como qwen3_5, lo que sugiere que la arquitectura subyacente deriva de la familia Qwen 3.5. No obstante, la model card del autor no detalla la longitud de contexto, los idiomas soportados ni la licencia, por lo que estos datos figuran como no disponibles en esta ficha. El checkpoint se actualizo el 19 de noviembre de 2026 con una recuantizacion, por lo que las copias anteriores deben descartarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de la familia qwen3_5, con cabeza MTP y modulo de vision |
| Parametros totales | 27.781.427.952 (27,781 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixta: affine 8-bit grupo 64 (98,143 % de pesos) + BF16 (1,857 %); media efectiva 8,639 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del checkpoint | 30,001 GB (27,941 GiB) |
| Desglose de almacenamiento | LM: 26,896 B / 26,617 GiB; vision: 0,461 B / 0,858 GiB; cabeza MTP: 0,425 B / 0,466 GiB |
| Modelo base | RadixArk/DaisyRose-27B |
| Herramienta de cuantizacion | oQ (oMLX v0.8.0) |

## Arquitectura y entrenamiento

La arquitectura del modelo base no se describe en la informacion proporcionada mas alla de la etiqueta qwen3_5, que apunta a un transformer de la familia Qwen 3.5. El checkpoint cuantizado conserva tres componentes diferenciados: el modelo de lenguaje principal (26,896 B de parametros), un modulo de vision (0,461 B) y una cabeza MTP (0,425 B). La presencia de la cabeza MTP indica que el modelo base fue entrenado con el objetivo de prediccion multi-token, una tecnica que permite generar varios tokens por paso y que se emplea habitualmente para decodificacion especulativa o para acelerar la inferencia autoregresiva.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones adicionales de atencion o arquitectura. La unica innovacion documentada en esta ficha es la cuantizacion mixta de oMLX: el autor asigna 8 bits afines con grupo de 64 a la practica totalidad de los pesos y mantiene en BF16 un 1,857 % de ellos, presumiblemente capas sensibles a la precision. Esta estrategia busca preservar la calidad del modelo original reduciendo el peso a aproximadamente un tercio del que tendria en BF16.

## Capacidades

- Generacion de texto y razonamiento: el modelo de lenguaje principal conserva los 26,896 B de parametros del original.
- Procesamiento de vision: incluye un modulo de vision de 0,461 B de parametros, lo que habilita tareas de comprension de imagenes.
- Prediccion multi-token: la cabeza MTP de 0,425 B permite generar varios tokens por paso, lo que puede acelerar la inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta en formato MLX y ocupa 27,941 GiB, por lo que se puede ejecutar en Macs con memoria unificada de 32 GB o superior, sin necesidad de GPU dedicada.
- Prototipado de asistentes multimodales: el modulo de vision integrado permite construir demos de descripcion de imagenes o respuesta a preguntas visuales en un unico modelo.
- Aceleracion de la generacion con MTP: la cabeza multi-token prediction se puede aprovechar en pipelines de decodificacion especulativa para reducir la latencia en tareas de generacion larga.
- Investigacion sobre cuantizacion: al ser un checkpoint oQ documentado con desglose de bits por componente, sirve como referencia para estudiar el impacto de la cuantizacion mixta en la calidad.
- Evaluacion comparativa de modelos de 27 B: permite contrastar el rendimiento del modelo original frente a su version cuantizada en tareas de razonamiento y generacion.
- Despliegue en estaciones de trabajo con memoria unificada: para equipos que no disponen de GPUs con 80 GB de VRAM, este checkpoint ofrece una alternativa de 30 GB con una perdida de precision controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 27,941 GiB de almacenamiento del checkpoint; la inferencia requiere memoria adicional para el estado de activaciones y la cache KV, por lo que se recomienda un minimo de 32 GB de memoria unificada.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4 con memoria unificada de 32 GB o mas). No se indica compatibilidad con CUDA.
- Cabe en GPU de consumo: en el ecosistema Apple, si cabe en equipos con 32 GB o mas de memoria unificada. En GPUs NVIDIA de consumo (por ejemplo, RTX 4090 con 24 GB) no cabria sin una cuantizacion adicional mas agresiva.
- Opciones de despliegue: MLX (libreria nativa del checkpoint) y oMLX. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en el formato publicado.
- Latencia y throughput: no disponibles. La presencia de la cabeza MTP sugiere una mejora potencial en la velocidad de decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| DaisyRose-27B-oQ8e-mtp | 27,781 B | no disponible | oQ 8-bit mixta (8,639 bits/peso) | no disponible | safetensors (MLX) |
| RadixArk/DaisyRose-27B (base) | 27,781 B | no disponible | BF16 | no disponible | no disponible |
| Qwen 3.5 (modelos de la familia) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a la familia qwen3_5, ya que no se dispone de datos de rendimiento ni de especificaciones de contexto que permitan contrastar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion proporcionada, por lo que no se puede confirmar el uso comercial del checkpoint ni del modelo base.
- La cuantizacion a 8,639 bits/peso introduce una perdida de precision respecto al modelo en BF16; el impacto exacto en calidad no se documenta.
- El checkpoint esta en formato MLX y esta pensado para Apple Silicon; no es directamente portable a otros ecosistemas sin conversion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- El autor indica que el checkpoint se recuantizo el 19 de noviembre de 2026; las copias anteriores deben descartarse.
- El repositorio tiene un numero bajo de descargas (108) y cero likes, lo que reduce la evidencia comunitaria sobre su calidad.
- La cabeza MTP y el modulo de vision anaden complejidad al despliegue; no se documenta como activarlos o desactivarlos en inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/krisfremen/DaisyRose-27B-oQ8e-mtp
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Herramienta de cuantizacion oMLX: https://github.com/jundot/omlx
