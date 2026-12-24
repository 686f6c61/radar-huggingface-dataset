# Daniele-04/dqn-SpaceInvadersNoFrameskip-v4

## Resumen

DQN para SpaceInvadersNoFrameskip-v4 es un agente de aprendizaje por refuerzo profundo entrenado con Stable-Baselines3 sobre el entorno Atari Space Invaders determinista (v4). Lo publica el usuario Daniele-04 como experimento de la unidad 3 del curso de Deep RL de Hugging Face, combinando un DQN online entrenado desde cero con un refinamiento offline sobre demostraciones generadas en un emulador separado. El repositorio no ocupa espacio apreciable (0.0 GB) y no registra descargas ni valoraciones en el momento de la consulta.

No es un modelo de lenguaje: es una politica convolucional que recibe cuatro fotogramas consecutivos en escala de grises de 84 x 84 pixeles, estima seis valores Q (uno por accion) y selecciona el maximo en modo greedy. Su relevancia practica reside en el analisis detallado que acompania a los pesos: documenta una puntuacion media de 19.328,50 +/- 147,45 en diez partidas greedy completas, pero tambien cuantifica con rigor la dependencia del entorno determinista (caida a 546,20 con acciones sticky al 25 %) y el solapamiento del 95,669 % de las pilas de observaciones con los ejemplos usados en el aprendizaje offline.

