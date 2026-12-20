# learner1119/dp-posco-r2s-v7-d0ngt-m45-square-joint27-s43-100k

## Resumen

`learner1119/dp-posco-r2s-v7-d0ngt-m45-square-joint27-s43-100k` es una política de difusión (Diffusion Policy) entrenada con LeRobot 0.4.4 para una única tarea robótica: manipular un "saggar" cuadrado (bandeja refractaria) depositándolo con el brazo y la mano derechos sobre la bandeja derecha. El modelo forma parte de la escalera de datos POSCO v7 y se ha entrenado sobre el conjunto `posco_r2s_v7_d0ngt_m45_square_joint27`, que combina 45 layouts reales con un modelo real2sim de MuJoCo.

Técnicamente es un modelo pequeño de robótica (repositorio de 1,1 GB, checkpoint en `checkpoint-<step>/model.pt`) que consume dos observaciones (cámara de cabeza y cámara de muñeca derecha, renderizadas en MuJoCo) y predice acciones de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha) como objetivos absolutos, con horizonte de 32 pasos e imágenes de 192 x 336 píxeles. Se entrenó durante 100 000 pasos con AdamW, learning rate 1e-4 con decaimiento coseno y batch 32, sobre una NVIDIA B200.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline real2sim para una tarea de manipulación concreta, con estado y acción escalados a [-1, 1], y muestra cómo se estructura un entrenamiento de Diffusion Policy en LeRobot con checkpoints cada 50 000 pasos. No es un modelo de lenguaje ni un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 32 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint de PyTorch con pesos y estadísticas) |

Datos adicionales de la model card: 2 observaciones (cámara de cabeza y cámara de muñeca derecha, render MuJoCo), resolución de imagen 192 x 336, estado/acción `joint27` (brazo derecho 7 + mano derecha 20, objetivos articulares absolutos), semilla 43, 100 000 pasos de entrenamiento con checkpoint cada 50 000, entrenado en una NVIDIA B200, tamaño del repositorio 1,1 GB.

## Arquitectura y entrenamiento

El modelo es una Diffusion Policy implementada sobre LeRobot 0.4.4. Genera trayectorias de acción mediante un proceso de difusión condicionado por observaciones visuales (dos cámaras) y por el estado articular actual. La salida son objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha), con un horizonte de predicción de 32 pasos. El estado y la acción se normalizan al rango [-1, 1] usando las estadísticas almacenadas junto a los pesos en `model.pt`.

El entrenamiento se realizó con el script `posco_act_task_train.py` durante 100 000 pasos, con optimizador AdamW, learning rate 1e-4 con decaimiento coseno, batch de 32 y semilla 43, guardando checkpoints cada 50 000 pasos. Los datos provienen del conjunto `posco_r2s_v7_d0ngt_m45_square_joint27`: 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera v7) y un modelo real2sim de MuJoCo en el que la pantalla derecha actúa como muro de colisión y el saggar tiene una masa de 400 g. La variante D0NGT escala el tiempo de cada fase según el layout sin modificar la trayectoria. No se indica en la información disponible si hubo etapas de RLHF, DPO u otro ajuste posterior.

## Capacidades

- Generación de trayectorias de acción para una única tarea de manipulación: colocar un saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Control articular        de 27 grados de libertad (brazo derecho 7 + mano derecha 20) mediante objetivos absolutos.
- Condicionamiento multimodal visual: dos cámaras simultáneas (cabeza y muñeca derecha), con imágenes de 192 x 336 píxeles.
- Predicción con horizonte de 32 pasos, adecuada para control de frecuencia media en manipulación.
- Generalización limitada a los 45 layouts reales del conjunto de entrenamiento y al modelo real2sim de MuJoCo.
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modo de pensamiento.
- No es un modelo de visión-lenguaje: las imágenes solo se usan como condición para la política de difusión.

## Casos de uso

- Investigación en imitación robótica: servir como punto de partida reproducible para estudiar Diffusion Policy en una tarea de manipulación concreta, con script de entrenamiento y checkpoints documentados.
- Validación de pipelines real2sim: evaluar la transferencia de políticas entrenadas en MuJoCo a un entorno real con un modelo de colisión explícito (pantalla derecha como muro) y una masa de objeto conocida (400 g).
- Benchmark interno de la escalera de datos POSCO v7: comparar esta variante (D0NGT, 45 layouts, semilla 43) frente a otras variantes de la escalera para medir el efecto del escalado temporal por layout.
- Control de brazo y mano diestros en un montaje de laboratorio: usar el modelo como política de referencia para depositar objetos cuadrados en una bandeja, con observaciones de cámara de cabeza y muñeca.
- Estudio de normalización estado/acción: analizar el efecto de escalar estado y acción a [-1, 1] en tareas con 27 grados de libertad y objetivos absolutos.
- Reproducción de experimentos: reentrenar con la misma semilla (43), batch (32) y schedule (AdamW 1e-4 coseno) para verificar la reproducibilidad de los resultados publicados en la escalera v7.
- Base para ajuste fino en tareas similares de pick-and-place: reutilizar los pesos como inicialización para tareas de colocación con el mismo espacio de acciones `joint27`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1,1 GB, lo que da una cota superior del tamaño de los pesos y estadísticas almacenados.
- GPU de entrenamiento utilizada: una NVIDIA B200, según la model card.
- GPU recomendadas para inferencia: no disponible. Por el tamaño del repositorio (1,1 GB) y la resolución de entrada (192 x 336), es plausible que quepa en GPU de consumo, pero la información disponible no lo confirma.
- Opciones de despliegue: LeRobot 0.4.4 (formato nativo del checkpoint `model.pt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/dp-posco-r2s-v7-d0ngt-m45-square-joint27-s43-100k` | Diffusion Policy (LeRobot 0.4.4) | no disponible | horizonte 32 pasos | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otras variantes de la escalera POSCO v7 | Diffusion Policy | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Diffusion Policy original (referencia) | Diffusion Policy | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento entre esta política y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: solo está entrenado para colocar el saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha; no generaliza a otras tareas sin reentrenamiento o ajuste fino.
- Dependencia del simulador: las observaciones son renders de MuJoCo y el entrenamiento usa un modelo real2sim con la pantalla derecha como muro de colisión; el rendimiento en un robot real no está documentado en la información disponible.
- Generalización limitada a 45 layouts reales; el comportamiento fuera de esa distribución no está caracterizado.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Sin métricas publicadas: no hay tasas de éxito, benchmarks ni curvas de aprendizaje en la información disponible, por lo que no se puede evaluar su rendimiento de forma objetiva.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que dificulta la validación por parte de la comunidad.
- No es un modelo de lenguaje: no soporta texto, tool calling ni capacidades multilingües; cualquier uso fuera de robótica de manipulación queda fuera de su ámbito.
- El checkpoint se distribuye como `model.pt` (pesos y estadísticas), no como safetensors ni GGUF; la carga requiere el entorno LeRobot 0.4.4.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0ngt-m45-square-joint27-s43-100k
- LeRobot (framework utilizado, versión 0.4.4): no se proporciona enlace en la información disponible.
- Script de entrenamiento `posco_act_task_train.py`: mencionado en la model card, sin enlace disponible.
- Paper o blog del autor: no disponible.
