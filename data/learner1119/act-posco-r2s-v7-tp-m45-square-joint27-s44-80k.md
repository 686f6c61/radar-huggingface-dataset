# learner1119/act-posco-r2s-v7-tp-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-tp-m45-square-joint27-s44-80k` es una política de robótica de una sola tarea entrenada con el algoritmo ACT (*Action Chunking Transformer*), en su implementación de LeRobot 0.4.4, por el usuario `learner1119`. El modelo aprende a colocar un *saggar* cuadrado (una bandeja refractaria de 400 g) con el brazo y la mano derechos sobre la bandeja derecha, dentro de una réplica MuJoCo del entorno real de POSCO.

El conjunto de datos empleado, `posco_r2s_v7_tp_m45_square_joint27`, reproduce en el simulador MuJoCo v7 los episodios reales de teleoperación correspondientes a 45 configuraciones (las 45 que conservaron los siete conjuntos de la escalera de datos v7). El estado y la acción se expresan como objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha), con dos cámaras de renderizado MuJoCo: cabeza y muñeca derecha.

Su relevancia es acotada pero clara: se trata de un artefacto de investigación reproducible (semilla 44, 80 000 pasos de entrenamiento en una NVIDIA B200) orientado a validar una tubería *real-to-sim* antes de transferir políticas a hardware físico. No es un modelo de propósito general ni un LLM: no tiene parámetros de lenguaje, contexto textual ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch `model.pt`) |
| Idiomas soportados | no disponible (modelo de robótica, sin modalidad textual) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, con pesos y estadísticas de normalización) |

Otros detalles declarados: resolución de entrada de 192 x 336 píxeles, normalización media/desviación estándar, optimizador AdamW con tasa de aprendizaje 5e-5, tamaño de lote 32, 80 000 pasos de entrenamiento con un checkpoint cada 10 000 pasos, semilla 44, entrenado en una NVIDIA B200, tamaño del repositorio 4,6 GB.

## Arquitectura y entrenamiento

ACT es una arquitectura *encoder-decoder* tipo Transformer con observaciones visuales procesadas por un *backbone* convolucional, diseñada para predecir *chunks* de acciones (aquí 30 pasos) en lugar de acciones individuales, lo que reduce el problema de acumulación de errores en políticas de imitación. El modelo consume las imágenes de las cámaras de cabeza y muñeca derecha junto con el estado articular de 27 grados de libertad y produce objetivos articulares absolutos para el brazo y la mano derechos.

El entrenamiento es de imitación supervisada sobre *replay* de teleoperación en MuJoCo: los episodios reales de 45 configuraciones se reproducen en el modelo `real2sim` v7, que incluye la pantalla derecha como muro de colisión y un *saggar* de 400 g. No se menciona RLHF, DPO ni ningún refinamiento por preferencias, lo cual es coherente con un modelo de control robótico. Se recomienda consultar el script `posco_act_task_train.py` para la configuración exacta de entrenamiento.

## Capacidades

- Generación de secuencias de acciones articulares (chunks de 30 pasos) a partir de observaciones visuales y propioceptivas.
- Control fino de una mano robótica de 20 grados de libertad combinado con un brazo de 7 grados de libertad (total 27).
- Percepción multimodal limitada a dos cámaras: cabeza y muñeca derecha, con renderizado MuJoCo.
- Ejecución de una única tarea: colocar un saggar cuadrado con el brazo derecho sobre la bandeja derecha, bajo el modelo 45 de 400 g.
- No dispone de tool calling, ni de razonamiento multi-paso, ni de capacidades multilingües, ni de modo de razonamiento, ni de visión genérica.
- No hay indicios de robustez a variaciones de objeto, escena o posición de cámara fuera del dominio de entrenamiento.

## Casos de uso

