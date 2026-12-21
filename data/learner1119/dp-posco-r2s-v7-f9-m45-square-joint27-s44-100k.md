# learner1119/dp-posco-r2s-v7-f9-m45-square-joint27-s44-100k

## Resumen

El modelo `dp-posco-r2s-v7-f9-m45-square-joint27-s44-100k` es un checkpoint de Diffusion Policy entrenado durante 100 000 pasos por el usuario `learner1119` para una tarea robótica concreta: manipulación de una pieza cuadrada (`square task`) con pinza, sobre el conjunto de datos `posco_r2s_v7_f9_m45_square_joint27`. No es un modelo de lenguaje: es una política de imitación (visuomotora) que predice acciones de robot a partir de observaciones, típicamente imágenes y estado del efector final.

El entrenamiento se realizó con 2 observaciones por paso, semilla 44, y un dataset de 45 layouts reales en su versión v7, set 9, con una estrategia de "approach funnel": waypoints por encima del agarre, en el levantamiento, por encima del lugar de depósito y en el retroceso, unidos por curvas sin paradas, con el agarre 0-1,1 cm más profundo, la señal GRP fijada solo mientras la mano cierra y abre, paradas eliminadas y escala temporal aleatoria por fase.

Es relevante ahora porque documenta una receta reproducible de entrenamiento de Diffusion Policy con currículo de datos muy específico (funnel de aproximación, eliminación de paradas, escalado temporal por fase), útil para laboratorios de robótica que quieran replicar o adaptar políticas de manipulación con datasets pequeños (45 layouts) y checkpoints de ~2,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo de difusión condicionado por observaciones, para generación de trayectorias de acción) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; 2 observaciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 2,1 GB; probablemente checkpoint PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy: un modelo generativo de difusión que, dado un historial corto de observaciones (2 observaciones en este caso), genera una secuencia de acciones para el robot denoised desde ruido gaussiano. La familia Diffusion Policy se usa habitualmente en manipulación robótica por su capacidad de representar distribuciones multimodales de acciones (agarres alternativos, trayectorias distintas) frente a políticas regresivas que colapsan a la media.

El entrenamiento se ejecutó durante 100 000 pasos con semilla 44 sobre el dataset `posco_r2s_v7_f9_m45_square_joint27`, compuesto por 45 layouts reales de la tarea `square` (versión v7, set 9). El dataset incorpora una estrategia de "approach funnel": waypoints situados por encima del agarre, en el levantamiento, por encima del punto de depósito y en el retroceso, unidos mediante curvas sin paradas; agarre 0-1,1 cm más profundo; la señal GRP fijada únicamente mientras la pinza cierra y abre; eliminación de paradas intermedias; y escala temporal aleatoria por fase. El código de entrenamiento referenciado es `posco_act_task_train.py` (fork `rim_v6`, directorio `temp/v7_collect_20261219/b200/queue_v9.sh`).

## Capacidades

