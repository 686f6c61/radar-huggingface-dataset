# alexhegit/microduck-sprint-race-straight-rocm

## Resumen

Microduck-sprint-race-straight-rocm es una política de control para un robot caminante cuadrúpedo (Microduck) desarrollada por el usuario alexhegit y publicada bajo licencia Apache 2.0. No se trata de un modelo de lenguaje, sino de un controlador neuronal entrenado con PPO (Proximal Policy Optimization) sobre el simulador MuJoCo mediante el framework microduck_rl_unilab, y exportado en formato ONNX para su despliegue. Su tarea concreta es competir en el evento `sprint-2m` de la Microduck Arena, una competición de robótica donde el robot debe recorrer una distancia en línea recta lo más rápido posible.

El modelo recibe 61 observaciones del entorno y emite 14 objetivos de posición articular a una frecuencia de control de 50 Hz. La variante publicada ha sido entrenada en una GPU AMD con ROCm y aplica un remapeo de la distribución de velocidades de entrenamiento (de Arena 0.20-1.20 a 2.2-3.0), lo que sugiere una política especializada en el tramo de sprint de la competición. Según la model card, la política completó 5 de 5 intentos con un tiempo local de 1,384 segundos.

Por su naturaleza, es un artefacto de investigación en robótica con aprendizaje por refuerzo, no un modelo generativo. Su relevancia radica en ser un ejemplo reproducible de entrenamiento de políticas de locomoción en hardware AMD (ROCm) y de su empaquetado en ONNX para inferencia de baja latencia en el bucle de control del robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (entrenada con PPO); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 valores por paso |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política se entrena con PPO sobre MuJoCo usando el repositorio microduck_rl_unilab, un framework de aprendizaje por refuerzo para el robot Microduck. La entrada es un vector de 61 observaciones y la salida son 14 objetivos de posición articular, ejecutados a 50 Hz, lo que corresponde a un bucle de control típico de locomoción cuadrúpeda. El entrenamiento se realizó en una GPU AMD con ROCm, lo que constituye el rasgo diferenciador de esta variante frente a otras políticas del mismo autor.

La model card indica un remapeo de la distribución de velocidades de entrenamiento: los valores de Arena 0.20-1.20 se reasignaron al rango 2.2-3.0. Este ajuste de dominio sugiere un fine-tuning o reentrenamiento orientado a forzar velocidades de sprint más altas en el evento `sprint-2m`. No se detalla el número de pasos de entrenamiento, la composición del dataset de rollouts ni si se aplicaron técnicas adicionales de regularización o curriculum learning.

## Capacidades

- Control de locomoción cuadrúpeda en línea recta a alta velocidad (evento sprint-2m).
- Inferencia en tiempo real a 50 Hz con 61 entradas y 14 salidas articulares.
- Despliegue mediante ONNX, lo que permite ejecución en runtimes ligeros y potencialmente en hardware embebido.
- Entrenamiento y ejecución compatibles con el stack AMD ROCm.
- Integración con el ecosistema Microduck Arena y el framework microduck_rl_unilab.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Competición en Microduck Arena: la política está diseñada específicamente para el evento `sprint-2m`, donde se evalúa el tiempo de recorrido en línea recta; su remapeo de velocidades a 2.2-3.0 apunta a maximizar la velocidad en ese tramo.
- Investigación en aprendizaje por refuerzo para robótica: sirve como referencia reproducible de un pipeline PPO sobre MuJoCo entrenado en ROCm, útil para comparar curvas de aprendizaje y estrategias de recompensa.
- Validación de despliegue ONNX en robots reales o simulados: el formato ONNX permite probar la política en distintos runtimes y medir latencia de inferencia en el bucle de control a 50 Hz.
- Benchmarking de hardware AMD para RL: al haberse entrenado en ROCm, permite evaluar el rendimiento de GPUs AMD en cargas de entrenamiento de políticas de locomoción.
- Docencia y prototipado en robótica cuadrúpeda: el modelo y su framework asociado ofrecen un caso completo de observaciones, acciones y frecuencia de control para cursos de RL aplicado.
- Base para fine-tuning en otras tareas de locomoción: la política puede servir como inicialización para tareas como giros, escalada o adaptación a terrenos irregulares dentro del mismo simulador.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo local en sprint-2m | 1,384 s |
| Tasa de exito | 5/5 intentos |
| Frecuencia de control | 50 Hz |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política pequeña en ONNX (repo de 0,0 GB), la huella es mínima y probablemente inferior a 1 GB.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una GPU AMD con ROCm. Para inferencia, cualquier GPU o CPU con runtime ONNX es suficiente.
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el reducido tamaño del artefacto y el bajo número de entradas y salidas.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con posible integración en el bucle de control del robot; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican.
- Latencia y throughput estimados: no disponibles; la política debe ejecutarse a 50 Hz, es decir, con un presupuesto de 20 ms por paso de control.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas comparables en la documentación proporcionada. El propio autor publica otras variantes de Microduck (por ejemplo, la variante sin sufijo ROCm), pero no se detallan sus especificaciones en esta ficha. Comparativa: no disponible.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada y remapeada para el evento `sprint-2m` en línea recta; su comportamiento fuera de ese dominio (giros, terrenos irregulares, perturbaciones) no está validado.
- Dependencia del simulador: el rendimiento reportado (1,384 s, 5/5) es local y en simulación; la transferencia al robot físico (sim-to-real) no está documentada.
- Sin datos de arquitectura ni parámetros: la model card no detalla la red neuronal, lo que dificulta la auditoría y la reproducibilidad completa.
- Sin información sobre sesgos: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero no se documentan sesgos de política (por ejemplo, dependencia de condiciones iniciales).
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Ausencia de métricas de robustez: no se reportan evaluaciones ante ruido en observaciones, latencia variable o fallos de actuadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/microduck-sprint-race-straight-rocm
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Framework de entrenamiento microduck_rl_unilab: https://github.com/rocPAI-Forge/microduck_rl_unilab
