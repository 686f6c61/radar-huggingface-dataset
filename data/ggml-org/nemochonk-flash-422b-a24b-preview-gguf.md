# ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Mistral AI (identificado en la model card como Mistral 5 Flash Preview) y convertido a formato GGUF por el equipo de ggml-org. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 433.775.134.547 parámetros totales en los pesos y aproximadamente 24.000 millones de parámetros activos por token, segun indica el sufijo A24B del nombre. El modelo base es `mistralai/NemoChonk-Flash-422B-A24B-Preview`.

La relevancia de esta ficha radica en que la conversion GGUF permite ejecutar un modelo MoE de gran escala en entornos locales mediante llama.cpp, incluyendo decodificacion especulativa nativa con una cabeza MTP (Multi-Token Prediction) integrada en los propios pesos. El repositorio ocupa 258,5 GB y ofrece variantes cuantizadas como MXFP4 e IQ2_M, lo que reduce sustancialmente los requisitos de memoria frente a los pesos originales.

Al tratarse de una preview y de una conversion automatica del modelo base, la informacion disponible sobre entrenamiento, benchmarks e idiomas es limitada y se detalla a continuacion con las advertencias correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal, con cabeza MTP integrada |
| Parametros totales | 433.775.134.547 (metadatos del Hub) |
| Parametros activos | ~24.000 millones (segun el sufijo A24B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos originales), IQ2_M (expertos enrutados con importance matrix, MTP en MXFP4, resto Q8_0), BF16 para el proyector multimodal |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | GGUF (multiplos shards por variante) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con un total de 433.775.134.547 parametros y aproximadamente 24.000 millones activos por token, lo que permite un coste de inferencia mucho menor que el de un modelo denso del mismo tamano. Incluye una cabeza MTP (Multi-Token Prediction) que habilita decodificacion especulativa nativa en llama.cpp mediante la opcion `--spec-type draft-mtp`, sin necesidad de un modelo draft externo. El pipeline declarado es `image-text-to-text`, lo que confirma capacidad multimodal de entrada de imagen y texto; la entrada de imagen requiere el fichero `mmproj-` en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card no detalla innovaciones adicionales mas alla de la cabeza MTP y del esquema de cuantizacion de los expertos enrutados mediante importance matrix para la variante IQ2_M. La conversion GGUF es automatica, generada con la herramienta `ggml-org/convert`.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Comprension de imagenes combinada con texto (pipeline `image-text-to-text`), con entrada de imagen mediante el proyector `mmproj-` en BF16.
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion proporcionada, aunque es esperable en un modelo de esta familia; no se confirma.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado en el Hub).
- Decodificacion especulativa nativa mediante cabeza MTP integrada, activable con `--spec-type draft-mtp`.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub).

## Casos de uso

- Inferencia local de un MoE de gran escala: gracias a la variante IQ2_M y al soporte de llama.cpp, es posible ejecutar el modelo en estaciones de trabajo con memoria suficiente, reduciendo el coste frente a servir los pesos originales.
- Procesamiento de documentos con imagenes: al ser un modelo `image-text-to-text`, puede emplearse para extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados combinados con instrucciones de texto.
- Asistentes conversacionales de contexto largo: aunque la longitud de contexto no esta documentada, la naturaleza MoE con ~24B activos permite servir conversaciones multi-turno con menor coste por token que un modelo denso equivalente.
- Aceleracion de generacion en produccion mediante decodificacion especulativa: la cabeza MTP integrada permite reducir la latencia de decodificacion sin desplegar un modelo draft separado.
- Evaluacion e investigacion de tecnicas de cuantizacion: las variantes MXFP4 e IQ2_M con importance matrix sirven como caso de estudio para medir el impacto de la cuantizacion de expertos enrutados.
- Integracion en pipelines de CI/CD para tareas de codigo: no confirmado por la informacion disponible; solo si se valida el soporte de tool calling y calidad en codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 258,5 GB; cada variante cuantizada se descarga por shards. La variante IQ2_M reduce el peso de los expertos enrutados respecto a MXFP4, por lo que su huella en memoria es menor, pero no se proporciona el tamano exacto por variante en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita. Por el tamano del modelo, el despliegue realista requiere GPUs de centro de datos (A100/H100 con 80 GB o configuraciones multi-GPU) o memoria unificada de gran capacidad; no se confirma compatibilidad con GPUs de consumo.
- Cabe en consumer GPU: no disponible; el volumen de pesos hace improbable que quepa en una unica GPU de consumo.
- Opciones de despliegue: llama.cpp, concretamente `llama-server` con `-hf ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF:MXFP4 --spec-type draft-mtp`. Requiere llama.cpp PR #35052 para la MTP integrada. Para entrada de imagen, usar el fichero `mmproj-` en BF16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (GGUF) | 433,8B totales / ~24B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | GGUF en ggml-org |
| Mistral 5 Flash Preview (modelo base) | 433,8B totales / ~24B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | pesos originales en mistralai |
| Otros MoE de ~400B con ~20-30B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Es una version "Preview": el comportamiento y la calidad pueden cambiar en versiones posteriores.
- La conversion GGUF es automatica (`ggml-org/convert`), por lo que pueden existir diferencias respecto a los pesos originales.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no se detallan aqui sus restricciones; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- El campo de idiomas no esta poblado, por lo que no se garantiza cobertura multilingue.
- No hay informacion sobre sesgos, riesgo de alucinacion ni sobre el dataset de entrenamiento.
- La decodificacion especulativa con MTP requiere una version concreta de llama.cpp (PR #35052); versiones anteriores no la soportaran.
- El tamano del repositorio (258,5 GB) exige almacenamiento y ancho de banda considerables; descargar todos los shards de una variante es obligatorio para el uso local.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Herramienta de conversion: https://github.com/ggml-org/convert
- PR de llama.cpp con soporte MTP: https://github.com/ggml-org/llama.cpp/pull/35052
- Dataset de importance matrix: https://huggingface.co/datasets/froggeric/imatrix/blob/4cb52cf0af4ba963fca22a083efac534d13b873d/groups_merged.txt
