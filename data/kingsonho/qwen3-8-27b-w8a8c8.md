# KingsonHO/Qwen3.8-27B-w8a8c8

## Resumen

Qwen3.8-27B-w8a8c8 es una version cuantizada del modelo Qwen/Qwen3.8-27B, publicada por el usuario KingsonHO en Hugging Face. No se trata de un modelo nuevo: es una conversion de los pesos del modelo base de Qwen a un formato de cuantizacion W8A8C8 (pesos INT8, activaciones INT8 y senales de atencion en 8 bits) generado con la herramienta msModelSlim de Ascend y adaptado para el stack CANN 9.3.0.P250. El objetivo es reducir la huella de memoria y acelerar la inferencia en hardware Ascend (NPU) sin perder practicamente precision.

El modelo conserva la arquitectura del Qwen3.8-27B original, orientada a tareas de imagen-texto-a-texto (VLM) segun las etiquetas de la model card, con 16 capas de atencion completa y una capa de prediccion multi-token (MTP) cuantizadas en INT8. El repositorio ocupa 30.9 GB repartidos en 8 ficheros safetensors, lo que refleja la reduccion de tamano respecto a los pesos en precision original.

Su relevancia actual es acotada: es un artefacto experimental de cuantizacion publicado el 24 de diciembre de 2026, sin descargas ni likes en el momento de la consulta. Es util para quien despliega Qwen3.8-27B en infraestructura Ascend o quiere evaluar el impacto de la cuantizacion W8A8C8 en la calidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion completa y capa MTP (multi-token prediction), segun la configuracion de cuantizacion del autor |
| Parametros totales | 27B (herencia del modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8C8 (pesos INT8 por canal, activaciones INT8 dinamicas por token; atencion INT8: Q y K dinamicos por token, V estatico por cabeza) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (8 shards + `quant_model_weights.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura del Qwen3.8-27B original sin reentrenamiento: las capacidades, datos de preentrenamiento y ajuste por alineacion son los del modelo base Qwen, no se detallan en la model card. La model card del repositorio se centra exclusivamente en el proceso de cuantizacion. Se sabe que el modelo base tiene 27B parametros, que la arquitectura incluye 16 capas de atencion completa y una capa MTP (multi-token prediction), ademas de capas de atencion lineal y modulos de vision que quedan excluidos de la cuantizacion `fa3_quant`.

El proceso de cuantizacion se realizo con msModelSlim sobre el commit `90ce1fd7e1bca9f366cc3a61426baa5a3d8da72e` (el commit padre del PR !1314 de Ascend/msmodelslim) con la version CANN 9.3.0.P250. Se aplica un esquema W8A8 dinamico: los pesos lineales se cuantizan por canal y las activaciones se cuantizan dinamicamente por token. La atencion se cuantiza en INT8 con Q y K dinamicos por token y V estatico por cabeza de atencion. El repositorio incluye una matriz de rotacion QuaRot en `optional/quarot.safetensors`, lo que sugiere que se aplico rotacion de activaciones para mitigar los valores atipicos antes de la cuantizacion. La configuracion completa se distribuye en `Qwen3.8-27B_best_practice.yaml`.

## Capacidades

- Procesamiento de imagen y texto a texto (etiqueta `image-text-to-text` en las tareas del modelo), segun las etiquetas SIN repostar no se confirma explicitamente en la model card, pero si en los tags.
- Prediccion multi-token (MTP) como mecanismo de decodificacion especulativa interna para acelerar la generacion en el modelo base.
- Razonamiento en multiples pasos y tareas que dependen de contexto largo, heredado del modelo base.
- Generacion de codigo y matematicas: las cifras de DeepSWE 1.1 (42.48 %) y GPQA Diamond (90.15 %) indican capacidad de razonamiento tecnico avanzado, aunque los datos completos de capacidades dependen del modelo base.
- Capacidades de agente y uso de herramientas: no se documenta en la model card; depende del modelo base.

## Casos de uso

- Despliegue en hardware Ascend: el modelo esta optimizado para NPU Ascend con CANN 9.3.0.P250 y el motor msModelSlim, por lo que es adecuado para servicios de inferencia sobre infraestructura Huawei.
- Evaluacion de calidad de cuantizacion W8A8C8: util para ingenieros que quieran reproducir el delta de precision frente al modelo base en sus propios conjuntos de evaluacion (GPQA, MMMU-Pro, DeepSWE).
- Servidores de inferencia con presupuesto de memoria ajustado: los 8 shards safetensors en INT8 reducen el espacio de pesos frente a los pesos en precision original, permitiendo servidores de menor RAM/VRAM.
- Aplicaciones de vision-lenguaje sobre documento o imagen: el modelo conserva el modulo de vision, aunque la model card aclara que ese modulo no se cuantiza, por lo que las tareas multimodal siguen siendo validas.
- Razonamiento tecnico en entornos de investigacion: GPQA Diamond alrededor del 90 % lo hace adecuado para tareas de razonamiento cientifico en contextos controlados.
- Reproducibilidad de recetas de cuantizacion: el repositorio incluye la receta completa (YAML, matriz QuaRot, instrucciones) para que otros equipos apliquen el mismo procedimiento a otros modelos.

## Benchmarks y rendimiento

Los unicos datos disponibles en la model card son los del delta de precision de la cuantizacion frente al modelo base:

| Evaluacion | W8A8C8 (%) | Modelo base de referencia (%) | Diferencia (pp) |
|---|---:|---:|---:|
| GPQA (Diamond) | 90.15 | 89.20 | +0.95 |
| MMMU-Pro | 75.52 | 76.00 | -0.48 |
| DeepSWE 1.1 | 42.48 | 42.20 | +0.28 |

La model card advierte que los resultados pueden variar segun la version del dataset, los parametros de inferencia y la herramienta de evaluacion. No hay datos de latencia o throughput del modelo cuantizado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 30.9 GB en INT8, lo que implica un minimo de aproximadamente 31 GB de memoria para cargar los pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no se indica ninguna en la model card; el flujo de cuantizacion se ejecuta sobre NPU Ascend con `--device npu`, por lo que el destino natural es hardware Ascend (por ejemplo, series 910B/910C), aunque no se detalla el modelo exacto.
- GPU de consumo: no disponible; 30.9 GB de pesos en INT8 excede la mayoria de GPUs consumer de 24 GB (RTX 3090/4090), aunque el modelo podria caber en GPUs con 48 GB o mas. No se confirma compatibilidad.
- Opciones de despliegue: el procedimiento documentado es msModelSlim/CANN sobre Ascend. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. La matriz QuaRot en `optional/quarot.safetensors` indica que la inferencia requiere aplicar esa rotacion si el motor no la aplica automaticamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3.8-27B-w8a8c8 (este) | 27B | no disponible | W8A8C8 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | FP16/BF16 (original) | Apache 2.0 | ModelScope, Hugging Face |
| Otros modelos cuantizados de Qwen3.8-27B (W4A16, GPTQ, AWQ) | 27B | no disponible | w4a16 etc. | Apache 2.0 | no disponible en la informacion proporcionada |

La comparativa mas directa es con el modelo base del que deriva. La model card del repositorio no menciona alternativas ni publica comparaciones con otros esquemas de cuantizacion. Se pueden citar otros 27B de la familia Qwen como candidatos, pero no hay datos en la informacion proporcionada para compararlos con rigor.

## Limitaciones y advertencias

- El modelo es un artefacto de cuantizacion experimental, sin descargas ni validacion de la comunidad en el momento de la consulta. No se debe asumir que el repositorio tenga el mismo soporte que el modelo oficial de Qwen.
- La cuantizacion W8A8C8 exige manejar correctamente la rotacion QuaRot y la configuracion `fa3_quant`; un despliegue con un motor que no aplique la rotacion o que ignore la configuracion puede degradar la precision.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad; estos dependen del modelo base Qwen3.8-27B y no se reproducen aqui.
- Riesgo de alucinacion: no se mide en la informacion proporcionada; es el mismo del modelo base y no se atenua con la cuantizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion, pero el repositorio puede incluir componentes de terceros (matriz QuaRot, scripts de msModelSlim) con sus propias condiciones; conviene revisar los ficheros del repo y la licencia del modelo base.
- Advertencia tecnica: es obligatorio conservar el archivo `quant_model_description.json` y la configuracion YAML; el autor indica verificar `mtp.layers.0.self_attn.quant_type = QK_INT8_DYNAMIC_V_INT8` tras la exportacion.
- No hay informacion sobre el contexto maximo soportado tras la cuantizacion, lo que impide planificar cargas con secuencias largas sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KingsonHO/Qwen3.8-27B-w8a8c8
- Modelo base en ModelScope: https://modelscope.cn/models/Qwen/Qwen3.8-27B
- Commit de msModelSlim usado como base: https://gitcode.com/Ascend/msmodelslim/commit/90ce1fd7e1bca9f366cc3a61426baa5a3d8da72e
- Pull request de adaptacion MTP FA3: https://gitcode.com/Ascend/msmodelslim/pull/1314
- Configuracion de cuantizacion incluida: `./Qwen3.8-27B_best_practice.yaml` (en el repositorio del modelo)
