# mradermacher/IteraCoder-2B-Adaptive-i1-GGUF

## Resumen

IteraCoder-2B-Adaptive-i1-GGUF es la distribucion en formato GGUF, con cuantizaciones ponderadas mediante imatrix, del modelo IteraCoder-2B-Adaptive desarrollado por IteraCompute. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos abiertos. El modelo base se presenta como un modelo de codigo y de agente de software (swe-agent), con soporte de tool calling, function calling y razonamiento adaptativo, afinado mediante ORPO sobre un adaptador LoRA.

La ficha del modelo base lo etiqueta como derivado de la familia Qwen 3.5 (etiquetas qwen3.5 y qwen3_5) y lo describe como multimodal, con soporte de MTP (multi-token prediction) y pensado para flujos de agente con razonamiento adaptativo. La licencia declarada es Apache 2.0. El repositorio ocupa 27,6 GB e incluye un amplio abanico de cuantizaciones, desde IQ1_S (0,9 GB) hasta Q6_K (1,7 GB), ademas de un fichero imatrix para generar cuantizaciones propias.

La relevancia de esta publicacion radica en que permite ejecutar un modelo orientado a codigo y agentes en hardware de consumo mediante llama.cpp y derivados, algo especialmente util para prototipado local de asistentes de programacion y pipelines de agente. No obstante, la informacion publica disponible es escasa: no se detallan resultados de benchmarks, composicion exacta del dataset ni especificaciones cerradas de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen 3.5 (segun etiquetas del autor); multimodal; MTP |
| Parametros totales | no disponible (el nombre comercial indica 2B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, Q2_K_S, Q3_K_S, IQ3_M, IQ3_XS, IQ3_S, Q3_K_M, Q4_K_S, Q3_K_L, Q4_0, IQ4_XS, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, mas fichero imatrix |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base sigue, segun las etiquetas del autor, la arquitectura de la familia Qwen 3.5, un transformer con capacidades multimodales y soporte de multi-token prediction (MTP). El ajuste se realizo mediante ORPO sobre un adaptador LoRA, segun la model card, partiendo del dataset IteraCoder-Adaptive-Agent-SFT-ORPO, orientado a SFT de agente y a la fase de preferencia ORPO. Las etiquetas indican tambien interes en razonamiento adaptativo (adaptive-reasoning), es decir, la capacidad de alternar entre modos de razonamiento segun la tarea.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni detalles sobre la estrategia de decodificacion especulativa o atencion lineal. La model card del repositorio GGUF se limita a describir el proceso de cuantizacion (quants ponderadas con imatrix, version 2 de quantize_version, salida en hf) y a listar los ficheros generados. La cuantizacion i1 con imatrix busca preservar mejor la perplejidad en tamanos pequenos que las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de codigo y asistencia a la programacion, segun las etiquetas coding y swe-agent del autor.
- Tool calling y function calling, orientados a integracion con APIs y ejecucion de acciones.
- Comportamiento de agente de software (swe-agent): resolucion de tareas multi-paso sobre repositorios.
- Razonamiento adaptativo: capacidad declarada de ajustar el esfuerzo de razonamiento segun la tarea.
- Capacidades multimodales (etiqueta multimodal; el autor indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico).
- Soporte multilingue limitado a ingles y chino segun la model card.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y uso conversacional.

## Casos de uso

- Asistente de programacion local: ejecutar la cuantizacion Q4_K_M (1,5 GB) en un portatil con llama.cpp u Ollama para autocompletar y explicar codigo sin conexion, aprovechando el enfoque coding del modelo base.
- Agente de resolucion de issues: usar el modelo como planificador en un bucle de agente que lee el repositorio, propone parches y ejecuta tests, apoyandose en su etiqueta swe-agent y en el tool calling.
- Integracion en pipelines de CI/CD: invocar el modelo via function calling para tareas de triaje de fallos, generacion de mensajes de commit o resumen de diffs, con un coste de inferencia muy bajo gracias a su tamano reducido.
- Prototipado de asistentes con vision: emplear los ficheros mmproj del repositorio estatico para tareas de descripcion de capturas o lectura de diagramas en entornos de desarrollo.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones IQ2 e IQ3 (en torno a 1 GB) permiten ejecucion en CPU en equipos modestos o en GPUs de gama baja, utiles para demos y pruebas de concepto.
- Evaluacion comparativa de tecnicas de cuantizacion: el fichero imatrix y el amplio conjunto de variantes permiten medir el impacto de cada tipo de cuantizacion sobre la calidad en tareas de codigo.
- Generacion de documentacion tecnica bilingue (ingles y chino): redaccion de docstrings y READMEs en ambos idiomas, dentro del alcance linguistico declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1 y 2,5 GB segun cuantizacion (IQ1_S 0,9 GB; Q4_K_M 1,5 GB; Q6_K 1,7 GB), mas el coste del contexto y, en su caso, del proyector multimodal.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente para las cuantizaciones de 4 bits; en A100/H100 el modelo queda muy sobredimensionado en memoria y se usaria por throughput agregado.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas, e incluso en CPU con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base, en formato transformers, puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| IteraCoder-2B-Adaptive-i1-GGUF | 2B (nominal) | no disponible | Codigo, agente, multimodal | Apache 2.0 | GGUF |
| mradermacher/A2-Coder-i1-GGUF | no disponible | no disponible | Codigo | no disponible | GGUF |
| mradermacher/Aetheris-Core-2B-i1-GGUF | 2B (nominal) | no disponible | Generalista | no disponible | GGUF |

La comparacion con alternativas de la misma categoria no puede completarse con rigor porque la informacion disponible sobre los modelos citados es minima y no incluye datos de rendimiento. No disponible.

## Limitaciones y advertencias

- La informacion publica es muy escasa: no hay benchmarks, ni ficha detallada de contexto, ni composicion del dataset de entrenamiento.
- El recuento de parametros del repositorio no esta verificado; el tamano de 2B procede del nombre comercial y no debe usarse para inferir requisitos de VRAM sin comprobar los pesos.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion en generacion de codigo y en llamadas a herramientas: conviene validar las salidas y los argumentos de function calling antes de ejecutarlos.
- Al ser un modelo pequeno, es esperable una menor robustez en tareas de razonamiento complejo y en contextos largos frente a modelos mayores.
- Las cuantizaciones IQ1 e IQ2 degradan la calidad de forma notable; el propio autor las describe como para casos desesperados.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base y el dataset cumplan condiciones compatibles.
- Los ficheros mmproj para vision no estan en este repositorio, sino en el repositorio estatico; sin ellos no hay capacidades multimodales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-2B-Adaptive-i1-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/IteraCoder-2B-Adaptive-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#IteraCoder-2B-Adaptive-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Ficha en OpenModelStats: https://openmodelstats.com/models/mradermacher/iteracoder-2b-adaptive-i1-gguf
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
