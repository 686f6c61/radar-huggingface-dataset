# jasminemo/GeoAAC-GR00T-N1.5-RoboCasa

## Resumen

GeoAAC-GR00T-N1.5-RoboCasa es un checkpoint de política robótica de inferencia (inference-only) publicado por el usuario jasminemo en Hugging Face, derivado del modelo GR00T N1.5 de NVIDIA y exportado desde el repositorio upstream `robocasa/robocasa365_checkpoints`. Se trata de un artefacto asociado al artículo GeoAAC (Geometry-Based Adaptive Action Chunking from Denoising Trajectories in VLA Policies), que propone un corrector temporal de horizonte fijo para políticas VLA (vision-language-action) sin introducir parámetros aprendidos nuevos.

El checkpoint corresponde a un entrenamiento multitarea de 120.000 pasos sobre el benchmark RoboCasa (configuración AAC-compatible RoboCasa v0.2), con 24 tareas canónicas, 1.912 trayectorias y 528.246 fotogramas, y 265 descripciones en lenguaje natural mapeadas a esas tareas. El modelo pesa 2.724.163.520 parámetros (unos 2,72 mil millones) y el repositorio ocupa 15,2 GB, con dos shards de safetensors, índice, `config.json` y metadatos de normalización.

La relevancia de esta ficha es doble: por un lado, documenta un checkpoint de robótica de propósito muy específico (manipulación multitarea en simulación RoboCasa); por otro, aclara que no se trata de un modelo de lenguaje general ni de un benchmark nuevo, sino de una exportación verificada por SHA-256 del checkpoint `checkpoint-120000` de GR00T N1.5. La licencia es la licencia de modelo de NVIDIA (nvidia-model-license), no una licencia permisiva genérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.5 (política VLA para robótica; arquitectura interna no detallada en la información disponible) |
| Parametros totales | 2.724.163.520 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors sin cuantizar) |
| Idiomas soportados | en |
| Licencia | nvidia-model-license (license: other) |
| Formato de pesos | safetensors (dos shards) + índice + `config.json` + `experiment_cfg/metadata.json` |

## Arquitectura y entrenamiento

El checkpoint es una política GR00T N1.5 entrenada en modo multitarea durante 120.000 pasos sobre RoboCasa v0.2 en configuración compatible con AAC. El conjunto de datos local descrito en la model card comprende 24 tareas canónicas, 1.912 trayectorias y 528.246 fotogramas, con 265 descripciones en lenguaje natural asociadas a dichas tareas. La model card aclara explícitamente que este conjunto describe el conjunto de trabajo/observación local y no mide el corpus completo de preentrenamiento de la política original.

La contribución de GeoAAC no añade parámetros aprendidos: introduce un selector temporal de horizonte fijo con corrección de punto medio `s * (1-s)**2`, normalizada a media uno, que puede aplicarse sobre los mismos pesos de política. Por tanto, las ejecuciones con horizonte fijo y con GeoAAC comparten los pesos. La exportación incluye dos shards de safetensors, su índice, `config.json` y `experiment_cfg/metadata.json`; es necesario conservar las estadísticas de embodiment y las definiciones de cámara/modalidad de esos metadatos al usar el cargador de políticas GR00T. Los cinco archivos de inferencia suman 7.586.192.796 bytes y se verificaron por tamaño y digest SHA-256 contra el checkpoint upstream fijado en la revisión `c484448aba1a9b60a04c9b0ca117241518ea69f3`.

## Capacidades

- Control de políticas VLA para manipulación robótica multitarea en simulación RoboCasa.
- Ejecución de 24 tareas canónicas con 265 descripciones en lenguaje natural asociadas.
- Inferencia-only: el checkpoint está pensado para ejecución, no para reentrenamiento ni fine-tuning documentado.
- Integración con el cargador de políticas GR00T N1.5 y sus estadísticas de embodiment y definiciones de cámara/modalidad.
- Compatibilidad con el selector temporal GeoAAC (corrección de punto medio) sin modificar pesos.
- Idiomas: únicamente inglés en las descripciones de lenguaje.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo thinking.

## Casos de uso

