# learner1119/dp1obs-posco-r2s-v7-d0n-m45-square-joint27-s43-100k

## Resumen

`learner1119/dp1obs-posco-r2s-v7-d0n-m45-square-joint27-s43-100k` es un checkpoint de Diffusion Policy entrenado durante 100 000 pasos (100k) por el usuario `learner1119`. No es un modelo de lenguaje: es una política de control robótico basada en difusión, orientada a una tarea concreta de manipulación llamada "square", con 27 articulaciones (joint27) y una sola observación de entrada (`POSCO_DP_N_OBS=1`).

El entrenamiento se realizó sobre el conjunto de datos `posco_r2s_v7_d0n_m45_square_joint27`, compuesto por 45 layouts reales de la tarea "square" en su versión v7. La variante `d0n` corresponde al planificador "con todas las paradas eliminadas" (según la model card, *the planner with every stop removed*), lo que sugiere un régimen de ejecución continuo sin pausas intermedias. La semilla utilizada fue 43.

El repositorio ocupa 2,1 GB y no incluye información sobre licencia, idiomas ni pipeline. Su relevancia es acotada: se trata de un artefacto de investigación reproducible para una configuración experimental muy específica, no de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control robótico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control; ventana de observación de 1 paso, `POSCO_DP_N_OBS=1`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamaño de repo 2,1 GB; probablemente checkpoints de PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

Diffusion Policy es una familia de políticas para robótica que generan acciones modelando la distribución condicional de trayectorias mediante un proceso de difusión (denoising). En lugar de predecir una acción determinista, el modelo muestrea una secuencia de acciones condicionada por las observaciones, lo que permite representar distribuciones multimodales de comportamiento. La arquitectura interna concreta (backbone de red, número de pasos de difusión, horizonte de predicción) no se detalla en la model card.

El entrenamiento se realizó con el script `posco_act_task_train.py` del repositorio `posco_act/code`, configurado con `POSCO_DP_N_OBS=1`, es decir, una única observación como entrada. El lote de entrenamiento se lanzó desde `rim_v6-fork temp/v7_collect_20261219/b200/queue_v9.sh`, lo que indica una ejecución en hardware NVIDIA B200 y una recolección de datos fechada el 19 de diciembre de 2026. El dataset contiene 45 layouts reales de la tarea "square" con 27 articulaciones y un planificador sin paradas (`d0n`). No se especifican el número de tokens (no aplica), la composición del dataset ni si hubo etapas de ajuste adicionales.

## Capacidades

- Generación de acciones de control robótico para la tarea "square" con 27 articulaciones.
- Condicionamiento a una única observación por paso (`N_OBS=1`).
- Ejecución de trayectorias continuas sin paradas intermedias, según la variante `d0n` del planificador.
- Muestreo multimodal de acciones mediante difusión.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni audio.
- No hay evidencia de soporte de tool calling, agentes o razonamiento multi-paso.
- No hay información sobre capacidades multilingües (no aplica).

## Casos de uso

- Investigación en políticas de difusión para manipulación robótica: el checkpoint sirve como referencia reproducible para comparar variantes de Diffusion Policy entrenadas con 100k pasos sobre el mismo dataset de 45 layouts.
- Reproducción de experimentos de ablación: la configuración `d0n` (planificador sin paradas) permite estudiar el efecto de eliminar pausas en la ejecución sobre la tasa de éxito de la tarea "square".
- Evaluación de políticas con observación única: útil para medir cuánto rendimiento se pierde al reducir la ventana de observación a un solo paso (`N_OBS=1`) frente a configuraciones con historial.
- Benchmark interno de control con 27 articulaciones: el modelo puede emplearse como línea base en tareas de alta dimensionalidad articular dentro del entorno `posco_act`.
- Estudio de robustez a variaciones de layout: al haberse entrenado con 45 layouts reales, permite analizar generalización a disposiciones no vistas.
- Integración en pipelines de simulación o banco de pruebas: el checkpoint puede cargarse en el entorno de entrenamiento `posco_act_task_train.py` para validación offline antes de desplegar en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 2,1 GB, pero no se especifica el tamaño del modelo ni el pico de memoria en inferencia).
- GPU recomendadas: no disponible. El entrenamiento se lanzó en NVIDIA B200 según la ruta `b200/queue_v9.sh`, pero no se indica el hardware mínimo de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El único entorno mencionado es el script de entrenamiento `posco_act_task_train.py` del repositorio `posco_act/code`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia conceptual, Diffusion Policy (Chi et al., 2023) es la familia de políticas de difusión para robótica más difundida, pero no se han aportado datos de rendimiento de este checkpoint ni de alternativas concretas para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp1obs-posco-r2s-v7-d0n-m45-square-joint27-s43-100k | no disponible | no aplica (N_OBS=1) | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse con 45 layouts reales de una única tarea ("square"), es esperable una generalización limitada fuera de esa distribución, aunque no se documenta explícitamente.
- Riesgo de alucinación: no aplica en el sentido lingüístico; en control robótico el riesgo equivalente es la generación de trayectorias fuera de distribución, no cuantificado en la model card.
- Limitaciones de contexto o idioma: la política usa una sola observación (`N_OBS=1`), lo que limita la capacidad de reaccionar a historiales largos. No hay información multilingüe por ser un modelo no lingüístico.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede asumirse uso comercial permitido. Cualquier despliegue en producción requiere contactar con el autor para aclarar los términos.
- Caveats para producción: el modelo es un artefacto de investigación con 0 descargas y 0 likes, sin pipeline declarado, sin métricas publicadas y sin documentación de seguridad. No se recomienda su uso en sistemas robóticos reales sin una evaluación exhaustiva previa.
- La variante `d0n` elimina todas las paradas del planificador; en entornos reales esto puede implicar riesgos de seguridad que no se abordan en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-d0n-m45-square-joint27-s43-100k
- Repositorio de código citado en la model card: `posco_act/code` (script `posco_act_task_train.py`); no se proporciona URL directa.
- Dataset citado: `learner1119 posco_r2s_v7_d0n_m45_square_joint27`; no se proporciona URL directa.
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
