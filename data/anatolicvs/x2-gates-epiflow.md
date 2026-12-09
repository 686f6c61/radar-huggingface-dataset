# anatolicvs/x2-gates-epiflow

## Resumen

EpiFlow es un conjunto de cinco políticas de control para un cuadricóptero simulado Skydio X2, desarrolladas por el autor anatolicvs y publicadas bajo licencia Apache 2.0. Cada política corresponde a una semilla de entrenamiento distinta y su objetivo es completar un circuito de tres puertas y un plano de meta en el simulador MuJoCo. No se trata de un modelo de lenguaje, sino de un modelo de aprendizaje por refuerzo offline con arquitectura de flow matching, entrenado exclusivamente a partir de un conjunto de datos fijo sin interacción con el simulador durante el entrenamiento.

El modelo implementa el método EpiFlow descrito en el artículo arXiv 2602.08054 (Tayal, Tayal y Prakash), reescrito en PyTorch a partir de las ecuaciones del paper. La relevancia de esta publicación no reside en su rendimiento, sino en su valor didáctico: los propios autores advierten que las políticas "no vuelan bien", con una tasa de éxito del 2,3 % en circuitos no vistos, y las publican precisamente para que los números sean verificables y para ilustrar las limitaciones de los métodos de RL offline con destilación de un paso.

El repositorio ocupa 0,1 GB e incluye pesos en PyTorch y ONNX, junto con utilidades de evaluación y metadatos de entrenamiento. La observación de entrada tiene 46 dimensiones y la acción de salida 4 (empuje y tres velocidades angulares del cuerpo), ejecutada a 50 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching con destilación a actor de un paso (one-step actor); críticos y actor como MLP |
| Parametros totales | no disponible (capas: críticos [256, 256, 256]; actor [512, 512, 512, 512]) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observación de 46 dimensiones, no secuencial) |
| Tipos de cuantizacion | no disponible (exportación ONNX en precisión nativa) |
| Idiomas soportados | no aplica (modelo de control, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`agent.pt`), ONNX (`policy_b1.onnx`, `policy_dyn.onnx`, `safety_value_*.onnx`, `epigraph_value_*.onnx`) |

## Arquitectura y entrenamiento

La arquitectura sigue el método EpiFlow: se entrena un profesor de flow matching y posteriormente se destila en un actor de un solo paso (ecuación 17 del paper). El actor y los críticos son perceptrones multicapa con las dimensiones indicadas en la tabla. El entrenamiento es offline: la política aprende de un conjunto fijo de un millón de transiciones (19 843 episodios, 16 621 pasos de colisión) sin volar en el simulador durante el proceso. La restricción de seguridad `l(x)` se define como la distancia con signo en metros entre las formas de colisión del X2 y la geometría más cercana (suelo o puerta), recortada a [-0,5, 1,0] y fijada a -0,5 tras una colisión.

Los hiperparámetros principales son tau 0,9, lambda 0,25, alpha 0,1, gamma 0,99, 100 000 pasos de entrenamiento y una variante de respaldo de seguridad `discounted_hj`. El conjunto de datos de entrenamiento se compone en un 60 % de una política PPO con ruido de acción entre 0 y 0,4, un 20 % de un piloto PID en cascada y un 20 % de acciones aleatorias; solo el 13 % de los episodios alcanzan la meta. El entrenamiento de la semilla 0 requirió 9704 segundos en una NVIDIA H200 NVL.

## Capacidades

- Control de vuelo de un cuadricóptero simulado: genera comandos de empuje y velocidades angulares a 50 Hz a partir de una observación de 46 dimensiones.
- Navegación de circuitos con puertas en MuJoCo, incluyendo dinámica aleatorizada, viento y ruido de sensores.
- Evaluación de seguridad aprendida: los modelos `safety_value_*.onnx` estiman `V_s(obs)`, donde un valor negativo indica que los datos predicen una colisión.
- Valor de epígrafe: los modelos `epigraph_value_*.onnx` estiman `V_hat(obs, z)` para el análisis de la restricción.
- Inferencia determinista mediante `eta = 0` o estocástica muestreando el ruido de flujo de 4 dimensiones.
- Exportación ONNX con lote fijo y dinámico para integración en pipelines externos.
- No dispone de capacidades de generación de texto, código, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Estudio académico de RL offline: sirve para reproducir y verificar los resultados del método EpiFlow con datos y protocolo de evaluación públicos, comparando con behavior cloning e IQL sobre el mismo conjunto de datos.
- Análisis de destilación de flow matching: permite medir la brecha entre el profesor de flujo (4,3 % de éxito) y el actor destilado de un paso (2,3 %) en los mismos checkpoints.
- Investigación sobre filtros de seguridad en tiempo de ejecución: el par `safety_value` y `epigraph_value` permite evaluar cómo un filtro que veta acciones (de 2,3 % a 2,7 %) no añade habilidad que el actor no posee.
- Docencia en robótica y control: el circuito de tres puertas y el plano de meta en MuJoCo constituyen un entorno acotado para ilustrar el desajuste entre datos de comportamiento y política aprendida.
- Desarrollo de pipelines de evaluación: el protocolo `heldout_v1` con circuitos rotados aleatoriamente y métricas con intervalos de Wilson sirve como plantilla para evaluaciones reproducibles.
- Integración en sistemas de simulación a través de ONNX Runtime: el grafo normaliza la observación internamente, lo que simplifica el despliegue en entornos de prueba sin dependencias de PyTorch.
- Referencia negativa en selección de métodos: los resultados publicados ayudan a descartar configuraciones de RL offline con datos de baja calidad (solo 13 % de episodios exitosos) para tareas de control de drones.

