# gulucaptain/Masked-View

## Resumen

Masked-View es un repositorio de checkpoints y datos de entrenamiento para políticas robóticas de manipulación bimanual, publicado por el usuario gulucaptain bajo licencia Apache 2.0. No es un modelo de lenguaje: agrupa 352 checkpoints entrenados con LeRobot para dos arquitecturas de política visual-motora, ACT y Diffusion Policy, sobre el entorno ALOHA de brazos duales. El experimento estudia la autooclusión de la vista (por ejemplo, cuando un brazo tapa el objetivo en la cámara cenital) mediante variantes de observación enmascarada.

El repositorio contiene tres tareas: inserción de clavija (AlohaInsertion), transferencia de cubo (AlohaTransferCube) y colocación en una almohadilla objetivo. Además de los pesos, incluye 12 conjuntos de datos con 50 episodios cada uno (600 episodios, 6,3 GB) e imágenes RGB de 480×640 con compresión sin pérdida. El tamaño total del repositorio es de 80,9 GB.

Es relevante ahora porque documenta de forma reproducible un protocolo de aumento/mascarado de observaciones para políticas de imitación en robótica, con checkpoints intermedios y máscaras de visibilidad del objetivo (`vis`), lo que permite analizar el efecto de la oclusión en la generalización de las políticas. Los pesos de evaluación corresponden a `step_30000` para ACT y `step_60000` para Diffusion Policy.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) y Diffusion Policy (política de difusión condicionada por observaciones; backbone convolucional/transformer, no detallado) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política robótica; las observaciones son imágenes 480×640 RGB y vector de estado) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

El repositorio expone dos familias de políticas: ACT (Action Chunking Transformer), que predice bloques de acciones a partir de observaciones visuales y de estado; y Diffusion Policy, que modela la distribución de acciones mediante difusión condicionada. Ambas se entrenan sobre el marco LeRobot para el brazo dual ALOHA (camisas de cámara cenital `top`, cámara de pilar derecho `pillar` y cámaras de muñeca `left_wrist`/`right_wrist` según el dataset). Las variantes de observación son `raw` (imagen original), `drop` (objetivo tapado/eliminado) y `rep` (objetivo dibujado de nuevo según la pose). Los archivos de entrada incluyen `img` (uint8), `state`, `action` y, para las cámaras no de muñeca, un campo `vis` con la visibilidad del objetivo.

Los datos de entrenamiento se organizan en 12 conjuntos de 50 episodios (`ep_<semilla>.npz`), con 600 episodios totales y 6,3 GB: inserción (`out/ds/`, con 7 observaciones por episodio), transferencia de cubo (`out/ds_cube/`, con 3 observaciones) y almohadilla objetivo (`out/ds_pad/`, con 2 observaciones, un piloto de 200 demostraciones). Los checkpoints se nombran `<observación>_s<semilla>/step_<pasos>` y se reparten en `runs2/` (inserción, 24 entrenamientos, 144 checkpoints), `runs_cube/` (18 ACT y 6 Diffusion Policy, 126 checkpoints), `runs_pad/` (12 entrenamientos más un `top_raw_s0_crash1` interrumpido, 76 checkpoints) y `runs_pad200/` (1 entrenamiento, 6 checkpoints). Cada directorio de entrenamiento incluye `args.json` con hiperparámetros y `train_log.jsonl` con curvas de entrenamiento. No se indica si hubo RLHF/DPO, número de pasos de entrenamiento ni elementos concretos del conjunto de datos.

## Capacidades

