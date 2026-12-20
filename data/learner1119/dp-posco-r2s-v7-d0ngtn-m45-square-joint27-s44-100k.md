# learner1119/dp-posco-r2s-v7-d0ngtn-m45-square-joint27-s44-100k

## Resumen

`dp-posco-r2s-v7-d0ngtn-m45-square-joint27-s44-100k` es un checkpoint de política robótica basada en Diffusion Policy (implementada sobre LeRobot 0.4.4), publicado por el usuario `learner1119`. No es un modelo de lenguaje: es un modelo de control visuomotor entrenado para una única tarea de manipulación, en concreto colocar con el brazo y la mano derechos un "saggar" cuadrado (una bandeja refractaria) sobre la bandeja derecha, dentro de un entorno simulado en MuJoCo derivado de datos reales de POSCO (real2sim).

El modelo se entrenó durante 100.000 pasos sobre una única NVIDIA B200, con observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo), estado y acción de 27 dimensiones (7 articulaciones del brazo derecho más 20 de la mano derecha, como objetivos articulares absolutos) y un horizonte de predicción de 32 pasos. El dataset asociado (`posco_r2s_v7_d0ngtn_m45_square_joint27`) cubre 45 layouts reales, incluye el modelo real2sim con la pantalla derecha como muro de colisión y un saggar de 400 g.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (semilla 44, 100.000 pasos, checkpoint cada 50.000) para una tarea concreta de la escalera de datos POSCO v7. No hay información pública sobre licencia, idiomas, pipeline ni benchmarks, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (horizonte de accion 32 pasos; 2 observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robotico) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadisticas) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: genera trayectorias de acción mediante un proceso de difusión condicionado por observaciones visuales y de estado. Según la model card, la implementación corresponde a LeRobot 0.4.4, con dos observaciones (cámaras de cabeza y muñeca derecha, renderizadas en MuJoCo a 192 x 336 píxeles), horizonte de 32 pasos y estado/acción normalizados al rango [-1, 1]. Las acciones son objetivos articulares absolutos de 27 dimensiones: 7 del brazo derecho y 20 de la mano derecha.

El entrenamiento se realizó con AdamW a 1e-4 con scheduler coseno, batch de 32, semilla 44 y 100.000 pasos, guardando un checkpoint cada 50.000 pasos, todo sobre una NVIDIA B200. El script de entrenamiento citado es `posco_act_task_train.py`. Los datos provienen del conjunto `posco_r2s_v7_d0ngtn_m45_square_joint27`, que combina 45 layouts reales con un modelo real2sim en MuJoCo (pantalla derecha como muro de colisión, saggar de 400 g). No se detalla la composición exacta del dataset, el número de episodios ni si hubo aumentos de datos.

## Capacidades

- Control visuomotor de una única tarea: colocar un saggar cuadrado sobre la bandeja derecha con el brazo y la mano derechos.
- Predicción de trayectorias de acción de 32 pasos en el espacio articular (27 dimensiones, objetivos absolutos).
- Condicionamiento multimodal: dos cámaras (cabeza y muñeca derecha) más estado articular.
- Operación en simulación MuJoCo (real2sim) con contacto físico modelado (saggar de 400 g, muro de colisión).
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación de políticas de manipulación en simulación: cargar el checkpoint en LeRobot 0.4.4 y ejecutar rollouts en MuJoCo para medir tasa de éxito en la tarea del saggar cuadrado sobre la bandeja derecha.
- Transferencia real2sim: usar el modelo como política de referencia antes de desplegar en el robot físico, aprovechando que el dataset incluye el modelo real2sim con la pantalla derecha como muro de colisión.
- Estudio de la escalera de datos POSCO v7: comparar este checkpoint (100.000 pasos, semilla 44, 45 layouts) con otros niveles de la escalera para analizar el efecto del volumen y la diversidad de datos en el rendimiento.
- Reproducción de experimentos: al fijarse semilla, hiperparámetros y número de pasos, permite reproducir el entrenamiento y verificar la estabilidad del pipeline de difusión.
- Benchmark interno de manipulación diestra: servir como línea base para políticas que controlan brazo de 7 articulaciones más mano de 20 articulaciones con objetivos articulares absolutos.
- Desarrollo de pipelines de evaluación en LeRobot: integrar el checkpoint en scripts de evaluación automatizada con observaciones de dos cámaras a 192 x 336 y horizonte 32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,1 GB, lo que da una cota superior aproximada del peso en disco de los checkpoints; el consumo real en GPU depende de la arquitectura interna de la red de difusión, no detallada.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, pero no se especifica la GPU mínima para inferencia.
- Cabe en GPU de consumo: no disponible; no hay datos para confirmarlo.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas) y MuJoCo para el entorno simulado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia genérica de la misma categoría (Diffusion Policy sobre LeRobot), existirían otras políticas de la escalera POSCO v7 y checkpoints de Diffusion Policy de LeRobot, pero no hay datos públicos de parámetros, contexto, rendimiento ni licencia para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d0ngtn-m45-square-joint27-s44-100k | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de la escalera POSCO v7 | no disponible | no aplica | no disponible | no disponible | no disponible |
| Otras políticas Diffusion Policy de LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación ni a otros objetos o bandejas.
- Entrenado en simulación (MuJoCo real2sim): el rendimiento en el robot físico no está documentado y puede degradarse por la brecha sim-a-real.
- Sin licencia declarada: no se puede asumir uso comercial; hay que contactar con el autor.
- Sin información de sesgos, alucinación o limitaciones de idioma porque no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No se documentan métricas de éxito, número de episodios del dataset ni detalles de la red de difusión, lo que dificulta evaluar su calidad.
- El nombre del repositorio y del dataset es críptico (`d0ngtn`, `m45`, `square`, `joint27`); conviene revisar la documentación del proyecto POSCO v7 antes de reutilizarlo.
- Los checkpoints se guardan cada 50.000 pasos; el checkpoint final corresponde a 100.000 pasos, pero no se indica cuál es el mejor.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0ngtn-m45-square-joint27-s44-100k
- Script de entrenamiento citado en la model card: `posco_act_task_train.py` (no se proporciona URL)
- Dataset citado: `posco_r2s_v7_d0ngtn_m45_square_joint27` (no se proporciona URL)
- LeRobot 0.4.4: no se proporciona URL en la información disponible
- MuJoCo: no se proporciona URL en la información disponible
