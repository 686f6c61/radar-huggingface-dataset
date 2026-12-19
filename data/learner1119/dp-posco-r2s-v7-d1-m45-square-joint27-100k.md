# learner1119/dp-posco-r2s-v7-d1-m45-square-joint27-100k

## Resumen

`dp-posco-r2s-v7-d1-m45-square-joint27-100k` es un checkpoint de una política de imitación basada en Diffusion Policy, entrenada con LeRobot 0.4.4 por el usuario `learner1119` para una única tarea robótica: manipular una pieza denominada "square saggar" con el brazo y la mano derechos y depositarla en la bandeja derecha, dentro de un entorno simulado en MuJoCo (modelo real2sim). No es un modelo de lenguaje ni un modelo multimodal de propósito general: es un controlador de acción (policy) que mapea observaciones visuales (cámara de cabeza y de muñeca derecha) y estado articular a objetivos de articulación absolutos de 27 grados de libertad.

El entrenamiento corresponde a la "escala de datos POSCO v7" (data ladder), en su variante `posco_r2s_v7_d1_m45_square_joint27`: 45 diseños reales de la escena, con la trayectoria D0 re-temporizada al progreso de la demo de teleoperación más cercana (se eliminan las paradas cerca del agarre y la mano se cierra en movimiento), un modelo MuJoCo real2sim con la pantalla derecha como pared de colisión y un saggar de 400 g. El estado y la acción son `joint27` = 7 articulaciones del brazo derecho + 20 de la mano derecha, en objetivos articulares absolutos.

Su relevancia es acotada pero clara para investigadores en aprendizaje por imitación y manipulación robótica: sirve como referencia reproducible de un pipeline Diffusion Policy completo (dataset, simulación real2sim, escalado de estado/acción a [-1, 1], entrenamiento de 100.000 pasos con AdamW y scheduler coseno, batch 32, imágenes de 192 x 336) entrenado en una sola NVIDIA B200 con semilla 42. El repositorio ocupa 1,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4), 2 observaciones, horizonte 32 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de acción; horizonte de predicción 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

Otros datos técnicos relevantes: estado/acción `joint27` (brazo derecho 7 + mano derecha 20, objetivos articulares absolutos), entrada de imagen 192 x 336, escalado de estado/acción a [-1, 1], optimizador AdamW con learning rate 1e-4 y scheduler coseno, batch 32, 100.000 pasos de entrenamiento, checkpoint cada 50.000 pasos, semilla 42, entrenado en una NVIDIA B200.

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy, es decir, un modelo generativo de difusión que predice secuencias de acciones (horizonte 32) condicionado por dos observaciones: las imágenes de las cámaras de cabeza y de muñeca derecha (renderizadas en MuJoCo) y el estado articular actual. La acción se representa como objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha), y tanto estado como acción se normalizan al rango [-1, 1] mediante las estadísticas almacenadas junto a los pesos en `model.pt`.

El entrenamiento se realizó con el script `posco_act_task_train.py` sobre el conjunto `posco_r2s_v7_d1_m45_square_joint27`, que forma parte de la escala de datos POSCO v7: 45 layouts reales (los 45 que conservaron las siete variantes de la escala), una trayectoria D1 obtenida re-temporizando la trayectoria D0 al progreso de la demo de teleoperación más cercana (eliminando las paradas próximas al agarre y cerrando la mano en movimiento), y un modelo MuJoCo real2sim que modela la pantalla derecha como pared de colisión y el saggar con 400 g de masa. Se ejecutaron 100.000 pasos con AdamW (lr 1e-4, coseno), batch 32, semilla 42, en una NVIDIA B200. No se documenta en la información disponible el número de tokens, la composición detallada del dataset ni el uso de RLHF/DPO (no aplica a este tipo de política).

## Capacidades

