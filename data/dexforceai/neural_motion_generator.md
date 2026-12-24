# DexForceAI/neural_motion_generator

## Resumen

Neural Motion Generator (NMG) es un conjunto de modelos preentrenados para planificación de movimiento robótico, publicados por DexForceAI en colaboración con el ecosistema EmbodiChain. El repositorio incluye artefactos de despliegue en ONNX y PyTorch exportado (PT2) para cuatro brazos robóticos concretos: Franka FR3 con pinza Robotiq 2F-140, AgileX PiPER V100, UR5 y Tianji (brazo izquierdo). El modelo resuelve el problema de generar trayectorias cinemáticas y dinámicas (kinodynamic) que llevan el efector final de un estado articular inicial a una pose objetivo, respetando límites de velocidad y aceleración, sin necesidad de un planificador clásico iterativo en tiempo de ejecución.

La versión `v2/` introduce `ModelBundle` autocontenidos de segundo orden con entidades articulares unificadas de 16 dimensiones, propuestas autosupervisadas de cinemática directa (8 candidatos en grafo), refinamiento analítico DLS mediante Cholesky 6x6 en dos pasos y un mecanismo de atraque (*docking*) de norma mínima condicionado por `stop_required`. Cada robot se entrenó con un presupuesto de 100 millones de interacciones efectivas bajo aleatorización correlacionada de velocidad y aceleración, con un reloj de control de 0,05 s y 75 pasos por objetivo.

