# GinDuck/microduck-roller-sprint-2m-roller-2-zc

## Resumen

`microduck-roller-sprint-2m-roller-2-zc` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje ni un sistema multimodal: es un checkpoint de política continua que convierte observaciones de 61 dimensiones en 14 acciones de control motor a 50 Hz, pensado para ejecutarse sobre el robot equipado con ruedas (rollers). Lo publica el usuario GinDuck como parte de su segunda tanda de experimentos ("roller run"), en la que ajustó la receta de entrenamiento priorizando la velocidad.

La relevancia del artefacto es acotada pero concreta: se trata de una política perpetua (se ejecuta de forma continua hasta que se le indique lo contrario) que, según el autor, se mantuvo sobre sus ruedas y cruzó la línea de meta en las cinco pruebas realizadas. Se distribuye en formato ONNX con el normalizador de observaciones embebido en el propio grafo, lo que simplifica el despliegue en el daemon del robot mediante `robotctl`. No hay información sobre licencia, idiomas ni rendimiento comparativo con otras políticas.

El checkpoint corresponde a la iteración 1750 de un entrenamiento con 2048 entornos paralelos, semilla 1, sobre la base `mjlab-microduck 0.1.0`. Al ser un artefacto de robótica y no un modelo generativo, muchas de las categorías habituales de esta ficha (contexto, cuantización, benchmarks de lenguaje) no aplican y se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (no se especifica la topología de red; empaquetada como grafo ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política reactiva; ventana de observación de 61 dimensiones por paso) |
| Tipos de cuantización | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con aprendizaje por refuerzo en simulación, presumiblemente con el stack mjlab (basado en MuJoCo) sobre la base `mjlab-microduck 0.1.0`. La tarea se identifica como `Mjlab-RollerSprint2m-MicroDuck`, dentro del repositorio `pollen-robotics/microduck-challenges`, rama `race-2`, commit `b44f7ffc9`. La política mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, y opera sobre el robot con ruedas. El normalizador de observaciones está integrado en el propio `policy.onnx`, de modo que la entrada debe ser la observación en bruto.

El entrenamiento se lanzó el 2 de noviembre de 2026 con 2048 entornos paralelos, un máximo de 6000 iteraciones y semilla 1, y el checkpoint publicado corresponde a la iteración 1750. El autor advierte explícitamente que el proceso no es reproducible bit a bit entre máquinas: repetir el comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no idéntica. No se documentan detalles sobre la composición del dataset (generado por el simulador), ni sobre técnicas de RLHF/DPO, ni innovaciones como decodificación especulativa, que no aplican a este tipo de artefacto.

## Capacidades

- Control locomotor continuo del microduck sobre ruedas: genera 14 acciones motoras a 50 Hz a partir de 61 observaciones.
- Política perpetua: se ejecuta de forma indefinida hasta que se le indique lo contrario, sin horizonte de episodio fijo.
- Estabilidad sobre ruedas: según el autor, se mantiene sobre sus ruedas y completó la línea de meta en las cinco pruebas realizadas.
- Despliegue directo en robot mediante `robotctl policy load <slot> <repo>`.
- Normalización de observaciones embebida: acepta observaciones en bruto sin preprocesado externo.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento (no es un modelo de lenguaje).

## Casos de uso

- Carreras y competiciones de robots: la política está entrenada específicamente para una tarea de sprint sobre ruedas y puede cargarse en un slot del daemon para competir en las pruebas de la Arena de QuackPack.
- Demostración de locomoción con ruedas en microduck: útil para validar la mecánica del robot y el pipeline de simulación a realidad en talleres y docencia.
- Pruebas de integración del daemon `robotctl`: sirve como política de referencia para verificar la carga de manifiestos schema 2 y la ejecución de políticas perpetuas.
- Benchmark interno de recetas de entrenamiento: al proceder de una "segunda tanda" con receta ajustada para velocidad, permite comparar contra otros checkpoints del mismo autor en la misma tarea.
- Base para fine-tuning o continuación de entrenamiento: el repositorio `microduck-challenges` y el comando de reproducción permiten reentrenar con otras semillas o hiperparámetros y comparar políticas.
- Investigación en RL aplicado a robótica de bajo coste: ejemplo reproducible de entrenamiento con 2048 entornos paralelos en MuJoCo/mjlab sobre hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es cualitativo y aportado por el autor: la política se mantuvo sobre sus ruedas y cruzó la línea de meta en las cinco pruebas realizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política de 61 entradas y 14 salidas empaquetada en ONNX, la huella es mínima y probablemente ejecutable en CPU.
- GPU recomendadas: no se especifican; para el entrenamiento se usó un stack con 2048 entornos paralelos, lo que requiere una GPU de gama alta (no se detalla el modelo).
- ¿Cabe en GPU de consumo? No hay datos oficiales, pero por el tamaño del artefacto (repo de 0.0 GB) es plausible que sí; no confirmado.
- Opciones de despliegue: ONNX Runtime a través del daemon microduck (`robotctl`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles; la política opera a 50 Hz por requisito de control del robot.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas microduck comparables ni datos de rendimiento que permitan una comparación cuantitativa. Como referencia cualitativa, el propio autor menciona una primera tanda de experimentos ("roller run") previa a esta segunda, pero no se aportan métricas de ninguna de las dos.

## Limitaciones y advertencias

- Licencia no especificada: no puede asumirse permiso para uso comercial ni redistribución; conviene contactar con el autor antes de reutilizarlo.
- Entrenado exclusivamente para la tarea `Mjlab-RollerSprint2m-MicroDuck` sobre microduck con ruedas; no es transferible a otras morfologías o tareas sin reentrenamiento.
- La validación es limitada: cinco pruebas del propio autor, sin métricas publicadas de éxito, velocidad o robustez ante perturbaciones.
- No reproducible bit a bit: reentrenar con la misma semilla produce pesos distintos, lo que complica la auditoría exacta del artefacto.
- Sin información sobre el dominio de observaciones, ruido del simulador ni brecha simulación-realidad (sim-to-real), lo que supone un riesgo en despliegues fuera del entorno previsto.
- No es un modelo de lenguaje: no debe evaluarse con métricas de MMLU, HumanEval o GSM8K, ni usarse para tareas de texto.
- El enlace de la model card a un sitio externo (QuackPack) es promocional y no constituye documentación técnica del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-zc
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas (`docs/policy-manifest.md` en el repositorio del daemon): no disponible como enlace directo en la información proporcionada
- Enlace externo citado en la model card (QuackPack): https://www.imundo.ch/quackpack/