- Investigación en aprendizaje por imitación: el modelo sirve como referencia reproducible (semilla fija, 80 000 pasos, checkpoints cada 10 000) para comparar variantes de ACT o de otras políticas en la misma tarea de POSCO.
- Validación de tuberías real-to-sim: permite evaluar si una política entrenada íntegramente en MuJoCo v7 se comporta de forma plausible antes de desplegarla sobre un brazo físico.
- Sustitución de teleoperación en tareas repetitivas de manipulación: la tarea de colocar un saggar con un brazo y mano derechos sobre una bandeja es un subproblema de manipulación en líneas de producción o laboratorio.
- Generación de datos sintéticos: el modelo puede ejecutarse en bucle dentro del simulador para producir trayectorias adicionales y ampliar conjuntos de datos de imitación.
- Estudio de la coordinación brazo-mano: con 7 grados de libertad de brazo y 20 de mano controlados de forma conjunta mediante objetivos articulares, sirve para analizar acoplamiento entre ambos subsistemas.
- *Benchmarking* de infraestructura de entrenamiento: al documentarse el uso de una NVIDIA B200 y un presupuesto de 80 000 pasos, resulta útil como caso de estimación de coste computacional para políticas ACT.
- Evaluación de robustez a colisiones y pesos de objeto: la definición del saggar de 400 g y la inclusión de la pantalla derecha como muro de colisión permiten estudiar fallos por contacto en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El autor solo documenta el entorno de entrenamiento: una NVIDIA B200.
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 4,6 GB, lo que incluye múltiples checkpoints; un solo checkpoint individual será sustancialmente menor, pero no se especifica su tamaño.
- GPU recomendadas: no disponible. La arquitectura ACT con imágenes de 192 x 336 y chunks de 30 pasos es, en general, de tamaño moderado y cabe en GPU de consumo, pero no hay datos oficiales para este artefacto.
- Opciones de despliegue: los pesos están en formato PyTorch (`model.pt`) con estadísticas de normalización, orientados a su carga mediante el script `posco_act_task_train.py` de LeRobot 0.4.4 y a la ejecución dentro del entorno MuJoCo. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-tp-m45-square-joint27-s44-80k | ACT (LeRobot 0.4.4) | no disponible | chunk de 30 pasos | no disponible | Hugging Face, 0 descargas |
| Otras políticas ACT en LeRobot | ACT | no disponible | chunk configurable | variable | Hugging Face Hub |
| Políticas basadas en difusión (p. ej. Diffusion Policy) | U-Net o Transformer de difusión | no disponible | horizonte configurable | variable | Hugging Face Hub |
| Políticas VLA (p. ej. RT-2, OpenVLA) | Transformer vision-lenguaje-acción | miles de millones | no comparable | variable | Según modelo |

La comparación es solo cualitativa: no hay datos públicos de este checkpoint ni cifras comparativas en la información proporcionada, y las alternativas son familias de modelos distintas en propósito y escala.

## Limitaciones y advertencias

- Tarea única: el modelo está entrenado exclusivamente para la colocación del saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha; fuera de ese dominio no se espera ningún comportamiento útil.
- Entrenado con replay real-to-sim: los episodios provienen de teleoperación reproducida en MuJoCo, de modo que la brecha sim-a-real no está evaluada en hardware físico, según la información disponible.
- Solo 45 configuraciones en los datos, lo que implica escasa cobertura de variaciones de posición, iluminación u objeto.
- Dependencias de versión: requiere LeRobot 0.4.4 y el modelo MuJoCo v7 para reproducir las observaciones correctamente.
- Sin licencia declarada: no se puede asumir permiso de uso comercial ni redistribución; hay que contactar con el autor antes de cualquier uso fuera de investigación privada.
- Idiomas y sesgos: no aplica en el sentido habitual, pero no hay ninguna documentación de comportamiento ético, sesgo ni seguridad física.
- Riesgo de alucinación: no aplica el concepto de alucinación textual, pero sí el de acciones erráticas en manipulación con contacto, con el consiguiente riesgo físico si se despliega en un robot real.
- Repositorio sin descargas ni *likes* en el momento de la consulta: no existe validación externa ni evidencia de reproducibilidad por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-tp-m45-square-joint27-s44-80k
- Repositorio de LeRobot: no disponible en la información proporcionada
- Script de entrenamiento `posco_act_task_train.py`: mencionado en la model card, sin URL proporcionada
- *Paper* de ACT: no disponible en la información proporcionada
