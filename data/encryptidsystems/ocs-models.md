# EncryptidSystems/ocs-models

## Resumen

`EncryptidSystems/ocs-models` es un repositorio de checkpoints de cabezas lineales (linear heads) publicados por EncryptidSystems para su librería de compresión `ocscompress`. No se trata de un modelo de lenguaje completo: el repositorio contiene cuatro ficheros en formato propietario `ocs-cap/1` con extensión `.gob` (`cap.gob`, `reasoning.gob`, `math.gob` y `code.gob`), cada uno de los cuales actúa como una cabeza de capacidad sobre una tabla de embeddings externa.

Las cabezas se ajustaron contra embeddings con forma 563206×2560, lo que sugiere un vocabulario de 563.206 tokens y una dimensión de modelo de 2.560, pero las tablas de embeddings en sí no están incluidas en el repositorio. El modelo que consume estas cabezas es `EncryptidSystems/hodge-5.2`, denominado "Hodge-5.2 speaker" en la model card.

El interés de este repositorio es acotado: sirve como material auxiliar para reproducir o desplegar el sistema Hodge-5.2 dentro del ecosistema `ocscompress`, no como un modelo autónomo evaluable. El repositorio ocupa 1,8 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas lineales (linear heads) sobre embeddings externos; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (las cabezas son lineales; el modelo base no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (sin terminos detallados en la informacion disponible) |
| Formato de pesos | `.gob` con formato propietario `ocs-cap/1` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Cada fichero `.gob` es una cabeza lineal que registra la ruta absoluta del embedding contra el que fue ajustada (`model.embed_tokens.weight`, forma 563206×2560). En la maquina de entrenamiento esas rutas eran `runs/full/embed/cyber.safetensors`, `reasoning.safetensors`, `math.safetensors` y `code.safetensors`. Las tablas de embeddings correspondientes no se distribuyen en este repositorio, por lo que las cabezas no son funcionales de forma aislada.

Las capacidades declaradas por fichero son: `cap.gob` cubre fact, command, talk, cyber y causal; `reasoning.gob` cubre fact, command, talk y reasoning; `math.gob` cubre fact, command, talk y math; `code.gob` cubre fact, command, talk y code. La model card advierte que `math.gob` y `code.gob` se ajustaron sobre una muestra corta de preguntas ("short question sample") y no sobre el corpus completo, lo que implica una cobertura limitada en esas dos capacidades. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a comandos a traves del sistema Hodge-5.2 que consume las cabezas.
- Capacidad de razonamiento (`reasoning.gob`), matematicas (`math.gob`) y codigo (`code.gob`), con la salvedad de que math y code provienen de un ajuste parcial sobre muestra corta.
- Capacidad "fact", "command" y "talk" presente en las cuatro cabezas.
- Capacidad "cyber" y "causal" especifica de `cap.gob`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada del repositorio.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Reproduccion del sistema Hodge-5.2: cargar las cabezas junto con las tablas de embeddings originales para reconstruir el "speaker" completo en un entorno controlado. Es el unico uso directamente soportado por la documentacion.
- Investigacion sobre cabezas lineales de capacidad: analizar como se separan dominios (razonamiento, matematicas, codigo, ciber) en cabezas independientes ajustadas sobre el mismo espacio de embeddings de 2.560 dimensiones.
- Evaluacion de la libreria `ocscompress`: usar los ficheros `.gob` como casos de prueba del formato `ocs-cap/1` y de las rutinas de carga de la libreria.
- Archivado de checkpoints intermedios: el repositorio conserva los ficheros de `runs/full`, lo que permite comparar frente a snapshots antiguos de `runs/old` que no se incluyen aqui.
- Integracion en pipelines internos de EncryptidSystems: sustituir cabezas de capacidad sin redistribuir el modelo base completo, al mantener las cabezas separadas de los embeddings.
- Auditoria de rutas y trazabilidad: las cabezas registran rutas absolutas de la maquina de entrenamiento, lo que permite verificar el origen de cada ajuste en procesos de auditoria interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,8 GB, pero las cabezas son lineales y el coste real depende del modelo base Hodge-5.2 y de las tablas de embeddings externas (forma 563206×2560, lo que en fp16 supone aproximadamente 2,9 GB solo para una tabla de embeddings).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base no documentado aqui.
- Opciones de despliegue: la libreria `ocscompress` (https://github.com/EncryptidSystems/ocscompress) es el unico runtime documentado. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.gob` es propietario.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de lenguaje completo sino cabezas lineales en formato propietario, por lo que no existe una categoria estandar de modelos comparables. La unica referencia directa es el modelo base `EncryptidSystems/hodge-5.2`, que consume estas cabezas.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: sin las tablas de embeddings (`cyber.safetensors`, `reasoning.safetensors`, `math.safetensors`, `code.safetensors`) las cabezas no pueden ejecutarse.
- Las cabezas registran rutas absolutas de la maquina de entrenamiento, lo que puede romper la carga en entornos distintos si la libreria no resuelve las rutas de forma relativa.
- `math.gob` y `code.gob` se ajustaron sobre una muestra corta de preguntas, no sobre el corpus completo; su cobertura es parcial.
- La licencia es "other" sin terminos publicados en la informacion disponible; no se puede asumir uso comercial sin consultar al autor.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El formato `.gob` (`ocs-cap/1`) es propietario y solo lo soporta `ocscompress`; no hay conversion documentada a safetensors ni a GGUF.
- El repositorio no registra descargas ni likes, y no hay documentacion externa, paper ni demo asociados en la informacion disponible.
- La fecha de creacion y actualizacion del repositorio (diciembre de 2026) es posterior a la fecha habitual de referencia; conviene verificar la vigencia de los enlaces antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EncryptidSystems/ocs-models
- Libreria ocscompress: https://github.com/EncryptidSystems/ocscompress
- Modelo base Hodge-5.2: https://huggingface.co/EncryptidSystems/hodge-5.2
