# BurnyCoder/GoalReachAnt

## Resumen

GoalReachAnt es una política de control continuo entrenada con Soft Actor-Critic (SAC) para el entorno Ant-v4 de MuJoCo. El modelo recibe el estado corporal del humanoide "ant" junto con el vector hacia un objetivo y devuelve un comando continuo para cada uno de sus ocho motores. Es un controlador de bajo nivel: camina hacia un punto variable sobre terreno abierto, pero no decide destinos intermedios ni resuelve laberintos.

El checkpoint procede del repositorio de scripts de generación de datasets de Minari (Farama Foundation) y se distribuye aquí como espejo de la comunidad, con los pesos sin modificar. El autor es BurnyCoder y el modelo se publica bajo licencia MIT. Aunque el paquete original de Stable-Baselines3 incluía críticos, optimizadores y la cabeza de escala estocástica, la exportación en SafeTensors contiene únicamente las capas ocultas y la cabeza de media del actor determinista (207.112 parámetros).

Su relevancia es doble: por un lado sirve como ejemplo reproducible y ligero de controlador robótico simulado; por otro, acompaña un estudio de interpretabilidad neuronal de la locomoción (dataset `BurnyCoder/locomotion-neuron-interpretability`). No es un modelo de lenguaje ni un modelo generativo generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) de 5 capas: 29 → 256 → 256 → 256 → 256 → 8, activación ReLU y salida tanh con reescalado Box |
| Parámetros totales | 207.112 (actor determinista exportado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (vector de observación fijo de 29 valores) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de control numérico, sin componentes lingüísticos) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (`model.safetensors`) y ZIP original de Stable-Baselines3 (`GoalReachAnt_model.zip`) |

## Arquitectura y entrenamiento

La política es un MLP feed-forward de 207.112 parámetros que toma un vector de 29 componentes: el estado del cuerpo del ant (coordenadas absolutas incluidas) y el vector diferencia entre el objetivo y la posición actual. La fórmula de construcción del input documentada es `np.r_[state[2:], goal_xy - state[:2]]`, sin normalización. La salida son 8 comandos continuos acotados entre −1 y 1, uno por motor, ordenados según `ant.xml` de Ant-v4 (Gymnasium v0.29.1).

El entrenamiento se realizó con Stable-Baselines3 2.0.0 usando SAC, semilla 42, 18.000.000 de pasos de entorno sobre un presupuesto de 30.000.000, y las recompensas se definen en el wrapper `reach_goal_ant.py` de Farama, que además reemplaza el objetivo al alcanzarlo. No se ha realizado entrenamiento adicional en este espejo. El ZIP original contiene el actor completo, los críticos, los optimizadores y la cabeza de escala estocástica; el export SafeTensors conserva solo las capas ocultas y la cabeza de media del actor determinista.

## Capacidades

- Control continuo de locomoción: genera 8 comandos motorizados por paso a partir del estado del cuerpo y del vector al objetivo.
- Navegación hacia un objetivo único en terreno abierto, con radio de llegada de 0,20 unidades y hasta 1.000 decisiones por episodio.
- Ejecución determinista: la exportación SafeTensors devuelve la acción de media del actor, sin muestreo estocástico.
- Compatible con el entorno Ant-v4 de Gymnasium (0.29.1) y MuJoCo (2.3.7).
- No incluye planificación jerárquica ni selección de destinos intermedios.
- No dispone de capacidades lingüísticas, de visión, de llamada a herramientas ni de razonamiento simbólico.

## Casos de uso

- Evaluación reproducible de controladores RL: el ejemplo `goalreachant.py` verifica la salida motora con tolerancia absoluta de 1e-10 a 1e-6 y permite repetir episodios con el mismo seed, útil para comparar implementaciones de MuJoCo o de inferencia.
- Estudio de interpretabilidad neuronal: el checkpoint es la base del dataset `BurnyCoder/locomotion-neuron-interpretability`, donde se analizan neuronas individuales durante la locomoción; encaja por su arquitectura pequeña (4 capas ocultas de 256) y su comportamiento determinista.
- Benchmark de tuberías de inferencia ligera: con 207.112 parámetros y solo SafeTensors + NumPy/PyTorch, sirve para validar pipelines de carga de pesos o de ejecución en CPU sin dependencias de modelos grandes.
- Controlador de bajo nivel en simulaciones jerárquicas: puede integrarse como subpolítica que recibe destinos intermedios generados por un planificador superior en un entorno tipo antmaze.
- Docencia en aprendizaje por refuerzo: ilustra el flujo completo SAC → exportación SafeTensors → rollout con Gymnasium/MuJoCo, con código de referencia y checksums publicados.
- Pruebas de regresión de simuladores: las trayectorias registradas (llegada en 33 acciones para el ejemplo) permiten detectar cambios de comportamiento al actualizar versiones de MuJoCo o del wrapper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos experimentales son comprobaciones de ingeniería del autor:

| Prueba | Resultado |
|---|---|
| Inicios piloto con objetivo original | 31 de 32 objetivos alcanzados (incluido 1 que ya estaba dentro del radio) |
| Inicios piloto con objetivo incorrecto | 2 de 32 alcanzados |
| Criterio de éxito | Distancia raíz-objetivo ≤ 0,20 en ≤ 1.000 decisiones |
| Ejemplo de replay | Llegada tras 33 acciones con el primer seed y destino del ejemplo |

