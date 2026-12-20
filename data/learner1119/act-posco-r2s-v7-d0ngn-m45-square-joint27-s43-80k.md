# learner1119/act-posco-r2s-v7-d0ngn-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d0ngn-m45-square-joint27-s43-80k` es una política robótica de una sola tarea entrenada con ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4. El modelo aprende a trasladar un saggar cuadrado (400 g) hasta la bandeja derecha usando el brazo y la mano derechos, con control a nivel de articulaciones (`joint27`: 7 articulaciones del brazo + 20 de la mano) y objetivos absolutos.

El autor (`learner1119`) lo entrena sobre el conjunto de datos `posco_r2s_v7_d0ngn_m45_square_joint27`, que combina 45 configuraciones reales de escena con un modelo real2sim de MuJoCo (incluyendo la pantalla derecha como pared de colisión) y 6 excursiones de hasta 0.075 rad etiquetadas al estilo DART. Las entradas son dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) a 192×336 píxeles.

Es relevante como ejemplo de flujo de entrenamiento reproducible en robótica: checkpoint cada 10.000 pasos hasta 80.000, semilla fija (43), normalización media/desviación y pesos más estadísticas empaquetados en `checkpoint-<step>/model.pt`. No es un modelo de lenguaje ni tiene capacidades de texto, visión general o tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de horizonte de chunk de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos + estadísticas) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación basada en transformers que predice "chunks" de acciones futuras en lugar de una sola acción por paso. En esta ficha el chunk es de 30 pasos, con normalización media/desviación sobre estado y acción, y objetivos absolutos de 27 articulaciones (7 del brazo derecho + 20 de la mano derecha). Las observaciones son dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución 192×336.

El entrenamiento usa AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 43 y 80.000 pasos con un checkpoint cada 10.000, ejecutado en una NVIDIA B200. Los datos provienen de la escalera POSCO v7: 45 layouts reales, un modelo real2sim de MuJoCo con el saggar de 400 g y la pantalla derecha como pared de colisión, más 6 excursiones de hasta 0.075 rad (ninguna a menos de 0.5 s de cerrar o abrir) con etiqueta que vuelve a la trayectoria D0NG (estilo DART). El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Control robótico de una sola tarea: colocar un saggar cuadrado en la bandeja derecha con brazo y mano derechos.
- Predicción de chunks de 30 acciones con objetivos absolutos de 27 articulaciones.
- Entrada multimodal limitada a dos cámaras renderizadas (cabeza y muñeca derecha) a 192×336.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades de generación de texto, código, matemáticas ni multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Automatización de manipulación en línea de producción: el modelo ejecuta la secuencia completa de agarre, traslado y colocación del saggar en la bandeja derecha, adecuado porque está entrenado específicamente sobre esa tarea y esos 45 layouts.
- Simulación y validación real2sim: al haberse entrenado con renders de MuJoCo que incluyen la pantalla derecha como pared de colisión, sirve para evaluar la política en simulación antes de desplegarla en el robot físico.
- Generación de datos sintéticos y aumento de dataset: las excursiones etiquetadas estilo DART permiten estudiar la robustez de la política ante desviaciones de hasta 0.075 rad en las articulaciones.
- Investigación en imitación con ACT: sirve como referencia reproducible (semilla 43, 80.000 pasos, checkpoints cada 10.000) para comparar configuraciones de chunk, normalización o resolución de imagen.
- Control de manos robóticas de 20 articulaciones: el espacio de acción `joint27` cubre 7 articulaciones de brazo más 20 de mano, útil para evaluar políticas de mano diestra en tareas de agarre de objetos de 400 g.
- Benchmark interno de la escalera POSCO: el modelo corresponde a un nivel concreto (D0NGN, 45 layouts) de la escalera v7, por lo que permite medir la ganancia de añadir datos de excursión y layouts reales frente a niveles inferiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0.4 GB, lo que sugiere pesos pequeños, pero no se detalla el tamaño del modelo ni el pico de memoria).
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot 0.4.4 con PyTorch (`checkpoint-<step>/model.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, ACT es la arquitectura base de LeRobot 0.4.4, pero no se han facilitado métricas ni fichas de alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0ngn-m45-square-joint27-s43-80k | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas, objetos ni configuraciones fuera de los 45 layouts de entrenamiento.
- Entrenado sobre renders de MuJoCo con un modelo real2sim concreto (saggar de 400 g, pantalla derecha como pared); la transferencia a un robot físico no está documentada en la información disponible.
- Sin licencia declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin idiomas ni pipeline declarados; no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- No hay resultados de benchmarks ni métricas de éxito publicadas, por lo que no se puede verificar el rendimiento real de la política.
- El checkpoint seleccionado (80.000 pasos, semilla 43) es una configuración concreta; el comportamiento de otros checkpoints de la misma ejecución no está descrito.
- Riesgo de sobreajuste a los 45 layouts y a las condiciones de iluminación, cámara y colisión del simulador.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngn-m45-square-joint27-s43-80k
- Script de entrenamiento citado en la model card: `posco_act_task_train.py` (no se proporciona URL)
- LeRobot 0.4.4: no se proporciona enlace en la información disponible
- Paper de ACT: no se proporciona enlace en la información disponible
