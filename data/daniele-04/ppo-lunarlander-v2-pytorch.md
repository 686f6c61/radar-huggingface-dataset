# Daniele-04/ppo-LunarLander-v2-PyTorch

## Resumen

`ppo-LunarLander-v2-PyTorch` es un agente de aprendizaje por refuerzo profundo (deep reinforcement learning) entrenado desde cero con el algoritmo PPO (Proximal Policy Optimization) en PyTorch para el entorno `LunarLander-v2` de Gymnasium. Lo publica el usuario Daniele-04 en Hugging Face como parte de la unidad 8 del curso Deep RL Course, y no es un modelo de lenguaje ni un transformer: es una politica discreta (actor-critica con redes MLP) que controla el aterrizaje de una nave en 2D a partir de observaciones de 8 dimensiones.

El interes practico del artefacto esta en su protocolo de evaluacion y en la trazabilidad de su entrenamiento. El autor reporta 292,93 de recompensa media en 10.000 vuelos retenidos, con 9.989 aterrizajes correctos, y compara el resultado contra un baseline de la unidad 1 sobre exactamente las mismas semillas iniciales. La model card documenta el linaje del entrenamiento (13.885.440 pasos de entorno en la politica seleccionada, 74.760.704 pasos en 15 ejecuciones), la seleccion de checkpoint y los ficheros de reproduccion.

Su relevancia es didactica y de verificabilidad: sirve como referencia reproducible de un agente PPO bien documentado, con metricas declaradas por el autor y no verificadas por la plataforma. No tiene capacidades de generacion de texto, codigo ni vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critico con redes perceptron multicapa (MLP), dos capas de 64 unidades con activacion tanh por red; simetria izquierda-derecha en la politica |
| Parametros totales | No disponible en la informacion proporcionada (redes de 2 x 64 unidades; el recuento exacto no se declara) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica: entorno de decision secuencial con observaciones de 8 dimensiones; sin ventana de contexto de texto |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `policy.pt` (checkpoint de PyTorch); repositorio con `requirements.txt`, `evaluate.py`, `test_ppo.py`, `results.json`, `selection.json`, `training.json`, `protocol.json`, `flights.csv` y `replay.mp4` |
| Algoritmo | PPO con objetivo recortado (clipped objective) y Generalized Advantage Estimation (GAE) |
| Entorno | `LunarLander-v2` (Gymnasium 0.29.1 en la evaluacion; el notebook original usa Gym 0.22) |
| Espacio de acciones | Discreto (4 acciones) |
| Preprocesado de observacion | 8 variables del entorno, reflejo izquierda-derecha y promedio de predicciones; 8 terminos adicionales de altura, velocidad e interacciones y 12 caracteristicas que aproximan margen de frenado, deriva y movimiento cerca del suelo |
| Funcion de valor | Critico con perdida de error cuadratico y promedio de las dos estimaciones de valor |
| Tamano del repositorio | 0,0 GB (practicamente vacio segun la plataforma, probablemente por redondeo) |

## Arquitectura y entrenamiento

El agente es un PPO discreto con actor y critico implementados como MLP de dos capas de 64 unidades y activacion tanh. En cada paso, la politica procesa las 8 variables de estado de Gymnasium junto con su reflejo izquierda-derecha, mapea los logits de accion reflejados de vuelta a las coordenadas originales y promedia ambas predicciones; el critico promedia igualmente las dos estimaciones de valor. La politica desplegada es determinista (se elige la accion con mayor puntuacion). Ademas de las 8 observaciones originales, el modelo usa 8 terminos extra que describen altura, velocidad y sus interacciones, y 12 caracteristicas adicionales que aproximan el margen de frenado, la deriva y el movimiento cerca del suelo mediante un modelo simplificado de movimiento vertical con empuje medio y plataforma nivelada. No hay acciones programadas ni overrides.

