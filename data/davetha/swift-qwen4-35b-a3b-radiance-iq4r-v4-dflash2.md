# davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2

## Resumen

Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 es un contenedor de cuantizacion publicado por el usuario davetha en Hugging Face, construido sobre el modelo base ukisai/Swift-Qwen4-35B-A3B. Se trata de una variante de 4 bits de un modelo de arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones de parametros activos, segun indica el sufijo A3B de su nombre. El contenedor combina una cuantizacion IQR-V4 de los expertos con un modelo drafter de decodificacion especulativa (DFlash2) integrado.

El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado para su uso en hardware ROCm sobre GPUs RDNA4, lo que lo orienta a despliegues en GPUs de consumo AMD mas que en aceleradores de datacenter. La relevancia de esta publicacion radica en el empaquetado conjunto de cuantizacion agresiva y decodificacion especulativa en un unico contenedor, una practica orientada a reducir la huella de memoria y aumentar el throughput en inferencia local.

Sin embargo, en el momento de redactar esta ficha el repositorio se encuentra en estado "in progress": el autor indica explicitamente que el archivo del modelo aun no esta subido y que los ficheros, la configuracion de servido y los resultados medidos se anadiran cuando la build se haya realizado y probado. Por tanto, no hay pesos descargables ni datos de rendimiento verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun etiquetas y nombre del modelo base |
| Parametros totales | 35B (35.000 millones, segun nombre del modelo) |
| Parametros activos | 3B (3.000 millones, segun sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (IQR-V4 sobre expertos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (fichero aun no publicado) |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-Qwen4-35B-A3B, un MoE de 35B totales con 3B activos por token, presumiblemente derivado de la familia Qwen4 segun la nomenclatura. La capa de cuantizacion aplicada por davetha es IQR-V4, una variante de cuantizacion de 4 bits sobre los expertos del MoE. Ademas, el contenedor incorpora el drafter RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa, lo que permite proponer varios tokens por paso y validarlos con el modelo principal.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se detalla la innovacion tecnica concreta de IQR-V4 ni de DFlash2 mas alla de su proposito declarado (cuantizacion de expertos y decodificacion especulativa respectivamente).

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no verificadas en esta build.
- Eficiencia de inferencia: los 3B parametros activos por token reducen el coste computacional frente a un denso de 35B.
- Decodificacion especulativa: el drafter DFlash2 integrado puede acelerar la generacion al proponer tokens candidatos.
- Despliegue en ROCm/RDNA4: etiquetado para GPUs AMD de consumo.
- Tool calling, agentes, vision, audio o modo thinking: no disponible (no confirmado en la informacion proporcionada).

## Casos de uso

- Inferencia local en GPUs AMD de consumo: el contenedor esta pensado para ejecutarse en GPUs RDNA4 con ROCm, aprovechando la cuantizacion de 4 bits para reducir la VRAM necesaria.
- Servicio de chat con latencia reducida: la combinacion de MoE con 3B activos y decodificacion especulativa busca aumentar tokens por segundo en entornos con recursos limitados.
- Prototipado de pipelines de generacion de texto: util para desarrolladores que quieran evaluar el rendimiento de un MoE cuantizado antes de comprometerse con un despliegue mayor.
- Experimentacion con decodificacion especulativa: permite comparar el throughput con y sin el drafter DFlash2 en el mismo hardware.
- Investigacion sobre cuantizacion IQR-V4: sirve como referencia para estudiar el impacto de la cuantizacion de expertos en la calidad de salida.
- Despliegue en estaciones de trabajo con una sola GPU: al no requerir multiples aceleradores, encaja en entornos de desarrollo individual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los resultados medidos se anadiran una vez completada y probada la build.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; un MoE de 35B en 4 bits requeriria del orden de 18-20 GB solo para los pesos, mas overhead de contexto y del drafter, aunque esta cifra no esta confirmada por el autor.
- GPU recomendadas: el autor orienta el modelo a GPUs AMD RDNA4 con ROCm; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: probablemente si en GPUs AMD de gama alta con suficiente VRAM, pero no verificado.
- Opciones de despliegue: contenedor Radiance (herramienta del autor); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 | 35B | 3B | no disponible | Apache 2.0 | En construccion, sin pesos |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | Modelo base de referencia |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | no disponible | Componente de decodificacion especulativa |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene aun el archivo del modelo; no es posible descargarlo ni ejecutarlo.
- No hay resultados de benchmarks ni mediciones de calidad o throughput publicadas.
- No se especifican los idiomas soportados ni la longitud de contexto.
- La cuantizacion de 4 bits puede degradar la calidad frente al modelo base en tareas sensibles.
- La integracion del drafter DFlash2 puede introducir discrepancias si no esta bien calibrada.
- El soporte se limita a ROCm/RDNA4 segun las etiquetas; el uso en CUDA no esta confirmado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del drafter antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en esta build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Herramienta Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
