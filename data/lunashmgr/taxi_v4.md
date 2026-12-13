# Lunashmgr/taxi_v4

## Resumen

`Lunashmgr/taxi_v4` es un agente de aprendizaje por refuerzo entrenado con el algoritmo Q-Learning tabular sobre el entorno `Taxi-v3` de Gymnasium. Lo publica el usuario Lunashmgr en Hugging Face y no se trata de un modelo de lenguaje, sino de un agente de politica discreta serializado (fichero `q-learning.pkl`) que resuelve la tarea clasica de recoger y dejar pasajeros en una cuadricula de 5x5.

El modelo no emplea arquitectura neuronal: es una tabla Q que mapea los 500 estados discretos de `Taxi-v3` a 6 acciones posibles (norte, sur, este, oeste, recoger pasajero y dejar pasajero). Su relevancia es educativa y de referencia: sirve como ejemplo minimo reproducible de entrenamiento por refuerzo con Q-Learning y como punto de partida para experimentos docentes o comparativas de algoritmos tabulares frente a metodos con aproximacion de funcion.

La model card es extremadamente escueta, con 0 descargas y 0 likes en el momento de la consulta, y no aporta informacion sobre hiperparametros de entrenamiento, semillas, numero de episodios ni procedimiento de evaluacion. El unico dato de rendimiento declarado es un `mean_reward` de 7,48 +/- 2,80 sobre `Taxi-v3`, marcado como no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q discreta, sin red neuronal) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones como maximo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de refuerzo, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (pickle de Python) |
| Entorno | `Taxi-v3` (Gymnasium) |
| Espacio de estados | 500 estados discretos |
| Espacio de acciones | 6 acciones discretas |
| Algoritmo | Q-Learning (off-policy, TD control) |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El agente implementa Q-Learning clasico, un metodo de control temporal-difference off-policy que actualiza una tabla Q(s, a) con la regla de Watkins: Q(s,a) <- Q(s,a) + alpha * [r + gamma * max_a' Q(s',a') - Q(s,a)]. Al tratarse de un entorno con espacio de estados y acciones finitos y pequenos (500 x 6), no necesita aproximacion de funcion ni red neuronal; la politica optima se extrae como argmax sobre la tabla Q en cada estado.

No se dispone de informacion sobre el numero de episodios de entrenamiento, la tasa de aprendizaje (alpha), el factor de descuento (gamma), la politica de exploracion (epsilon-greedy u otra), la semilla aleatoria ni la configuracion de `is_slippery`. La model card solo indica que se trata de un agente Q-Learning entrenado sobre `Taxi-v3` y muestra el codigo de carga mediante `load_from_hub` con el fichero `q-learning.pkl`. No consta que se haya aplicado RLHF, DPO ni ninguna tecnica de ajuste fino adicional, algo por otra parte ajeno a este tipo de agente.

## Capacidades

- Resolucion del entorno `Taxi-v3`: recoger un pasajero en una de las cuatro paradas y dejarlo en su destino dentro de una cuadricula de 5x5.
- Politica determinista derivada de la tabla Q (accion argmax por estado).
- Aprendizaje tabular off-policy con Q-Learning, adecuado para espacios de estados discretos y pequenos.
- Serializacion en pickle para carga directa con `load_from_hub` y `gym.make`.
- No soporta tool calling, function calling, agentes multi-paso fuera del entorno, ni capacidades multilingues.
- No dispone de modo de razonamiento explicito, vision, audio ni generacion de texto.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo funcional de Q-Learning tabular en asignaturas o talleres, cargandolo con `load_from_hub` y evaluandolo en `Taxi-v3` para ilustrar la convergencia de la tabla Q.
- Baseline de comparacion: servir de referencia minima frente a agentes con aproximacion de funcion (DQN, redes pequenas) o metodos de policy gradient en el mismo entorno, para medir la ganancia de complejidad anadida.
- Pruebas de infraestructura de RL: validar pipelines de evaluacion, logging de recompensas y reproduccion de episodios en Gymnasium sin depender de recursos de GPU.
- Experimentos de ablation: modificar hiperparametros (alpha, gamma, epsilon) y reentrenar para estudiar su efecto sobre la recompensa media, partiendo de esta implementacion como esqueleto.
- Demostraciones interactivas: integrar el agente en un cuaderno o demo visual de `Taxi-v3` para mostrar la politica aprendida paso a paso.
- Verificacion de entornos personalizados: adaptar el codigo de carga a variantes de `Taxi-v3` (por ejemplo, con `is_slippery` distinto) para comprobar la robustez de la politica tabular ante cambios de dinamica.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7,48 +/- 2,80 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible. No hay comparaciones con otros agentes en la model card ni datos de varianza por episodio, tasa de exito o longitud media de episodio.

## Requisitos de hardware

- VRAM: no requiere GPU; el agente es una tabla Q en memoria y se ejecuta en CPU.
- GPU recomendadas: ninguna; cualquier CPU es suficiente.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y entornos sin acelerador.
- Despliegue: Python con `gymnasium` y la utilidad `load_from_hub` de Hugging Face; no aplica vLLM, llama.cpp, Ollama ni TGI, que estan pensados para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica, la inferencia es una consulta O(1) a la tabla Q por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lunashmgr/taxi_v4 | Q-Learning tabular | Taxi-v3 | Tabla Q (500 x 6) | no aplica | no disponible | Hugging Face |
| Agentes DQN para Taxi-v3 | Red neuronal (DQN) | Taxi-v3 | Miles de parametros | no aplica | variable | Repositorios de RL |
| Agentes Q-Learning de referencia (p. ej. ejemplos de Gymnasium) | Q-Learning tabular | Taxi-v3 | Tabla Q | no aplica | variable | Documentacion y tutoriales |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- El agente solo funciona en `Taxi-v3`; no generaliza a otros entornos ni a variantes con distinta dinamica sin reentrenamiento.
- La recompensa media declarada (7,48 +/- 2,80) no esta verificada y presenta una desviacion tipica alta, lo que sugiere variabilidad considerable entre episodios.
- No hay informacion sobre hiperparametros, semillas ni protocolo de evaluacion, lo que dificulta la reproducibilidad.
- El formato pickle (`q-learning.pkl`) implica riesgo de seguridad al deserializar ficheros de origen no confiable; conviene auditar antes de cargar.
- No dispone de capacidades de lenguaje, vision ni tool calling; no debe confundirse con un modelo generativo.
- No se documentan sesgos, pero al ser un agente tabular sobre un entorno sintetico, los riesgos eticos tipicos de modelos de lenguaje no aplican.

## Enlaces

- Hugging Face: https://huggingface.co/Lunashmgr/taxi_v4
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de Q-Learning en Gymnasium: https://gymnasium.farama.org/tutorials/training_agents/blackjack_tutorial/
- Utilidad `load_from_hub`: https://huggingface.co/docs/hub/en/models-downloading
