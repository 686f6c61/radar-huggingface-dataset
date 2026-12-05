# c851458/warehouse-rush-qlearning

## Resumen

Warehouse Rush · Q-learning es un agente de aprendizaje por refuerzo tabular que controla un robot de bodega en el entorno `WarehouseRush-v1`, desarrollado sobre Gymnasium. No es un modelo de lenguaje ni una red neuronal: se trata de una tabla Q de tipo `float32` con forma `[11, 15, 5, 2, 3, 40, 7]` que indexa la observación del entorno (posición, nivel de batería, estado de carga, tipo de paquete y objetivo) contra siete acciones discretas (movimiento en cuatro direcciones, recoger, entregar y cargar).

El problema que resuelve es la logística interna de un almacén simulado: cada episodio es un pedido de tres paquetes que el robot debe recoger de las estanterías y entregar en orden en la zona de su color, gestionando paquetes normales, pesados (consumen el doble de batería) y frágiles (se rompen con los choques), además de recargar en la estación de carga cuando sea necesario.

Su relevancia es acotada y muy específica: sirve como referencia reproducible de un agente Q-learning tabular bien entrenado (40.000 episodios) sobre un entorno concreto, con una tasa de éxito declarada del 98,6 % sobre 500 pedidos de evaluación no vistos durante el entrenamiento. No tiene aplicación fuera de `WarehouseRush-v1` ni capacidades de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q, sin red neuronal) |
| Parametros totales | 11 × 15 × 5 × 2 × 3 × 40 × 7 celdas (tabla Q discreta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; observación discreta del entorno) |
| Tipos de cuantizacion | no disponible (pesos en `float32` sin cuantización) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `q_table.npy` (NumPy, `float32`) |

## Arquitectura y entrenamiento

La "arquitectura" es una tabla Q clásica de Q-learning tabular, sin aproximación funcional. La tabla tiene forma `[11, 15, 5, 2, 3, 40, 7]`, indexada por la observación `[fila, columna, nivel de batería, lleva paquete, tipo del paquete que lleva, objetivo]` y por la acción (0 arriba, 1 abajo, 2 izquierda, 3 derecha, 4 recoger, 5 entregar, 6 cargar). La política en inferencia es greedy puro: `argmax` sobre la fila de la tabla correspondiente a la observación.

El entrenamiento se realizó durante 40.000 episodios con tasa de aprendizaje α = 0,1, factor de descuento γ = 0,99 y un ε mínimo de 0,05 alcanzado al 70 % del entrenamiento. El entorno tiene batería máxima de 100 y un límite de 400 pasos por pedido. El autor referencia un run de MLflow (`5cb6f867b34b4a57bce0d49436c42f07`) y un commit de git (`faa34d6`) como trazabilidad del pipeline.

## Capacidades

- Control de un robot de bodega en el entorno `WarehouseRush-v1` (Gymnasium).
- Recogida y entrega ordenada de paquetes de tres tipos: normales, pesados y frágiles.
- Gestión de batería: planificación de recargas en la estación de carga.
- Evitación de choques (los paquetes frágiles se rompen al colisionar).
- Política determinista greedy (`argmax` sobre la tabla Q).
- No soporta tool calling, agentes multi-paso genéricos, ni capacidades multilingües.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Simulación y docencia de Q-learning tabular: el agente sirve como ejemplo reproducible y funcional de un pipeline completo de RL clásico, útil para comparar contra variantes con aproximación funcional (DQN, etc.).
- Baseline en investigación de entornos logísticos: puede usarse como referencia de rendimiento (98,6 % de pedidos completos) frente a nuevos algoritmos sobre `WarehouseRush-v1`.
- Validación de entornos Gymnasium: sirve para comprobar que un entorno de bodega recién implementado o modificado se comporta de forma coherente con un agente conocido.
- Demostraciones visuales en 3D: mediante `./train3d.py --demo-only --modelo hf:c851458/warehouse-rush-qlearning` se puede reproducir el comportamiento del agente en una visualización tridimensional.
- Pruebas de integración de pipelines de RL: el run de MLflow y el commit de git permiten auditar la reproducibilidad del entrenamiento en un flujo MLOps.
- Estudio del efecto de la exploración: al estar documentados α, γ y el decaimiento de ε, permite analizar empíricamente cómo afectan estos hiperparámetros a la tasa de éxito en tareas de planificación con recursos limitados (batería).

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados por un tercero), evaluados sin exploración sobre 500 pedidos no usados en entrenamiento:

| Métrica | Valor |
|---|---|
| Pedidos completos | 98,6 % |
| Paquetes entregados por pedido | 2,980 |
| Pasos por pedido | 68,066 |
| Recompensa media | 62,592 |
| Rescates por batería agotada | 0,168 |
| Paquetes frágiles rotos | 0,000 |
| Cargas de batería | 0,174 |
| Choques | 0,014 |

## Requisitos de hardware

- VRAM: no aplica; la inferencia es una consulta `argmax` sobre un array NumPy en CPU.
- GPU: no se requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo: la tabla Q es de tamaño reducido (forma `[11, 15, 5, 2, 3, 40, 7]` en `float32`, del orden de cientos de KB).
- Despliegue: carga directa con `numpy` y `huggingface_hub` (`hf_hub_download`), sin necesidad de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por la naturaleza de la operación (una indexación y un `argmax`), la latencia es despreciable frente a la simulación del entorno.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros agentes entrenados sobre `WarehouseRush-v1` ni sobre entornos comparables que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no se puede confirmar el uso comercial ni la redistribución.
- El agente está acoplado al entorno `WarehouseRush-v1`: la tabla Q solo es válida para esa definición exacta de observación y acciones.
- La política es una tabla discreta; no generaliza a variaciones del entorno (nuevos tamaños de rejilla, tipos de paquete o niveles de batería) sin reentrenar.
- La tasa de éxito del 98,6 % es un dato declarado por el autor y marcado como no verificado (`verified: false`).
- No procesa lenguaje, por lo que no aplican consideraciones de sesgo lingüístico ni de alucinación textual; el riesgo de comportamiento erróneo se limita a decisiones subóptimas en el entorno.
- El repositorio tiene un tamaño de 0,0 GB declarado, coherente con un único archivo `q_table.npy`, lo que descarta artefactos adicionales de entrenamiento.
- Para producción en un almacén real sería necesario validar el agente en simulaciones con mayor fidelidad física y ruido, ya que el entorno actual es determinista en su definición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/c851458/warehouse-rush-qlearning
- Entorno Gymnasium `WarehouseRush-v1`: no disponible (no se proporciona enlace)
- Repositorio del proyecto (`train3d.py`): no disponible (no se proporciona enlace)
- Run de MLflow `5cb6f867b34b4a57bce0d49436c42f07`: no disponible (identificador sin URL)
- Commit de git `faa34d6`: no disponible (identificador sin URL)
