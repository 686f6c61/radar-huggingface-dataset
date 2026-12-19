# learner1119/act-posco-r2s-v7-dp-m44-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-dp-m44-square-joint27-s43-80k` es un checkpoint de política robótica de una sola tarea entrenado con ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4, publicado por el usuario `learner1119`. La tarea consiste en manipular un saggar cuadrado (una bandeja refractaria) con el brazo y la mano derechos y depositarlo sobre la bandeja derecha, en un entorno simulado con MuJoCo que replica un montaje real (modelo real2sim con la pantalla derecha como pared de colisión y un saggar de 400 g).

El modelo consume observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y produce objetivos absolutos de articulación para 27 grados de libertad: 7 del brazo derecho y 20 de la mano derecha. Se entrenó durante 80.000 pasos con semilla 43 sobre una NVIDIA B200, con checkpoints cada 10.000 pasos, y el repositorio ocupa 1,2 GB.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un artefacto de investigación reproducible para una tarea concreta de manipulación. Resulta útil como referencia de entrenamiento ACT con datos sintéticos real2sim y como baseline para comparar políticas de imitación en el mismo banco de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer que predice un bloque (chunk) de 30 acciones futuras a partir de la observación actual, lo que reduce el error de acumulación típico de las políticas paso a paso. La entrada son imágenes de 192 x 336 píxeles procedentes de dos cámaras (cabeza y muñeca derecha) junto con el estado articular; la salida son consignas absolutas de articulación para las 27 articulaciones del brazo y la mano derechos. La normalización de entradas y salidas usa media y desviación estándar calculadas sobre el conjunto de entrenamiento.

El entrenamiento emplea AdamW con tasa de aprendizaje 5e-5, tamaño de lote 32 y 80.000 pasos, con checkpoints cada 10.000 pasos, ejecutado en una NVIDIA B200. Los datos provienen del conjunto `posco_r2s_v7_dp_m44_square_joint27`, una variante de la escalera de datos POSCO v7: la variante DP cambia únicamente la pose de agarre por la que usaba D4 (la pose de palma al cierre de una demostración de teleoperación, desplazada con el saggar), de modo que el último acercamiento se curva hacia ella mientras el transporte conserva la trayectoria del saggar de D1. El conjunto contiene 44 disposiciones reales (las 45 emparejadas menos la disposición 140) y el entorno MuJoCo incorpora la pantalla derecha como pared de colisión. No se documenta el número de tokens ni de episodios, ni el uso de RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Generación de trayectorias de acción para una única tarea: acercamiento, agarre, transporte y colocación del saggar cuadrado sobre la bandeja derecha.
- Predicción de chunks de 30 acciones absolutas de articulación (27 grados de libertad: 7 del brazo derecho y 20 de la mano derecha).
- Fusión de dos vistas (cámara de cabeza y cámara de muñeca derecha) con estado articular propioceptivo.
- Generalización limitada a las 44 disposiciones de entrenamiento del conjunto `posco_r2s_v7_dp_m44_square_joint27`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento, visión generalista, audio ni otras modalidades fuera de las dos cámaras del simulador.

## Casos de uso

- Reproducción de experimentos de imitación en robótica: el checkpoint permite evaluar en MuJoCo la política ACT entrenada sobre la variante DP del conjunto POSCO v7 y comparar su tasa de éxito con los checkpoints intermedios publicados cada 10.000 pasos.
- Estudio de sensibilidad al diseño de datos: al cambiar solo la pose de agarre respecto de D1, sirve para aislar el efecto de una única modificación en la distribución de demostraciones sobre el rendimiento de la política.
- Validación de tuberías real2sim: el modelo está entrenado con renders de MuJoCo y un modelo de colisión que incluye la pantalla derecha, por lo que es adecuado para comprobar la fidelidad de la transferencia de simulación a realidad en un montaje POSCO.
- Benchmark interno de políticas de manipulación: con 27 grados de libertad y un objeto de 400 g, el escenario es una prueba exigente de coordinación brazo-mano que puede usarse como referencia frente a otras políticas (difusión, flow matching) entrenadas con los mismos datos.
- Depuración de currículos de datos: la nomenclatura de la escalera v7 y la exclusión de la disposición 140 permiten analizar cómo afecta la cobertura de disposiciones al comportamiento del agarre.
- Docencia e investigación en aprendizaje por imitación: el repositorio, de 1,2 GB y con formato `model.pt` compatible con LeRobot 0.4.4, es un ejemplo autocontenido de configuración de entrenamiento ACT (chunk 30, AdamW 5e-5, lote 32, 80.000 pasos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,2 GB, lo que incluye los checkpoints cada 10.000 pasos; el tamaño de un checkpoint individual no se detalla.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, lo que no implica requisitos equivalentes para inferencia.
- Cabe en GPU de consumo: no disponible; no se documenta el consumo de memoria en inferencia.
- Opciones de despliegue: LeRobot 0.4.4 cargando `checkpoint-<step>/model.pt`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a una política ACT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-dp-m44-square-joint27-s43-80k | no disponible | no aplica (chunk de 30 acciones) | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| ACT estándar de LeRobot (referencia de la arquitectura) | no disponible | no aplica (chunk configurable) | no disponible | no disponible | Disponible en el ecosistema LeRobot |
| Políticas de difusión para manipulación (p. ej. Diffusion Policy) | no disponible | no aplica | no disponible | no disponible | Disponible en implementaciones abiertas |

No se dispone de datos de rendimiento ni de licencia para establecer una comparación cuantitativa con alternativas; la comparativa se limita a la categoría (políticas de imitación para manipulación robótica).

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a objetos, bandejas ni brazos distintos de los del conjunto `posco_r2s_v7_dp_m44_square_joint27`.
- Entrenado sobre renders de MuJoCo: el rendimiento en el montaje físico real no está documentado y puede degradarse por la brecha simulación-realidad.
- Cobertura de datos reducida: 44 disposiciones reales, con la disposición 140 excluida; la generalización a disposiciones no vistas es incierta.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sin model card de evaluación: no hay tasas de éxito, curvas de pérdida ni métricas publicadas.
- Riesgo de sobreajuste a la trayectoria de transporte de D1, ya que la variante DP solo modifica la pose de agarre.
- Sin soporte lingüístico ni de herramientas: no debe emplearse fuera del ámbito de control robótico para el que fue entrenado.
- El repositorio incluye múltiples checkpoints; debe seleccionarse explícitamente el paso deseado, ya que no se indica cuál es el mejor.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-dp-m44-square-joint27-s43-80k
- LeRobot (librería utilizada, versión 0.4.4): https://github.com/huggingface/lerobot
- MuJoCo (simulador empleado para el modelo real2sim): https://github.com/google-deepmind/mujoco
- Artículo original de ACT (Action Chunking with Transformers): https://arxiv.org/abs/2304.13705
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
