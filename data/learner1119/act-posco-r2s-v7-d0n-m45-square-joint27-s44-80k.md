# learner1119/act-posco-r2s-v7-d0n-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d0n-m45-square-joint27-s44-80k` es un checkpoint de política robótica de un solo cometido entrenado con la arquitectura ACT (Action Chunking Transformer) en el entorno LeRobot 0.4.4. Lo publica el usuario `learner1119` como parte de la escalera de datos "POSCO v7" y resuelve una tarea concreta de manipulación: colocar un saggar cuadrado (400 g) en la bandeja derecha con el brazo y la mano derechos.

El modelo consume observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y emite objetivos absolutos de 27 articulaciones (7 del brazo derecho más 20 de la mano derecha). El dataset de entrenamiento, `posco_r2s_v7_d0n_m45_square_joint27`, combina 45 layouts reales con un modelo real2sim de MuJoCo en el que la pantalla derecha actúa como muro de colisión.

Es relevante como ejemplo de política de imitación de escala pequeña y propósito único, reproducible y con pesos autocontenidos (estadísticas de normalización incluidas en el propio `model.pt`), entrenada durante 80 000 pasos en una NVIDIA B200. No es un modelo de lenguaje: no tiene contexto textual, licencia declarada ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4, chunk de 30 pasos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; horizonte de chunk de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |

Otras especificaciones declaradas: resolución de imagen 192 x 336, normalización mean/std, optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 44, 80 000 pasos de entrenamiento con checkpoint cada 10 000, entrenado en una NVIDIA B200. Tamaño del repositorio: 1,2 GB.

## Arquitectura y entrenamiento

ACT es un transformer de chunking de acciones: en lugar de predecir una acción por paso, predice un bloque de 30 acciones futuras a partir de las observaciones actuales, lo que reduce el error de acumulación típico de las políticas de imitación por comportamiento clonado. La entrada son dos vistas de cámara (cabeza y muñeca derecha, render MuJoCo) a 192 x 336 píxeles; la salida es un vector de 27 articulaciones con objetivos absolutos (7 del brazo derecho y 20 de la mano derecha).

El entrenamiento se realizó sobre el conjunto `posco_r2s_v7_d0n_m45_square_joint27`. La variante D0N es D0 con todas las esperas eliminadas (inicio, cierre y apertura de mano, uniones y final): los ticks en movimiento conservan la velocidad de D0, las esperas se recorren a la velocidad de sus vecinos en movimiento, sin retención en el cierre y sin ticks de D1. Se usaron los 45 layouts reales que conservaron las siete variantes de la escalera. El modelo real2sim de MuJoCo modela la pantalla derecha como muro de colisión y asigna al saggar una masa de 400 g. El script de entrenamiento citado es `posco_act_task_train.py`. No se documenta uso de RLHF, DPO ni refuerzo; es comportamiento clonado supervisado.

## Capacidades

- Ejecución de una única tarea de manipulación: llevar el saggar cuadrado a la bandeja derecha con el brazo y la mano derechos.
- Política de imitación con salida de chunk de 30 pasos y objetivos articulares absolutos en espacio de 27 articulaciones.
- Percepción visual desde dos cámaras (cabeza y muñeca derecha) con resolución 192 x 336.
- Inferencia en simulación MuJoCo (real2sim) con la pantalla derecha como obstáculo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento, visión general, audio ni generación de texto.

## Casos de uso

- Validación de pipelines real2sim: ejecutar la política en el modelo MuJoCo con el saggar de 400 g y la pantalla derecha como muro para medir la tasa de éxito antes de transferir a hardware.
- Línea base en la escalera de datos POSCO v7: comparar el checkpoint de 80 000 pasos con los checkpoints intermedios (cada 10 000) para estudiar la curva de aprendizaje con los 45 layouts comunes.
- Estudio de ablación de esperas (D0 frente a D0N): evaluar si eliminar las esperas del dataset mejora la suavidad y la velocidad de la política en la misma tarea.
- Referencia reproducible de ACT en LeRobot 0.4.4: servir como ejemplo de configuración (chunk 30, AdamW 5e-5, batch 32, 192 x 336) para replicar el entrenamiento en otros objetos o bandejas.
- Evaluación de robustez a layout: probar la política en layouts no vistos dentro del mismo entorno simulado para cuantificar la generalización posicional del brazo derecho.
- Integración en bucle de control robótico: cargar `model.pt` (pesos y estadísticas incluidas) en un entorno LeRobot y ejecutar la política a la frecuencia de control del simulador para tareas de pick-and-place de un solo objeto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,2 GB, por lo que la inferencia en precisión nativa cabe con holgura en GPUs consumer de 8 GB o más.
- GPU de entrenamiento declarada: una NVIDIA B200 para 80 000 pasos.
- GPU recomendadas para inferencia: cualquier GPU con al menos 4-8 GB de VRAM; no se documentan requisitos mínimos.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4070 y RTX 4090, aunque el autor no lo confirma.
- Opciones de despliegue: LeRobot 0.4.4 (formato nativo `model.pt`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0n-m45-square-joint27-s44-80k | ACT (LeRobot 0.4.4), política de un cometido | no disponible | no aplica (chunk 30) | no disponible | Hugging Face, repo de 1,2 GB |
| Otros checkpoints ACT de la escalera POSCO v7 | ACT, misma tarea y dataset | no disponible | no aplica | no disponible | no disponible en la información proporcionada |
| Políticas ACT genéricas de LeRobot | ACT | no disponible | no aplica | no disponible | no disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento, parámetros ni licencia de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Política de un solo cometido: no generaliza a otras tareas, objetos ni brazos; el espacio de acción está fijado a 27 articulaciones del lado derecho.
- Entrenada en simulación (real2sim MuJoCo); el rendimiento en hardware real no está documentado y puede degradarse por diferencias de dinámica, fricción o calibración.
- Depende de dos cámaras concretas (cabeza y muñeca derecha) a 192 x 336; cambios de montaje o resolución invalidan la política.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de éxito ni de robustez.
- Dataset reducido a 45 layouts reales; la variabilidad posicional cubierta es limitada.
- Riesgo de sobreajuste a la configuración del simulador (pantalla derecha como muro, saggar de 400 g); cambios en masa o colisiones alteran el comportamiento.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural ni razonamiento simbólico.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0n-m45-square-joint27-s44-80k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
