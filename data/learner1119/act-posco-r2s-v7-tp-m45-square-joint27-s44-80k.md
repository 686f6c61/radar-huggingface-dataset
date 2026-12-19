# learner1119/act-posco-r2s-v7-tp-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-tp-m45-square-joint27-s44-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking Transformer) sobre la librería LeRobot 0.4.4. Lo publica el usuario `learner1119` en Hugging Face y corresponde a la tarea "square saggar": trasladar un saggar (bandeja refractaria) cuadrado de 400 g con el brazo y la mano derechos hasta una bandeja situada a la derecha, en un entorno simulado de MuJoCo que replica una célula real de POSCO.

El modelo no es un LLM ni un modelo de visión-lenguaje: es un policy de imitación que mapea observaciones (cámaras de cabeza y de muñeca derecha, renderizadas en MuJoCo) y estado articular a objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho + 20 de la mano derecha). El dataset de entrenamiento, `posco_r2s_v7_tp_m45_square_joint27`, procede de reproducir en el modelo MuJoCo v7 (real2sim) los episodios de teleoperación reales de 45 layouts que sobrevivieron a las siete etapas de la "data ladder" v7.

Es relevante como ejemplo de pipeline real2sim para manipulación robótica de precisión: entrena en simulación con datos de teleoperación real, usa imágenes de 192 x 336 píxeles y produce chunks de 30 acciones, lo que permite evaluar transferencia sim-a-real en una tarea industrial concreta sin depender de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de 30 acciones por inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT: un transformer que consume observaciones visuales (cámaras de cabeza y de muñeca derecha, renderizadas en MuJoCo a 192 x 336 píxeles) junto con el estado articular y predice un chunk de 30 acciones, es decir, 30 conjuntos consecutivos de objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha). La normalización de entradas y salidas es mean/std, calculada sobre el dataset y almacenada junto a los pesos en `model.pt`.

El entrenamiento se hizo con AdamW a learning rate 5e-5, batch de 32, semilla 44 y 80.000 pasos, guardando un checkpoint cada 10.000 pasos, en una única NVIDIA B200. Los datos provienen de `posco_r2s_v7_tp_m45_square_joint27`: los episodios reales de teleoperación de los 45 layouts que las siete etapas de la data ladder v7 conservaron, reproducidos en el modelo MuJoCo v7 (real2sim) con la pantalla derecha modelada como pared de colisión y un saggar de 400 g. El script de entrenamiento citado en la model card es `posco_act_task_train.py`.

## Capacidades

- Generación de trayectorias articulares para una única tarea: llevar el saggar cuadrado a la bandeja derecha con brazo y mano derechos.
- Predicción en chunks de 30 acciones con objetivos articulares absolutos de 27 grados de libertad.
- Fusión de dos vistas (cabeza y muñeca derecha) con estado propioceptivo.
- Control de mano de 20 grados de libertad, incluida la prensión del saggar de 400 g.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito, visión general ni audio; la "visión" se limita a las dos cámaras renderizadas de MuJoCo.

## Casos de uso

- Automatización de manipulación de saggares en célula industrial: el policy ejecuta la secuencia de agarre y colocación con objetivos articulares absolutos, adecuado porque fue entrenado sobre los 45 layouts reales que superaron la data ladder v7.
- Validación de pipelines real2sim: sirve para comprobar si un modelo MuJoCo (con la pantalla derecha como pared de colisión y saggar de 400 g) reproduce fielmente la teleoperación real antes de desplegar en hardware.
- Evaluación de robustez por layout: al cubrir 45 layouts, permite medir la tasa de éxito por configuración y detectar configuraciones problemáticas.
- Generación de datos sintéticos de imitación: el checkpoint puede rodar en bucle en MuJoCo para producir trayectorias adicionales o para filtrar episodios fallidos.
- Benchmark interno de ACT en LeRobot: con 80.000 pasos y checkpoints cada 10.000, es una referencia reproducible (semilla 44) para comparar hiperparámetros de ACT en tareas de precisión.
- Base para ajuste fino en una tarea adyacente: al estar en formato LeRobot 0.4.4 con estadísticas de normalización incluidas, se puede reentrenar sobre nuevos layouts del mismo saggar sin reconstruir el pipeline.
- Estudio de control de mano diestra de 20 grados de libertad: el espacio de acción joint27 permite analizar el reparto entre brazo (7) y mano (20) en agarres de objetos de 400 g.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 0,2 GB, lo que sugiere un checkpoint pequeño, pero no se especifica el consumo en inferencia.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200, dato que no implica requisito para inferencia.
- Cabe en GPU de consumo: no disponible; no se indica si el checkpoint se ha probado en RTX 4090 u otras.
- Opciones de despliegue: formato `model.pt` de LeRobot 0.4.4; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no para policies ACT).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la model card ni en los metadatos de Hugging Face; no hay datos de parámetros, contexto, rendimiento ni licencia de alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-tp-m45-square-joint27-s44-80k | no disponible | no disponible (chunk de 30 acciones) | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| Alternativas ACT/LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo objeto (saggar cuadrado de 400 g): no generaliza a otras tareas ni a otros objetos sin reentrenamiento.
- Entrenado íntegramente en simulación (MuJoCo v7 real2sim): el rendimiento en hardware real no está documentado y puede degradarse por diferencias de dinámica, fricción o calibración.
- El modelo asume una configuración fija de cámaras (cabeza y muñeca derecha, 192 x 336) y un espacio articular concreto (joint27: brazo derecho 7 + mano derecha 20); cambios en la cinemática o en la resolución invalidan las estadísticas de normalización.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de trayectorias inválidas o colisiones fuera de la distribución de los 45 layouts de entrenamiento.
- Sin información de sesgos, idiomas ni evaluación cuantitativa: la ficha no puede avalar calidad de ejecución.
- Repositorio con 0 descargas y 0 likes y creado en 2026-12-19: no hay evidencia de uso comunitario ni de validación externa.
- El checkpoint publicado corresponde al paso 80.000 con semilla 44; no se detalla cuál de los checkpoints intermedios (cada 10.000 pasos) es el mejor.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-tp-m45-square-joint27-s44-80k
- LeRobot (librería citada, versión 0.4.4): no disponible en la información proporcionada
- Script de entrenamiento `posco_act_task_train.py`: no disponible en la información proporcionada
- Paper de ACT: no disponible en la información proporcionada
- Dataset `posco_r2s_v7_tp_m45_square_joint27`: no disponible en la información proporcionada
