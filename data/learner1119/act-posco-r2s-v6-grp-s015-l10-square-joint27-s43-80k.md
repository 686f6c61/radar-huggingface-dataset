# learner1119/act-posco-r2s-v6-grp-s015-l10-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v6-grp-s015-l10-square-joint27-s43-80k` es un checkpoint de política robótica basada en la arquitectura ACT (Action Chunking with Transformers) de LeRobot 0.4.4, publicado por el usuario `learner1119`. No es un modelo de lenguaje: es una política de imitación entrenada para una única tarea de manipulación en un entorno MuJoCo simulado, concretamente colocar el saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha, dentro del conjunto de tareas POSCO v6.

El modelo consume observaciones de dos cámaras (cabeza y muñeca operativa, renders de MuJoCo) y un estado articular de 27 dimensiones, y predice objetivos articulares absolutos en formato `joint27` (7 articulaciones del brazo operativo más 20 de la mano) con un horizonte de chunk de 30 pasos. Se entrenó con 80 000 pasos de optimización (AdamW, learning rate 5e-5, batch 32, semilla 43) sobre una NVIDIA B200, con checkpoints cada 10 000 pasos.

Su relevancia es acotada: sirve como referencia reproducible de una política de imitación de una sola tarea con datos aumentados mediante perturbaciones gaussianas de trayectoria, no como modelo de propósito general. La información pública es mínima (sin licencia, idiomas, pipeline ni métricas declaradas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de chunk de 30 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de política robótica, sin entrada/salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice una secuencia (chunk) de acciones futuras a partir de observaciones visuales y propioceptivas, con normalización media/desviación estándar. En este caso el espacio de estado y acción es `joint27`: 7 articulaciones del brazo operativo y 20 de la mano, con objetivos articulares absolutos. Las entradas visuales son dos cámaras renderizadas en MuJoCo (cabeza y muñeca operativa) a resolución 192 x 336.

Los datos provienen de `MP_MuJoCo_GRP v6`: episodios de MP v6 ejecutados con una banda de trayectoria gaussiana aleatoria alrededor de la trayectoria planificada (sigma 0.15 rad, escala de longitud 1.0 s, con banda lejana y banda cercana al agarre), etiquetados con el comando ejecutado. Se usan los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`) y los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`), reservando 10 layouts reales por tarea como conjunto de evaluación. El entrenamiento se realizó con AdamW a 5e-5, batch 32, semilla 43, 80 000 pasos y checkpoints cada 10 000, en una NVIDIA B200.

## Capacidades

- Política de imitación de una sola tarea: colocar el saggar cuadrado con brazo y mano derechos sobre la bandeja derecha.
- Entrada multimodal: dos cámaras (cabeza y muñeca) más estado articular de 27 dimensiones.
- Salida de acciones: chunk de 30 pasos de objetivos articulares absolutos en `joint27`.
- Ejecución en simulación MuJoCo; no se declara transferencia a hardware real.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de entradas de audio o texto.

## Casos de uso

- Evaluación de políticas de imitación en simulación: usar el checkpoint para reproducir la tarea del saggar cuadrado en MuJoCo y comparar con los 10 layouts reales reservados por tarea.
- Estudio de aumento de datos por perturbación de trayectoria: analizar el efecto de la banda gaussiana (sigma 0.15 rad, escala 1.0 s) frente a entrenar solo con trayectorias planificadas.
- Línea base para experimentos de chunking: comparar horizontes de chunk (aquí 30) y su impacto en estabilidad y tasa de éxito en tareas de manipulación.
- Integración en pipelines de LeRobot: cargar `checkpoint-<step>/model.pt` con LeRobot 0.4.4 para entrenamiento o evaluación adicional con los mismos layouts v6.
- Depuración de representaciones visuales: evaluar el uso conjunto de cámara de cabeza y de muñeca en tareas de agarre y colocación con mano de 20 articulaciones.
- Benchmark interno de simulación a realidad: servir como política de referencia simulada antes de intentar transferencia a un brazo y mano reales con la misma parametrización `joint27`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no declara tasas de éxito, errores de posición ni métricas de evaluación sobre los 10 layouts reales reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publica el número de parámetros ni el tamaño del checkpoint).
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200.
- Cabe en GPU de consumo: no disponible; ACT con imágenes de 192 x 336 y chunk 30 suele ser ligero, pero no hay datos publicados para confirmarlo.
- Opciones de despliegue: LeRobot 0.4.4 cargando `checkpoint-<step>/model.pt`; no se declaran exportaciones a GGUF, ONNX ni otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma tarea ni de la misma familia POSCO v6 en la información disponible.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno simulado (MuJoCo); no generaliza a otras tareas ni a hardware real sin validación adicional.
- Licencia no declarada: no se puede asumir uso comercial ni redistribución.
- Sin métricas publicadas: no hay evidencia declarada de tasa de éxito ni de robustez fuera de los layouts de entrenamiento.
- Dependencia de los layouts v6 y de los renders de MuJoCo; cambios en cámaras, resolución (192 x 336) o parametrización `joint27` invalidan la política.
- Riesgo de sobreajuste a los layouts compartidos: solo 10 layouts reales por tarea quedan fuera del entrenamiento.
- El checkpoint incluye estadísticas de normalización; usar pesos sin esas estadísticas produce acciones incorrectas.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto, código o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-grp-s015-l10-square-joint27-s43-80k
- LeRobot (framework): no disponible en la información proporcionada
- Paper de ACT: no disponible en la información proporcionada
- Repositorio o demo del autor: no disponible en la información proporcionada