El entrenamiento usa objetivo PPO recortado, GAE, perdida de critico con error cuadratico y una escala de recompensa constante durante el entrenamiento. Los limites temporales se tratan con bootstrap desde la ultima observacion antes del reinicio. El linaje de la politica suma 13.885.440 pasos de entorno repartidos en cuatro fases: simetrica (2.826.240), precision (2.949.120), cinematica (4.669.440) y planeo (3.440.640). En fases posteriores se sobremuestrearon descensos casi verticales con semillas de reinicio nuevas y se penalizaron nuevos contactos con el suelo a alta velocidad descendente, penalizacion que no se aplica en evaluacion. En total, 15 ejecuciones consumieron 74.760.704 pasos de entorno, excluyendo evaluacion. Una ejecucion de referencia siguio el presupuesto de ejemplo de 50.000 pasos redondeado a la baja para completar lotes, con MLP plano y una perdida de valor distinta a la de la leccion. El cribado de desarrollo uso 48 y 256 vuelos; hubo diagnosticos adicionales sobre 3.072 inicios ordinarios y 1.024 inicios dificiles seleccionados. Los 8 finalistas se fijaron antes de probar sobre 1.024 vuelos adicionales y el checkpoint seleccionado se congelo antes de los dos paneles finales.

La evaluacion suma las recompensas originales sin escalar en un mundo Box2D nuevo para cada semilla. El simulador otorga +100 por un aterrizaje terminal correcto; un resultado de -100 tambien puede significar salir del area permitida.

## Capacidades

- Control de politica en un entorno de refuerzo discreto: selecciona una de las 4 acciones de `LunarLander-v2` a partir de 8 observaciones continuas.
- Inferencia determinista (politica voraz), adecuada para evaluacion reproducible.
- Tratamiento de simetria izquierda-derecha mediante promediado de predicciones en coordenadas originales.
- Extraccion de caracteristicas manual del movimiento vertical (altura, velocidad, margen de frenado, deriva) integrada en la entrada del modelo.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni agentes de proposito general.
- No tiene capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (etiquetas think) ni de decodificacion especulativa.

## Casos de uso

- Reproduccion didactica del curso: el repositorio permite ejecutar `python -m unittest -q test_ppo` y `python evaluate.py policy.pt check.json --split course --video check.mp4` para validar la politica con el protocolo declarado en entorno fijado (CPython 3.12.10, PyTorch en CPU, Gymnasium 0.29.1).
- Verificacion de metodos de evaluacion en RL: el autor documenta intervalos de Wilson, bootstrap emparejado y comparacion sobre las mismas 10.000 semillas iniciales, lo que lo convierte en un ejemplo practico de evaluacion estadisticamente rigurosa para un entorno de control.
- Docencia sobre PPO: sirve para explicar objetivo recortado, GAE, bootstrap en limites temporales y el efecto de distintas fases de entrenamiento con distintas distribuciones de estado.
- Estudio de sesgo de metrica: la comparativa entre unidades muestra que el agente de la unidad 8 gana en recompensa media menos desviacion tipica pero la unidad 1 completa mas aterrizajes (10 mas), lo que ilustra como optimizar una estadistica de recompensa puede no maximizar fiabilidad.
- Referencia de linea base para nuevos experimentos: cualquiera que entrene PPO en `LunarLander-v2` dispone de un checkpoint con protocolo, semillas y registros por episodio (`flights.csv`) para comparar de forma pareada.
- Diagnostico de comportamientos indeseados en simulacion: el autor describe diagnosticos para detectar contactos a alta velocidad y disparo repetido cerca de reposo, utiles como caso de analisis de recompensas mal especificadas.
- Generacion de videos de evaluacion: el script de evaluacion puede renderizar (`--video check.mp4`) para inspeccion visual de la politica, util en presentaciones y revisiones cualitativas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card y en el model-index (no verificados por la plataforma):

