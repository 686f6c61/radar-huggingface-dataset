# GinDuck/microduck-duck-rock

## Resumen

duck-rock es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No se trata de un modelo de lenguaje, sino de un controlador neuronal que genera de forma continua patrones de marcha a partir de observaciones proprioceptivas del robot. El autor, GinDuck, lo publica como una política "perpetua" que se ejecuta indefinidamente hasta que se le indique lo contrario, pensada para cargarse en una ranura de política del daemon robotctl del microduck.

La política consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, lo que la sitúa en el ámbito del control de locomoción de bajo nivel para robótica de patas. El modelo se distribuye en formato ONNX con el normalizador de observaciones integrado, de modo que el robot puede alimentar observaciones en bruto sin preprocesado externo. Se entrenó con el framework mjlab y el conjunto de retos microduck-challenges de Pollen Robotics.

Es relevante ahora porque forma parte del ecosistema emergente de políticas de control reutilizables y reproducibles para robots de bajo coste, con un manifiesto estandarizado (schema 2) y un pipeline de entrenamiento documentado. Su tamaño de repositorio es de 0.0 GB, coherente con una red neuronal pequeña típica de control motor, aunque no se detallan los parámetros exactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control neuronal para robótica; red neuronal de política entrenada con RL) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no aplica (control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json (schema 2) |

## Arquitectura y entrenamiento

La política sigue el paradigma de aprendizaje por refuerzo para control motor: una red neuronal que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, entrenada en simulación con el framework mjlab (base mjlab-microduck 0.1.0 @ 1efd853be). El entrenamiento se realizó sobre la tarea Mjlab-GotATalent-MicroDuck del repositorio microduck-challenges (rama main, commit dc73b9237), con checkpoint 2750, semilla 1 y 4096 entornos paralelos durante un máximo de 3000 iteraciones. La observación incluye el normalizador integrado en el propio ONNX, lo que simplifica el despliegue.

La model card describe el comportamiento como una "canción rock": un cantante que hace headbanging al frente y tres acróbatas invitados (volteretas laterales de JacoCronje, volteretas hacia atrás de dashi y un giro de cabeza de ElectricShaka) que ejecutan sus trucos al ritmo. Esto sugiere una política con movimientos expresivos y sincronizados, probablemente con fases de marcha y acrobacias. No se detalla la composición del dataset de entrenamiento ni si hubo ajuste fino con datos reales; el autor advierte que el entrenamiento no es bit-reproducible entre máquinas, aunque con el mismo código, uv.lock y semilla se obtiene una política comparable.

## Capacidades

- Generación de marcha continua y perpetua para el robot microduck a 50 Hz.
- Control de locomoción con 14 acciones de salida a partir de 61 observaciones.
- Ejecución de movimientos expresivos y acrobáticos (volteretas, giros) sincronizados con un patrón rítmico.
- Normalización de observaciones integrada en el ONNX, sin preprocesado externo.
- Carga directa en ranuras de política mediante robotctl.
- Compatible con el manifiesto de políticas schema 2 del daemon de microduck.
- No soporta tool calling, agentes ni capacidades lingüísticas (no es un modelo de lenguaje).

## Casos de uso

- Demostración de locomoción perpetua: cargar la política en una ranura del microduck para que el robot camine indefinidamente en exhibiciones o ferias, aprovechando su naturaleza de gait continua.
- Investigación en aprendizaje por refuerzo: servir como referencia reproducible de una política entrenada con mjlab y el conjunto microduck-challenges, permitiendo comparar resultados con la misma semilla y configuración.
- Pruebas de rendimiento del daemon robotctl: validar la carga de políticas, la integración del manifiesto schema 2 y el flujo de observaciones en bruto con normalizador integrado.
- Desarrollo de rutinas acrobáticas: usar los movimientos de voltereta y giro como base para coreografías robóticas en eventos o competiciones (Microduck Arena).
- Benchmarking de simulación a realidad: evaluar la transferencia de una política entrenada en simulación (4096 entornos, 3000 iteraciones) al robot físico, midiendo degradación de la marcha.
- Educación y talleres de robótica: emplear la política como ejemplo práctico de entrenamiento RL y despliegue en un cuadrúpedo de bajo coste, con comandos de reproducción documentados.
- Replicación científica: reproducir el entrenamiento con el mismo commit, uv.lock y semilla para estudiar la variabilidad de políticas RL no deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB, lo que sugiere una red pequeña que probablemente quepa en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no disponible; para el entrenamiento se usaron 4096 entornos paralelos, lo que requiere una GPU de gama alta (no especificada).
- Cabe en GPU consumer: probablemente sí, dado el tamaño del artefacto, aunque no se confirma.
- Opciones de despliegue: ONNX Runtime en el propio robot microduck mediante robotctl; no se documentan vLLM, llama.cpp ni Ollama (no aplican).
- Latencia y throughput: 50 Hz de frecuencia de control según la model card; no se detallan latencias adicionales.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otras políticas de control para microduck ni de modelos comparables en la información disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; contactar con el autor antes de usarla en producción.
- No es un modelo de lenguaje: no soporta texto, código, visión ni tool calling; cualquier uso fuera del control del microduck no aplica.
- Entrenamiento no bit-reproducible: el autor advierte que repetir el entrenamiento genera una política comparable, no idéntica.
- Dependencia del hardware específico: diseñada para el microduck (61 observaciones, 14 acciones, 50 Hz); no es portable a otros robots sin reentrenamiento.
- Riesgo de degradación sim-to-real: no se documentan métricas de transferencia al robot físico.
- Sesgos y alucinaciones: no aplican en el sentido habitual, pero la política puede fallar en condiciones no vistas durante el entrenamiento (terrenos, perturbaciones).
- Idiomas: no aplica; no hay capacidades multilingües.
- Contexto: no aplica; es una política reactiva sin memoria de contexto larga.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-duck-rock
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas: docs/policy-manifest.md en el repositorio del daemon (referenciado en la model card)