- Generación de acciones para control bimanual a partir de observaciones visuales y de estado (inserción, transferencia y colocación de objetos).
- Políticas de imitación con predicción de bloques de acción (ACT) y políticas generativas por difusión (Diffusion Policy).
- Condicionamiento por cámaras múltiples: cenital, pilar y cámaras de muñeca cuando el dataset lo incluye.
- Embudo de evaluación con observaciones enmascaradas (`drop`) y reconstruidas (`rep`) para analizar robustez a la autooclusión.
- Registro de visibilidad del objetivo (`vis`) por episodio en las cámaras no de muñeca.
- No dispone de generación de texto, razonamiento lingüístico, tool calling ni capacidades de agentes: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de autooclusión en manipulación bimanual: los 352 checkpoints y los archivos `args.json` permiten replicar exactamente la comparativa entre observaciones `raw`, `drop` y `rep` para ACT y Diffusion Policy.
- Desarrollo de políticas de imitación sobre ALOHA: los datos `out/ds/`, `out/ds_cube/` y `out/ds_pad/` sirven para reentrenar ACT o Diffusion Policy con LeRobot y medir el efecto de cada tipo de máscara.
- Evaluación de robustez en entornos con oclusión: la evaluación con `step_30000` (ACT) y `step_60000` (DP) mide cómo responde la política cuando el objetivo se tapa o se reconstruye.
- Estudio comparativo de arquitecturas: 18 entrenamientos ACT frente a 6 de Diffusion Policy en la transferencia de cubo permiten comparar precisión y estabilidad de ambas familias bajo el mismo protocolo.
- Segmentación automática de visibilidad: el campo `vis` de los episodios puede usarse para etiquetar cuándo el objetivo era visible y entrenar modelos auxiliares de percepción.
- Formación e investigación académica: el conjunto de 600 episodios etiquetados por tarea y semilla es un caso de estudio reproducible de diseño experimental en robótica de imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica qué checkpoints se usan para evaluación (`step_30000` en ACT, `step_60000` en Diffusion Policy) y que `train_log.jsonl` contiene las curvas de entrenamiento, pero no seaportan métricas de éxito de tarea ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La card no publica el número de parámetros ni el tamaño de cada checkpoint; el repositorio completo ocupa 80,9 GB, pero es un paquete de 352 checkpoints más 6,3 GB de datos, no un único modelo.
- GPU recomendadas: no disponibles. La inferencia de políticas ACT y Diffusion Policy sobre imágenes 480×640 RGB es viable en GPU de gama media/alta con CUDA, pero la card no especifica modelos concretos.
- ¿Cabe en GPU de consumo? No basta la información disponible. Al no dar tamaño de un checkpoint concreto, no se puede confirmar.
- Opciones de despliegue: LeRobot (biblioteca oficial de los pesos) y descarga mediante `hf download` con `--include` para elegir solo los pesos de evaluación (`*/step_30000/*`, `*/dp_*/step_60000/*`, `*/args.json`) o solo los datos (`out/*`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a modelos comparables ni datos numéricos de ACT y Diffusion Policy en ALOHA. Se puede indicar únicamente que el propio repositorio contiene dos familias de política comparables entre sí (18 entrenamientos ACT y 6 de Diffusion Policy en la tarea de transferencia de cubo), pero no hay cifras de rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de visión-lenguaje: no carece de limitaciones de idioma porque no procesa texto, pero tampoco puede usarse para tareas de generación textual.
- La card no presenta número de parámetros, VRAM, métricas de éxito ni resultados de evaluación: falta información para decidir si apto para producción.
- La tarea `runs_pad/` se señala como «tarea abandonada» y contiene un entrenamiento interrumpido (`top_raw_s0_crash1`), por lo que esos checkpoints no deben considerarse representativos del estado final.
- El repositorio incluye 352 checkpoints y 6,3 GB de datos, con un tamaño total de 80,9 GB: la descarga completa es costosa en almacenamiento y ancho de banda.
- La calidad de la evaluación depende de elegir los pasos correctos (`step_30000` para ACT y `step_60000` para Diffusion Policy); el resto son checkpoints intermedios.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribución y notas de licencia.
- Posee etiquetas automáticas de Hugging Face (lerobot, robotics, diffusion-policy, aloha) sin validación externa en la información disponible; conviene verificar los archivos antes de integrarlos en pipelines.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de generalización deficiente de las políticas fuera de las condiciones de captura del dataset (cámaras, poses y objetos concretos).

## Enlaces

- Hugging Face: https://huggingface.co/gulucaptain/Masked-View
- LeRobot (biblioteca de referencia para cargar los pesos): https://github.com/huggingface/lerobot
- ALOHA (entorno bimanual): https://aloha-2.github.io/
- Diffusion Policy (paper de referencia): https://diffusion-policy.cs.columbia.edu/
- ACT (Action Chunking Transformer): https://tonyzhaozh.github.io/aloha/
