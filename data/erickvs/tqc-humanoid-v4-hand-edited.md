# erickvs/tqc-Humanoid-v4-hand-edited

## Resumen

Este modelo es una política de aprendizaje por refuerzo (reinforcement learning) para el entorno `Humanoid-v4` de MuJoCo, distribuida a través de la librería Stable-Baselines3. No es un modelo de lenguaje: es un agente TQC (Truncated Quantile Critics) entrenado para controlar un cuerpo humanoide simulado y desplazarse hacia delante sin caer. Lo publica el usuario `erickvs` como una edición manual (weight editing) del modelo oficial `sb3/tqc-Humanoid-v3` del RL Baselines3 Zoo.

La relevancia del artefacto no está en el entrenamiento, sino en el método: en lugar de reentrenar, se modificaron directamente un conjunto reducido de pesos de la red para corregir un fallo de comportamiento. El TQC original del zoo es el más rápido de los humanoides del zoo (SAC, TD3 y TQC), pero sobre el MuJoCo actual cae en aproximadamente dos de cada tres episodios. Esta versión editada completa el episodio el 99,95% de las veces manteniendo la mayor parte de la velocidad.

El modelo base se entrenó sobre `Humanoid-v3`, una versión del entorno en la que 84 observaciones de fuerza de contacto (índices 292 a 375) eran siempre cero por un bug de `mujoco-py`. Al ejecutarse sobre `Humanoid-v4`, esas entradas llegan con valores reales y desestabilizan la política. La edición corrige ese desajuste y ajusta además la percepción de velocidad del agente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de política TQC (actor-critic con cabezas cuantílicas truncadas) sobre observaciones y acciones continuas de MuJoCo `Humanoid-v4` |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de control continuo, no secuencial de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | pesos de Stable-Baselines3 (`.zip`), cargables con `stable_baselines3` y `sb3-contrib` |

## Arquitectura y entrenamiento

El modelo subyacente es un agente TQC de `sb3-contrib`, una variante de actor-critic off-policy que estima la distribución del retorno mediante cuantiles truncados. La política es una red neuronal densa que mapea el vector de observaciones del humanide (posiciones, velocidades, fuerzas de contacto) a acciones continuas de par articular, con una salida pasada por `tanh`. El modelo base `sb3/tqc-Humanoid-v3` proviene del RL Baselines3 Zoo, entrenado con el algoritmo TQC estándar sobre `Humanoid-v3`.

Esta versión concreta no se reentrenó. Se aplicó una edición manual de pesos en cuatro pasos: (1) se pusieron a cero los pesos de primera capa correspondientes a las 84 observaciones de fuerza de contacto, reparando el desajuste entre `Humanoid-v3` y `Humanoid-v4`; (2) se desplazaron los sesgos de primera capa para que la red perciba su velocidad de torso y de cada cuerpo 0,2 m/s más rápida; (3) se desplazó la velocidad lateral percibida −0,15 m/s hacia el lado al que mira el torso; (4) se multiplicaron por 0,7 los pesos y sesgos de la capa final, suavizando las órdenes antes del `tanh`. La edición se realizó con una herramienta denominada WSP Lab, según la model card, en un proceso de aproximadamente 27 minutos de edición efectiva.

## Capacidades

- Control continuo de un humanide simulado en MuJoCo `Humanoid-v4`: locomoción hacia delante, equilibrio y mantenimiento de la marcha durante el episodio completo.
- Robustez frente a la caída: 0,05% de caídas en 2.000 episodios con acciones deterministas.
- Velocidad de avance de 2,47 m/s, ligeramente por debajo del TQC original (2,34 m/s medido en la tabla comparativa del autor) pero con estabilidad muy superior.
- Compatibilidad con la API de Stable-Baselines3: se carga como un modelo TQC estándar y se ejecuta con `model.predict(obs, deterministic=True)`.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento: es una política de control, no un modelo generativo.
- La edición es específica del entorno `Humanoid-v4`; no se declara transferencia a otros entornos.

## Casos de uso

- Evaluación de algoritmos de RL: sirve como referencia estable de TQC sobre `Humanoid-v4` para comparar curvas de aprendizaje de nuevos agentes sin el ruido de caídas del modelo original.
- Reproducción de experimentos: al cargarse con Stable-Baselines3 y ejecutarse de forma determinista, permite reproducir el retorno declarado (7.951 con 0,2% de caídas en 500 semillas según el autor) en pipelines de evaluación.
- Docencia y demostraciones: el par de vídeos del autor (misma semilla, lado a lado) ilustra de forma directa el efecto de una edición de pesos sobre el comportamiento, útil en materiales sobre interpretabilidad y edición de políticas.
- Estudio de robustez ante cambios de versión del entorno: el caso documenta cómo un bug de `mujoco-py` (observaciones de contacto siempre a cero) degrada una política al migrar a `Humanoid-v4`, y cómo una reparación de pesos lo corrige.
- Base para experimentos de weight editing: el modelo editado y el original permiten comparar técnicas de edición (cero en pesos, desplazamiento de sesgos, escalado de capa final) sobre una misma política.
- Control de referencia en simuladores de robótica: como política de locomoción bípeda estable, puede usarse como baseline en entornos de simulación física que compartan la interfaz de Gymnasium.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente; `verified: false`). Evaluación sobre 2.000 episodios de `Humanoid-v4`, semillas 2.000.000 a 2.001.999, acciones deterministas:

