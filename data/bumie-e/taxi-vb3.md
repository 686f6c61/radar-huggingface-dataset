# bumie-e/Taxi-vb3

## Resumen

Taxi-vb3 es un agente de aprendizaje por refuerzo entrenado con Q-learning sobre el entorno Taxi-v3 de Gymnasium, publicado por el usuario bumie-e en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda: se trata de una implementación propia de Q-learning tabular que resuelve la tarea clásica de recoger y dejar pasajeros en una cuadrícula de 5x5 con cuatro posibles destinos.

El artefacto distribuido es un fichero `q-learning.pkl` que contiene la política aprendida junto con metadatos del entorno (como `env_id`). El autor declara un `mean_reward` de 7,52 +/- 2,67 en Taxi-v3, un resultado modesto que sugiere una política funcional pero lejos del óptimo teórico del entorno (en torno a 8-9 de recompensa media en políticas bien convergidas).

Su relevancia es limitada fuera del ámbito educativo: sirve como ejemplo reproducible de un pipeline de RL clásico (entorno Gymnasium + Q-learning + serialización con pickle) y como referencia para comparar implementaciones propias frente a las de librerías estándar como Stable-Baselines3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (sin red neuronal) |
| Parametros totales | No disponible (tabla Q de 500 estados x 6 acciones en Taxi-v3, 3000 entradas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de un solo paso, sin contexto textual) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Pickle (`.pkl`) |

## Arquitectura y entrenamiento

El agente emplea Q-learning, un algoritmo de diferencias temporales off-policy que actualiza una tabla Q(s, a) mediante la regla de Bellman con tasa de aprendizaje y factor de descuento. En Taxi-v3 el espacio de estados es discreto y finito (500 estados) y el de acciones también (6 acciones: norte, sur, este, oeste, recoger y dejar), por lo que una representación tabular es suficiente y no requiere aproximación funcional.

La model card no detalla hiperparámetros (tasa de aprendizaje, gamma, epsilon de exploración, número de episodios), ni la composición de datos (en RL no hay dataset de entrenamiento en el sentido supervisado), ni si se aplicaron técnicas como decaimiento de epsilon o inicialización optimista. Tampoco se documenta si el entrenamiento usó `is_slippery` u otras variantes del entorno. El único dato objetivo es la recompensa media declarada de 7,52 +/- 2,67, marcada como no verificada.

## Capacidades

- Resolución del entorno Taxi-v3 de Gymnasium: recoger un pasajero en una de las cuatro paradas y dejarlo en su destino.
- Política determinista derivada de la tabla Q aprendida (selección de la acción con mayor valor Q por estado).
- Carga mediante `load_from_hub` con el fichero `q-learning.pkl`, que incluye el `env_id` para instanciar el entorno.
- No soporta generación de texto, código, matemáticas, visión, tool calling, agentes multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo mínimo y reproducible de Q-learning tabular, cargando el `.pkl` y ejecutando episodios en Taxi-v3 para ilustrar la diferencia entre política aleatoria y política entrenada.
- Comparación de implementaciones propias: servir de línea base frente a agentes de Stable-Baselines3 o implementaciones de referencia, evaluando la recompensa media obtenida en el mismo entorno.
- Pruebas de integración de Gymnasium: validar pipelines de carga de entornos y agentes serializados en entornos de desarrollo o CI, comprobando que `gym.make(model["env_id"])` y la política cargada funcionan de extremo a extremo.
- Reproducción de experimentos: partir de este artefacto para reentrenar con otros hiperparámetros y medir el impacto en la recompensa media, dado que el resultado declarado (7,52) deja margen de mejora.
- Evaluación de robustez del entorno: ejecutar la política bajo variantes de Taxi-v3 (por ejemplo, con `is_slippery` activado) para estudiar la degradación de rendimiento de una política tabular entrenada sin estocasticidad.
- Material de tutorial o blog: ilustrar el flujo completo de publicación de un agente en Hugging Face con `model-index`, `load_from_hub` y metadatos de evaluación.

## Benchmarks y rendimiento

| Modelo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Taxi-vb3 | Taxi-v3 | mean_reward | 7,52 +/- 2,67 | No |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el agente es una tabla Q de 500 x 6 entradas almacenada en un fichero pickle de tamano despreciable (el repo ocupa 0,0 GB).
- GPU: no requiere GPU; se ejecuta integramente en CPU.
- Cabe en cualquier equipo consumer, incluidos Raspberry Pi y entornos sin acelerador.
- Despliegue: no procede vLLM, llama.cpp, Ollama ni TGI; la carga se realiza con `load_from_hub` o deserializando el `.pkl` con `pickle`/`joblib` y ejecutando el bucle de interacción con Gymnasium.
- Latencia y throughput: no disponibles; en la práctica, la inferencia es una búsqueda en tabla de complejidad O(1) por paso, con latencia dominada por el propio entorno Gymnasium.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Taxi-vb3 | Q-learning tabular | Taxi-v3 | Tabla Q 500x6 | No aplica | mean_reward 7,52 +/- 2,67 (no verificado) | No disponible | Hugging Face |
| Stable-Baselines3 DQN (referencia) | DQN con red neuronal | Taxi-v3 | Red pequeña (MLP) | No aplica | No disponible en la informacion proporcionada | MIT (libreria) | pip / GitHub |
| Q-learning tabular de referencia (Gymnasium) | Q-learning tabular | Taxi-v3 | Tabla Q 500x6 | No aplica | No disponible en la informacion proporcionada | No disponible | Documentacion de Gymnasium |

No se dispone de datos comparativos verificados para los modelos alternativos en la informacion proporcionada; la comparativa se limita a categoria, tipo de representacion y disponibilidad.

## Limitaciones y advertencias

- El resultado declarado (mean_reward 7,52 +/- 2,67) esta marcado como `verified: false` y no viene acompanado de protocolo de evaluacion (numero de episodios, semilla, politica de exploracion), por lo que no es directamente comparable con otras cifras publicadas.
- La recompensa media es inferior a la de politicas bien convergidas en Taxi-v3, lo que sugiere convergencia incompleta o hiperparametros suboptimos.
- La licencia no esta especificada, lo que impide determinar si el uso comercial esta permitido; conviene contactar con el autor antes de reutilizarlo en productos.
- El formato pickle implica riesgos de seguridad al deserializar ficheros de origen no confiable; debe cargarse solo desde fuentes de confianza o en entornos aislados.
- El agente esta acoplado al entorno Taxi-v3 y a su espacio de estados; no generaliza a otros entornos ni a variantes con distinto numero de estados o acciones.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de contexto o idioma porque no es un modelo de lenguaje.
- La model card contiene una errata ("playing1") y no documenta hiperparametros ni procedimiento de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/bumie-e/Taxi-vb3
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de Q-learning en Gymnasium: https://gymnasium.farama.org/tutorials/training_agents/blackjack_tutorial/
