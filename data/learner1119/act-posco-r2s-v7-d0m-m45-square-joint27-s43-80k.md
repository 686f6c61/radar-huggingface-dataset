# learner1119/act-posco-r2s-v7-d0m-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d0m-m45-square-joint27-s43-80k` es un checkpoint de política robótica entrenada con ACT (Action Chunking with Transformers), implementado sobre LeRobot 0.4.4. El modelo pertenece a una escalera de datos ("POSCO v7 data ladder") y resuelve una tarea única de manipulación: colocar un saggar cuadrado (400 g) con el brazo y la mano derechos sobre la bandeja derecha, en un entorno simulado en MuJoCo con el modelo real2sim del escenario POSCO.

El autor es `learner1119`, que publica el checkpoint como artefacto experimental. La configuración usa 45 layouts reales (los que conservaron las siete variantes de la escalera), observaciones de dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) y un espacio de acción de 27 articulaciones (7 del brazo derecho + 20 de la mano derecha) con objetivos articulares absolutos.

Es relevante como ejemplo de política visuomotora de un solo cometido, con chunking de acciones de 30 pasos, normalización media/desviación estándar y 80 000 pasos de entrenamiento en una NVIDIA B200. No es un modelo de lenguaje ni un VLM: es un controlador de imitación para robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (política robótica) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos + estadísticas) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un chunk de 30 acciones futuras a partir de observaciones visuales y del estado articular. La entrada visual son dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo a 192 x 336 píxeles; el estado y la acción son vectores de 27 dimensiones (7 articulaciones del brazo derecho + 20 de la mano derecha), expresados como objetivos articulares absolutos. Las observaciones se normalizan con media y desviación estándar calculadas sobre el conjunto de entrenamiento.

El entrenamiento usó AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 43 y 80 000 pasos, con un checkpoint cada 10 000 pasos, sobre una NVIDIA B200. El conjunto de datos `posco_r2s_v7_d0m_m45_square_joint27` corresponde a la variante D0M: D0 con la velocidad de movimiento de D1 (piezas móviles de D0 con el timing de D1, esperas de D0 conservadas y retenciones de D1 eliminadas), sobre 45 layouts reales. El simulador es un modelo real2sim de MuJoCo con la pantalla derecha como pared de colisión y un saggar de 400 g.

## Capacidades

- Control visuomotor de un solo cometido: colocar el saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Predicción de chunks de acción de 30 pasos con objetivos articulares absolutos de 27 dimensiones.
- Fusión de dos vistas (cabeza y muñeca derecha) renderizadas en MuJoCo.
- Ejecución en un entorno real2sim con restricciones de colisión (pantalla derecha como pared).
- No soporta tool calling, agentes, razonamiento multi-paso, ni capacidades multilingües.
- No dispone de modo de razonamiento ni de percepción de audio.

## Casos de uso

- Automatización de una celda de manipulación concreta: el checkpoint ejecuta la secuencia de agarre y colocación del saggar sobre la bandeja derecha en el simulador POSCO, sirviendo como política de referencia para comparar variantes de la escalera de datos.
- Evaluación de currículos de datos sintéticos: permite medir el efecto de la variante D0M (velocidad de D1, esperas de D0, retenciones eliminadas) frente a otras variantes de la escalera v7 sobre los mismos 45 layouts.
- Estudio de transferencia real2sim: al entrenarse sobre un modelo MuJoCo con la pantalla derecha como pared de colisión, es útil para analizar la brecha entre simulación y robot físico antes de desplegar en hardware.
- Generación de datos de imitación para políticas de manipulación bimanual o de una sola mano: el chunk de 30 acciones y la representación joint27 sirven como formato de referencia para nuevos conjuntos de datos.
- Validación de infraestructura de entrenamiento LeRobot: el checkpoint y el script `posco_act_task_train.py` permiten reproducir el pipeline (AdamW 5e-5, batch 32, 80 000 pasos) y verificar el rendimiento de una B200 en cargas ACT.
- Análisis de sensibilidad a la resolución de entrada: con imágenes de 192 x 336 y dos cámaras, es un caso de estudio para medir el impacto de la resolución y del número de vistas en tareas de precisión con objetos de 400 g.
- Benchmark interno de checkpoints intermedios: al guardarse un checkpoint cada 10 000 pasos, se pueden comparar curvas de éxito entre los pasos 10k, 20k, ..., 80k sobre los 45 layouts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,4 GB, lo que sugiere un modelo pequeño que cabe holgadamente en GPU de consumo, pero no se publica el desglose de memoria.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200.
- GPU de consumo: no se confirma compatibilidad, aunque el tamaño del checkpoint (0,4 GB) es compatible con GPUs de consumo medias.
- Opciones de despliegue: inferencia en PyTorch con LeRobot 0.4.4; no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el chunk de 30 pasos condiciona la frecuencia de control efectiva, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0m-m45-square-joint27-s43-80k | no disponible | chunk 30 | Colocación de saggar (POSCO v7) | no disponible | Hugging Face, 0 descargas |
| ACT (LeRobot 0.4.4) genérico | no disponible | chunk configurable | Imitación visuomotora | no disponible | Repositorio LeRobot |
| Otras variantes de la escalera POSCO v7 | no disponible | chunk 30 | Misma tarea, distinto currículo de datos | no disponible | No verificadas en la información disponible |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada, por lo que la comparativa se limita a configuración y disponibilidad.

## Limitaciones y advertencias

- Política de un solo cometido: no generaliza a otras tareas, objetos ni disposiciones fuera de los 45 layouts de entrenamiento.
- Entrenada sobre renderizados de MuJoCo (real2sim); el rendimiento en el robot físico no está documentado y puede degradarse por la brecha sim-real.
- Depende de la configuración exacta de cámaras (cabeza y muñeca derecha a 192 x 336) y del espacio joint27; cambiar la resolución, el número de vistas o el orden de articulaciones invalida el checkpoint.
- El modelo asume la pantalla derecha como pared de colisión y un saggar de 400 g; variaciones de masa o de geometría no están cubiertas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Sin métricas publicadas de éxito, latencia ni robustez; no apta para producción sin evaluación propia.
- Riesgo de sobreajuste a los 45 layouts y a la variante D0M concreta, dado que no se reportan resultados de validación.
- El repositorio tiene 0 descargas y 0 likes, y no incluye pipeline declarado; el soporte y la reproducibilidad no están garantizados.

## Enlaces

- [Hugging Face: learner1119/act-posco-r2s-v7-d0m-m45-square-joint27-s43-80k](https://huggingface.co/learner1119/act-posco-r2s-v7-d0m-m45-square-joint27-s43-80k)
