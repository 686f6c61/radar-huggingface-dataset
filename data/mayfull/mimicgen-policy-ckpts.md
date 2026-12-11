# Mayfull/mimicgen-policy-ckpts

## Resumen

MimicGen policy checkpoints es un repositorio de Hugging Face publicado por el usuario Mayfull que contiene checkpoints de políticas de imitación entrenadas sobre tareas de manipulación robótica del benchmark MimicGen. No se trata de un modelo de lenguaje ni de un modelo fundacional generativo, sino de un conjunto de pesos de políticas visomotoras (BC-RNN y Diffusion Policy) entrenadas para resolver tareas concretas de robosuite como `square`, `stack_three`, `coffee`, `hammer_cleanup` y `mug_cleanup`. El repositorio se describe como privado en su propia model card, aunque es accesible públicamente en Hugging Face.

Cada entrada del repositorio corresponde a una ejecución de entrenamiento concreta, con tres semillas (202601, 202602, 202603) y evaluación sobre 300 escenas de test con horizonte 600. Los resultados se reportan como tasas de éxito en porcentaje con media y desviación estándar muestral. El repositorio incluye artefactos de entrenamiento completos: `checkpoint.json`, `pretrained_model/`, `stats.json`, `training_state.pt`, `resolved_config.yaml`, `provenance.json` y los resultados de evaluación por escena en `episodes.jsonl`.

La relevancia de este repositorio es fundamentalmente de investigación: permite reproducir y comparar experimentos de selección de checkpoints y mezcla de datos (skillmix, mixup, factor experiments) en políticas de imitación para manipulación robótica. El tamaño del repositorio (214 GB) refleja la acumulación de múltiples ejecuciones con pesos completos, estados de entrenamiento y logs de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BC-RNN (política recurrente con codificador visual) y Diffusion Policy (política de difusión condicionada por observación) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (políticas de control, no modelos de lenguaje); horizonte de evaluación de 600 pasos |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors, junto con `checkpoint.json`, `stats.json` y `training_state.pt` |

## Arquitectura y entrenamiento

El repositorio contiene dos familias de políticas. Por un lado, BC-RNN, una política de imitación recurrente que procesa observaciones visuales (generaciones `pool_robosuite_image`, `pool_soft_img`, `pool_sparse_img`) o de baja dimensión, y que se entrena con aprendizaje supervisado sobre trayectorias de demostración. Por otro, Diffusion Policy, que modela la distribución de acciones mediante un proceso de difusión condicionado por la observación, y que en este repositorio aparece principalmente en variantes de baja dimensión (`pool_factor_lowdim`).

El entrenamiento se organiza en torno a "generaciones" de datos (por ejemplo, `pool_robosuite_image`, `pool_factor_lowdim`, `pool_soft_img`) y "métodos de selección" de checkpoint (`official-none`, `nearest-skillmix_nearest`, `ours-mixup_only`, `ours-skillmix`, `ours-skillmix_uniform`, `ours-skillmix_top1`, `ours-skillmix_select`). Cada ejecución se repite con tres semillas y se evalúa sobre las mismas 300 escenas de test con horizonte 600, lo que permite comparar métodos de selección y mezcla de datos de forma controlada. Los checkpoints seleccionados se eligen por mejor éxito de validación (`SELECTED.json`). No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO, ya que no aplica a este tipo de políticas.

## Capacidades

- Control robótico visomotor para tareas de manipulación de robosuite: `square`, `stack_three`, `coffee`, `hammer_cleanup`, `mug_cleanup`.
- Políticas de imitación entrenadas con aprendizaje supervisado sobre demostraciones (BC-RNN) y políticas generativas de acciones (Diffusion Policy).
- Procesamiento de observaciones visuales (imágenes) en las generaciones `pool_robosuite_image`, `pool_soft_img` y `pool_sparse_img`.
- Procesamiento de observaciones de baja dimensión en las generaciones `pool_factor_lowdim`.
- Evaluación reproducible con semillas fijas y escenas de test compartidas.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión general, audio ni modos de razonamiento tipo thinking: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de selección de checkpoint: el repositorio incluye `SELECTED.json`, `validation.jsonl` y `resolved_config.yaml` por ejecución, lo que permite replicar exactamente qué checkpoint se eligió y con qué criterio en cada semilla.
- Comparación de métodos de mezcla de datos (skillmix, mixup) en políticas de imitación: las tablas de resultados por tarea y método permiten aislar el efecto de cada estrategia de generación de datos sobre la tasa de éxito.
- Estudio de la varianza entre semillas: al reportar media y desviación estándar muestral sobre tres semillas, el repositorio sirve para analizar la estabilidad de los métodos de entrenamiento en tareas como `stack_three` (22.4 ± 11.1 frente a 38.3 ± 4.0).
- Investigación en políticas de difusión para control: las ejecuciones de Diffusion Policy en `coffee`, `hammer_cleanup`, `mug_cleanup` y `square` con observación de baja dimensión permiten estudiar el comportamiento de políticas de difusión en tareas de manipulación con contacto.
- Análisis de brecha entre observación visual y de baja dimensión: comparar `pool_factor_lowdim` frente a `pool_robosuite_image` en `square` (69.1 % frente a 20.9 % para `ours-skillmix_uniform` y `ours-none` respectivamente) ayuda a cuantificar la dificultad adicional del control visomotor.
- Reutilización de checkpoints como línea base en nuevos trabajos de robótica: los pesos en safetensors y los estados de entrenamiento permiten inicializar o comparar políticas en experimentos posteriores sobre MimicGen o robosuite.
- Auditoría de artefactos de entrenamiento: la presencia de `provenance.json`, `training_state.pt` y `episodes.jsonl` facilita la trazabilidad completa de cada ejecución para revisión por pares o replicación.

