# eijkmann/Taxi-v4-QLearning

## Resumen

Taxi-v4-QLearning es un agente de aprendizaje por refuerzo entrenado mediante Q-Learning tabular para resolver el entorno Taxi-v3 de Gymnasium. Lo publica el usuario eijkmann en Hugging Face y no se trata de un modelo de lenguaje ni de una red neuronal profunda: es una tabla Q serializada que asigna valores de accion a cada par estado-accion del entorno discreto Taxi-v3, un problema clasico de planificacion con 500 estados y 6 acciones posibles.

El modelo resuelve la tarea de recoger un pasajero en una de cuatro ubicaciones de una cuadricula y dejarlo en su destino, con recompensas penalizadas por pasos y por acciones ilegales. Su relevancia es fundamentalmente didactica: sirve como referencia minima de un pipeline completo de RL (entorno, agente, entrenamiento, evaluacion y publicacion) y como punto de comparacion para algoritmos mas avanzados como DQN o PPO sobre el mismo entorno.

La informacion disponible es muy limitada: el repositorio ocupa 0.0 GB, no declara licencia ni idiomas, no tiene descargas ni likes, y la model card solo documenta el uso basico mediante `load_from_hub` y el resultado declarado de recompensa media. No hay arquitectura neuronal, tokenizador ni pesos en safetensors; el artefacto es un fichero `q-learning.pkl`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q estado-accion, sin red neuronal) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones como maximo, no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno episodico de horizonte limitado, 200 pasos por defecto en Taxi-v3) |
| Tipos de cuantizacion | no disponible (no aplica; pesos discretos en tabla Q) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (pickle de Python, cargado via `load_from_hub`) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning clasico, un metodo de diferencias temporales off-policy y tabular. Mantiene una tabla Q indexada por estado discreto y accion, actualizada con la regla de Bellman `Q(s,a) <- Q(s,a) + alpha * (r + gamma * max_a' Q(s',a') - Q(s,a))`. El entorno Taxi-v3 tiene 500 estados discretos y 6 acciones (mover norte, sur, este, oeste, recoger pasajero y dejar pasajero), por lo que la tabla Q es de tamano reducido y no requiere GPU.

No se documentan en la informacion proporcionada los hiperparametros de entrenamiento (tasa de aprendizaje alpha, factor de descuento gamma, politica de exploracion epsilon-greedy, numero de episodios), ni la composicion del dataset (aqui el "dataset" es el propio entorno de simulacion), ni si se aplico alguna variante como Q-Learning con elegibilidad de trazas o Double Q-Learning. Tampoco se indica si el entrenamiento uso la version resbaladiza (`is_slippery=True`) o determinista del entorno; la model card advierte explicitamente de que el usuario debe comprobar si necesita anadir atributos como `is_slippery=False` al cargar el entorno, lo que sugiere que la configuracion exacta no esta fijada en el artefacto.

## Capacidades

- Resolucion del entorno Taxi-v3 de Gymnasium: recogida y entrega de pasajeros en una cuadricula con recompensas por pasos y penalizaciones por acciones ilegales.
- Politica greedy derivada de la tabla Q: seleccion de la accion con mayor valor Q para cada estado observado.
- Aprendizaje tabular sin generalizacion: solo cubre los 500 estados discretos de Taxi-v3, no extrapola a estados no vistos ni a otros entornos.
- Carga estandar via `load_from_hub` con el fichero `q-learning.pkl`.
- No soporta tool calling, function calling, agentes multi-paso fuera del entorno, capacidades multilingues, vision, audio ni modo de razonamiento extendido.
- No es un modelo generativo: no produce texto ni codigo.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo minimo y reproducible de Q-Learning tabular en un curso introductorio, cargando el pickle y ejecutando episodios en Taxi-v3 para ilustrar la convergencia de la tabla Q.
- Baseline de comparacion: emplear la recompensa media declarada (7.56 +/- 2.71) como referencia para evaluar algoritmos mas complejos (DQN, PPO, A2C) sobre el mismo entorno y comprobar si superan a un agente tabular.
- Pruebas de infraestructura de RL: validar pipelines de evaluacion, logging y publicacion en Hugging Face con un artefacto ligero que no requiere GPU ni dependencias pesadas.
- Experimentos de robustez del entorno: comparar el rendimiento del agente con `is_slippery=True` frente a `is_slippery=False` para estudiar como afecta la estocasticidad del entorno a una politica entrenada.
- Demostraciones interactivas: integrar el agente en notebooks o demos web de visualizacion de entornos Gymnasium para mostrar la politica aprendida paso a paso.
- Analisis de sensibilidad a hiperparametros: reentrenar Q-Learning con distintas combinaciones de alpha, gamma y epsilon y comparar contra este agente publicado para estudiar la varianza del resultado.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7.56 +/- 2.71 |

No se han publicado otros resultados de benchmarks en la informacion disponible. La recompensa media de 7.56 con desviacion tipica de 2.71 sugiere una politica funcional pero con varianza apreciable entre episodios; no se aporta numero de episodios de evaluacion ni semillas utilizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el artefacto es un pickle de tabla Q que se carga en CPU y memoria RAM (unos pocos kilobytes).
- GPU recomendadas: ninguna; no se requiere aceleracion por hardware.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna; tambien en entornos sin GPU (portatiles, contenedores ligeros, CI).
- Opciones de despliegue: Python con `gymnasium` y `huggingface_hub` (`load_from_hub`); no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; al ser una consulta a tabla, la latencia por paso es del orden de microsegundos y el throughput esta limitado por la simulacion del entorno, no por el agente.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eijkmann/Taxi-v4-QLearning | Q-Learning tabular | Taxi-v3 | 7.56 +/- 2.71 (declarado) | no disponible | Hugging Face |
| Agentes DQN sobre Taxi-v3 | Deep Q-Network | Taxi-v3 | no disponible | variable | implementaciones de referencia en librerias de RL |
| Agentes PPO sobre Taxi-v3 | Policy gradient | Taxi-v3 | no disponible | variable | implementaciones de referencia en librerias de RL |

No se dispone de resultados numericos de los modelos alternativos en la informacion proporcionada; la comparativa es cualitativa. Frente a DQN o PPO, este agente es mas simple, determinista en la consulta y no requiere GPU, pero no generaliza ni escala a entornos con espacio de estados continuo.

## Limitaciones y advertencias

- Solo funciona en Taxi-v3; no es transferible a otros entornos ni tareas.
- La tabla Q no generaliza: estados no visitados durante el entrenamiento pueden tener valores Q sin inicializar o mal estimados.
- Varianza elevada en la recompensa declarada (desviacion tipica de 2.71 sobre media de 7.56), lo que indica episodios con rendimiento desigual.
- No se documenta la configuracion del entorno usada en el entrenamiento (en particular `is_slippery`), lo que puede provocar discrepancias entre entrenamiento y evaluacion.
- Licencia no disponible: no se puede asumir permiso para uso comercial ni redistribucion sin consultar al autor.
- Sin descargas ni validacion de la comunidad; el resultado del benchmark no esta verificado (`verified: false`).
- El fichero es un pickle de Python: cargarlo implica riesgos de seguridad inherentes a la deserializacion de pickles de origen no verificado.
- No apto para produccion en tareas de lenguaje, vision o agentes conversacionales; su uso es educativo y experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eijkmann/Taxi-v4-QLearning
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de `load_from_hub` (Hugging Face Hub): https://huggingface.co/docs/huggingface_hub
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
