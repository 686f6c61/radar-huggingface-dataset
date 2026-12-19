# learner1119/act-posco-r2s-v7-dpl-m44-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-dpl-m44-square-joint27-s44-80k` es una política de imitación de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4. El objetivo es el traslado de una pieza tipo "saggar" cuadrada a una bandeja mediante el brazo y la mano derechos de un robot, dentro de un entorno simulado en MuJoCo que reproduce una celda real (modelo real2sim con una pantalla como muro de colisión y una pieza de 400 g).

El modelo no es un modelo de lenguaje ni un modelo multimodal general: es un checkpoint de control robótico que consume observaciones de cámara (cabeza y muñeca derecha) y estado articular, y produce objetivos de posición articular absolutos. El espacio de acción es `joint27` (7 articulaciones del brazo derecho más 20 de la mano), con un horizonte de predicción de 30 pasos y normalización media/desviación típica.

Su relevancia es acotada pero clara: documenta una receta reproducible de entrenamiento con aumento de datos de tipo DPL (DP más un "pin" suelto: la pose de agarre se desplaza una vez por episodio con ruido gaussiano de 1 cm por eje y 5 grados por eje, conservando solo las muestras exitosas) sobre 44 disposiciones reales, con 80.000 pasos de entrenamiento en una NVIDIA B200. Es un artefacto de investigación de autor individual, sin licencia declarada y sin descargas ni interacciones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); horizonte de chunk de 30 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, sin entrada/salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |
| Tarea | Política de una sola tarea: traslado de saggar cuadrado a bandeja derecha |
| Espacio de acción | joint27: 7 articulaciones de brazo derecho + 20 de mano derecha, objetivos absolutos |
| Entradas | Cámaras cabeza y muñeca derecha (render MuJoCo), imágenes 192 x 336 |
| Normalización | media/desviación típica |
| Optimizador | AdamW, learning rate 5e-5, batch 32 |
| Pasos de entrenamiento | 80.000 (checkpoint cada 10.000) |
| Semilla | 44 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Tamaño del repositorio | 1.0 GB |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder diseñado para imitación robótica que predice un chunk de acciones futuras en lugar de una única acción, lo que reduce el error de acumulación y suaviza la ejecución. En esta configuración el modelo consume imágenes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo a 192 x 336) junto con el estado articular, y emite 30 pasos de objetivos articulares absolutos sobre las 27 articulaciones del brazo y la mano derechos.

El entrenamiento se realizó sobre el conjunto `posco_r2s_v7_dpl_m44_square_joint27`, derivado de una escalera de datos POSCO v7. La particularidad metodológica es el aumento DPL: en cada episodio la pose de agarre se perturba una vez con ruido gaussiano N(0, 1 cm) por eje de traslación y N(0, 5 grados) por eje de rotación, descartando los intentos fallidos y conservando únicamente las extracciones exitosas. El conjunto final contiene 44 disposiciones reales (las 45 emparejadas menos la disposición 140). El entorno simulado real2sim de MuJoCo modela la pantalla derecha como muro de colisión y asigna a la pieza una masa de 400 g. El entrenamiento corrió 80.000 pasos con AdamW a 5e-5, batch 32 y semilla 44, guardando checkpoints cada 10.000 pasos.

## Capacidades

- Control robótico de una sola tarea: traslado de una pieza cuadrada (saggar) de 400 g a la bandeja derecha con brazo y mano derechos.
- Predicción de chunks de acción de 30 pasos sobre 27 articulaciones (7 de brazo, 20 de mano) como objetivos articulares absolutos.
- Fusión de observaciones visuales de dos cámaras (cabeza y muñeca derecha) con estado propioceptivo articular.
- Generalización limitada a variaciones de pose de agarre dentro de la distribución de aumento DPL (desplazamientos de hasta ~1 cm y ~5 grados por eje respecto a la pose nominal).
- No soporta tool calling, ni razonamiento multi-paso simbólico, ni capacidades multilingües, ni modos de pensamiento, ni visión general fuera del pipeline de control.
- No es un modelo de propósito general: no genera texto, código ni respuestas conversacionales.