Estos resultados corresponden a un único checkpoint simulado y no establecen rendimiento en el mundo real ni un mecanismo de navegación general.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos en float32 (207.112 parámetros); el modelo cabe holgadamente en CPU y en cualquier GPU.
- GPU recomendadas: no requiere GPU; funciona en CPU con NumPy o PyTorch. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) es sobredimensionada para la inferencia del actor.
- Cabe en GPU consumer: sí, en todas; también en hardware embebido con Python.
- Opciones de despliegue: SafeTensors con PyTorch y NumPy (script `goalreachant.py` del autor); ZIP original con Stable-Baselines3 2.0.0; rollout completo con Gymnasium 0.29.1 y MuJoCo 2.3.7. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras publicadas; la inferencia de un MLP de este tamaño es del orden de microsegundos por paso en CPU.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros checkpoints Ant-v4/SAC en la información proporcionada. Como referencia cualitativa de la misma categoría (checkpoints de control para Ant en MuJoCo con SAC):

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GoalReachAnt (este) | 207.112 (actor exportado) | Vector fijo de 29 entradas | 31/32 objetivos alcanzados en pilotos | MIT | Hugging Face y Minari-Dataset-Generation-Scripts |
| Checkpoints SAC de Stable-Baselines3 para Ant-v4 (referencia upstream) | No disponible | No disponible | No disponible | MIT (repositorio Farama) | Repositorio de scripts Minari-Dataset-Generation-Scripts |
| Otros controladores Ant-v4 de la comunidad | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de bajo nivel: no incluye planificación de caminos ni selección de destinos intermedios; un laberinto necesitaría un planificador superior.
- Alcance del olfato: evaluado solo en terreno abierto y en simulación; no hay evidencia de transferencia al mundo real.
- Resultados piloto limitados: 32 inicios, un único checkpoint; con objetivo incorrecto alcanzó el 2/32, lo que indica sensibilidad al vector de objetivo pero no una garantía de robustez.
- Diferencias numéricas entre build de MuJoCo, PyTorch o NumPy pueden acumularse durante el movimiento y alterar la trayectoria; el ejemplo reproduce solo la primera llegada.
- Uso de entrada sensible: el modelo espera coordenadas absolutas y sin normalización en el orden exacto de `example.json`; un orden o formato incorrecto degrada la acción sin aviso.
- Formato ZIP: el archivo original de Stable-Baselines3 contiene objetos Python serializados; solo debe cargarse desde fuentes de confianza. La exportación SafeTensors no incluye críticos, optimizadores ni la cabeza de escala.
- Sin soporte multilingüe: no tiene capacidades de texto, visión ni audio.
- Licencia MIT: permite uso comercial y modificación, pero exige mantener el aviso de copyright y la atribución a los contribuyentes originales del checkpoint de Farama Foundation.
- Sesgos: no se han documentado sesgos específicos; al ser un modelo numérico de control, los riesgos se limitan a comportamiento incorrecto en escenarios fuera de su distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/GoalReachAnt
- Repositorio original del checkpoint (Farama Foundation, Minari-Dataset-Generation-Scripts): https://github.com/Farama-Foundation/Minari-Dataset-Generation-Scripts/blob/a8b7c7736451d422c46843876dccc0e078ec922b/scripts/D4RL/antmaze/GoalReachAnt_model.zip
- Código de entrenamiento original: https://github.com/Farama-Foundation/Minari-Dataset-Generation-Scripts/blob/a8b7c7736451d422c46843876dccc0e078ec922b/scripts/D4RL/antmaze/train_ant.py
- Wrapper de recompensas y objetivos: https://github.com/Farama-Foundation/Minari-Dataset-Generation-Scripts/blob/a8b7c7736451d422c46843876dccc0e078ec922b/scripts/D4RL/antmaze/reach_goal_ant.py
- Licencia original del upstream: https://github.com/Farama-Foundation/Minari-Dataset-Generation-Scripts/blob/a8b7c7736451d422c46843876dccc0e078ec922b/LICENSE
- Repositorio del estudio de interpretabilidad: https://github.com/BurnyCoder/reinforcement-learning-locomotion-neuron-interpretability
- Guía de reproducción: https://github.com/BurnyCoder/reinforcement-learning-locomotion-neuron-interpretability/blob/main/docs/reference.md
- Resultados piloto: https://github.com/BurnyCoder/reinforcement-learning-locomotion-neuron-interpretability/blob/main/results/ant-sb3/pilot/summary.json
- Comparación de referencia: https://github.com/BurnyCoder/reinforcement-learning-locomotion-neuron-interpretability/blob/main/results/reference/comparison-0.29.1.json
- Dataset de neuronas: https://huggingface.co/datasets/BurnyCoder/locomotion-neuron-interpretability
- Resultados interactivos: https://burnycoder.github.io/reinforcement-learning-locomotion-neuron-interpretability/
- Entorno Ant-v4 (Gymnasium v0.29.1): https://github.com/Farama-Foundation/Gymnasium/blob/v0.29.1/gymnasium/envs/mujoco/assets/ant.xml
- Formato de guardado de Stable-Baselines3: https://stable-baselines3.readthedocs.io/en/v2.0.0/guide/save_format.html
- Documentación de SafeTensors: https://huggingface.co/docs/safetensors/
