# ghostcitadel/factory-scheduling-agent

## Resumen

`ghostcitadel/factory-scheduling-agent` es un agente de aprendizaje por refuerzo desarrollado por el usuario ghostcitadel para planificación de talleres job-shop flexibles (flexible job-shop scheduling). El agente combina una red neuronal de grafos del tipo Graph Isomorphism Network (GIN) con un actor-crítico PPO entrenado desde cero sobre un entorno propio (`jss_env.py`) derivado del simulador de rutas de vehículos del autor, con 15 operaciones distribuidas en 15 grupos de máquinas con estaciones paralelas.

El interés de este modelo no reside en su rendimiento, sino en que se publica como resultado negativo documentado: en 100 instancias no vistas con 20 trabajos y 50 instancias con 50 trabajos, el agente obtiene exactamente el mismo makespan que reglas de despacho simples (FIFO, EDD, SPT) y no supera a EDD en tardiness (0,107 días frente a 0,065 días con n=20). El autor concluye explícitamente que las reglas de despacho simples siguen siendo la línea base operativa correcta para esta familia de instancias.

Es relevante para investigadores en scheduling con RL porque documenta con detalle la arquitectura, el entorno y la evaluación honesta de un caso donde el RL no aporta ventaja frente a heurísticas clásicas, algo poco frecuente en publicaciones de este tipo. El repositorio de pesos ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Graph Isomorphism Network (GIN) con 2 iteraciones de message passing, 64 dimensiones ocultas, BatchNorm y mean pooling; actor-crítico PPO |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el estado es un grafo de operaciones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`model.pt`) con `state_dict` |

## Arquitectura y entrenamiento

La política es una Graph Isomorphism Network con 2 iteraciones de message passing, 64 unidades ocultas, normalización por lotes y agregación por media (mean pooling), acoplada a un actor-crítico PPO con surrogate recortado, γ=1, clip 0,2, coeficiente de entropía 0,01 y tasa de aprendizaje 2e-5. Los nodos del grafo representan operaciones con vectores de características de 7 dimensiones (cota inferior de finalización, longitud de cola, holgura respecto a la fecha de entrega, entre otras) y las aristas codifican cadenas de precedencia. La recompensa se define como la mejora de la cota inferior menos la tardanza terminal. Respecto a la referencia L2D (arXiv:2010.12367), el autor simplifica el diseño ampliando las características de nodo y añadiendo aristas de cadena de precedencia.

El entrenamiento se realizó desde cero en una Nvidia T4 durante aproximadamente 25 minutos, con 400 iteraciones de 2 episodios cada una y un número de trabajos muestreado entre 15, 20 y hasta 50. El pico de memoria GPU fue de 234 MiB. El conjunto de datos asociado es `ghostcitadel/the-last-bolt` y el código del entorno y de evaluación está incluido tanto en el repositorio como en el dataset bajo `rl/src/`. Las curvas de entrenamiento se publican en `training_curves.json`.

## Capacidades

- Planificación de secuencias de despacho en entornos job-shop flexibles con estaciones paralelas.
- Representación de estados mediante grafos con características de operación y restricciones de precedencia.
- Política estocástica entrenada con PPO y evaluación greedy mediante `greedy_episode`.
- Generalización entre tamaños de instancia: entrenado con n_jobs entre 15 y 50 y evaluado con n=20 y n=50.
- No es un modelo de lenguaje: no genera texto, no hace tool calling, no soporta agentes conversacionales ni capacidades multilingües.
- No incluye modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Línea base de investigación en scheduling con RL: sirve como referencia reproducible para comparar nuevos agentes GIN+PPO sobre el mismo entorno `jss_env.py`, con código de evaluación incluido.
- Estudio de resultados negativos en RL aplicado a operaciones: útil en docencia o artículos metodológicos para ilustrar por qué reglas de despacho simples (FIFO, EDD, SPT) pueden igualar o superar a un agente entrenado en familias de instancias concretas.
- Prototipado de entornos de simulación: el código del entorno y del entrenamiento (400 iteraciones en una T4 en ~25 minutos) permite reproducir el pipeline completo en hardware de gama media.
- Evaluación de representaciones con grafos: el diseño GIN con 2 iteraciones y características de 7 dimensiones sirve como punto de partida para experimentar con features adicionales o mayor profundidad de message passing.
- Análisis de métricas de tardanza frente a makespan: el agente se evaluó con makespan, tardanza en días y porcentaje de trabajos a tiempo, lo que permite estudiar qué métricas son sensibles a la política de despacho.
- Comparación de tamaños de instancia: al entrenar con n_jobs de 15 a 50 y evaluar con n=20 y n=50, se puede analizar la degradación de la política al escalar el número de trabajos.
- Integración con simuladores de rutas de vehículos: el entorno deriva del simulador de rutas del autor, por lo que el agente puede adaptarse a problemas de scheduling con estaciones paralelas similares.

