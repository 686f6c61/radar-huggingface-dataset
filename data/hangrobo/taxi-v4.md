# hangrobo/taxi-v4

## Resumen

`hangrobo/taxi-v4` es un agente de aprendizaje por refuerzo entrenado con Q-learning para el entorno Taxi-v4 de Gym, distribuido como repositorio en Hugging Face por el usuario `hangrobo`. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un agente tabular que resuelve una tarea de planificacion discreta en la que un taxi debe recoger y dejar pasajeros en una cuadricula de 5x5.

El problema que resuelve es el entorno clasico Taxi de Gymnasium, un benchmark de control secuencial con 500 estados y 6 acciones. El agente almacena su politica en forma de tabla Q, seriada en un fichero `q-learning.pkl` que se carga con `load_from_hub` y se ejecuta contra `gym.make(model["env_id"])`. El repositorio no ocupa espacio apreciable (0.0 GB) y no publica especificaciones de arquitectura ni datos de entrenamiento en la model card.

Su relevancia es limitada fuera del ambito educativo y de investigacion basica en RL: sirve como referencia de implementacion minimalista de Q-learning y como ejemplo reproducible de integracion de agentes de Gym en el Hub de Hugging Face. No dispone de descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (custom-implementation), no neuronal |
| Parametros totales | no disponible (tabla Q sobre 500 estados x 6 acciones; el autor no publica el recuento) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (entorno gobernado por la variable de observacion del Taxi-v4; sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

La arquitectura es Q-learning tabular, un algoritmo de control off-policy de diferencias temporales sin aproximador funcional. El agente mantiene una tabla Q indexada por estado y accion del entorno Taxi-v4 (500 estados discretos, 6 acciones). El autor etiqueta el modelo con `custom-implementation`, lo que indica que la implementacion del algoritmo no proviene de una libreria estandar de RL sino de codigo propio.

La model card no aporta informacion sobre hiperparametros (tasa de aprendizaje, factor de descuento, epsilon de exploracion), numero de episodios, politica de decaimiento ni semillas empleadas. Tampoco indica si se aplico algun refinamiento posterior a la convergencia. El unico dato de entrenamiento disponible es la metrica declarada en el `model-index` de la propia model card: `mean_reward = 7.50 +/- 2.73` sobre el dataset Taxi-v4, marcada como `verified: false`.

## Capacidades

- Seleccion de acciones discretas en el entorno Taxi-v4 (recoger pasajero, dejarlo, mover en cuatro direcciones).
- Politica estacionaria obtenida por Q-learning tabular, sin inferencia neuronal.
- Carga e integracion con Gymnasium mediante `load_from_hub` y `gym.make(model["env_id"])`.
- No soporta generacion de texto, codigo, matematicas, vision, audio ni razonamiento en lenguaje natural.
- No soporta tool calling, function calling ni flujos de agentes multi-paso fuera del bucle episodico de Gym.
- No dispone de capacidades multilingues: no procesa texto.
- No hay modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: agente minimo reproducible para practicar Q-learning tabular, visualizando la convergencia de la tabla Q frente a un反腐败hardcoded baseline.
- Validacion de pipelines de RL: permite comprobar de extremo a extremo la integracion entre `load_from_hub`, el entorno Gymnasium y un bucle de evaluacion de `mean_reward`.
- Comparacion de algoritmos tabulares: sirve como linea base frente a implementaciones propias de SARSA, Monte Carlo o Q-learning con otras configuraciones de exploracion.
- Pruebas de entorno e infraestructura: util para verificar instalaciones de Gymnasium y dependencias de RL en contenedores o entornos aislados antes de lanzar experimentos mayores.
- Ejemplo de publicacion en el Hub: referencia de formato `model-index` y estructura de model card para agentes RL que se suben a Hugging Face.
- Reproduccion de benchmarks academicos: permite repetir la evaluacion estandar del entorno Taxi-v4 con una politica concreta y comparar el `mean_reward` reportado.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7.50 +/- 2.73 | false |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el agente es una tabla Q tabular almacenada en un pickle, sin requisitos de GPU apreciables.
- GPU recomendadas: no aplica; puede ejecutarse integramente en CPU.
- Cabe en cualquier consumer GPU y tambien en CPU, por el tamano reducido del entorno y del fichero de politica.
- Opciones de despliegue: carga directa con `load_from_hub` y ejecucion contra `gym.make(model["env_id"])`; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Contexto | Metrica reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| hangrobo/taxi-v4 | Q-learning tabular | Taxi-v4 | no disponible | no aplica | mean_reward 7.50 +/- 2.73 (no verificado) | no disponible | Hugging Face, 0 descargas |
| Agentes Q-learning de la comunidad `RL-Library`/`made-with-huggingface` | Q-learning tabular | Taxi-v4 | no disponible | no aplica | no disponible | no disponible | no disponible |
| Alternativas neuronales (DQN sobre Taxi-v4) | Deep Q-Network | Taxi-v4 | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El valor `mean_reward = 7.50 +/- 2.73` esta marcado como `verified: false`; conviene reevaluarlo en entornos locales antes de tomarlo como referencia.
- No se especifica la licencia, por lo que el uso comercial y la redistribucion no estan autorizados de forma explicita.
- El agente esta acoplado al entorno Taxi-v4 y a su version de Gymnasium; cambios de version o de configuracion del entorno (`is_slippery`, `env_id`) pueden invalidar la politica.
- Es una implementacion tabular: no generaliza a otros entornos ni a variantes con espacio de estados continuo.
- Al ser un pickle, existe riesgo de ejecucion de codigo arbitrario al cargarlo desde fuentes no confiables; utilicese en entornos controlados.
- La model card no documenta hiperparametros ni regimen de entrenamiento, lo que dificulta la reproducibilidad.
- No hay advertencias sobre sesgos o alucinaciones porque el modelo no genera lenguaje; la limitacion relevante es la ausencia de documentacion tecnica.
- Riesgo de sobreajuste al comportamiento estocastico del entorno: la varianza reportada (+/- 2.73) indica una dispersion notable en la recompensa media.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hangrobo/taxi-v4
- Repositorio de Hugging Face: https://huggingface.co/hangrobo/taxi-v4/tree/main
- Fichero de pesos: https://huggingface.co/hangrobo/taxi-v4/blob/main/q-learning.pkl
- Referencia del entorno Taxi-v4 en Gymnasium: https://gymnasium.farama.org/environments/toy_text/taxi/
