# learner1119/dp-posco-r2s-v7-d1-m45-square-joint27-s44-100k

## Resumen

`learner1119/dp-posco-r2s-v7-d1-m45-square-joint27-s44-100k` es un checkpoint de política robótica entrenada con Diffusion Policy (implementación de LeRobot 0.4.4) para una única tarea de manipulación: colocar un saggar cuadrado (un recipiente refractario de 400 g) con el brazo y la mano derechos sobre la bandeja derecha. El autor es el usuario de Hugging Face `learner1119`, y el modelo forma parte de una "escalera de datos" denominada POSCO v7, en la que este checkpoint corresponde al conjunto `posco_r2s_v7_d1_m45_square_joint27`.

No es un modelo de lenguaje ni un modelo fundacional multimodal: es una política de imitación (behavior cloning) que mapea observaciones (dos cámaras: cabeza y muñeca derecha, renderizadas en MuJoCo, más estado articular) a acciones de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha) expresadas como objetivos articulares absolutos. Su relevancia es acotada: sirve como referencia reproducible de entrenamiento de Diffusion Policy en un simulador real2sim, no como componente de propósito general.

El repositorio ocupa 1,1 GB y contiene pesos en formato PyTorch (`model.pt`) junto con las estadísticas de normalización. No se ha publicado información sobre licencia, idiomas, pipeline ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4), política de difusión para acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 32 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos + estadísticas) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: un modelo generativo de difusión que produce secuencias de acciones condicionadas por las observaciones. La configuración declarada incluye 2 observaciones (cámaras de cabeza y muñeca derecha, renderizadas en MuJoCo), un horizonte de predicción de 32 pasos, estado y acción escalados al rango [-1, 1], optimizador AdamW con tasa de aprendizaje 1e-4 y planificación coseno, tamaño de lote 32 e imágenes de resolución 192 x 336. La representación de estado y acción es `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, con objetivos articulares absolutos.

El entrenamiento se realizó durante 100.000 pasos con semilla 44, guardando un checkpoint cada 50.000 pasos, sobre una única NVIDIA B200. Los datos provienen del conjunto `posco_r2s_v7_d1_m45_square_joint27`, construido a partir de 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera) y de un modelo real2sim en MuJoCo con la pantalla derecha modelada como pared de colisión y un saggar de 400 g. La variante D1 retemporiza la trayectoria D0 al progreso de la demo de teleoperación más cercana: elimina las paradas cerca del agarre y cierra la mano mientras se desplaza. No se documenta si hubo entrenamiento por refuerzo, RLHF o DPO; el pipeline es de imitación supervisada.

## Capacidades

- Generación de trayectorias de acción de 32 pasos para una tarea única de manipulación (colocar el saggar cuadrado en la bandeja derecha).
- Control conjunto de brazo derecho (7 articulaciones) y mano derecha (20 articulaciones) mediante objetivos articulares absolutos.
- Condicionamiento multimodal sobre dos vistas de cámara (cabeza y muñeca derecha) más estado articular.
- Ejecución en bucle cerrado en un simulador MuJoCo con modelo real2sim.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento, visión semántica ni procesamiento de audio.

## Casos de uso

- Evaluación reproducible de Diffusion Policy: el checkpoint permite reproducir el entrenamiento y comparar variantes de la escalera de datos POSCO v7 bajo condiciones idénticas (semilla 44, 100.000 pasos, imágenes 192 x 336).
- Investigación en real2sim: sirve para medir la brecha entre políticas entrenadas en MuJoCo (con la pantalla derecha como pared de colisión y saggar de 400 g) y su transferencia a un robot físico con brazo y mano de 27 articulaciones.
- Estudio de retemporización de demos: la variante D1 (cierre de mano en movimiento, sin paradas cerca del agarre) es un caso concreto para analizar cómo afecta la retemporización al éxito de la política.
- Benchmark de infraestructura de entrenamiento: al estar entrenado en una NVIDIA B200 con lote 32 e imágenes 192 x 336, sirve como referencia de throughput y consumo para pipelines de LeRobot 0.4.4.
- Base para fine-tuning en tareas de pick-and-place: el checkpoint puede inicializar políticas para tareas relacionadas con saggars y bandejas en el mismo entorno simulado.
- Docencia y divulgación: ejemplo compacto de política de difusión con estado/acción `joint27` y estadísticas de normalización incluidas en el propio `model.pt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,1 GB e incluye pesos y estadísticas; el tamaño exacto de los pesos no se detalla.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200 durante 100.000 pasos con lote 32.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si el checkpoint cabe en tarjetas como RTX 4090.
- Opciones de despliegue: LeRobot 0.4.4 (script `posco_act_task_train.py` mencionado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (políticas de manipulación de una sola tarea) en la información disponible.

## Limitaciones y advertencias

- Tarea única: la política solo cubre la colocación del saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenada en simulación (MuJoCo real2sim): el rendimiento en un robot físico no está documentado y puede degradarse por diferencias de dinámica, fricción o calibración.
- Dependencia de las cámaras: requiere las dos vistas (cabeza y muñeca derecha) a 192 x 336; cambios de cámara o resolución invalidan la política.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- Sin métricas publicadas: no hay tasas de éxito, curvas de pérdida ni evaluaciones en el repositorio.
- Repositorio con 0 descargas y 1 like: no hay evidencia de validación por parte de la comunidad.
- El checkpoint corresponde al paso 100.000 (semilla 44); los checkpoints intermedios cada 50.000 pasos pueden no estar incluidos en el repo.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para generación de código o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d1-m45-square-joint27-s44-100k
- LeRobot (framework utilizado, versión 0.4.4): no se proporciona enlace en la información disponible.
- Script de entrenamiento mencionado (`posco_act_task_train.py`): no se proporciona enlace en la información disponible.