- Generación de trayectorias de acción para control robótico en la tarea `square` (manipulación de pieza cuadrada con pinza).
- Política de imitación condicionada por 2 observaciones por paso (típicamente imagen + estado propioceptivo, aunque la composición exacta no está disponible).
- Representación multimodal de acciones gracias al paradigma de difusión (múltiples modos de agarre y aproximación).
- Ejecución de curvas continuas sin paradas entre waypoints del funnel de aproximación.
- Control de la señal de agarre (GRP) sincronizada con el cierre y apertura de la pinza.
- No dispone de tool calling, razonamiento multi-paso simbólico, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Replicación de experimentos de Diffusion Policy en manipulación: el checkpoint sirve como referencia para validar pipelines de entrenamiento con 45 layouts y 100 000 pasos, comparando curvas de éxito frente a variantes sin funnel de aproximación.
- Pick-and-place de piezas cuadradas en banco de laboratorio: la política está especializada en la tarea `square` con agarre 0-1,1 cm más profundo, por lo que es adecuada para montajes de evaluación con pinza de dos dedos y objeto cuadrado.
- Estudio de currículos de datos en imitación robótica: el dataset subyacente incorpora escalado temporal aleatorio por fase y eliminación de paradas, lo que permite analizar el efecto de estas decisiones sobre la suavidad de la trayectoria generada.
- Punto de partida para fine-tuning en tareas análogas: al ser un checkpoint de 2,1 GB, puede adaptarse a otras geometrías de pieza o a otros layouts si se dispone de demostraciones adicionales.
- Evaluación de robustez a variaciones de layout: al haberse entrenado con 45 layouts reales, permite medir generalización a posiciones no vistas del objeto y del punto de depósito.
- Integración en simuladores de robótica: la política puede cargarse en un entorno simulado para comprobar la coherencia entre las trayectorias generadas y las curvas sin paradas descritas en la model card.
- Docencia en aprendizaje por imitación: ejemplo compacto de Diffusion Policy con receta de datos documentada, útil para prácticas de posgrado sobre políticas generativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 2,1 GB, lo que sugiere un checkpoint de tamaño moderado que probablemente quepa en GPUs de consumo, aunque no se confirma el desglose entre pesos y otros artefactos.
- GPU recomendadas: no disponibles; para Diffusion Policy se suelen usar GPUs con al menos 8-16 GB de VRAM, pero no hay datos específicos de este checkpoint.
- Cabe en consumer GPU: no confirmado; por el tamaño del repo (2,1 GB) es plausible en RTX 3060/4060 o superiores, pero no está verificado.
- Opciones de despliegue: no disponibles; al ser un checkpoint de Diffusion Policy, el despliegue típico sería mediante PyTorch en un bucle de control robótico, no mediante vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; en Diffusion Policy la latencia depende del número de pasos de denoising y del tamaño del modelo, datos no proporcionados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dp-posco-r2s-v7-f9-m45-square-joint27-s44-100k | Diffusion Policy (robótica) | no disponible | no aplica (2 observaciones) | no disponible | no disponible | Hugging Face (repo público, 0 descargas) |
| Diffusion Policy original (Chi et al., 2023) | Diffusion Policy (robótica) | no disponible | no aplica | benchmarks en tareas de manipulación publicados en el paper | código de referencia público | repositorio de investigación |
| ACT (Action Chunking with Transformers) | Política de imitación basada en transformer | no disponible | no aplica | benchmarks en tareas bimanuales publicados en el paper | código de referencia público | repositorio de investigación |

No se dispone de datos comparativos cuantitativos entre este checkpoint y las alternativas citadas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para la tarea `square` con 45 layouts reales; no se espera generalización fuera de esa distribución.
- Licencia no especificada: no hay información sobre permisos de uso comercial, redistribución ni atribución; debe contactarse con el autor antes de cualquier uso productivo.
- Sin métricas publicadas: no hay tasas de éxito, benchmarks ni curvas de entrenamiento en la model card, por lo que el rendimiento real es desconocido.
- Riesgo de sobreajuste a los 45 layouts: con un dataset pequeño y 100 000 pasos de entrenamiento, es plausible el sobreajuste a posiciones y condiciones de iluminación vistas.
- Dependencia del código de entrenamiento referenciado (`posco_act_task_train.py`, fork `rim_v6`): sin ese código y la configuración exacta (`queue_v9.sh`), la reproducibilidad no está garantizada.
- Sin información sobre composición de observaciones (imagen, estado propioceptivo, resolución): dificulta la integración en un pipeline de control distinto del usado por el autor.
- Riesgo de alucinación en el sentido de acciones fuera de distribución: como política generativa, puede producir trayectorias plausibles pero incorrectas ante entradas anómalas.
- Repo con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- Fecha de creación futura en los metadatos (2026-12-21): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-f9-m45-square-joint27-s44-100k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
