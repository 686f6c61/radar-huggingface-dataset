# Chungulus/Qwen4-35B-A3B-Uncensored-Q5_K_S-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q5_K_S-GGUF es una cuantizacion en formato GGUF de tipo Q5_K_S del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, generada por el usuario Chungulus mediante llama.cpp. Se trata de una variante multimodal (pipeline image-text-to-text) de la familia Qwen4 con arquitectura MoE, disenada para ejecucion local en CPU y GPU de consumo a traves del ecosistema llama.cpp. El repositorio incluye los pesos cuantizados divididos en cuatro shards, un fichero independiente para el embedding n-gram original de Qwen4 y un proyector multimodal en F16 (mmproj) para entrada de imagenes.

El interes de esta publicacion es practico: permite desplegar un modelo de gran tamano con capacidades de vision y texto en hardware modesto, manteniendo la licencia Apache 2.0 del modelo fuente. La cuantizacion Q5_K_S es un compromiso habitual entre calidad y tamano, adecuado para inferencia en estaciones de trabajo con GPU de consumo. No obstante, el modelo no cuenta con descargas ni interacciones en el momento de la ficha, y la informacion tecnica publicada por el autor es minima.

Es relevante ahora porque ejemplifica el flujo de trabajo habitual en la comunidad open source: tomar un modelo base afinado sin censura, cuantizarlo con llama.cpp y publicar artefactos listos para usar con llama-cli, con verificacion de hashes SHA-256 de los tensores y estructura de ficheros. No obstante, la ausencia de benchmarks, de model card detallada sobre el modelo fuente y de datos de entrenamiento limita la evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de la familia Qwen4; multimodal image-text-to-text |
| Parametros totales | 20.480.458.752 (~20,5 mil millones, segun safetensors del modelo base) |
| Parametros activos | 3B (indicado en el nombre del modelo, no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_S (GGUF); proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 shards) + fichero de embedding n-gram + mmproj F16 |
| Tamano del repositorio | 40,5 GB |

## Arquitectura y entrenamiento

El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante de la familia Qwen4 con arquitectura MoE (el sufijo A3B indica aproximadamente 3 mil millones de parametros activos por token, aunque este dato no se verifica en la informacion disponible). La cuantizacion Q5_K_S se genero directamente con llama.cpp a partir del modelo fuente, preservando el embedding n-gram original de Qwen4 en un fichero separado para permitir su colocacion independiente en disco. El pipeline declarado es image-text-to-text, lo que implica soporte de entrada de imagenes mediante el proyector mmproj incluido en el repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo fuente utilizo RLHF, DPO u otras tecnicas de alineacion. El autor indica que se verificaron las codificaciones de tensores, la estructura de ficheros y los digests SHA-256 subidos, lo que aporta cierta garantia de integridad del artefacto, pero no hay datos sobre el proceso de cuantizacion mas alla de la herramienta empleada (llama.cpp, commit 59b7165).

## Capacidades

- Generacion de texto y razonamiento en un modelo de gran tamano con arquitectura MoE.
- Procesamiento de imagenes y texto (image-text-to-text) mediante el proyector mmproj en F16.
- Ejecucion local con llama.cpp: llama-cli, llama-server y herramientas compatibles con GGUF.
- Soporte de modo razonamiento conmutables mediante el flag `--reasoning off` (etiquetas think).
- Posible soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Variante "uncensored": el modelo fuente esta afinado para reducir rechazos, segun el nombre, aunque no se detalla el proceso.

## Casos de uso

- Inferencia local de un modelo multimodal en estaciones de trabajo: gracias a la cuantizacion Q5_K_S y al proyector mmproj, se puede ejecutar con llama-cli o llama-server en una GPU de consumo con suficiente VRAM, procesando imagenes y texto en un unico flujo.
- Prototipado de asistentes con vision: el modelo puede describir imagenes, responder preguntas sobre capturas o diagramas y mantener conversaciones, lo que resulta util para demos y validacion de producto antes de pasar a APIs en la nube.
- Experimentacion con modelos sin censura: investigadores interesados en estudiar el comportamiento de modelos afinados para reducir rechazos pueden desplegar esta variante en local y comparar respuestas con el modelo base original.
- Despliegue en entornos sin conectividad: al ser un artefacto GGUF autocontenido, permite ejecutar el modelo en maquinas aisladas o con requisitos de privacidad estrictos, sin enviar datos a terceros.
- Evaluacion de cuantizaciones: el repositorio sirve como referencia para comparar la calidad de Q5_K_S frente a otras cuantizaciones del mismo modelo fuente en tareas de texto e imagen.
- Integracion en pipelines de llama.cpp: el formato GGUF y los shards permiten incorporar el modelo en flujos existentes basados en llama-server, con gestion independiente del fichero de embedding n-gram en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 40,5 GB, por lo que se necesita al menos esa cantidad de VRAM para cargar todos los pesos en GPU; con offloading parcial a CPU se puede reducir el requisito a costa de latencia.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU; en consumo, una RTX 4090 (24 GB) no cabe completa y requeriria offloading o una cuantizacion menor.
- Cabe en GPU de consumo: no de forma completa con Q5_K_S; si con cuantizaciones mas agresivas (Q3, Q4) o con offloading parcial a RAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y herramientas compatibles con GGUF como Ollama o LM Studio, siempre que soporten el proyector mmproj y el fichero de embedding n-gram separado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q5_K_S-GGUF (este) | ~20,5B totales, ~3B activos | no disponible | Apache 2.0 | GGUF Q5_K_S | Cuantizacion de OpenUncensored/Qwen4-35B-A3B-Uncensored |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~20,5B totales | no disponible | Apache 2.0 | safetensors | Modelo fuente sin cuantizar |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | ~20,5B totales | no disponible | Apache 2.0 | GGUF | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no incluye informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Al ser una variante "uncensored", puede generar contenido que otros modelos rechazarian; se recomienda supervision y filtros en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide garantizar su idoneidad para conversaciones largas o para castellano.
- El requisito de VRAM (40,5 GB) limita su uso en GPU de consumo sin offloading.
- La licencia Apache 2.0 permite uso comercial, pero el modelo fuente y sus datos de entrenamiento pueden tener restricciones adicionales no documentadas en esta ficha.
- El repositorio no tiene descargas ni interacciones, por lo que no hay validacion de la comunidad sobre su calidad o funcionamiento.
- La ficha del modelo fuente no esta incluida en la informacion proporcionada; conviene revisarla antes de un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-Q5_K_S-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision del modelo base referenciada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp empleado: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