## Benchmarks y rendimiento

| Escenario | Métrica | Agente GIN+PPO | EDD | FIFO | SPT |
|---|---|---|---|---|---|
| 100 instancias no vistas, n_jobs=20 | Makespan | igual que las reglas | igual | igual | igual |
| 100 instancias no vistas, n_jobs=20 | Tardanza (días) | 0,107 | 0,065 | no disponible | no disponible |
| 50 instancias, n_jobs=50 | Trabajos a tiempo (%) | 17,2 | no disponible | 15,4 | no disponible |
| 50 instancias, n_jobs=50 | Tardanza (días) | 6,32 | no disponible | 6,30 | no disponible |

El autor indica que SPT iguala a FIFO en todos los números porque todos los trabajos tienen la misma duración, por lo que no se reporta como línea base separada.

## Requisitos de hardware

- Entrenamiento: Nvidia T4, ~25 minutos para 400 iteraciones × 2 episodios, con pico de GPU de 234 MiB.
- Inferencia: el checkpoint `model.pt` se carga con `torch.load(..., map_location="cpu")` y se ejecuta en CPU, así que no requiere GPU.
- GPU recomendadas: cualquier GPU consumer o incluso CPU es suficiente dado el tamaño reducido del grafo (64 dimensiones ocultas, 15 operaciones en el caso base).
- Cabida en GPU consumer: sí, con margen amplio; el pico de 234 MiB está muy por debajo de cualquier GPU consumer actual.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama o TGI); la ejecución es mediante PyTorch y el script `train_ppo.py` del repositorio.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (agentes RL para job-shop scheduling) con datos de parámetros, contexto o rendimiento. La única referencia mencionada es L2D (arXiv:2010.12367), usada como base arquitectónica y no como comparativa de resultados.

## Limitaciones y advertencias

- Resultado negativo publicado: el agente no supera a reglas de despacho simples; en makespan iguala a FIFO, EDD y SPT, y en tardanza con n=20 EDD lo mejora (0,065 días frente a 0,107 días).
- En n=50 el agente tiene más trabajos a tiempo que FIFO (17,2 % frente a 15,4 %) pero también más tardanza (6,32 días frente a 6,30 días).
- El autor indica que en este entorno el orden de despacho no puede cambiar el makespan, lo que limita el margen de mejora de cualquier política.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling, agentes conversacionales ni multilingües; cualquier uso fuera del entorno `jss_env.py` requiere reentrenamiento.
- El repositorio pesa 0,0 GB y no registra descargas ni likes; conviene verificar la disponibilidad y el contenido real de los ficheros antes de reutilizarlo.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales documentadas.
- No se reportan sesgos ni riesgos de alucinación porque no es un modelo generativo de lenguaje.
- No hay datos sobre cuantización, formatos GGUF ni despliegue en servidores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/ghostcitadel/factory-scheduling-agent
- Dataset asociado: https://huggingface.co/datasets/ghostcitadel/the-last-bolt
- Referencia L2D: https://arxiv.org/abs/2010.12367
