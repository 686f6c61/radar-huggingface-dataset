# learner1119/dp-posco-r2s-v7-d0ngn-m45-square-joint27-s43-100k

## Resumen

`dp-posco-r2s-v7-d0ngn-m45-square-joint27-s43-100k` es un checkpoint de política de difusión (Diffusion Policy) entrenado con LeRobot 0.4.4 por el usuario `learner1119`. No es un modelo de lenguaje, sino un modelo de control robótico de una sola tarea: depositar un "square saggar" (una bandeja o recipiente) en la bandeja derecha mediante el brazo y la mano derechos.

El modelo se ha entrenado sobre el conjunto de datos `posco_r2s_v7_d0ngn_m45_square_joint27`, que combina 45 disposiciones reales con un modelo MuJoCo de real2sim (pantalla derecha como muro de colisión, saggar de 400 g) y datos de excursiones articulares de hasta 0,075 rad etiquetadas con retorno a la trayectoria nominal (estilo DART). El espacio de estado y acción es `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha) en objetivos articulares absolutos, con observaciones de dos cámaras (cabeza y muñeca derecha).

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (semilla 43, 100.000 pasos, un checkpoint cada 50.000) para una tarea concreta de manipulación, no de un modelo de propósito general. El repositorio ocupa 1,1 GB y no declara licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de predicción de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas) |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy implementada en LeRobot 0.4.4, con 2 observaciones por paso, un horizonte de predicción de 32 pasos y estado/acción normalizados al rango [-1, 1]. La entrada visual son imágenes de 192 x 336 píxeles procedentes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo). El espacio de acción es `joint27`: 7 articulaciones del brazo derecho y 20 de la mano derecha, expresadas como objetivos articulares absolutos.

El entrenamiento emplea AdamW con tasa de aprendizaje 1e-4 y decaimiento coseno, batch de 32, semilla 43 y 100.000 pasos con un checkpoint cada 50.000, ejecutado en una única NVIDIA B200. Los datos provienen del conjunto `posco_r2s_v7_d0ngn_m45_square_joint27`, que incluye 45 disposiciones reales (las que conservaron los siete conjuntos de la escalera) y 6 excursiones de hasta 0,075 rad etiquetadas con retorno a la trayectoria nominal D0NG (estilo DART), sin excursiones dentro de 0,5 s de las fases de cierre y apertura. El modelo real2sim en MuJoCo incorpora la pantalla derecha como muro de colisión y un saggar de 400 g.

## Capacidades

- Control robótico de una única tarea: colocar el square saggar en la bandeja derecha con brazo y mano derechos.
- Predicción de secuencias de acciones articulares (horizonte 32) a partir de estado articular y dos vistas de cámara.
- Manipulación bimanual limitada al lado derecho (7 + 20 articulaciones).
- Condicionamiento visual con dos cámaras (cabeza y muñeca derecha).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento, visión semántica ni audio.

## Casos de uso

- Investigación en políticas de difusión para manipulación: sirve como referencia reproducible (semilla fija, checkpoints intermedios) para comparar variantes de datos o hiperparámetros en la misma tarea.
- Evaluación sim2real en MuJoCo: el modelo se entrenó con un real2sim que modela la pantalla como muro y el saggar de 400 g, por lo que es adecuado para validar transferencia antes de desplegar en hardware.
- Benchmark interno de la escalera de datos POSCO v7: permite medir el efecto de añadir excursiones etiquetadas (estilo DART) frente a la trayectoria nominal D0NG.
- Automatización de una celda de pick-and-place específica: si el entorno físico coincide con las 45 disposiciones del conjunto, el modelo puede ejecutar la colocación del saggar en la bandeja derecha.
- Generación de datos sintéticos de trayectorias: las predicciones del checkpoint pueden usarse para aumentar el conjunto de entrenamiento con rollouts adicionales.
- Estudio de robustez a perturbaciones articulares: las excursiones de 0,075 rad permiten analizar la recuperación del modelo ante desviaciones en las articulaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 1,1 GB, lo que sugiere un modelo pequeño que probablemente quepa en GPU de consumo, aunque no se especifica.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se indica hardware objetivo.
- Cabe en GPU de consumo: no disponible (no se confirma).
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia genérica de la misma familia, Diffusion Policy de LeRobot y ACT (Action Chunking Transformer) son alternativas habituales para control robótico con horizonte de predicción, pero no se aportan datos de parámetros, contexto ni rendimiento para comparar.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno: no generaliza a otras tareas, objetos ni disposiciones fuera de las 45 incluidas en el conjunto.
- Sesgos conocidos: no disponibles, aunque el entrenamiento con 45 disposiciones reales limita la variabilidad geométrica cubierta.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones fuera de distribución ante estados no vistos.
- Limitaciones de contexto o idioma: no aplica; el horizonte de predicción es de 32 pasos.
- Restricciones de licencia: la licencia no está declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveat para producción: el modelo se entrenó en simulación (MuJoCo real2sim) con render de cámaras; el despliegue real requiere validar la brecha sim2real, la calibración de cámaras y la correspondencia exacta de las articulaciones `joint27`.
- El repositorio no declara pipeline, idiomas ni licencia, lo que dificulta su integración en flujos automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0ngn-m45-square-joint27-s43-100k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