Su relevancia actual radica en que ofrece planificación neural lista para producción en formato ONNX y PT2, con precisión declarada superior al 96 % en evaluaciones de desarrollo y superior al 99 % en la suite de límites variables, lo que permite integrar planificación de movimiento en simuladores y controladores reales sin reentrenamiento. El tamaño del repositorio es de 0,3 GB y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política de planificación de movimiento con propuestas de cinemática directa en grafo y refinamiento DLS 6x6; no se especifica la arquitectura interna detallada (no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el horizonte de planificación es de 75 pasos por objetivo con reloj de control de 0,05 s (50 ms) |
| Tipos de cuantizacion | No disponible (se distribuyen grafos ONNX y PT2 sin cuantización declarada) |
| Idiomas soportados | No disponible (modelo de robótica, sin entrada/salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`), PyTorch exportado (`policy.pt2`) y `manifest.json` por bundle |

## Arquitectura y entrenamiento

NMG se presenta como un generador de movimiento de segundo orden que opera sobre entidades articulares unificadas de 16 dimensiones. Dentro del grafo se ejecuta una propuesta autosupervisada de cinemática directa con 8 candidatos, seguida de un refinamiento analítico de mínimos cuadrados amortiguados (DLS, *damped least squares*) mediante factorización de Cholesky de matrices 6x6 en dos pasos iterativos. El cierre de la trayectoria incorpora un mecanismo de atraque de norma mínima condicionado por la señal `stop_required`, que gestiona la llegada cercana al objetivo. La inferencia produce trayectorias a 50 ms de reloj de control, con remuestreo cuadrático interno a 100 Hz de aceleración constante, sin retiming posterior.

El entrenamiento se realizó con un presupuesto de 100 millones de interacciones efectivas por robot bajo aleatorización correlacionada de velocidad y aceleración (`v_max` en el rango [0,30, 6,20] rad/s y `a_max` en [0,48, 16,12] rad/s²). Franka y PiPER se entrenaron con esa configuración. UR5 y Tianji izquierdo se entrenaron desde cero con semilla 2051 y límites por defecto de 2 rad/s y 4 rad/s²; UR5 usa propuestas condicionadas por estado sin penalización de reposo (75 113 664 interacciones) y Tianji izquierdo usa la estructura de propuesta original con una pérdida de equilibrio de reposo de 0,06 (99 999 804 interacciones). La selección de checkpoints se hizo sobre 1024 secuencias de desarrollo por robot, priorizando K=8, después el peor K y finalmente el éxito medio. No se menciona uso de RLHF ni DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Planificación de movimiento kinodinámico de segundo orden para brazos robóticos de 6 y 7 grados de libertad.
- Generación de trayectorias articulares con restricciones de velocidad y aceleración variables por eje.
- Propuestas de cinemática directa autosupervisadas en grafo con 8 candidatos por paso.
- Refinamiento analítico DLS 6x6 con Cholesky para convergencia a la pose objetivo.
- Atraque de norma mínima condicionado por `stop_required` para llegada precisa.
- Remuestreo interno a 100 Hz con aceleración constante y reloj de control de 50 ms.
- Integración con EmbodiChain mediante `NeuralPlanner` y con el paquete `neural_motion_generator` mediante `ModelBundle.load`.
- Ejecución directa en ONNX Runtime y en `torch.export.load`.
- Modo de estado condicionado por pose disponible en UR5 (`pose_state_conditioned: true`), ausente en Tianji izquierdo (`false`).
- No dispone de capacidades de texto, visión, audio ni tool calling.

## Casos de uso

- Planificación en simulación robótica: integrar el `ModelBundle` en EmbodiChain con `NeuralPlannerCfg` para generar trayectorias de brazo en entornos simulados con `steps_per_goal=75` y `dt=0,01`, sustituyendo planificadores iterativos por una política neuronal desplegable en ONNX.
- Control de brazo Franka FR3 con pinza Robotiq 2F-140 en investigación de manipulación: el bundle `v2/franka/` ofrece 7-DOF a 50 ms con un 98,44 % de éxito en K=8 y un 99,81 % en la suite de límites variables, adecuado para tareas de pick-and-place en laboratorio.
- Manipulación con AgileX PiPER V100: el bundle `v2/piper/` alcanza un 100,00 % en la suite de límites variables (514/514) con 6-DOF, útil para tareas de ensamblaje de precisión con pinza paralela nativa.
- Aplicaciones industriales con UR5: el bundle `v2/ur5/` soporta propuestas condicionadas por estado y límites de velocidad y aceleración variables, lo que permite desplegar planificación en celdas colaborativas con restricciones de seguridad cambiantes.
- Robots duales o humanoides con brazo Tianji: el bundle `v2/tianji_left/` ofrece 7-DOF con un 97,66 % en K=8 y un 100,00 % en la suite de límites variables, para planificación de brazo izquierdo en plataformas bimanuales.
- Despliegue en tiempo real con presupuesto ajustado: al exportarse en ONNX, la inferencia puede ejecutarse en ONNX Runtime sobre CPU o GPU y en `torch.export.load`, facilitando su inclusión en bucles de control con reloj de 50 ms.
- Validación de tolerancias sostenidas: los diagnósticos de control continuo reportan 62/64 peticiones en UR5 y 63/64 en Tianji izquierdo que mantienen tolerancias de geometría y velocidad durante 10 s sin latching, lo que resulta útil para pruebas de robustez antes de pasar a hardware real.
- Compatibilidad con versiones previas: los exports de primera generación en `v1/` (`franka`, `piper`, `tianji_left`) permiten mantener pipelines existentes sin migrar de inmediato a los bundles de `v2/`.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a evaluaciones internas de desarrollo, no a benchmarks estándar de la literatura:

| Bundle | Robot | DOF y reloj | Dev K=8 | Peor K | Media equal-K | Suite de límites variables (#71) |
|---|---|---|---|---|---|---|
| `v2/franka/` | Franka FR3 + Robotiq 2F-140 | 7-DOF @ 50 ms | 98,44 % | 93,75 % | 97,27 % | 99,81 % (514/515) |
| `v2/piper/` | AgileX PiPER V100 + pinza paralela | 6-DOF @ 50 ms | 96,09 % | 95,31 % | 97,66 % | 100,00 % (514/514) |
| `v2/ur5/` | UR5 | 6-DOF @ 50 ms | 96,88 % | 96,09 % | 97,85 % | 99,81 % (513/514) |
| `v2/tianji_left/` | Tianji brazo izquierdo | 7-DOF @ 50 ms | 97,66 % | 96,88 % | 99,02 % | 100,00 % (515/515) |

Diagnósticos adicionales declarados: la selección se realizó sobre 1024 secuencias de desarrollo por robot, con 1002 completadas en UR5 y 1014 en Tianji izquierdo. En el issue #71, UR5 y Tianji izquierdo retuvieron todos los éxitos de su versión previa con límites fijos y ganaron 111 y 276 éxitos respectivamente. Bajo control continuo sin latching, 62/64 peticiones en UR5 y 63/64 en Tianji izquierdo mantuvieron tolerancias de geometría y velocidad durante 10 s. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,3 GB, por lo que un bundle individual (`manifest.json`, `policy.onnx`, `policy.pt2`) cabe holgadamente en cualquier GPU con 2-4 GB de VRAM o incluso en CPU con ONNX Runtime.
- GPU recomendadas: no se especifican; el ejemplo de la model card utiliza `device="cuda:0"` con `NeuralMotionGenerator.from_bundle`. Dada la naturaleza de red pequeña, GPU de gama media como RTX 3060 o superiores son suficientes en términos de memoria; para latencia mínima en bucle de control, GPU dedicada es preferible a CPU.
- GPU de consumo: sí, cabe en cualquier GPU de consumo actual y en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime, `torch.export.load`, el paquete `neural_motion_generator` (`ModelBundle.load` + `NeuralMotionGenerator`) y EmbodiChain (`NeuralPlanner` + `MotionGenerator`). No se mencionan vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita. El reloj de control es de 50 ms por paso y el horizonte de planificación es de 75 pasos por objetivo, con remuestreo interno a 100 Hz, lo que da una trayectoria de 3,75 s por objetivo si se ejecuta a tiempo real (no confirmado explícitamente).

## Comparativa con modelos similares

| Modelo | Tipo | DOF / robots | Licencia | Formato | Rendimiento declarado |
|---|---|---|---|---|---|
| NMG (este modelo) | Planificador neuronal kinodinámico | 6-7 DOF; Franka, PiPER, UR5, Tianji | Apache 2.0 | ONNX, PT2 | 96-100 % en suite de límites variables |
| v1 NMG (histórico en este repo) | Exports de primera generación | franka, piper, tianji_left | Apache 2.0 | ONNX, PT2 | No disponible específico v1 |
| Planificadores clásicos (OMPL, MoveIt) | Trayectoria basada en muestreo/optimización | Multi-robot | Diversas (habitualmente BSD) | No aplica | Depende de la tarea; no comparables directamente |
| Otros planificadores neuronales (p. ej. IkFlow, ONNet) | Redes de cinemática inversa o planificación | Multi-robot | Diversas | PyTorch / ONNX | No disponibles en la información proporcionada |

Nota: no se dispone de datos de benchmarks homogéneos para comparar frente a alternativas neuronales de planificación de movimiento en la información proporcionada; la comparación se limita a categoría, licencia y formato. Los nombres de alternativas externas se citan como referencia de categoría sin datos cuantitativos del repositorio.

## Limitaciones y advertencias

- Solo cubre los cuatro robots incluidos (Franka FR3, AgileX PiPER V100, UR5 y Tianji izquierdo); para otra cinemática es necesario reentrenar.
- Los resultados son diagnósticos de software con una única semilla, según el propio autor; no sustituyen validación en hardware real ni en múltiples semillas.
- Los manifiestos de `v2/` requieren un loader de NMG que reconozca el campo `pose_state_conditioned`; los loaders estrictos anteriores rechazan el campo, lo que puede romper integraciones existentes.
- Cambios en frenado en tiempo de ejecución y en alcanzabilidad requieren actualizar el runtime, según advierte la model card.
- Las métricas de éxito son autoinformadas y no se han publicado resultados en benchmarks estándar ni evaluaciones independientes.
- No dispone de capacidades de texto, visión, audio ni tool calling; no es adecuado para tareas fuera de la planificación de movimiento robótico.
- Los diagnósticos de control continuo sin latching (62/64 y 63/64) muestran que aún existen peticiones que no mantienen ambas tolerancias, por lo que en producción conviene monitorizar la convergencia.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las obligaciones de aviso de cambios y redistribución; no se declaran restricciones adicionales específicas del modelo.
- No se especifica la arquitectura interna ni el número de parámetros, lo que dificulta estimar coste de entrenamiento o adaptación a nuevos robots.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DexForceAI/neural_motion_generator
- Rama v2 de bundles: https://huggingface.co/DexForceAI/neural_motion_generator/tree/main/v2
- Issue #71 sobre diagnósticos de límites variables: https://github.com/gs-world/neural_motion_generator/issues/71
- Repositorio GitHub del proyecto: https://github.com/gs-world/neural_motion_generator