- Evaluación de políticas VLA en RoboCasa: usar el checkpoint como referencia de política multitarea de 120.000 pasos para reproducir experimentos de manipulación en simulación con la configuración AAC-compatible RoboCasa v0.2.
- Comparación de selectores temporales: ejecutar la misma política con horizonte fijo y con el selector GeoAAC (`s * (1-s)**2`) para medir el efecto del chunking adaptativo sin cambiar pesos.
- Investigación en action chunking: analizar cómo la corrección temporal de GeoAAC afecta a la ejecución de trayectorias de desruido en políticas VLA, usando el checkpoint como base fija.
- Integración en pipelines de simulación: cargar el checkpoint mediante `snapshot_download` y el loader de GR00T, conservando `experiment_cfg/metadata.json` para estadísticas de embodiment y definiciones de cámara.
- Verificación de procedencia de artefactos: emplear `artifact_manifest.json` y `SHA256SUMS` como ejemplo de exportación reproducible y auditada de checkpoints de robótica.
- Docencia y divulgación: ilustrar el flujo completo de una política VLA multitarea (datos, checkpoint, selector temporal y evaluación en simulación) en cursos de robótica o aprendizaje por imitación.
- Baseline para nuevas políticas: usar este checkpoint como punto de partida comparable al evaluar políticas propias sobre las 24 tareas canónicas de RoboCasa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que esta publicación es una exportación de artefacto y no una nueva ejecución de benchmark, y que no se reclaman tasas de éxito reproducidas del artículo. Tampoco se reclama evaluación sobre el conjunto completo RoboCasa365.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, 2,72 mil millones de parámetros en safetensors sin cuantizar implican varios GB de pesos; el repo completo ocupa 15,2 GB, aunque la exportación de inferencia son 7,59 GB.
- GPU recomendadas: no disponible. No se documentan requisitos de GPU en la model card.
- ¿Cabe en GPU de consumo? No disponible; no se indica.
- Opciones de despliegue: carga mediante `huggingface_hub.snapshot_download` y el cargador de políticas GR00T N1.5. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política robótica).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoAAC-GR00T-N1.5-RoboCasa | 2.724.163.520 | no disponible | Política VLA para RoboCasa | nvidia-model-license | Hugging Face (jasminemo) |
| GR00T N1.5 (upstream RoboCasa365) | no disponible | no disponible | Política VLA multitarea | términos upstream de NVIDIA | Hugging Face (robocasa/robocasa365_checkpoints) |
| Políticas RoboCasa genéricas | no disponible | no disponible | Manipulación en simulación | variable | no disponible |

La comparativa se limita al ecosistema GR00T/RoboCasa porque no se dispone de datos de modelos alternativos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint inference-only: no está pensado para reentrenamiento ni fine-tuning documentado.
- Ámbito de evaluación restringido: 24 tareas canónicas, 1.912 trayectorias y 528.246 fotogramas; no se reclama evaluación sobre el conjunto completo RoboCasa365.
- No es un benchmark nuevo: la publicación es una exportación de artefacto; las tasas de éxito del artículo no se han reproducido aquí.
- Idioma: solo inglés en las descripciones de lenguaje.
- Licencia: nvidia-model-license, con términos de modelos/componentes upstream que aplican independientemente de la licencia del código GeoAAC. Es necesario conservar `LICENSE`, `LICENSE_APACHE_2.0` y `THIRD_PARTY_NOTICES.md`.
- Dependencia de metadatos: es imprescindible conservar las estadísticas de embodiment y las definiciones de cámara/modalidad de `experiment_cfg/metadata.json` para un uso correcto con el loader de GR00T.
- Corrección de release: esta exportación sustituye a una anterior seleccionada de un experimento legacy `target/atomic_seen/checkpoint-60000`; tanto el contenido como la etiqueta de benchmark se corrigieron.
- Sesgos, alucinación y riesgos de producción: no documentados en la información disponible.
- Uso comercial: sujeto a los términos de la licencia de NVIDIA; no se detallan restricciones adicionales en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/jasminemo/GeoAAC-GR00T-N1.5-RoboCasa
- Licencia: https://huggingface.co/jasminemo/GeoAAC-GR00T-N1.5-RoboCasa/blob/main/LICENSE
- Paper GeoAAC (arXiv): https://arxiv.org/abs/2609.20776
- Checkpoint upstream: https://huggingface.co/robocasa/robocasa365_checkpoints/tree/c484448aba1a9b60a04c9b0ca117241518ea69f3/gr00t_n1-5/multitask_learning/checkpoint-120000
