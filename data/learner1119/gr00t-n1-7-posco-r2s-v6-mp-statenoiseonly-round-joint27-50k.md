# learner1119/gr00t-n1.7-posco-r2s-v6-mp-statenoiseonly-round-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-mp-statenoiseonly-round-joint27-50k` es un checkpoint de política robótica de una sola tarea derivado de GR00T N1.7 (NVIDIA), afinado por el usuario `learner1119`. La tarea consiste en manipular un "round saggar" (una pieza cerámica) con el brazo y la mano izquierdos y depositarlo sobre la bandeja izquierda, en un entorno real2sim modelado en MuJoCo.

El entrenamiento se realizó sobre episodios generados mediante planificación de movimiento en MuJoCo (MP_MuJoCo v6), partiendo de layouts y estados iniciales reales, con ruido gaussiano (sigma 0,005 rad) inyectado únicamente en las articulaciones del brazo del estado, sin alterar imágenes ni acciones. El modelo parte de `nvidia/GR00T-N1.7-3B` con el VLM congelado y se entrena durante 50.000 pasos con un horizonte de acción de 30 y un espacio de estado/acción conjunto de 27 articulaciones (7 del brazo operativo + 20 de la mano).

Es relevante como ejemplo de flujo de trabajo de sim-a-real para políticas de manipulación con modelos fundacionales de robótica, y por su configuración específica de aumento de datos (ruido solo en el estado) y de representación de acciones en espacio conjunto de articulaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLM congelado + política de acción con horizonte 30) |
| Parametros totales | 3B (modelo base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de GR00T N1.7-3B, un modelo fundacional de robótica que combina un VLM congelado con una cabeza de política que predice acciones en un horizonte de 30 pasos. El espacio de estado y acción es `joint27`: 7 articulaciones del brazo operativo más 20 articulaciones de la mano, con objetivos articulares absolutos.

El dataset de entrenamiento (MP_MuJoCo v6) se compone de episodios planificados por movimiento en un modelo MuJoCo real2sim, generados a partir de layouts reales (`layout_real_v6.json`, sha256 961b7a1b...). Cada mano se planificó con su propio brazo. Se añadió ruido gaussiano de sigma 0,005 rad sobre las articulaciones del brazo del estado, excluyendo las fases de agarre y colocación, sin modificar imágenes ni acciones. Se usaron las cámaras de cabeza y de muñeca operativa (render MuJoCo). Se reservaron 10 layouts reales por tarea como conjunto de evaluación.

Hiperparámetros: lr 1e-4, batch 32, seed 42, 50.000 pasos con checkpoint cada 10.000, entrenado en una NVIDIA B200. Configuración: `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json` en `meta/` del dataset.

## Capacidades

- Política de manipulación robótica de una sola tarea: agarrar un round saggar con brazo y mano izquierdos y colocarlo en la bandeja izquierda.
- Predicción de acciones en espacio conjunto de 27 articulaciones (7 brazo + 20 mano) con objetivos absolutos.
- Horizonte de acción de 30 pasos.
- Entrada multimodal: imágenes de cámara de cabeza y de muñeca operativa más estado articular.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni agentes; el VLM está congelado y actúa como codificador de percepción.

## Casos de uso

- Evaluación de políticas sim-a-real: el checkpoint permite medir la transferencia de episodios planificados en MuJoCo a layouts reales reservados (10 por tarea), comparando el rendimiento con variantes TP, MP y GRP.
- Estudio de aumento de datos con ruido en el estado: sirve para analizar si añadir ruido gaussiano solo en articulaciones del brazo (sin tocar imágenes ni acciones) mejora la robustez frente a variaciones de estado inicial.
- Benchmark interno de representación de acciones: al usar `joint27` con objetivos absolutos, permite comparar esta representación frente a otras (espacio cartesiano, deltas) en la misma tarea.
- Base para fine-tuning adicional: al estar construido sobre GR00T N1.7-3B, puede reutilizarse como punto de partida para otras tareas de manipulación con la misma configuración de 27 articulaciones.
- Validación de pipelines de entrenamiento en B200: el checkpoint documenta una receta reproducible (lr, batch, seed, pasos) útil como referencia de coste y convergencia.
- Investigación en planificación de movimiento para manos articuladas: los episodios MP con planificación independiente por brazo y mano pueden reutilizarse para estudiar coordinación bimanual/mano-brazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base es de 3B parámetros y el repo pesa 12,6 GB, lo que sugiere pesos en precisión completa o mixta.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser una política robótica, el despliegue típico sería mediante el stack de GR00T).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-mp-statenoiseonly-round-joint27-50k | 3B (base) | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| nvidia/GR00T-N1.7-3B (base) | 3B | no disponible | no disponible | no disponible | Hugging Face (oficial NVIDIA) |
| Otras variantes POSCO v6 (TP, MP, GRP) | 3B (base) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Política de una sola tarea: solo cubre el agarre y colocación del round saggar con brazo y mano izquierdos; no generaliza a otras tareas sin reentrenamiento.
- Entrenada principalmente con episodios simulados (MuJoCo real2sim); el rendimiento en el mundo real depende de la fidelidad del modelo real2sim y de los 10 layouts reservados.
- Licencia no especificada en la información disponible: no puede asumirse uso comercial sin consultar la licencia del modelo base y del checkpoint.
- Sin datos de benchmarks ni métricas de éxito publicadas; no hay evidencia cuantitativa de rendimiento.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni soporte documentado.
- El VLM está congelado: el modelo no aporta capacidades de lenguaje ni razonamiento general.
- Riesgo de sobreajuste a los layouts de entrenamiento y a la distribución de ruido específica (sigma 0,005 rad solo en articulaciones del brazo).
- No se documentan sesgos, idiomas ni restricciones de contexto aplicables a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-statenoiseonly-round-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