| Evaluacion | Vuelos | Aterrizajes | Recompensa media | Desviacion tipica poblacional | Media menos SD |
|---|---:|---:|---:|---:|---:|
| Seleccion final | 1.024 | 1.023 | 293,16 | 19,16 | 273,99 |
| Envio del curso (model-index) | 10 | 10 | 299,69 +/- 17,88 | 17,88 | 281,81 |
| Vuelos retenidos | 10.000 | 9.989 | 292,93 | 19,75 | 273,17 |
| Unidad 1 sobre los mismos vuelos retenidos | 10.000 | 9.999 | 289,19 | 19,21 | 269,97 |

Notas del autor sobre estos datos:

- El comprobador del curso lee los dos numeros redondeados de la model card y resta el segundo del primero; el resto de filas usan retornos de episodio a precision completa.
- Diez episodios dan una estimacion ruidosa. En el test grande se registraron 6 resultados terminales negativos y 5 tiempos agotados; la tasa de aterrizaje tiene un intervalo de Wilson al 95 % de 99,803 % a 99,939 %.
- El baseline de unidad 1 se evaluo por separado con inferencia determinista de Stable-Baselines3. La diferencia en media menos SD fue de +3,202 puntos para la unidad 8, con intervalo bootstrap emparejado al 95 % de +2,232 a +4,107.
- Ambos modelos se enfrentaron a las mismas 10.000 semillas iniciales. La unidad 8 obtuvo mas recompensa en 9.894 vuelos y promedio 173,5 pasos de simulacion por episodio frente a 185,8 de la unidad 1; la unidad 1 completo 10 aterrizajes mas.
- El intervalo cuantifica variacion entre inicios para estos dos conjuntos de pesos; comparar algoritmos de RL requeriria varias ejecuciones de entrenamiento independientes.
- En una comprobacion separada sobre Gym 0.22, las trazas de accion voraz coincidieron en 10/10 vuelos con diferencia maxima de recompensa 0. Una ejecucion complementaria con el procedimiento de muestreo del cuaderno sobre diez episodios consecutivos de otro flujo aleatorio promedio 288,42 con desviacion tipica no completa en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no son aplicables ni figuran).

## Requisitos de hardware

