# EncryptidSystems/ocs-models

## Resumen

EncryptidSystems/ocs-models es un repositorio de checkpoints asociado a la herramienta ocscompress (EncryptidSystems), no un modelo de lenguaje en el sentido convencional. Contiene cinco ficheros en formato propietario: cuatro cabezas lineales de capacidad (`cap.gob`, `reasoning.gob`, `math.gob`, `code.gob`) en formato `ocs-cap/1` y un modelo de lenguaje n-grama de bytes de orden 8 (`final.gob`) en formato `ocs-lm/5`. El repositorio ocupa 1,8 GB y no incluye las tablas de embeddings contra las que se ajustaron las cabezas.

Cada fichero de capacidad es una cabeza lineal que registra la ruta absoluta del embedding con el que fue entrenada (`model.embed_tokens.weight`, forma 563206×2560), apuntando a rutas locales de la maquina de entrenamiento (`runs/full/embed/cyber.safetensors`, `reasoning.safetensors`, `math.safetensors` y `code.safetensors`). Es decir, las cabezas no son autonomamente utilizables sin esos embeddings, que no se distribuyen en este repositorio. Las cabezas `math.gob` y `code.gob` se ajustaron sobre una muestra corta de preguntas, no sobre el corpus completo.

El interes del artefacto es acotado: sirve como material de referencia para quien trabaje con el pipeline ocscompress, no como un modelo desplegable para inferencia general. No hay informacion publica sobre arquitectura de red neuronal subyacente, datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (cabezas lineales `ocs-cap/1` y modelo n-grama de bytes de orden 8 `ocs-lm/5`) |
| Parametros totales | No disponible (embedding referenciado de forma 563206×2560) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | `.gob` propietario (`ocs-cap/1`, `ocs-lm/5`); embeddings referenciados en safetensors, no incluidos |

## Arquitectura y entrenamiento

La model card describe un conjunto de cabezas lineales de capacidad, cada una asociada a un embedding de forma 563206×2560 entrenado por separado para dominios distintos: `cap.gob` cubre fact, command, talk, cyber y causal; `reasoning.gob` cubre fact, command, talk y reasoning; `math.gob` y `code.gob` cubren fact, command, talk junto con math y code respectivamente. Las cabezas `math.gob` y `code.gob` se ajustaron sobre una muestra corta de preguntas, no sobre el corpus completo, lo que limita su cobertura. El fichero `final.gob` es un modelo de lenguaje n-grama de bytes de orden 8 sin embedding asociado, y el paquete `cap` se niega a cargarlo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Las cabezas dependen de rutas absolutas de la maquina de entrenamiento, lo que implica que su carga fuera de ese entorno requiere reasignar manualmente el embedding correspondiente.

## Capacidades

- Generacion de texto: no confirmada; el unico componente generativo descrito es un n-grama de bytes de orden 8, sin evaluacion publicada.
- Razonamiento: cabeza lineal `reasoning.gob` entrenada para la etiqueta reasoning, sin metricas disponibles.
- Matematicas: cabeza lineal `math.gob` ajustada sobre una muestra corta de preguntas, cobertura limitada.
- Codigo: cabeza lineal `code.gob` ajustada sobre una muestra corta de preguntas, cobertura limitada.
- Ciberseguridad: cabeza `cap.gob` incluye la etiqueta cyber.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Referencia para el pipeline ocscompress: usar los ficheros `runs/full` como checkpoints de partida para reproducir el flujo de entrenamiento de cabezas de capacidad descrito en el repositorio de GitHub.
- Investigacion sobre cabezas lineales sobre embeddings congelados: las cabezas `ocs-cap/1` permiten estudiar como se comporta una proyeccion lineal por dominio sobre un embedding de 563206×2560 sin reentrenar la base.
- Analisis de modelos n-grama de bytes: `final.gob` (orden 8) sirve como linea base ligera para comparar perplejidad frente a modelos neuronales en tareas de modelado de lenguaje.
- Auditoria de artefactos de entrenamiento: el repositorio documenta rutas absolutas y formatos, util para revisar trazabilidad de checkpoints en un entorno de investigacion.
- Prototipado de clasificacion por dominio: las cabezas fact, command, talk, cyber, causal, reasoning, math y code pueden emplearse como etiquetadores lineales si se dispone del embedding original.
- Docencia sobre limitaciones de artefactos parciales: caso practico de repositorio que no es autonomamente desplegable por depender de embeddings no distribuidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del embedding referenciado, que no se incluye en el repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin el embedding base.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el unico runtime citado es el paquete `cap` del proyecto ocscompress.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la misma categoria (cabezas lineales de capacidad sobre embeddings congelados en formato `.gob` propietario) con datos publicos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio no incluye las tablas de embeddings (`model.embed_tokens.weight`); las cabezas registran rutas absolutas de la maquina de entrenamiento y no son cargables tal cual en otro entorno.
- `math.gob` y `code.gob` se ajustaron sobre una muestra corta de preguntas, no sobre el corpus completo, por lo que su cobertura es parcial.
- `final.gob` es un n-grama de bytes de orden 8 sin embedding; el paquete `cap` rechaza cargarlo.
- Licencia "other" sin terminos publicados: no se puede confirmar el uso comercial.
- Sin informacion sobre sesgos, riesgo de alucinacion, idiomas o contexto; no apto para produccion sin evaluacion propia.
- Formato `.gob` propietario: sin soporte en herramientas estandar de inferencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/EncryptidSystems/ocs-models
- Repositorio del proyecto: https://github.com/EncryptidSystems/ocscompress
