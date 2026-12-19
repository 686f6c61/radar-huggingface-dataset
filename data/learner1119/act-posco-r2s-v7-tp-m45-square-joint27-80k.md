# learner1119/act-posco-r2s-v7-tp-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-tp-m45-square-joint27-80k` es una política de manipulación robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking Transformer, implementación de LeRobot 0.4.4) por el usuario `learner1119`. La tarea consiste en transferir un "saggar" (bandeja refractaria) cuadrado de 400 g con el brazo y la mano derechos hasta una bandeja situada a la derecha, en un entorno simulado de MuJoCo construido como gemelo digital de un montaje real (POSCO v7).

El modelo consume observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo a 192 x 336 píxeles) y predice secuencias de 30 pasos de acciones articulares absolutas sobre 27 grados de libertad (7 del brazo derecho más 20 de la mano derecha). Se entrenó durante 80 000 pasos con AdamW a 5e-5, batch 32 y semilla 42 sobre una NVIDIA B200, guardando un checkpoint cada 10 000 pasos.

Su relevancia es acotada pero clara: es un ejemplo reproducible de entrenamiento de una política visuomotora con datos de teleoperación real reinyectados en simulación (real2sim), útil para investigar transferencia sim-a-real en manipulación diestra con manos articuladas de 20 GDL y para validar pipelines de LeRobot/ACT antes de desplegar en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer, LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; horizonte de chunk de 30 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint `model.pt` en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada/salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de chunking de acciones: un codificador visual procesa las imágenes de las cámaras de cabeza y muñeca derecha, y un transformer codificador-decodificador con consultas aprendidas predice un bloque de 30 acciones futuras, que se ejecutan en bucle cerrado con agregación temporal. La entrada de estado y la salida de acción son vectores de 27 dimensiones correspondientes a objetivos articulares absolutos (7 del brazo derecho + 20 de la mano derecha). Las imágenes se redimensionan a 192 x 336 y se normalizan con media y desviación estándar calculadas sobre el conjunto de entrenamiento.

Los datos provienen del conjunto `posco_r2s_v7_tp_m45_square_joint27`: 45 layouts reales de teleoperación que se conservaron en las siete escalas ("ladder sets") del proyecto, reproducidos en el modelo MuJoCo v7 con el saggar de 400 g y la pantalla derecha modelada como muro de colisión. El entrenamiento usó AdamW con tasa 5e-5, batch 32, semilla 42 y 80 000 pasos en una NVIDIA B200; el repositorio pesa 0,8 GB y contiene checkpoints cada 10 000 pasos. No se documenta el número de episodios, la duración total de los datos ni si hubo aumento de datos adicional.

## Capacidades

- Generación de acciones de manipulación diestra: predice objetivos articulares absolutos de 27 GDL (brazo derecho de 7 GDL y mano derecha de 20 GDL).
- Política de una sola tarea: transferencia de un saggar cuadrado de 400 g a una bandeja a la derecha.
- Percepción visual bimodal: cámara de cabeza y cámara de muñeca derecha, renderizadas en MuJoCo a 192 x 336.
- Chunking de acciones con horizonte de 30 pasos y ejecución en bucle cerrado.
- Entrada de estado propioceptivo (posición articular) junto con las imágenes.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni capacidades multilingües: es una política de imitación puramente visuomotora.
- No dispone de modo de pensamiento ni de otras modalidades (audio, vídeo, profundidad explícita).

## Casos de uso

- Validación de pipelines real2sim: el modelo permite comprobar que una política entrenada sobre episodios de teleoperación reinyectados en MuJoCo reproduce la tarea antes de invertir en hardware, gracias a que el entorno simulado incluye la pantalla derecha como muro de colisión y el peso real del saggar (400 g).
- Investigación en manipulación con manos articuladas: sirve como referencia para estudiar el control de 20 GDL de mano más 7 de brazo con un transformer de chunking y un horizonte de 30 pasos.
- Benchmark interno de ACT en LeRobot 0.4.4: al estar entrenado con hiperparámetros explícitos (AdamW 5e-5, batch 32, 80 000 pasos, semilla 42) y checkpoints cada 10 000 pasos, permite trazar curvas de éxito frente a pasos de entrenamiento.
- Estudio de transferencia sim-a-real: la política se entrenó íntegramente sobre renders de MuJoCo; evaluarla en el montaje físico POSCO mide la brecha de dominio con datos de teleoperación real como referencia.
- Generación de datos sintéticos y aumento: las trayectorias predichas por el modelo pueden usarse para filtrar o ampliar el conjunto de 45 layouts conservados en las siete escalas del ladder.
- Docencia y reproducción: el repositorio de 0,8 GB con checkpoints intermedios y el script `posco_act_task_train.py` permiten reproducir el entrenamiento en una sola GPU de centro de datos (B200 en el original).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, errores de posición ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio de 0,8 GB sugiere que los pesos de un checkpoint caben holgadamente en GPUs de consumo, pero no se especifica el tamaño del modelo ACT ni el de los checkpoints individuales.
- GPU de entrenamiento documentada: una NVIDIA B200 para 80 000 pasos con batch 32 e imágenes de 192 x 336.
- GPU recomendadas para inferencia: no disponibles; por el tamaño del repositorio, cualquier GPU con al menos unos pocos GB de VRAM debería poder cargar el checkpoint, aunque no hay datos confirmados.
- Cabe en GPU de consumo: probablemente sí, pero no confirmado por el autor.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas de normalización); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El horizonte de chunk de 30 pasos implica una inferencia por cada 30 acciones ejecutadas, pero no se publican tiempos por paso ni frecuencia de control.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia cualitativa, ACT es el algoritmo base de la familia de políticas de imitación de LeRobot, frente a alternativas como Diffusion Policy o VQ-BeT, pero la model card no aporta datos que permitan comparar parámetros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-tp-m45-square-joint27-80k | no disponible | no aplica (chunk de 30 pasos) | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no hay información sobre permisos de uso comercial, redistribución ni atribución; debe consultarse al autor antes de cualquier uso en producción.
- Tarea única y muy especializada: el modelo solo está entrenado para el saggar cuadrado de 400 g con el brazo y la mano derechos sobre la bandeja derecha; no generaliza a otras tareas, objetos ni configuraciones.
- Entrenado solo en simulación (MuJoCo): no hay evidencia en la model card de evaluación en el robot físico; el rendimiento sim-a-real es desconocido.
- Dependencia de las cámaras y del render: las observaciones son renders de MuJoCo a 192 x 336; diferencias de iluminación, calibración o textura entre simulación y realidad pueden degradar la política.
- Sin datos de sesgo, alucinación o idioma: no aplican en el sentido habitual, pero tampoco se documentan análisis de robustez ante perturbaciones, oclusiones o cambios de fricción.
- Sin métricas de éxito publicadas: no es posible estimar la fiabilidad en producción a partir de la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- El formato de pesos es un `.pt` de PyTorch con estadísticas de normalización incluidas, lo que obliga a usar el pipeline de LeRobot o replicar exactamente el preprocesado (media/desviación estándar, redimensionado a 192 x 336).

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-tp-m45-square-joint27-80k
- LeRobot (framework de entrenamiento e inferencia): https://github.com/huggingface/lerobot
- MuJoCo (simulador usado para el real2sim): https://github.com/google-deepmind/mujoco
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos asociados a este modelo.