## Benchmarks y rendimiento

Los resultados publicados en la model card son tasas de éxito de test en porcentaje, media ± desviación estándar muestral sobre tres semillas. Se muestran las entradas más representativas por tarea y método.

| Tarea | Política | Método de selección | Éxito test % | Generación / observación |
|---|---|---|---|---|
| square | BC-RNN | official-none | 21.6 ± 4.2 | pool_robosuite_image / image |
| square | BC-RNN | nearest-skillmix_nearest | 25.7 ± 4.1 | pool_robosuite_image / image |
| stack_three | BC-RNN | nearest-skillmix_nearest | 22.4 ± 11.1 | pool_robosuite_image / image |
| stack_three | BC-RNN | ours-mixup_only | 38.3 ± 4.0 | pool_soft_img / image |
| coffee | Diffusion Policy | ours-skillmix_uniform | 66.1 ± 1.4 | pool_factor_lowdim / low_dim |
| hammer_cleanup | Diffusion Policy | ours-none | 51.9 ± 8.3 | pool_factor_lowdim / low_dim |
| mug_cleanup | Diffusion Policy | ours-none | 34.9 ± 7.8 | pool_factor_lowdim / low_dim |
| mug_cleanup | Diffusion Policy | ours-skillmix | 55.2 ± 2.6 | pool_factor_lowdim / low_dim |
| square | Diffusion Policy | ours-skillmix_uniform | 69.1 ± 2.3 | pool_factor_lowdim / low_dim |
| square | Diffusion Policy | ours-skillmix | 65.2 ± 3.3 | pool_factor_lowdim / low_dim |
| square | Diffusion Policy | ours-none | 51.9 ± 3.6 | pool_factor_lowdim / low_dim |
| square | Diffusion Policy | ours-none | 20.9 ± 2.3 | pool_robosuite_image / image |
| square | Diffusion Policy | official-none | 24.1 ± 4.2 | pool_robosuite_image / image__mg_img_20261121 |
| stack_three | Diffusion Policy | official-none | 54.6 ± 3.2 | pool_robosuite_image / image |
| stack_three | Diffusion Policy | nearest-skillmix_nearest | 54.3 ± 0.7 | pool_robosuite_image / image |
| stack_three | Diffusion Policy | ours-mixup_only | 42.1 ± 3.8 | pool_soft_img / image |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Al tratarse de políticas de control con codificadores visuales y cabezas de acción, el consumo es muy inferior al de un LLM; una GPU consumer moderna debería bastar para inferencia, aunque no se especifica.
- GPU recomendadas: en el repositorio se mencionan A100, Isaac y Kakao como servidores o raíces de datos usadas durante el entrenamiento, no como requisito de inferencia.
- Cabe en GPU consumer: probablemente sí para inferencia de una sola política, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. El despliegue habitual sería cargar los pesos safetensors con el código de entrenamiento correspondiente (robomimic / diffusion policy) en un entorno robosuite.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MimicGen policy checkpoints (este repo) | BC-RNN y Diffusion Policy | square, stack_three, coffee, hammer_cleanup, mug_cleanup | Horizonte 600 | no disponible | Hugging Face, repo de 214 GB |
| Políticas oficiales de MimicGen | BC-RNN y Diffusion Policy | Tareas MimicGen | no disponible | no disponible | Repositorios oficiales de MimicGen |
| Políticas de robomimic | BC, BC-RNN, IRIS, etc. | Tareas robosuite | no disponible | no disponible | Repositorios de robomimic |

La comparativa con alternativas concretas no está disponible en la información proporcionada más allá de las referencias internas del propio repositorio a métodos `official-none` y `nearest-skillmix_nearest`, que actúan como líneas base dentro del mismo conjunto de experimentos.

## Limitaciones y advertencias

- El repositorio se describe como "private repository" en su propia model card, lo que genera ambigüedad sobre su estatus de acceso y sobre las condiciones de uso.
- No se especifica licencia, por lo que no se puede garantizar el uso comercial ni la redistribución de los pesos.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling, agentes ni capacidades multilingües.
- Las tasas de éxito son moderadas en varias tareas (por ejemplo, 21.6 ± 4.2 en `square` con BC-RNN y `official-none`), lo que limita su uso directo en producción sin ajuste adicional.
- La varianza entre semillas es alta en algunos casos (22.4 ± 11.1 en `stack_three` con BC-RNN), lo que indica inestabilidad del entrenamiento y dificulta extraer conclusiones robustas.
- Los resultados están ligados a escenas de test concretas (300 escenas, horizonte 600) y a versiones específicas de datos (`tmg_data`, `mg_img_20261121/data`, `sq_regen_1129/data`), por lo que la generalización a otros entornos no está garantizada.
- El tamaño del repositorio (214 GB) y la inclusión de `training_state.pt` complican su descarga y almacenamiento.
- No se documentan sesgos ni riesgos de alucinación en el sentido habitual, pero sí existe riesgo de sobreajuste a las distribuciones de entrenamiento y de fallo silencioso en escenarios fuera de distribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mayfull/mimicgen-policy-ckpts
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
