# linjianman/LIT

## Resumen

LIT (Latent Interface Training) es una colección de checkpoints para modelos fundacionales de robótica de tipo vision-language-action (VLA), publicada por el autor linjianman y asociada al artículo *Breaking the Vision–Action Shortcut: Latent Interface Training for Generalizable Robot Foundation Models*, desarrollado en MAGICLAB-NUS. El repositorio no contiene un único modelo, sino dos etapas de entrenamiento (Stage-1 y Stage-2) sobre cuatro backbones distintos: MolmoAct2, π0.5, FAST-WAM e ImageWAM (basado en FLUX.2 Klein 4B).

El problema que aborda es el "atajo visión-acción": los modelos VLA tienden a mapear directamente la observación visual a la acción sin construir una representación intermedia generalizable. LIT introduce una interfaz latente que separa ambas fases, con un prior de acción en Stage-1 condicionado por SE(3) y sin imágenes, del que parte el Stage-2 multimodal. Los checkpoints están evaluados en los benchmarks LIBERO y LIBERO-Plus, además de en demostraciones con robot real bimanual YAM.

Es relevante porque publica pesos listos para evaluar con LeRobot y con pipelines propios, con licencia Apache 2.0, y porque cubre varios backbones en un mismo marco, lo que facilita comparaciones controladas de generalización en manipulación robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con interfaz latente en dos etapas; backbones: MolmoAct2, π0.5, FAST-WAM e ImageWAM (FLUX.2 Klein 4B) |
| Parametros totales | no disponible (el repo ocupa 94.3 GB en total, repartido entre checkpoints de varios backbones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; también `model.pt` + `config.yaml` + `dataset_stats.json` para FAST-WAM e ImageWAM; directorios de política LeRobot para MolmoAct2 y π0.5 |

## Arquitectura y entrenamiento

LIT se organiza en dos etapas. El Stage-1 es un prior de acción sin imágenes, condicionado por SE(3), que aprende la dinámica de la acción al margen de la observación visual. El Stage-2 parte de ese prior e incorpora la información visual para producir políticas VLA completas. Esta separación es el mecanismo central para evitar el atajo visión-acción y mejorar la generalización ante perturbaciones.

Se publican checkpoints Stage-1 y Stage-2 para cuatro backbones: MolmoAct2 y π0.5 (empaquetados como directorios de política LeRobot, evaluables con `lerobot_eval --policy.path`), y FAST-WAM e ImageWAM (con `model.pt`, `config.yaml` y `dataset_stats.json`, evaluables pasando `ckpt=<dir>/model.pt` y `EVALUATION.dataset_stats_path=<dir>/dataset_stats.json`). Los baselines de MolmoAct2 y π0.5 fueron ajustados por los autores sobre LIBERO y están disponibles bajo petición; los de FAST-WAM e ImageWAM son los pesos liberados por sus autores. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Control robótico de manipulación a partir de observaciones visuales y lenguaje (políticas VLA).
- Evaluación en LIBERO y LIBERO-Plus, incluyendo las siete ejes de perturbación de LIBERO-Plus (con `LIBERO_PLUS_FIX_LANG=1`).
- Prior de acción condicionado por SE(3) en Stage-1, sin entrada de imágenes.
- Integración con el ecosistema LeRobot para los backbones MolmoAct2 y π0.5.
- Soporte de evaluación en robot real bimanual YAM (tres tareas, formato LeRobot v3.0).
- Capacidades de lenguaje, tool calling, agentes o razonamiento general: no disponible en la información proporcionada.

## Casos de uso

- Evaluación comparativa de generalización en manipulación: usar los checkpoints Stage-2 de los cuatro backbones sobre LIBERO-Plus para medir el impacto de la interfaz latente frente a baselines ajustados, aprovechando que todos comparten protocolo de evaluación.
- Investigación en representaciones visión-acción: emplear el Stage-1 (prior SE(3) sin imágenes) como punto de partida para estudiar cómo se desacopla la dinámica de la acción de la percepción visual.
- Desarrollo de políticas con LeRobot: cargar `molmoact2/lit_stage2` o `pi05/lit_stage2` con `lerobot_eval --policy.path` e integrarlos en flujos de entrenamiento y evaluación existentes del ecosistema.
- Experimentos con modelos generativos como backbone: utilizar `imagewam/lit_stage2` (FLUX.2 Klein 4B) para explorar políticas VLA construidas sobre modelos de difusión de imagen.
- Transferencia a robot real: reproducir las demostraciones bimanuales YAM del artículo con el dataset publicado en LeRobot v3.0 y los checkpoints Stage-2.
- Reproducción de resultados del artículo: regenerar las tablas I, II y III siguiendo los pasos del repositorio GitHub y la página del proyecto.
- Análisis de robustez ante perturbaciones: evaluar el comportamiento de cada backbone bajo los siete ejes de perturbación de LIBERO-Plus para seleccionar el más adecuado en entornos con variabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas I, II y III del artículo y a la página del proyecto para los resultados numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 94.3 GB, pero ese tamaño agrega checkpoints de cuatro backbones y dos etapas, por lo que no equivale a la memoria necesaria para cargar un único modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: evaluación mediante `lerobot_eval` (backbones MolmoAct2 y π0.5) y mediante scripts propios con `ckpt` y `EVALUATION.dataset_stats_path` (FAST-WAM e ImageWAM). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIT (este repo) | VLA con interfaz latente en dos etapas | MolmoAct2, π0.5, FAST-WAM, ImageWAM | no disponible | Apache 2.0 | Pesos públicos en Hugging Face |
| MolmoAct2 (baseline) | VLA | MolmoAct2 | no disponible | no disponible | Ajuste en LIBERO disponible bajo petición |
| π0.5 (baseline) | VLA | π0.5 | no disponible | no disponible | Ajuste en LIBERO disponible bajo petición |
| FAST-WAM (baseline) | VLA | FAST-WAM | no disponible | no disponible | Pesos liberados por sus autores |
| ImageWAM (baseline) | VLA generativo | FLUX.2 Klein 4B | no disponible | no disponible | Pesos liberados por sus autores |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; en modelos VLA el riesgo se traslada a acciones incorrectas más que a texto.
- Limitaciones de contexto o idioma: no disponible; el repositorio no declara idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los backbones subyacentes (MolmoAct2, π0.5, FAST-WAM, ImageWAM) pueden tener licencias propias que condicionen el uso combinado; conviene verificarlas antes de producción.
- El repositorio contiene múltiples checkpoints y etapas; es necesario seleccionar el directorio correcto y respetar el formato de carga de cada backbone (LeRobot frente a `model.pt` + `config.yaml`).
- Los baselines de MolmoAct2 y π0.5 no están publicados en este repositorio y solo están disponibles bajo petición, lo que dificulta la reproducción completa de las comparativas.
- Para LIBERO-Plus debe activarse `LIBERO_PLUS_FIX_LANG=1`; omitirlo altera la evaluación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria pública.

## Enlaces

- Hugging Face: https://huggingface.co/linjianman/LIT
- Código y reproducción: https://github.com/MAGICLAB-NUS/LIT
- Página del proyecto: https://magiclab-nus.github.io/LIT/
- Dataset de demostraciones reales (YAM bimanual): https://huggingface.co/datasets/chinchinati/yam_bimanual_manipulation
