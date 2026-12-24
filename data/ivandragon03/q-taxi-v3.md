# Ivandragon03/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo que implementa Q-Learning tabular sobre el entorno Taxi-v3 de Gymnasium. Lo publica el usuario Ivandragon03 en Hugging Face como parte de un ejercicio practico del curso Deep RL Course de Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda: es una tabla Q de 500 estados por 6 acciones almacenada en un fichero `q-learning.pkl`, junto con los hiperparametros de entrenamiento.

El problema que resuelve es el clasico de control secuencial de Taxi-v3: recoger un pasajero en una de cuatro localizaciones y dejarlo en su destino, con 500 estados discretos y 6 acciones posibles (norte, sur, este, oeste, recoger y dejar). Su relevancia es fundamentalmente didactica: sirve como referencia minima y reproducible de un agente Q-Learning convergido, con una recompensa media declarada de 7,56 +/- 2,71 sobre 100 partidas evaluadas con las semillas del curso.

Al tratarse de un artefacto tabular, no tiene arquitectura transformer, parametros en el sentido habitual, ventana de contexto ni soporte multilingue. La ficha se adapta a esa naturaleza y marca como "no disponible" todo lo que no aplica o no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q de 500 estados x 6 acciones) |
| Parametros totales | 3000 entradas de tabla Q (500 x 6); no aplica el concepto de parametros de red neuronal |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | fichero Pickle (`q-learning.pkl`) |
| Tamano del repositorio | 0,0 GB |
| Entorno | Taxi-v3 (Gymnasium) |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

La arquitectura es Q-Learning tabular sin aproximador de funcion: una tabla Q indexada por estado (500 estados discretos de Taxi-v3) y accion (6 acciones). El fichero `q-learning.pkl` contiene dicha tabla junto con los parametros de entrenamiento. No hay red neuronal, ni funcion de valor aproximada, ni proceso de RLHF/DPO.

La model card no detalla el numero de episodios de entrenamiento, la tasa de aprendizaje, el factor de descuento, la politica de exploracion (epsilon-greedy u otra) ni la composicion del dataset, por lo que esos datos deben considerarse no disponibles. La evaluacion declarada se realizo sobre 100 partidas usando las semillas de evaluacion del Deep RL Course de Hugging Face, obteniendo una recompensa media de 7,56 +/- 2,71.

## Capacidades

- Control discreto en el entorno Taxi-v3: seleccionar una de 6 acciones a partir de un estado discreto.
- Politica greedy derivada de la tabla Q entrenada.
- Evaluacion reproducible con las semillas del Deep RL Course de Hugging Face.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso fuera del bucle propio del entorno.
- No tiene capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Docencia de Q-Learning: usar el fichero `q-learning.pkl` como ejemplo de tabla Q convergida para comparar con implementaciones propias en ejercicios de refuerzo.
- Reproduccion de resultados del Deep RL Course: cargar la tabla y evaluar con las mismas semillas para verificar la recompensa media declarada de 7,56 +/- 2,71.
- Linea base en experimentos de RL tabular: servir de referencia minima frente a variantes como SARSA, Double Q-Learning o aproximadores con redes neuronales en Taxi-v3.
- Analisis de politicas: inspeccionar la tabla Q para estudiar que acciones el agente prefiere en cada estado y detectar estados con valores poco diferenciados.
- Pruebas de infraestructura de evaluacion: validar pipelines de carga de artefactos Pickle y de evaluacion en Gymnasium antes de escalar a entornos mayores.
- Material de formacion en talleres: ilustrar el ciclo estado-accion-recompensa con un agente cuyo comportamiento es completamente inspeccionable al no haber pesos neuronales.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7,56 +/- 2,71 | false |

La metrica corresponde a la recompensa media sobre 100 partidas evaluadas con las semillas del Deep RL Course de Hugging Face. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia consiste en consultar una tabla de 500 x 6 entradas en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer, incluidos equipos sin GPU dedicada.
- Despliegue: carga directa del fichero Pickle con Python y ejecucion sobre el entorno Taxi-v3 de Gymnasium; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma publicada; al ser una consulta a tabla, la latencia vendria dominada por el propio entorno Taxi-v3.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. Como referencia conceptual, cualquier agente tabular para Taxi-v3 (Q-Learning, SARSA, Monte Carlo) seria comparable en estado, acciones y metrica, pero no se aportan cifras de alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q-Taxi-v3 | Tabla Q 500 x 6 | no aplica | mean_reward 7,56 +/- 2,71 | no disponible | Hugging Face |
| Alternativas tabulares para Taxi-v3 | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en Taxi-v3; no generaliza a otros entornos ni tareas.
- La metrica mean_reward declarada no esta verificada (`verified: false`).
- La licencia no esta especificada, por lo que no se puede confirmar el uso comercial ni la redistribucion.
- El formato Pickle implica riesgos de seguridad al deserializar ficheros de origen no confiable.
- No se documentan hiperparametros de entrenamiento ni numero de episodios, lo que dificulta la reproducibilidad completa.
- La recompensa media de 7,56 con desviacion 2,71 indica variabilidad considerable entre partidas; conviene evaluar con mas semillas antes de extraer conclusiones firmes.
- No dispone de capacidades de lenguaje, vision ni agentes fuera del bucle del entorno.

## Enlaces

- Hugging Face: https://huggingface.co/Ivandragon03/q-Taxi-v3
- Deep RL Course de Hugging Face (referencia de evaluacion citada en la model card): https://huggingface.co/learn/deep-rl-course