| Modelo | Retorno medio | Caídas | Velocidad de avance |
|---|---|---|---|
| Este modelo (TQC editado) | 7.949 | 0,05% | 2,47 m/s |
| `sb3/sac-Humanoid-v3` (con la reparación) | 6.251 | 1,05% | 1,15 m/s |
| `sb3/td3-Humanoid-v3` (con la reparación) | 5.542 | 1,15% | 0,67 m/s |
| `sb3/tqc-Humanoid-v3` (con la reparación, sin editar) | 5.412 | 64,65% | 2,34 m/s |

Métrica declarada en el model-index: `mean_reward` = 7.949,36 ± 140,50 sobre `Humanoid-v4`. Diferencias pareadas con intervalos bootstrap del 95%: +2.538 (+2.430 a +2.645) frente al TQC sin editar, y +1.699 (+1.680 a +1.720) frente a SAC, con mejor resultado en 1.999 de los 2.000 episodios. Cargado a través de Stable-Baselines3 (float32), el autor reporta 7.951 con 0,2% de caídas en 500 semillas separadas.

## Requisitos de hardware

- Inferencia en CPU: la política es una red densa pequeña; la model card indica que toda la edición y auditoría se realizó en un portátil Apple M5 Max sin GPU dedicada.
- VRAM estimada: no disponible; no se publican requisitos de memoria. Por el tamaño típico de una política TQC para `Humanoid-v4`, la inferencia cabe holgadamente en cualquier GPU consumer, aunque no se aporta cifra concreta.
- GPU recomendadas: no disponible. Para evaluación masiva de episodios (miles de rollouts) conviene cualquier GPU con soporte de MuJoCo; para uso puntual, CPU es suficiente.
- Despliegue: `stable-baselines3` junto con `sb3-contrib` y `gymnasium` con el extra `mujoco`. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponible. El autor menciona ejecuciones de prueba de unos 10 segundos por episodio en su portátil, pero no publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Retorno medio | Caídas | Licencia |
|---|---|---|---|---|---|
| Este modelo | TQC (editado a mano) | `Humanoid-v4` | 7.949 | 0,05% | MIT |
| `sb3/tqc-Humanoid-v3` | TQC | `Humanoid-v4` (con reparación) | 5.412 | 64,65% | MIT |
| `sb3/sac-Humanoid-v3` | SAC | `Humanoid-v4` (con reparación) | 6.251 | 1,05% | MIT |
| `sb3/td3-Humanoid-v3` | TD3 | `Humanoid-v4` (con reparación) | 5.542 | 1,15% | MIT |

Los tres modelos del zoo comparten licencia MIT y disponibilidad pública en Hugging Face bajo la organización `sb3`. La diferencia principal de esta versión es que no requiere reentrenamiento para funcionar sobre `Humanoid-v4`, a costa de una edición manual no reproducible de forma automática a partir de los pesos publicados.

## Limitaciones y advertencias

- Los resultados son declarados por el autor y están marcados como `verified: false`; no hay auditoría independiente publicada.
- La edición es específica de `Humanoid-v4` y de la versión concreta de MuJoCo empleada; cambios en el entorno o en la versión de la librería pueden alterar el comportamiento.
- El modelo cede algo de velocidad punta a cambio de estabilidad: en la semilla 3, donde el original no cae, el editado obtiene 7.950 frente a 8.067 del original.
- El proceso de edición depende de una herramienta propietaria (WSP Lab, en fase de prototipo y lista de espera); la model card no documenta los pesos exactos modificados de forma que puedan reproducirse sin ella.
- Las diferencias entre la evaluación del autor (float64) y la carga vía Stable-Baselines3 (float32) cambian episodios individuales, aunque no las medias.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, visión ni multilingües, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; el autor no ofrece soporte ni mantenimiento.
- El modelo base arrastra el sesgo del dataset de entrenamiento del zoo, que no se documenta en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erickvs/tqc-Humanoid-v4-hand-edited
- Modelo base: https://huggingface.co/sb3/tqc-Humanoid-v3
- Vídeo explicativo: https://huggingface.co/erickvs/tqc-Humanoid-v4-hand-edited/resolve/main/videos/explainer.mp4
- Vídeo comparativo (semilla 4): https://huggingface.co/erickvs/tqc-Humanoid-v4-hand-edited/resolve/main/videos/side_by_side_seed4.mp4
- Vídeo primeras cuatro semillas: https://huggingface.co/erickvs/tqc-Humanoid-v4-hand-edited/resolve/main/videos/first_four_seeds.mp4
- WSP Lab: https://wsp-lab.ai/
- RL Baselines3 Zoo: https://github.com/DLR-RM/rl-baselines3-zoo
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- sb3-contrib: https://github.com/Stable-Baselines-Team/stable-baselines3-contrib