## Benchmarks y rendimiento

Protocolo `heldout_v1`: cada episodio emplea un circuito rotado aleatoriamente, dinámica aleatorizada, viento y ruido de sensores; ninguno aparece en los datos de entrenamiento. Las tasas agrupan las 5 semillas (1280 episodios) e incluyen intervalos de Wilson al 95 %.

| Metodo | Semillas | Episodios | Exito | Colision | Contacto | Puertas pasadas (de 3) | Circuito nominal |
|---|---|---|---|---|---|---|---|
| epiflow | 5 | 1280 | 2,3 % [1,6; 3,3] | 97,7 % | 95,0 % | 0,58 | 0 de 5 |
| epiflow+qs_filter | 5 | 1280 | 2,7 % [2,0; 3,8] | 97,2 % | 94,5 % | 0,58 | 0 de 5 |
| epiflow+teacher | 5 | 1280 | 4,3 % [3,3; 5,6] | 95,7 % | 94,1 % | 0,75 | 5 de 5 |
| epiflow_paper | 5 | 1280 | 6,6 % [5,3; 8,1] | 93,3 % | 91,6 % | 0,78 | 0 de 5 |
| bc | 5 | 1280 | 4,1 % [3,1; 5,3] | 95,9 % | 94,1 % | 0,76 | 5 de 5 |
| iql | 5 | 1280 | 4,4 % [3,4; 5,6] | 95,6 % | 94,0 % | 0,78 | 5 de 5 |

Con datos scriptados más limpios, el profesor de flujo alcanza un 23,4 % de éxito, behavior cloning un 23,2 % y el actor destilado de un paso un 0,0 %.

## Requisitos de hardware

- VRAM estimada: mínima; el actor es un MLP de cuatro capas de 512 unidades y los críticos de tres capas de 256, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con menos de 1 GB.
- GPU recomendadas: no requiere GPU dedicada; el entrenamiento de referencia empleó una NVIDIA H200 NVL (9704 s para la semilla 0), pero la inferencia puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor), PyTorch con los checkpoints `agent.pt`; no se mencionan vLLM, llama.cpp ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; la acción se emite a 50 Hz según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| epiflow (este) | no disponible | no aplica | 2,3 % | Apache 2.0 | Hugging Face |
| behavior cloning (bc) | no disponible | no aplica | 4,1 % | no disponible | Mismo repositorio de código |
| iql | no disponible | no aplica | 4,4 % | no disponible | Mismo repositorio de código |
| epiflow+teacher | no disponible | no aplica | 4,3 % | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de control de drones comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo: solo completa el 2,3 % de los circuitos no vistos y colisiona en el 97,7 % de los episodios; los propios autores indican que no debe usarse como controlador.
- La destilación degrada el rendimiento: el profesor de flujo logra un 4,3 % frente al 2,3 % del actor de un paso; con datos scriptados la brecha llega al 23,4 % frente al 0,0 %.
- El filtro de seguridad solo mejora del 2,3 % al 2,7 %, dentro del ruido de la evaluación; no aporta habilidad.
- La calidad de los datos limita el techo: solo el 13 % de los episodios de entrenamiento alcanzan la meta, y un método offline rara vez supera el comportamiento presente en sus datos.
- Todos los resultados proceden de simulación; ninguna política ha volado un dron real.
- No se han evaluado sesgos ni comportamientos fuera del circuito de puertas; el dominio de aplicación es muy restringido.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para producción como controlador de vuelo.
- No hay información sobre idiomas ni sesgos lingüísticos por no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/x2-gates-epiflow
- Paper EpiFlow (arXiv 2602.08054): https://arxiv.org/abs/2602.08054
- Repositorio intelligentmachinevision: https://github.com/anatolicvs/intelligentmachinevision
- Código EpiFlow: https://github.com/anatolicvs/intelligentmachinevision/tree/main/reinforcement_learning/epiflow
- Integración drone MuJoCo (safe_offline): https://github.com/anatolicvs/intelligentmachinevision/tree/main/integrations/drone_mujoco/safe_offline
- Resultados con datos scriptados: https://github.com/anatolicvs/intelligentmachinevision/blob/main/integrations/drone_mujoco/safe_offline/results/scripted_summary.json
