# capstone2026d17A/claire-drone-residual-ppo

## Resumen

`claire-drone-residual-ppo` es un conjunto de políticas de aprendizaje por refuerzo (PPO) entrenadas para que un cuadricóptero Iris siga rutas tridimensionales temporizadas en presencia de viento. Lo desarrolla el equipo del capstone DSC 180A de la UCSD y se entrena en NVIDIA Isaac Sim 6.2.0. La idea central es el control residual: un PID vuela el dron y la política PPO añade una corrección acotada sobre el empuje colectivo y los tres pares (roll, pitch, yaw) que calcula el PID. El repositorio incluye tres variantes (residual con PID antiguo, control directo con PID antiguo y residual con PID nuevo) más los historiales de entrenamiento.

El modelo es un artefacto de investigación, no software de vuelo. Se entrenó con una sola semilla (seed 0) por variante, con un presupuesto de 1.501.184 decisiones y un currículo de cuatro etapas. La red es un MLP pequeño (unas 199.000 a 215.000 parámetros entrenables) que consume 128 valores float32 (32 señales × las últimas 4 decisiones) y emite 4 acciones en [−1, 1]. La frecuencia de decisión es de 10 Hz sobre una simulación y PID a 120 Hz.

Su relevancia es doble: por un lado, demuestra que una corrección residual aprendida mejora de forma muy marcada el seguimiento de trayectoria frente al PID solo en condiciones de viento (RMSE de 0,100 m frente a 0,483 m en el rango de entrenamiento); por otro, expone con rigor las cautelas de un trabajo académico: física antigua en la evaluación disponible, modelo del PID nuevo pendiente de evaluar y licencia aún sin decidir.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP (actor-crítico) con PPO de Stable-Baselines3; control residual sobre un PID |
| Parámetros totales | 198.921 (residual, PID antiguo); 214.665 (control directo); no disponible para el modelo con PID nuevo |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 128 float32 (32 señales × 4 decisiones) |
| Tipos de cuantización | no disponible (pesos de política pequeña, entrenados y ejecutados en CPU) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | TODO (sin decidir en la model card; el campo de licencia del repo figura como TODO) |
| Formato de pesos | no especificado en la información disponible; artefactos de Stable-Baselines3 (`.zip`) junto con `ppo_contract.json` y `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

La política es un MLP con PPO (`PPO("MlpPolicy")`) de Stable-Baselines3 2.7.0. En la variante residual con PID antiguo, actor y crítico son 256 × 256 con activación ReLU; en la variante de control directo, el actor es 64-128-256-64 y el crítico 128-256-256-128. La observación son 32 señales (error de posición y velocidad respecto a la referencia, velocidad y aceleración de referencia, ejes del cuerpo, error de actitud frente a la actitud deseada del PID, velocidad angular, empuje colectivo menos el de hover, los tres pares del PID y la acción previa), normalizadas por una escala fija y recortadas a ±10, apiladas en las últimas 4 decisiones. La acción residual se multiplica por unos límites (0,8 N de empuje; 0,05 / 0,03 / 0,02 N·m de roll / pitch / yaw) y se suma a la salida del PID; 0 equivale a PID puro.

El entrenamiento usa un único entorno, `n_steps` 2048, lote 256, 10 épocas, tasa de aprendizaje 3e-4, gamma 0,99, GAE λ 0,95, clip 0,2, `ent_coef` 0,001, `target_kl` 0,02, sin `VecNormalize`, en CPU y con seed 0. El currículo tiene cuatro etapas (short_slow, turns, climbs_loops y full) que cambian a las 150k, 400k y 800k decisiones, con rutas más largas y rápidas y viento más fuerte en cada etapa. El viento (velocidad media, rachas y cambios de dirección) actúa sobre el dron pero la política nunca lo observa. La variante residual antigua acumuló 10.305 pasos de gradiente en 8,51 h; la de control directo, 12.153 pasos en 8,59 h. El software es PyTorch 2.14.1, gymnasium 1.2.3, NumPy 2.3.1 y Python 3.12.14.

## Capacidades

- Seguimiento de rutas 3D temporizadas por un cuadricóptero en simulador, con corrección residual acotada sobre un PID.
- Robustez ante viento no observado: media de 0 a 7 m/s durante el entrenamiento, con rachas y cambios de dirección.
- Control directo alternativo (variante `direct_ppo`): emite comandos de velocidad en marco mundial y ángulo de yaw que entran en el PID por sustitución de objetivo.
- Generalización fuera del rango de entrenamiento: la variante residual antigua mantiene 0 fallos de 180 vuelos con viento fuera de rango, frente a 110 del PID solo.
- Compatibilidad verificable: cada modelo incluye un `ppo_contract.json` con ganancias del PID, límites residuales y ajustes de observación, y las comprobaciones del proyecto rechazan desajustes en ambos sentidos.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni modalidades de texto, visión o audio.
- No hay modo de razonamiento (thinking) ni etiquetas think: es una política de control, no un modelo generativo.

## Casos de uso

- Investigación en control híbrido aprendizaje-clásico: usar la política residual como caso de estudio reproducible de cómo una corrección acotada sobre un PID mejora el rechazo de perturbaciones, con contratos y sumas SHA256 para verificar artefactos.
- Prototipado de seguimiento de trayectorias en simulador: integrar la política en Isaac Sim para probar rutas 3D temporizadas antes de invertir en control clásico, dado su coste de inferencia mínimo (MLP de ~200k parámetros en CPU).
- Evaluación comparativa de robustez frente al viento: emplear los perfiles de viento del protocolo (training_range, unseen_gusts, outside_range, still_air) como banco de pruebas para comparar controladores PID ajustados.
- Docencia y reproducción académica: el repositorio incluye historiales de entrenamiento, auditorías de ejecución (46/46 y 47/47 PASS) y checkpoints de curva de aprendizaje a 150k, 400k y 800k decisiones, útiles para estudiar el efecto del currículo.
- Estudio de límites de seguridad en RL: los resultados con viento fuerte (16 fallos de 180 a 10–14 m/s y 107 de 180 a 14–16 m/s) sirven para analizar dónde deja de ser fiable una política residual y cómo diseñar envolventes operativas.
- Base para experimentos de control directo frente a residual: la variante `direct_ppo` permite comparar ambas formulaciones de acción sobre el mismo PID y currículo, aunque su evaluación estadística aún no existe.

## Benchmarks y rendimiento

Resultados de eval-v1 (protocolo congelado, física antigua) para `old_pid/residual_ppo_s0_1p5m`: 30 semillas de evaluación × 6 tipos de ruta = 180 vuelos emparejados por perfil de viento, frente al mismo PID solo. Diferencia de RMSE emparejada con IC bootstrap al 95 %; fallos con test exacto de McNemar.

| Perfil de viento | RMSE PPO / PID (m) | Diferencia emparejada (m) | Fallos PPO / PID (de 180) |
|---|---|---|---|
| training_range | 0,100 / 0,483 | −0,3825 [−0,4557, −0,3141] | 0 / 0 |
| unseen_gusts | 0,103 / 0,484 | −0,3813 [−0,4411, −0,3235] | 0 / 0 |
| outside_range | 0,252 / 1,641 | −1,3889 [−1,4397, −1,3350] | 0 / 110 (p = 1,5e-33) |
| still_air (reportado) | 0,062 / 0,183 | −0,1213 [−0,1285, −0,1142] | 0 / 0 |
| strong_range, 10–14 m/s (secundario) | no disponible | no disponible | 16 / 179 (p = 1,7e-49) |
| beyond_strong, 14–16 m/s (secundario) | no disponible | no disponible | 107 / 180 (p = 2,1e-22) |

El modelo con PID nuevo (`new_pid/residual_ppo_newpid_s0_1p5m`) no tiene resultados: eval-v2 pendiente. El modelo de control directo solo cuenta con 18 vuelos de demostración descriptivos, sin test estadístico. No hay benchmarks de MMLU, HumanEval ni GSM8K porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto; el MLP de ~200k parámetros ocupa menos de 1 MB en float32 y se ejecuta en CPU (el entrenamiento se hizo en CPU).
- GPU recomendadas: ninguna imprescindible. Para el simulador Isaac Sim 6.2.0 se requiere una GPU compatible con RTX (por ejemplo, RTX 4090 o superiores) y drivers actualizados; la política en sí no necesita GPU.
- Cabe en cualquier GPU consumer e incluso en CPU; el cuello de botella es la simulación física a 120 Hz, no la inferencia de la política a 10 Hz.
- Opciones de despliegue: carga directa con Stable-Baselines3 2.7.0 y PyTorch 2.14.1; no se documentan exportaciones a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput: no se publican cifras; por el tamaño de la red y la frecuencia de decisión (10 Hz), la inferencia es despreciable frente al paso de simulación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entorno | Evaluación | Licencia |
|---|---|---|---|---|---|
| `old_pid/residual_ppo_s0_1p5m` | PPO residual sobre PID | 198.921 | Isaac Sim 6.2.0 | eval-v1 completa (180 vuelos por perfil) | TODO |
| `old_pid/direct_ppo_s0_1p5m` | PPO de control directo | 214.665 | Isaac Sim 6.2.0 | solo 18 vuelos de demostración | TODO |
| `new_pid/residual_ppo_newpid_s0_1p5m` | PPO residual sobre PID nuevo | no disponible | Isaac Sim 6.2.0 | eval-v2 pendiente | TODO |
| Alternativas externas de RL para cuadricópteros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada; la comparativa se limita a las tres variantes del propio repositorio.

## Limitaciones y advertencias

- Solo simulación: los autores indican explícitamente que son artefactos de investigación y no software de vuelo; no deben usarse en drones reales sin validación adicional.
- Una sola semilla de entrenamiento (seed 0) por modelo, lo que limita las conclusiones sobre varianza entre ejecuciones.
- Los resultados de eval-v1 corresponden al PID antiguo (`61d2722`) y a la física antigua; no dicen nada sobre el modelo con PID nuevo, cuya evaluación (eval-v2) está pendiente.
- Los modelos con PID antiguo y PID nuevo no son intercambiables; las comprobaciones de contrato rechazan desajustes de ganancias, límites residuales u observación.
- El modelo de control directo carece de evaluación estadística; sus únicos vuelos son demostraciones descriptivas.
- Degradación con viento fuerte: 16 fallos de 180 a 10–14 m/s y 107 de 180 a 14–16 m/s, frente a 0 fallos en el rango de entrenamiento.
- La política no observa el viento, por lo que su robustez depende de la distribución de entrenamiento y no de una estimación explícita de la perturbación.
- Licencia sin decidir (TODO): no hay autorización clara para uso comercial ni para redistribución; conviene contactar con los autores antes de cualquier uso más allá de la investigación.
- El repositorio figura con 0 GB de tamaño y 0 descargas; verificar la integridad con `SHA256SUMS.txt` antes de confiar en los artefactos.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/capstone2026d17A/claire-drone-residual-ppo
- Informe de evaluación frente al PID (eval-v1): https://github.com/randonDsc/drone_final_project1/blob/3fd51df/residual_ppo/results/eval/eval-v1/pid_ppo/report_vs_pid.txt
- Resultados del hito 7: https://github.com/randonDsc/drone_final_project1/blob/3fd51df/residual_ppo/docs/milestone7_results.md
- Repositorio del proyecto (GitHub, randonDsc/drone_final_project1): https://github.com/randonDsc/drone_final_project1
- README de referencia para el orden y escalas de observación (`models/residual_ppo_oldpid/`): https://github.com/randonDsc/drone_final_project1/tree/main/models/residual_ppo_oldpid
- Demostraciones del hito 9 (`residual_ppo/results/m9_demo/`): https://github.com/randonDsc/drone_final_project1/tree/main/residual_ppo/results/m9_demo
