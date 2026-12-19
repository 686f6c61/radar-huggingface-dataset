# learner1119/dp-posco-r2s-v7-d4-m45-square-joint27-100k

## Resumen

`dp-posco-r2s-v7-d4-m45-square-joint27-100k` es una política de difusión (Diffusion Policy) entrenada con LeRobot 0.4.4 por el usuario `learner1119`. No es un modelo de lenguaje, sino un modelo de control robótico de una sola tarea: depositar una vasija (saggar) cuadrada en la bandeja derecha manipulándola con el brazo y la mano derechos. El repositorio ocupa 1,1 GB y contiene pesos y estadísticas de normalización en formato `model.pt` por cada checkpoint.

El modelo forma parte de la "escalera de datos" POSCO v7 y se entrenó sobre el conjunto `posco_r2s_v7_d4_m45_square_joint27`, que combina 45 disposiciones reales de la escena y una demostración de teleoperación reajustada al nuevo layout, renderizada en MuJoCo con un modelo real2sim. Las observaciones son dos cámaras (cabeza y muñeca derecha) a resolución 192 x 336, y las acciones son objetivos absolutos de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha).

Su relevancia es acotada: se trata de un experimento de investigación reproducible sobre aprendizaje por imitación en robótica manipulativa, con 100.000 pasos de entrenamiento en una NVIDIA B200, sin métricas publicadas ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4), horizonte de predicción 32 pasos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; 2 observaciones por paso) |
| Tipos de cuantizacion | no disponible (checkpoints en `model.pt`, sin versiones GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de control robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy, es decir, un modelo generativo que predice secuencias de acciones denoising a partir de observaciones visuales y de estado. Según la model card, el modelo consume 2 observaciones (cámaras de cabeza y muñeca derecha, renderizadas en MuJoCo), con un horizonte de 32 pasos, estado y acción escalados a [-1, 1] y entrada de imagen de 192 x 336 píxeles. El espacio de acción es `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, expresadas como objetivos articulares absolutos.

El entrenamiento empleó AdamW con tasa de aprendizaje 1e-4 y scheduler coseno, batch de 32, semilla 42 y 100.000 pasos, con un checkpoint cada 50.000 pasos, sobre una única NVIDIA B200. Los datos provienen del conjunto `posco_r2s_v7_d4_m45_square_joint27`: 45 disposiciones reales que sobrevivieron a los siete conjuntos de la escalera v7, más una demostración de teleoperación (leave-one-out) reajustada al nuevo layout. El modelo real2sim de MuJoCo modela la pantalla derecha como pared de colisión y asigna 400 g al saggar. No se documentan fases de RLHF, DPO ni ajuste por refuerzo.

## Capacidades

- Control robótico de una única tarea: colocar el saggar cuadrado en la bandeja derecha con brazo y mano derechos.
- Generación de trayectorias de acción de 32 pasos en el espacio articular `joint27` (objetivos absolutos).
- Fusión de dos vistas (cámara de cabeza y de muñeca derecha) con estado propioceptivo.
- Ejecución en simulación MuJoCo con modelo real2sim (pared de colisión en la pantalla derecha, saggar de 400 g).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni visión general: es una política específica de tarea.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como referencia reproducible (semilla 42, hiperparámetros y dataset documentados) para comparar variantes de Diffusion Policy en una tarea de manipulación concreta.
- Evaluación de escaleras de datos (data ladders): el nombre del dataset indica que el modelo forma parte de una serie de experimentos sobre cuántos datos y qué disposiciones bastan para generalizar; se usaría para medir el efecto de D4 y de las 45 disposiciones retenidas.
- Validación de pipelines real2sim: al entrenarse sobre renderizados de MuJoCo con colisiones y masas explícitas, es útil para comprobar la fidelidad del gemelo digital antes de transferir a hardware real.
- Benchmark interno de robótica de manipulación: con checkpoints en 50.000 y 100.000 pasos, permite estudiar la curva de convergencia y el sobreajuste en una tarea de una sola etapa.
- Base para ajuste fino con nuevas disposiciones: al ser una política pequeña de una tarea, se puede reentrenar con datos adicionales de teleoperación para ampliar la cobertura de layouts.
- Docencia y prototipado con LeRobot: el formato `model.pt` con estadísticas de normalización integradas facilita cargar el modelo en LeRobot 0.4.4 para demostraciones de políticas de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,1 GB, lo que da un orden de magnitud del tamaño de los checkpoints, pero no se detalla el consumo en inferencia.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200 durante 100.000 pasos.
- GPU de consumo: no disponible; no se indica si la política cabe en tarjetas como RTX 4090 o similares.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas) y simulación en MuJoCo con el modelo real2sim descrito. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables ni métricas que permitan establecer una comparación con otras Diffusion Policy, ACT, pi0 u otras arquitecturas de control robótico.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo objeto (saggar cuadrado de 400 g): no generaliza a otras tareas, objetos ni configuraciones de brazo.
- Entrenado sobre renderizados de MuJoCo, no sobre imágenes reales; el rendimiento en hardware físico no está documentado.
- Sin métricas de éxito ni evaluación publicada: no hay evidencia cuantitativa de fiabilidad en producción.
- Licencia no declarada: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sin información sobre sesgos, alucinación o cobertura lingüística porque no es un modelo de lenguaje; esos riesgos no aplican, pero sí el riesgo de fallo de agarre o colisión en entornos no modelados.
- El dataset depende de 45 disposiciones concretas; layouts fuera de esa distribución pueden degradar el comportamiento.
- Los pesos están en `model.pt` (PyTorch) y requieren LeRobot 0.4.4; no hay formatos alternativos ni cuantizaciones publicadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d4-m45-square-joint27-100k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
