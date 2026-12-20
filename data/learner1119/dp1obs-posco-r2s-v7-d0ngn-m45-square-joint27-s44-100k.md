# learner1119/dp1obs-posco-r2s-v7-d0ngn-m45-square-joint27-s44-100k

## Resumen

`dp1obs-posco-r2s-v7-d0ngn-m45-square-joint27-s44-100k` es un checkpoint de Diffusion Policy entrenado por el usuario `learner1119` para la tarea robótica `square` del conjunto de datos `posco_r2s_v7_d0ngn_m45_square_joint27`. No es un modelo de lenguaje: se trata de una política de difusión (Diffusion Policy) que mapea observaciones del entorno a acciones de control, entrenada durante 100 000 pasos con una sola observación de entrada (`POSCO_DP_N_OBS=1`) y semilla 44.

El modelo se apoya en 45 layouts reales de la tarea `square` en su versión v7. La variante `d0ngn` indica que se han eliminado las paradas (`stops removed`), se incorpora `GRP` y se añade ruido de estado (`state noise`) con una etiqueta que devuelve al robot a la trayectoria. El repositorio ocupa 2,1 GB y no incluye información sobre licencia, idiomas ni pipeline.

Su relevancia es acotada: es un artefacto de investigación reproducible dentro de un flujo de trabajo concreto (`posco_act_task_train.py`, `queue_v9.sh`), útil para quien quiera replicar o continuar experimentos de políticas de difusión en manipulación robótica, pero no es un modelo de propósito general ni está documentado para uso fuera de ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control robótico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo ocupa 2,1 GB; no se detalla el formato de los ficheros) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de Diffusion Policy: una red neuronal que genera trayectorias de acción mediante un proceso de difusión condicionado por observaciones del entorno. El nombre del checkpoint indica que se entrenó con 100 000 pasos, una única observación por paso (`POSCO_DP_N_OBS=1`) y semilla 44. No se especifica el backbone (por ejemplo, U-Net o transformer), el número de pasos de difusión, ni la dimensión de las acciones.

Los datos de entrenamiento provienen del conjunto `posco_r2s_v7_d0ngn_m45_square_joint27`, compuesto por 45 layouts reales de la tarea `square`. La configuración `d0ngn` implica tres modificaciones: eliminación de paradas, inclusión de `GRP` y ruido de estado con una etiqueta que devuelve al robot a la trayectoria. El entrenamiento se realizó con el script `posco_act_task_train.py` del repositorio `posco_act/code`, lanzado mediante `queue_v9.sh` en la ruta `rim_v6-fork temp/v7_collect_20261219/b200/`. No se documentan datos sobre RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de acciones de control robótico para la tarea `square` a partir de observaciones del entorno.
- Condicionamiento con una sola observación por paso (`POSCO_DP_N_OBS=1`).
- Entrenamiento sobre 45 layouts reales, lo que sugiere cierta capacidad de generalización dentro de esa distribución de configuraciones.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural, no soporta tool calling ni agentes multi-paso.
- No se documentan capacidades multilingües, de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Replicación de experimentos de Diffusion Policy: el checkpoint permite reproducir el entrenamiento con semilla 44 y comparar curvas de aprendizaje frente a otras semillas o configuraciones (`d0ngn` frente a variantes sin ruido de estado).
- Investigación en manipulación robótica con la tarea `square`: sirve como política base para evaluar el efecto de eliminar paradas y añadir ruido de estado en la robustez de la trayectoria.
- Ablación de número de observaciones: al estar entrenado con `POSCO_DP_N_OBS=1`, permite comparar frente a checkpoints con más observaciones para medir el impacto en el éxito de la tarea.
- Punto de partida para fine-tuning en tareas o layouts cercanos: los 45 layouts reales de `square` pueden servir como inicialización para adaptar la política a nuevas configuraciones.
- Integración en pipelines de evaluación offline: el checkpoint puede cargarse en un entorno de simulación para medir métricas de éxito y trayectoria sin necesidad de reentrenar.
- Estudio de robustez ante ruido de estado: la configuración `d0ngn` incorpora ruido de estado con etiqueta de retorno a la trayectoria, lo que lo hace adecuado para analizar recuperación tras perturbaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (2,1 GB) sugiere que el checkpoint cabe en GPUs de consumo, pero no se detalla la huella en memoria durante la inferencia.
- GPU recomendadas: no disponible. El nombre de la ruta de entrenamiento incluye `b200`, lo que podría indicar ejecución en NVIDIA B200, pero no se confirma.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de política de difusión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp1obs-posco-r2s-v7-d0ngn-m45-square-joint27-s44-100k | Diffusion Policy | no disponible | no disponible | no disponible | Hugging Face (repo público) |
| Otras variantes de `posco_act` del mismo autor | Diffusion Policy | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Diffusion Policy original (Chi et al.) | Diffusion Policy | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse con 45 layouts reales de una única tarea (`square`), la política puede sobreajustarse a esa distribución y degradarse fuera de ella.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generar trayectorias no válidas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveats para producción: el checkpoint está documentado únicamente como artefacto de investigación con una configuración muy específica (`POSCO_DP_N_OBS=1`, semilla 44, 100k pasos). No hay información sobre métricas de éxito, robustez en hardware real ni procedimiento de despliegue. El nombre del repositorio incluye la fecha 2026-12-20, lo que sugiere un artefacto reciente y posiblemente en evolución.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp1obs-posco-r2s-v7-d0ngn-m45-square-joint27-s44-100k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
