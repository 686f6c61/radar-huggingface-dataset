# learner1119/dp-posco-r2s-v7-d0-m45-square-joint27-s44-100k

## Resumen

`learner1119/dp-posco-r2s-v7-d0-m45-square-joint27-s44-100k` es un checkpoint de política de difusión (Diffusion Policy) entrenado con LeRobot 0.4.4 para una única tarea de manipulación robótica: trasladar una bandeja refractaria cuadrada (saggar) con el brazo y la mano derechos hasta otra bandeja situada a la derecha. No es un modelo de lenguaje: es un modelo de control que mapea observaciones (dos cámaras renderizadas en MuJoCo, cabeza y muñeca derecha, más el estado articular) a objetivos de articulaciones absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha).

El entrenamiento combina planificación de movimiento sintética (D0, planificador v7 con comprobación de colisión y margen de 5 cm) con 45 diseños reales, sobre un modelo real2sim en MuJoCo que incluye la pantalla derecha como pared de colisión y una bandeja de 400 g. Se ejecutaron 100.000 pasos con semilla 44 en una NVIDIA B200, guardando checkpoints cada 50.000 pasos.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline real2sim para una tarea industrial concreta (manipulación de saggares en un contexto tipo POSCO), con hiperparámetros y datos documentados en la model card, lo que facilita la comparación dentro de la escalera de datos v7 del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4), 2 observaciones, horizonte 32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control con horizonte de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue el esquema Diffusion Policy implementado en LeRobot 0.4.4: una política generativa que produce secuencias de acciones (horizonte 32) condicionadas por dos observaciones visuales (cámaras de cabeza y muñeca derecha, renderizadas en MuJoCo a 192 x 336 píxeles) y por el estado articular. El espacio de estado y acción corresponde a `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha), con objetivos articulares absolutos normalizados al rango [-1, 1].

El entrenamiento se realizó con AdamW, tasa de aprendizaje 1e-4 con decaimiento coseno, batch de 32 y 100.000 pasos, con checkpoints cada 50.000 pasos. Los datos provienen del conjunto `posco_r2s_v7_d0_m45_square_joint27`: D0 corresponde a planificación de movimiento sintética con el planificador v7 (comprobación de colisión con margen de 5 cm) y los 45 diseños reales son los que conservaron los siete conjuntos de la escalera v7. El modelo real2sim en MuJoCo incorpora la pantalla derecha como pared de colisión y una bandeja de 400 g. El script de entrenamiento citado es `posco_act_task_train.py`. No se documentan datos de RLHF, DPO ni otras técnicas de ajuste por preferencias, algo esperable en un modelo de control.

## Capacidades

- Generación de trayectorias de acción para una única tarea: llevar una bandeja cuadrada con el brazo y la mano derechos hasta la bandeja derecha.
- Control articular de 27 grados de libertad (brazo derecho de 7 y mano derecha de 20), con objetivos absolutos normalizados.
- Condicionamiento multimodal: dos vistas de cámara (cabeza y muñeca derecha) más estado articular.
- Planificación a horizonte fijo de 32 pasos por inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de manipulación de saggares en línea industrial: el modelo ejecuta la transferencia de una bandeja de 400 g entre posiciones fijas, adecuado porque fue entrenado específicamente sobre esa tarea y esos 45 diseños reales.
- Validación de pipelines real2sim: sirve para comprobar la transferencia de una política entrenada en MuJoCo (con la pantalla como pared de colisión) a un entorno físico, gracias a que la model card documenta el modelo de simulación y los datos.
- Banco de pruebas de Diffusion Policy en LeRobot 0.4.4: útil para reproducir hiperparámetros (AdamW 1e-4 coseno, batch 32, 100.000 pasos) y comparar variantes dentro de la escalera v7.
- Estudio de escalado de datos sintéticos frente a reales: la configuración D0 más 45 diseños reales permite analizar cuánto aporta la planificación sintética frente a las demostraciones reales.
- Control de manos de 20 grados de libertad: el modelo puede emplearse como referencia para políticas que combinan brazo y mano articulada con objetivos absolutos.
- Investigación en políticas generativas para robótica: como checkpoint intermedio (50.000 o 100.000 pasos) para estudiar convergencia y estabilidad del entrenamiento por difusión.
- Evaluación de robustez ante colisiones: al incluir la pantalla derecha como pared en el modelo de simulación, permite medir el comportamiento de la política cerca de obstáculos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,1 GB, lo que da una cota superior aproximada del peso en disco de los checkpoints, pero no se detalla el desglose por checkpoint ni el consumo en GPU.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, lo que indica que el autor dispuso de hardware de gama alta, pero no se especifica el mínimo para inferencia.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio (1,1 GB) es plausible que quepa en GPUs de consumo, pero no hay dato confirmado.
- Opciones de despliegue: LeRobot 0.4.4 (formato `model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, dentro de la misma familia del autor existirían otras variantes de la escalera v7 (por ejemplo, configuraciones con distinto número de diseños reales o distinta semilla), pero no se dispone de sus fichas ni de resultados para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero la política puede generar trayectorias no válidas fuera de la distribución de los 45 diseños reales y de la planificación D0.
- Limitaciones de contexto: la política está condicionada a un horizonte fijo de 32 pasos y a una única tarea; no generaliza a otras tareas ni a otros objetos.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede asumirse su uso comercial sin consultar al autor.
- Caveats para producción: el entrenamiento se basa en gran medida en datos sintéticos (D0) y en un modelo real2sim; la transferencia al entorno físico no está cuantificada en la información disponible. El checkpoint concreto corresponde al paso 100.000 con semilla 44, y no se documenta su rendimiento frente al de 50.000 pasos. El repositorio no incluye pipeline declarado ni metadatos de idiomas, lo que dificulta su integración automática en plataformas estándar.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0-m45-square-joint27-s44-100k
- LeRobot (framework citado en la model card): no se proporciona enlace en la información disponible.
- Script de entrenamiento citado (`posco_act_task_train.py`): no se proporciona enlace en la información disponible.
- Paper o blog del autor: no disponible.