La ficha refleja tanto el resultado declarado como las advertencias de generalizacion que el propio autor publica en la model card, con ficheros JSON de evaluacion y auditoria incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (DQN con encoder convolucional congelado durante el refinamiento offline); procesa pilas de 4 fotogramas de 84 x 84 en escala de grises y produce 6 valores Q |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 4 observaciones consecutivas (pila de fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiquetado como en, it en metadatos; no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | pesos de Stable-Baselines3 cargables con `DQN.load` y `predict` (formato zip de SB3) |

## Arquitectura y entrenamiento

El agente sigue el esquema DQN clasico de Atari: un encoder convolucional compartido procesa la pila de cuatro fotogramas de 84 x 84 en grises y una cabeza linear estima seis valores Q, uno por accion del espacio de acciones de SpaceInvadersNoFrameskip-v4. En inferencia greedy se elige siempre la accion con el Q maximo; los pesos guardados no contienen estado del emulador, direcciones de memoria, lista de acciones, semilla, reloj, procedimiento de busqueda ni tablas de consulta de observaciones.

El entrenamiento tuvo dos fases. La primera fue un DQN online iniciado en una Tesla T4 de Google Colab; la ultima validacion GPU guardada corresponde a 3,1 millones de decisiones, aunque la sesion gratuita termino antes de alcanzar el objetivo de 10 millones. El checkpoint de Colab seleccionado tenia 1,6 millones de decisiones y se limito a 4 millones el conjunto elegible antes de la evaluacion del curso (una continuacion en CPU habia llegado a 4,584 millones, excluida por el tope). La segunda fase fue un refinamiento offline: se generaron 57.307 transiciones propias (y 2.238 rutas de recuperacion verificadas tras desviaciones) mediante beam search con estados guardados del simulador, recompensas de entrenamiento e informacion sobre formaciones enemigas; todas las demostraciones se reprodujeron en el entorno original. El encoder convolucional permanece congelado y la actualizacion combinada de DQN mezcla objetivos de un paso y multistep con una perdida de margen amplio, mas un ajuste de minimos cuadrados regularizado para reforzar decisiones dificiles y una red de confianza aprendida que reduce la correccion fuera de las demostraciones. Al plegar esa red en la red Q se conservaron todas las elecciones greedy sobre los ejemplos de entrenamiento.

## Capacidades

- Control de politica en el entorno Atari SpaceInvadersNoFrameskip-v4: seleccion greedy de acciones a partir de pilas de cuatro fotogramas en grises de 84 x 84.
- Inferencia autocontenida mediante `DQN.load` y `predict` de Stable-Baselines3, sin estado auxiliar del emulador.
- Evaluacion reproducible con la opcion `--deterministic` de RL Zoo (semilla 0) y con el evaluador de Hugging Face.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision general, tool calling, agentes, capacidades multilingues ni modo de razonamiento extendido.
- El autor reporta repeticion de los mismos retornos en distintos arranques iniciales: 4 retornos distintos en el barrido de 30 partidas con esperas iniciales de 1 a 30 fotogramas.

## Casos de uso

- Reproduccion del ejercicio de la unidad 3 del curso de Deep RL de Hugging Face: sirve como referencia de un DQN entrenado desde cero y evaluado con RL Zoo en modo determinista.
- Estudio de sobreajuste al determinismo del entorno: la model card compara el rendimiento greedy (19.328,50) con acciones sticky al 25 % (546,20) y con exploracion epsilon del 1 % (685,50 y 837,95 segun semilla), lo que lo convierte en material didactico para medir fragilidad de politicas.
- Auditoria de solapamiento entre entrenamiento y evaluacion: los ficheros `overlap.json` permiten analizar tasas de coincidencia exacta de pilas de observaciones (95,669 % en greedy) y cuantificar fuga de informacion en pipelines de RL offline.
- Benchmark de infraestructura de evaluacion: util para validar integraciones de `stable-baselines3`, RL Zoo v2.8.0 y el evaluador de Hugging Face con `Monitor` y retornos completos sin recorte.
- Docencia y formacion interna en RL profundo: el repositorio incluye `replay.mp4` de la primera partida evaluada (19.345 puntos, unos 12,1 minutos a velocidad de juego) como demostracion visual del comportamiento de la politica.
- Analisis de metodos de refinamiento con busqueda: documenta costes de computo independientes del entrenamiento online y tecnicas de reetiquetado de acciones perturbadoras, aplicable como caso de estudio metodologico.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (metrica `mean_reward`, `verified: false`):

| Entorno / condicion | Partidas | Media | Desviacion poblacional | Media - SD | Mediana | Percentil 10 |
|---|---:|---:|---:|---:|---:|---:|
| Evaluacion del curso, greedy (semilla 0, RL Zoo `--deterministic`) | 10 | 19.328,50 | 147,45 | 19.181,05 | 19.302,5 | 19.120,0 |
| Greedy, semilla separada | 100 | 19.334,90 | 155,63 | 19.179,27 | 19.345,0 | 19.120,0 |
| Greedy, barrido de todas las esperas iniciales | 30 | 19.320,67 | 146,79 | 19.173,88 | 19.345,0 | 19.120,0 |
| Defecto de RL Zoo, 1 % de exploracion | 10 | 685,50 | 364,19 | 321,31 | 572,5 | 346,0 |
| 1 % de exploracion, semilla separada | 100 | 837,95 | 392,37 | 445,58 | 770,0 | 415,5 |
| Acciones sticky al 25 %, greedy | 100 | 546,20 | 238,42 | 307,78 | 550,0 | 242,5 |

Auditoria de solapamiento con los ejemplos de aprendizaje Q offline:

| Evaluacion | Decisiones | Coincidencia exacta | Pilas distintas | Pilas ausentes de los ejemplos offline |
|---|---:|---:|---:|---:|
| Greedy, todas las esperas iniciales | 332.329 | 95,669 % | 43.028 | 1.692 |
| 1 % de exploracion | 108.269 | 30,304 % | 74.149 | 70.137 |
| Acciones sticky al 25 % | 86.854 | 14,275 % | 70.343 | 68.982 |

Intervalos bootstrap condicionales al 95 % para la puntuacion de 100 partidas: 371,4 a 525,8 con 1 % de exploracion y 253,9 a 365,8 con acciones sticky. Ninguna de las diez partidas greedy alcanzo los 108.000 fotogramas nativos. No se han publicado resultados de comparacion frente a otras politicas del entorno en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor no publica el numero de parametros de la red. Al tratarse de un agente convolutional con entrada de cuatro fotogramas de 84 x 84 y cabeza de seis acciones, el requisito realista esta en el rango de unos pocos cientos de megabytes de memoria, pero la cifra no esta verificada en el repositorio.
- GPU utilizadas durante el entrenamiento: Tesla T4 en Google Colab para la fase online; no hay datos de GPU para la fase offline de busqueda.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no verificado; el modelo infiere en CPU con Stable-Baselines3 (la model card menciona una continuacion de entrenamiento en CPU hasta 4,584 millones de decisiones).
- Opciones de despliegue: carga directa con `DQN.load` y `predict` de Stable-Baselines3; evaluacion compatible con RL Zoo v2.8.0 y con el evaluador de Hugging Face.
- Latencia y throughput: no disponibles. Como referencia temporal, la primera partida evaluada dura unos 12,1 minutos a velocidad de juego.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Media reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daniele-04/dqn-SpaceInvadersNoFrameskip-v4 | DQN + refinamiento offline | SpaceInvadersNoFrameskip-v4 determinista | 19.328,50 +/- 147,45 (10 partidas greedy) | no disponible | Hugging Face, 0 descargas |
| Defecto de RL Zoo con 1 % de exploracion (misma politica) | DQN con exploracion | SpaceInvadersNoFrameskip-v4 | 685,50 (10 partidas) | no disponible | evaluacion incluida en el repo |
| Politica DQN puramente online de Stable-Baselines3 / RL Zoo | DQN online | SpaceInvadersNoFrameskip-v4 | no disponible en la informacion facilitada | no disponible | RL Zoo |

El autor advierte que la busqueda sobre el simulador anade un coste de computo considerable, por lo que la comparacion con un DQN puramente online debe hacerse con cautela. No hay referencias externas a otros DQN publicados para este entorno en la informacion disponible.

## Limitaciones y advertencias

- Especializacion extremada en el entorno v4 determinista: un 1 % de exploracion reduce la media a 685,50 (10 partidas) o 837,95 (100 partidas) y un 25 % de acciones sticky a 546,20, frente a 19.328,50 en greedy.
- Solapamiento muy alto con los datos de refinamiento offline: el 95,669 % de las pilas de observaciones de la evaluacion greedy coincide exactamente con ejemplos usados para el aprendizaje Q, lo que limita lo que la puntuacion dice sobre generalizacion.
- Repeticion de situaciones en la evaluacion: los arranques iniciales separados cuatro fotogramas ven la misma secuencia de imagenes durante al menos las ultimas 10.788 decisiones, y el barrido completo solo produce 4 retornos distintos.
- Las pilas ausentes pueden parecerse mucho a ejemplos de entrenamiento, por lo que el recuento de pares exactos subestima la similitud real; la comparacion excluye el replay online y los negativos auxiliares de confianza.
- Metricas marcadas como `verified: false`: las cifras proceden del modelo del autor, no de una verificacion independiente.
- Licencia no especificada: no hay autorizacion explicita para uso comercial ni distribucion derivada; en produccion debe tratarse como uso incierto hasta que el autor publique terminos.
- No es un modelo de proposito general: solo controla SpaceInvaders y no ofrece generacion de texto, vision general, tool calling ni soporte multilingue, pese a las etiquetas `en` e `it`.
- Reproducibilidad de la fase online limitada: sesion de Colab interrumpida, checkpoint seleccionado de 1,6 millones de decisiones frente a un objetivo de 10 millones y checkpoints posteriores a 4 millones excluidos.
- Los intervalos de confianza publicados reflejan muestreo de partidas con pesos fijos; no capturan la variabilidad derivada de la incertidumbre en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Daniele-04/dqn-SpaceInvadersNoFrameskip-v4
- Unidad 3 del curso Deep RL de Hugging Face: https://huggingface.co/learn/deep-rl-course/en/unit3/hands-on
- RL Zoo (script `push_to_hub.py`): https://github.com/DLR-RM/rl-baselines3-zoo/blob/v2.8.0/rl_zoo3/push_to_hub.py
- Ficheros de evaluacion y auditoria referenciados en el repo: `course.json`, `test.json`, `sweep.json`, `default.json`, `exploration.json`, `sticky.json`, `results.json`, `overlap.json`, `uncertainty.json`
- Video de partida evaluada: `replay.mp4`