## Casos de uso

- Investigación en imitación robótica: servir como referencia reproducible de una receta ACT con aumento DPL sobre una tarea de manipulación concreta, permitiendo comparar curvas de entrenamiento entre checkpoints cada 10.000 pasos.
- Evaluación de pipelines real2sim: el modelo está entrenado sobre renders MuJoCo con una pantalla modelada como muro de colisión, por lo que es útil para medir la brecha entre política simulada y ejecución en la celda real.
- Benchmark de robustez al ruido de agarre: el aumento DPL con perturbaciones de 1 cm y 5 grados por eje permite estudiar la sensibilidad de ACT a desalineaciones de la pose de agarre en tareas de precisión con piezas de 400 g.
- Automatización de una celda de traslado de piezas en laboratorio: como política de una sola tarea para mover un saggar cuadrado a una bandeja, siempre que el layout físico coincida con una de las 44 disposiciones del conjunto.
- Reentrenamiento y ajuste fino: al publicarse el script `posco_act_task_train.py` y los checkpoints intermedios, el artefacto sirve como punto de partida para añadir disposiciones o modificar la masa de la pieza en el modelo MuJoCo.
- Docencia en robótica de manipulación: ejemplo compacto (repo de 1 GB) de un pipeline completo LeRobot 0.4.4 con normalización media/desviación, chunk de 30 y evaluación por checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1.0 GB, lo que da una cota superior aproximada del peso en disco de los checkpoints, pero no se detalla el consumo en GPU.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, pero no se especifica el hardware mínimo de inferencia.
- Cabe en GPU de consumo: no disponible; por el tamaño del artefacto (1.0 GB) es plausible en GPUs de consumo medias, pero no hay confirmación en la información.
- Opciones de despliegue: integración con LeRobot 0.4.4 cargando `checkpoint-<step>/model.pt` (pesos más estadísticas de normalización). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, ACT (Action Chunking with Transformers) es la arquitectura base frente a alternativas de imitación como Diffusion Policy o VQ-BeT, pero no se han publicado métricas de este checkpoint que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-dpl-m44-square-joint27-s44-80k | no disponible | chunk de 30 pasos | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el conjunto de datos cubre únicamente 44 disposiciones reales de una tarea concreta, por lo que el sesgo de distribución hacia esas configuraciones es inherente.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización errónea fuera del dominio de las 44 disposiciones y del rango de perturbación DPL (1 cm, 5 grados por eje).
- Limitaciones de contexto o idioma: el modelo no procesa texto ni lenguaje; su "contexto" es el chunk de 30 pasos y las observaciones de dos cámaras a 192 x 336.
- Restricciones de licencia: la licencia no está declarada, por lo que no se puede asumir uso comercial permitido; debe contactarse con el autor antes de cualquier explotación.
- Caveats para producción: el modelo está entrenado sobre renders MuJoCo (real2sim) con una pantalla modelada como muro de colisión y una pieza de 400 g; cualquier cambio de masa, fricción, iluminación o layout puede degradar el rendimiento. Es un artefacto de autor individual, sin descargas ni validación de la comunidad, y sin pipeline declarado en Hugging Face.
- El checkpoint se distribuye como `model.pt` con estadísticas de normalización embebidas; no hay pesos en safetensors ni GGUF, y no se documenta compatibilidad con otros formatos.
- No se especifica el hardware mínimo de inferencia ni métricas de éxito de la tarea, por lo que no es posible estimar la tasa de acierto en la celda real.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-dpl-m44-square-joint27-s44-80k
- Script de entrenamiento mencionado en la model card: `posco_act_task_train.py` (no se proporciona URL)
- LeRobot 0.4.4: no se proporciona URL en la información disponible
- Paper de ACT (Action Chunking with Transformers): no se proporciona URL en la información disponible
