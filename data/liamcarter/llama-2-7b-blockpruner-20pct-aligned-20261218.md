# LiamCarter/Llama-2-7B-BlockPruner-20pct-aligned-20261218

## Resumen

Llama-2-7B-BlockPruner-20pct-aligned-20261218 es un checkpoint derivado de meta-llama/Llama-2-7b-hf al que se ha aplicado una poda estructurada mediante el metodo BlockPruner, con un objetivo de reduccion del 20 % de parametros. El autor del repositorio es LiamCarter y el modelo se distribuye bajo la licencia Llama 2. El checkpoint conserva 5.323.821.056 parametros tras eliminar el 20,9930 % del total, lo que lo situa como una variante compacta del Llama 2 original de 7B (aproximadamente 6.700 millones de parametros).

El modelo se publica como decoder enmascarado con pesos PyTorch fragmentados (sharded) y requiere aplicar la lista `del_block_list` definida en `blockpruner_config.json` sobre las ramas de atencion y MLP y sus normas asociadas para reconstruir el decoder antes de cargar los shards. La fecha del repositorio (diciembre de 2026) corresponde al lote de evaluacion, mientras que los pesos originales se guardaron en agosto de 2026.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible de poda estructurada por bloques en un modelo Llama 2, permitiendo estudiar el impacto de eliminar un 20 % de parametros sobre tareas de sentido comun (CS5) y sobre la calidad general del modelo. No es un modelo de proposito general listo para produccion, sino un artefacto de investigacion sobre compresion de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 2) con poda estructurada por bloques (BlockPruner) |
| Parametros totales | 5.323.821.056 (tras poda; reduccion del 20,9930 % respecto al Llama 2 7B base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Llama 2 7B base, 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | llama2 |
| Formato de pesos | PyTorch sharded, decoder enmascarado con `del_block_list` en `blockpruner_config.json` |
| Tamano del repo | 10,6 GB |
| Modelo base | meta-llama/Llama-2-7b-hf |
| Metodo de poda | BlockPruner (structured pruning) |
| Configuracion nativa | `del_block_num=16` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder estilo Llama 2, con atencion causal y bloques compuestos por ramas de atencion y MLP. Sobre esa base se aplica BlockPruner, una tecnica de poda estructurada que elimina bloques completos (ramas de atencion y MLP junto con sus normas asociadas) en lugar de podar pesos individuales. El resultado es un decoder enmascarado en el que las ramas eliminadas se omiten en el camino residual, segun indica la model card.

El checkpoint corresponde a una ejecucion con `del_block_num=16` y un objetivo de poda del 20 %, con una reduccion efectiva del 20,9930 % de parametros. No se dispone de informacion sobre el proceso de calibracion, el dataset utilizado para determinar que bloques eliminar, ni sobre si hubo reentrenamiento posterior a la poda. Tampoco se indica si el modelo fue sometido a RLHF o DPO; al derivar directamente de Llama-2-7b-hf, hereda el entrenamiento del modelo base, pero no se documenta ningun ajuste adicional en este repositorio.

La model card menciona que se evaluo el checkpoint en tareas de sentido comun (CS5), con resultados guardados el 17 de diciembre de 2026, pero no se incluyen las metricas obtenidas en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva heredada de Llama 2 7B, con capacidad reducida tras la poda del 20 %.
- Razonamiento y comprension de lenguaje natural, evaluado en el conjunto CS5 segun la model card.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, aunque no se documentan resultados especificos tras la poda.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo base Llama 2 7B esta orientado principalmente al ingles.
- Capacidades especiales (vision, audio, modo de pensamiento): no disponibles.

## Casos de uso

- Investigacion en compresion de modelos: el checkpoint permite reproducir y analizar el efecto de la poda estructurada por bloques sobre un Llama 2 7B, comparando la degradacion en tareas de sentido comun (CS5) frente al modelo base sin podar.
- Estudio de eficiencia en inferencia: al reducir un 20,9930 % los parametros, sirve para medir la mejora en memoria y latencia en entornos controlados, siempre que se reconstruya correctamente el decoder enmascarado.
- Benchmarking de tecnicas de poda: puede emplearse como punto de comparacion frente a otros metodos de poda estructurada (por ejemplo, poda por capas o por atencion) aplicados al mismo modelo base.
- Validacion de pipelines de carga de modelos enmascarados: el requisito de aplicar `del_block_list` y omitir ramas en el camino residual lo convierte en un caso de prueba util para herramientas de carga y despliegue que deban soportar arquitecturas podadas.
- Experimentos academicos de destilacion o recuperacion de capacidades: permite estudiar si un modelo podado al 20 % puede recuperar rendimiento mediante ajuste fino posterior.
- Analisis de robustez y alucinacion tras poda: util para cuantificar como afecta la eliminacion de bloques a la coherencia y a la tendencia a alucinar en comparacion con el Llama 2 7B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se guardaron resultados de evaluacion en CS5 (sentido comun) el 17 de diciembre de 2026, pero no se incluyen las cifras en el repositorio ni en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 5.323.821.056 parametros, en precision FP16 se requieren aproximadamente 10,6 GB solo para pesos, mas memoria para el contexto y overhead de ejecucion (del orden de 12-14 GB en total). En cuantizacion de 8 bits, alrededor de 5,3 GB; en 4 bits, alrededor de 2,7 GB, aunque no se documentan cuantizaciones soportadas.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs con 16 GB o mas en FP16 (por ejemplo, RTX 4090, A10, L4) y en GPUs de datacenter como A100 o H100 sin problemas de memoria.
- Cabe en consumer GPU: si, en GPUs de 16 GB o superiores en FP16; en GPUs de 8-12 GB requeriria cuantizacion, no documentada en este repositorio.
- Opciones de despliegue: no disponible. El formato es PyTorch sharded con decoder enmascarado, por lo que no es directamente compatible con llama.cpp, Ollama o vLLM sin una conversion previa que aplique `del_block_list` y reconstruya el modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-2-7B-BlockPruner-20pct-aligned-20261218 | 5.323.821.056 | no disponible (base: 4096) | llama2 | Hugging Face (LiamCarter) | Poda estructurada del 20,9930 % sobre Llama 2 7B |
| meta-llama/Llama-2-7b-hf | ~6.700 millones | 4096 | llama2 | Hugging Face (Meta) | Modelo base sin podar |
| Llama-2-7b-chat-hf | ~6.700 millones | 4096 | llama2 | Hugging Face (Meta) | Variante ajustada para dialogo |
| Otras variantes podadas de Llama 2 | no disponible | no disponible | llama2 | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La poda estructurada del 20,9930 % implica una perdida de capacidad respecto al Llama 2 7B original; no se documenta el grado de degradacion en benchmarks.
- El modelo requiere reconstruir un decoder enmascarado aplicando `del_block_list` antes de cargar los shards; una carga ingenua de los pesos puede fallar o producir resultados incorrectos.
- Riesgo de alucinacion: heredado de Llama 2 7B y potencialmente incrementado por la poda, sin evaluacion documentada en este repositorio.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base.
- Limitaciones de contexto e idioma: no documentadas; el modelo base esta orientado principalmente al ingles y a un contexto de 4096 tokens.
- Restricciones de licencia: la licencia llama2 impone condiciones de uso comercial (politica de uso aceptable de Llama 2); es necesario revisar `LICENSE.txt`, `Notice` y `USE_POLICY.md` incluidos en el repositorio.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado pipeline ni resultados de evaluacion en la model card, lo que limita su validacion independiente.
- No se documentan cuantizaciones soportadas ni formatos alternativos (GGUF, safetensors estandar), lo que dificulta su despliegue en herramientas habituales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LiamCarter/Llama-2-7B-BlockPruner-20pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Metadatos del checkpoint: `./provenance.json` (relativo al repositorio)
- Checksums: `./SHA256SUMS` (relativo al repositorio)
- Licencia: `./LICENSE.txt` (relativo al repositorio)
- Aviso legal: `./Notice` (relativo al repositorio)
- Politica de uso aceptable: `./USE_POLICY.md` (relativo al repositorio)
- Configuracion de poda: `blockpruner_config.json` (relativo al repositorio)