- Generación de secuencias de acción de 27 dimensiones (objetivos articulares absolutos) para el brazo y la mano derechos, con horizonte de 32 pasos.
- Condicionamiento multimodal limitado: dos observaciones (cámara de cabeza y cámara de muñeca derecha, render MuJoCo) más estado articular.
- Ejecución de una única tarea: agarrar la pieza "square saggar" y colocarla en la bandeja derecha.
- Política de imitación entrenada sobre 45 layouts reales, con capacidad de generalización limitada a variaciones de disposición dentro de ese conjunto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Investigación en aprendizaje por imitación: reproducir el pipeline completo de Diffusion Policy con LeRobot 0.4.4 (dataset POSCO v7, normalización a [-1, 1], horizonte 32) y comparar curvas de entrenamiento entre los checkpoints de 50.000 y 100.000 pasos.
- Benchmark de escalado de datos (data ladder): usar esta política como punto de la escala (45 layouts, trayectoria D1) para medir cómo varía la tasa de éxito al aumentar el número de layouts o al cambiar la re-temporización de trayectorias.
- Validación de modelos real2sim: evaluar en MuJoCo (con la pantalla derecha como pared de colisión y el saggar de 400 g) la transferencia de políticas entrenadas en simulación antes de desplegarlas en un brazo real con mano de 20 grados de libertad.
- Estudio de representación de acciones: comparar objetivos articulares absolutos `joint27` frente a deltas o espacios de tarea en tareas de pick-and-place con mano diestra.
- Generación de datos sintéticos de evaluación: ejecutar la política en el simulador para producir rollouts etiquetados y analizar modos de fallo (agarre fallido, colisión con la pared, deriva articular).
- Línea base para ablation de re-temporización: comparar la trayectoria D1 (mano que cierra en movimiento, sin paradas cerca del agarre) frente a D0 para cuantificar el efecto de la re-temporización en la suavidad de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- El repositorio ocupa 1,1 GB, lo que corresponde a los pesos y estadísticas de dos checkpoints (`checkpoint-50000` y `checkpoint-100000`, cada uno con `model.pt`). El tamaño exacto de parámetros no está disponible, por lo que la VRAM de inferencia solo puede acotarse de forma aproximada.
- Entrenamiento documentado: una NVIDIA B200, 100.000 pasos, batch 32, imágenes 192 x 336. No se indica duración ni consumo de memoria.
- Inferencia: por el tamaño del checkpoint (del orden de cientos de MB por checkpoint), es previsible que quepa en GPU de consumo (RTX 3090, RTX 4090, RTX A5000) e incluso en GPUs de 8-12 GB, aunque no hay datos confirmados en la información disponible.
- Opciones de despliegue: LeRobot 0.4.4 es el framework de referencia; el checkpoint se carga con `posco_act_task_train.py` o con las utilidades de LeRobot. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a una política de difusión).
- Latencia y throughput: no disponibles. La inferencia de una Diffusion Policy requiere iteraciones de denoising por paso de control, lo que condiciona la frecuencia de control alcanzable, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este checkpoint ni de políticas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, puede situarse frente a otras políticas de manipulación del ecosistema LeRobot (por ejemplo, ACT o políticas de difusión de la librería), pero no se aportan parámetros, contexto ni licencias de esas alternativas en la información disponible.

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d1-m45-square-joint27-100k | no disponible | horizonte 32 | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas LeRobot (ACT, Diffusion Policy estándar) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de un solo propósito: solo ejecuta la tarea "square saggar a bandeja derecha" con el brazo y la mano derechos; no es reutilizable para otras tareas sin reentrenamiento.
- Entrenado sobre 45 layouts reales concretos; la generalización a disposiciones, objetos o condiciones de iluminación distintos no está documentada y es previsiblemente limitada.
- Depende del render de MuJoCo y de un modelo real2sim concreto (pantalla derecha como pared de colisión, saggar de 400 g); la transferencia a hardware real no está validada en la información disponible.
- No hay métricas de éxito ni análisis de modos de fallo publicados, por lo que no puede evaluarse su fiabilidad en producción.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- El repositorio no tiene descargas ni likes, lo que reduce la evidencia externa sobre su reproducibilidad.
- Riesgo de alucinación no aplica (no es un modelo de lenguaje), pero sí existe riesgo de acciones inseguras o colisiones en el simulador si se ejecuta fuera de la distribución de entrenamiento.
- El estado y la acción están normalizados a [-1, 1] con estadísticas guardadas en `model.pt`; usar los pesos sin esas estadísticas produce salidas inválidas.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d1-m45-square-joint27-100k
- LeRobot (framework de entrenamiento e inferencia): https://github.com/huggingface/lerobot
- Diffusion Policy (paper de referencia): https://arxiv.org/abs/2303.04137
- MuJoCo (simulador usado para el modelo real2sim): https://mujoco.org
- Script de entrenamiento citado en la model card: `posco_act_task_train.py` (no se proporciona URL en la información disponible)