- VRAM estimada para inferencia: minima. Las redes son MLP de dos capas de 64 unidades y el checkpoint `policy.pt` cabe holgadamente en cualquier GPU de consumo y en CPU; la model card indica que la evaluacion probada se ejecuto con PyTorch en CPU.
- GPU recomendadas: no aplica; el entorno de referencia es CPU. Cualquier GPU con soporte CUDA de PyTorch, incluso modesta, acelera la simulacion, pero el cuello de botella real es Box2D.
- Cabe en GPU de consumo: si, en todas; tambien ejecuta en CPU sin dependencias de aceleracion.
- Opciones de despliegue: inferencia directa con PyTorch y Gymnasium 0.29.1 (script `evaluate.py` del repositorio); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un agente de RL).
- Latencia y throughput: no disponibles de forma agregada; el autor indica que la reproduccion en video corre a los 50 fps nativos del simulador y que la unidad 8 promedio 173,5 pasos de simulacion por episodio frente a 185,8 de la unidad 1.
- Entorno de software fijado para reproducibilidad: CPython 3.12.10 en Windows x86-64, PyTorch en CPU y Gymnasium 0.29.1.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Daniele-04/ppo-LunarLander-v2-PyTorch` (este) | PPO, MLP 2 x 64 tanh, simetria y caracteristicas extra | No disponible | No aplica | 292,93 media (10.000 vuelos), 9.989 aterrizajes | No disponible | Hugging Face, 0 descargas y 0 likes a fecha de la ficha |
| `Daniele-04/ppo-LunarLander-v2` (unidad 1, baseline del autor) | PPO, MLP plano | No disponible | No aplica | 289,19 media (10.000 vuelos), 9.999 aterrizajes | No disponible | Rama o version anterior en Hugging Face |
| Checkpoint de ejemplo de CleanRL para `LunarLander-v2` | PPO con MLP | No disponible | No aplica | No disponible en la informacion proporcionada | No disponible | Repositorio CleanRL y unidad 8 del curso |
| Agente de referencia del cuaderno del curso (Gym 0.22, accion muestreada) | PPO del cuaderno | No disponible | No aplica | 288,42 de media en 10 episodios muestreados (desviacion tipica no completa) | No disponible | Cuaderno de la unidad 8 |

La comparativa se limita a agentes entrenados para el mismo entorno; no existen alternativas de la misma categoria con datos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas son datos declarados por el autor y marcadas como `verified: false` en el model-index. No consta verificacion independiente.
- La evaluacion de referencia se hizo con 10 episodios en el comprobador del curso, lo que produce estimaciones ruidosas segun admite el propio autor.
- El modelo no es un modelo de lenguaje: no genera texto, no razona en lenguaje natural, no soporta tool calling ni capacidades multilingues, y no debe evaluarse con benchmarks de LLM.
- Especifico del entorno: el agente esta sobreajustado a `LunarLander-v2` (espacio de 8 observaciones y 4 acciones). Cambios en la version de Gymnasium/Gym (0.22 frente a 0.29.1), en Box2D o en la fisica del simulador pueden alterar el comportamiento y las recompensas; el autor insiste en fijar la version del entorno.
- La politica es voraz en evaluacion, mientras que el cuaderno original muestrea de la distribucion de acciones; los resultados no son directamente intercambiables.
- Funciones manuales de extraccion de caracteristicas (margen de frenado, deriva, movimiento vertical simplificado) introducen suposiciones sobre la dinamica; no hay garantia de generalizacion a variantes del entorno con empuje no constante o plataforma inclinada.
- Penalizaciones aplicadas durante el entrenamiento (contactos nuevos a alta velocidad) no se aplican en evaluacion, de modo que la recompensa reportada no refleja ese termino de entrenamiento.
- La optimizacion del estadistico media menos desviacion tipica no maximiza la tasa de aterrizaje: la unidad 1 completo mas aterrizajes en el conjunto retenido.
- Algunas tasas de exito se miden con datos de 10.000 vuelos pero los intervalos de confianza son anchos; conclusiones sobre superioridad de algoritmos requeririan multiples ejecuciones de entrenamiento independientes.
- La licencia no esta especificada en la informacion disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Riesgo de alucinacion no aplica (agente de control), pero si el riesgo de generalizar el exito en este entorno a otros dominios de control.
- El tamano de repositorio reportado (0,0 GB) sugiere que la plataforma no esta contando correctamente los ficheros; conviene comprobar los archivos adjuntos antes de asumir que el paquete completo esta disponible.
- Estado del arte: 0 descargas y 0 likes en el momento de consulta; es un artefacto de curso, no un modelo mantenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daniele-04/ppo-LunarLander-v2-PyTorch
- Version anterior (unidad 1) del autor: https://huggingface.co/Daniele-04/ppo-LunarLander-v2/tree/3708e5d57812904af97ca6b84ce10e7890c486a6
- Video de repeticion: https://huggingface.co/Daniele-04/ppo-LunarLander-v2-PyTorch/resolve/main/replay.mp4
- Ficheros auxiliares citados en la model card: `./replay.mp4`, `./results.json`, `./selection.json`, `./training.json`, `./flights.csv`, `./protocol.json`, `./policy.pt` (rutas relativas al repositorio)
- Unidad 8 del Deep RL Course (CleanRL): https://huggingface.co/learn/deep-rl-course/en/unit8/hands-on-cleanrl
- Comprobador del curso: https://huggingface.co/spaces/ThomasSimonini/Check-my-progress-Deep-RL-Course/blob/main/app.py
