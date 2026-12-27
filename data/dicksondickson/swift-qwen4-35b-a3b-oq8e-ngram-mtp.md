# dicksondickson/Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp

## Resumen

dicksondickson/Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp es una cuantizacion en 8 bits de tipo oQe del modelo ukisai/Swift-Qwen4-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts) de la familia Qwen (referenciada como "qwen4") orientado al ecosistema MLX de Apple. El checkpoint ha sido generado por el usuario dicksondickson mediante oMLX 0.8.9 con tabla imatrix activada y conservando la tabla n-gram en los pesos originales, un esquema de cuantizacion que busca preservar mejor la distribucion de activaciones frente a una cuantizacion uniforme.

La relevancia de esta publicacion es practica: permite ejecutar en hardware Apple el modelo base de 35B parametros en 8 bits con un formato optimizado para MLX, reduciendo el coste de memoria respecto al checkpoint original. El repositorio ocupa 80,0 GB segun los metadatos de Hugging Face, pero el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

El modelo no registra descargas ni likes en el momento de la consulta, carece de pipeline declarado y de idiomas especificados, y se distribuye bajo licencia MIT. Los detalles de arquitectura interna, datos de entrenamiento y capacidades del modelo base no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag qwen4_moe); detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (etiqueta "A3B" del nombre; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQe con tabla imatrix, tabla n-gram conservada de los pesos originales) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base ukisai/Swift-Qwen4-35B-A3B, etiquetado como qwen4_moe, lo que indica un transformer de mezcla de expertos. El nombre "35B-A3B" sugiere 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, una configuracion tipica de MoE disperso que reduce el coste computacional por token frente a un modelo denso equivalente. No se dispone de informacion sobre numero de capas, dimension de embeddings, numero de expertos, top-k, mecanismos de atencion ni datos de entrenamiento del modelo base.

La contribucion tecnica de este checkpoint es el proceso de cuantizacion: segun la model card, se aplico oMLX 0.8.9 con imatrix habilitado y se mantuvo la tabla n-gram en los pesos originales. El sufijo "ngram" del nombre y la mencion "mtp" (posiblemente multi-token prediction) aparecen en el identificador, aunque la model card no describe su funcionamiento ni proporciona detalles adicionales sobre el proceso. Tampoco se documenta si el modelo base recibio RLHF, DPO u otras etapas de alineamiento.

## Capacidades

La informacion disponible no documenta las capacidades del modelo. Solo las etiquetas permiten indicar lo siguiente:

- Generacion de texto como tarea base presumible del pipeline, aunque el campo pipeline figura como no disponible.
- Posible soporte de prediccion multi-token, sugerido por el sufijo "mtp" del identificador, sin confirmacion en la model card.
- Posible uso de tabla n-gram en los pesos, segun la model card, sin descripcion del mecanismo asociado.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes, multilingue y modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con chip Apple Silicon: el modelo esta en formato MLX y puede cargarse con oMLX, lo que permite ejecutar localmente un checkpoint de 35B con 3B activos sin depender de GPUs dedicadas.
- Prototipado de aplicaciones de texto en entornos Apple: util para desarrolladores que quieran probar generaciones con un modelo MoE cuantizado a 8 bits antes de llevarlo a produccion.
- Experimentos de cuantizacion: sirve como referencia para comparar el impacto de la cuantizacion oQe con imatrix frente a pesos originales en terminos de calidad de generacion.
- Evaluacion de modelos MoE en consumo: la configuracion 35B-A3B permite medir latencia y throughput con activacion dispersa en hardware domestico.
- Investigacion sobre prediccion multi-token: la inclusion de "mtp" en el identificador hace al checkpoint candidato para estudiar el efecto de esta tecnica, aunque no hay documentacion al respecto.
- Pruebas de pipeline con checkpoint comunitario: util para validar flujos de carga y servicio con oMLX en entornos de integracion continua, dado que el formato es compatible con la herramienta indicada en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El recuento de parametros no esta verificado y los metadatos advierten explicitamente de no inferir tamano de pesos ni VRAM a partir de el.
- El repositorio ocupa 80,0 GB, por lo que la descarga y el almacenamiento requieren al menos esa capacidad.
- Las etiquetas apuntan al ecosistema Apple (mlx, apple), lo que orienta el despliegue a equipos con Apple Silicon y memoria unificada.
- Opcion de despliegue documentada: oMLX (https://github.com/jundot/omlx).
- vLLM, llama.cpp, Ollama, TGI, latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dicksondickson/Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | MIT | Hugging Face (0 descargas) |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 8 bits, incluso con imatrix, introduce perdida de precision frente a los pesos originales; no hay evaluaciones publicadas del impacto en calidad.
- No existe informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El checkpoint tiene 0 descargas y 0 likes, sin validacion comunitaria visible.
- La licencia MIT permite uso comercial, pero el modelo base ukisai/Swift-Qwen4-35B-A3B no declara licencia propia en la informacion disponible; conviene verificar los terminos del upstream antes de un uso productivo.
- El campo pipeline es no disponible y las capacidades no estan documentadas, por lo que no se recomienda asumir funcionalidades de chat, tool calling o agentes.
- El sufijo "mtp" y la funcion de la tabla n-gram no se explican en la model card, lo que deja sin verificar su efecto real en la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dicksondickson/Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- oMLX (herramienta de cuantizacion e inferencia): https://github.com/jundot/omlx
