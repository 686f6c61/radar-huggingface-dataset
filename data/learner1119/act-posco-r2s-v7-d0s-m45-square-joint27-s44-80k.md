# learner1119/act-posco-r2s-v7-d0s-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d0s-m45-square-joint27-s44-80k` es un checkpoint de política robótica basado en ACT (Action Chunking with Transformers), entrenado con LeRobot 0.4.4 por el usuario `learner1119`. No es un modelo de lenguaje: es un modelo de control visuomotor de una sola tarea, entrenado para manipular una pieza denominada "square saggar" (400 g) con el brazo y la mano derechos y depositarla en la bandeja derecha.

El modelo forma parte de una escalera de datos ("POSCO v7 data ladder") y se entrenó sobre el conjunto `posco_r2s_v7_d0s_m45_square_joint27`, que combina la configuración D0 con las paradas de D1 (sin esperas de D0, con las retenciones de D1 y los tiempos de movimiento de D0) y 45 layouts reales. La simulación se realizó en MuJoCo con un modelo real2sim que incluye la pantalla derecha como muro de colisión.

Su relevancia es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes, sin licencia declarada, orientado a experimentos de imitación en robótica con representación de estado/acción de 27 articulaciones (7 del brazo derecho + 20 de la mano derecha) y observaciones de cámara de cabeza y muñeca derecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (modelo visuomotor, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, con pesos y estadísticas de normalización) |

Otros datos técnicos relevantes: resolución de imagen 192 x 336, normalización mean/std, optimizador AdamW con learning rate 5e-5, batch 32, semilla 44, 80 000 pasos de entrenamiento con checkpoint cada 10 000 pasos, entrenado en una NVIDIA B200. Tamaño del repositorio: 1,7 GB.

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una política de imitación que predice bloques ("chunks") de acciones futuras en lugar de una única acción por paso, lo que reduce el error de acumulación en tareas de manipulación de precisión. En esta configuración el chunk es de 30 pasos. La entrada combina imágenes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) con el estado articular, y la salida son objetivos absolutos de 27 articulaciones: 7 del brazo derecho y 20 de la mano derecha.

El entrenamiento se realizó sobre el conjunto `posco_r2s_v7_d0s_m45_square_joint27`, con 45 layouts reales seleccionados por ser los conservados en las siete variantes de la escalera de datos. La variante D0S mantiene los tiempos de movimiento de D0 pero sustituye sus esperas por las retenciones de D1. El entorno de simulación es un modelo real2sim en MuJoCo con la pantalla derecha modelada como muro de colisión y una pieza de 400 g. No se documenta el número de trayectorias, la composición exacta del dataset ni si hubo aumentación de datos.

## Capacidades

- Control visuomotor de una única tarea: coger la pieza "square saggar" con el brazo y la mano derechos y colocarla en la bandeja derecha.
- Predicción de chunks de acción de 30 pasos sobre 27 articulaciones en coordenadas absolutas.
- Fusión de dos vistas (cabeza y muñeca derecha) con estado propioceptivo articular.
- Ejecución en simulación MuJoCo con modelo real2sim.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Validación de políticas de imitación en simulación: el checkpoint sirve para evaluar en MuJoCo si la política entrenada con 80 000 pasos generaliza a los 45 layouts reales del conjunto, midiendo tasa de éxito de colocación en la bandeja.
- Estudio de ablación de la escalera de datos: al ser un punto intermedio (D0S) de la serie POSCO v7, permite comparar el efecto de eliminar esperas de D0 e introducir retenciones de D1 frente a otros checkpoints de la misma escalera.
- Transferencia real2sim: el modelo se entrenó con la pantalla derecha como muro de colisión, por lo que es adecuado para probar políticas que deban evitar ese obstáculo antes de llevarlas a un robot físico.
- Generación de datos sintéticos de manipulación: ejecutando la política en MuJoCo se pueden grabar trayectorias adicionales de 27 articulaciones para aumentar datasets de imitación.
- Investigación en control de mano antropomórfica: las 20 articulaciones de la mano derecha en la salida permiten estudiar el agarre de una pieza de 400 g con objetivos articulares absolutos.
- Benchmarking de checkpoints intermedios: al publicarse un checkpoint cada 10 000 pasos, el repositorio permite analizar la curva de aprendizaje de ACT en una tarea de precisión concreta.
- Reproducción de experimentos con LeRobot: el script `posco_act_task_train.py` y la configuración de hiperparámetros (AdamW 5e-5, batch 32, semilla 44) permiten replicar el entrenamiento en hardware equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 1,7 GB, lo que sugiere que un único checkpoint cabe holgadamente en GPU de consumo; el tamaño exacto de un checkpoint individual no se indica.
- GPU de entrenamiento documentada: una NVIDIA B200 para 80 000 pasos.
- GPU recomendadas para inferencia: no disponibles. Por el tamaño del artefacto (1,7 GB para el conjunto de checkpoints), es razonable esperar que un checkpoint individual se ejecute en GPUs de consumo, pero no hay medición publicada.
- Opciones de despliegue: inferencia mediante LeRobot 0.4.4 cargando `model.pt`; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo visuomotor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0s-m45-square-joint27-s44-80k | ACT (LeRobot 0.4.4), una tarea | no disponible | chunk 30 | no disponible | Hugging Face, 0 descargas |
| Otros checkpoints de la escalera POSCO v7 | ACT, una tarea | no disponible | no disponible | no disponible | no verificada en la información proporcionada |
| ACT original (Zhao et al.) | ACT, imitación | no disponible | chunk configurable | no disponible en esta ficha | paper y código públicos |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras piezas, bandejas ni configuraciones de brazo.
- Entrenado únicamente en simulación (MuJoCo real2sim); el rendimiento en robot físico no está documentado y puede degradarse por la brecha sim2real.
- Licencia no declarada: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sin métricas publicadas de tasa de éxito, latencia ni robustez; 0 descargas y 0 likes indican que no ha sido validado por terceros.
- Dependencia de la versión exacta de LeRobot (0.4.4) y del script de entrenamiento para cargar pesos y estadísticas de normalización.
- El estado y la acción están fijados a 27 articulaciones (brazo y mano derechos); no es reutilizable con otra morfología sin reentrenar.
- Las observaciones son renders de MuJoCo a 192 x 336; cámaras reales con distinta iluminación, calibración o resolución pueden requerir ajuste.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas lingüísticas.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0s-m45-square-joint27-s44-80k
- LeRobot (framework): no se proporciona enlace en la información disponible.
- Paper de ACT: no se proporciona enlace en la información disponible.
- Repositorio o demo adicionales: no disponibles.
