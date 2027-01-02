# clementkao1/deep-rl-course-taxi-v3

## Resumen

`clementkao1/deep-rl-course-taxi-v3` es un agente de aprendizaje por refuerzo tabular basado en Q-learning, entrenado sobre el entorno `Taxi-v3` de Gymnasium. Lo publica el usuario `clementkao1` como artefacto reproducible de la receta oficial de la Unidad 2 del curso Deep RL de Hugging Face, con semilla de entrenamiento 42 y 25.000 episodios.

No es un modelo de lenguaje ni una red neuronal: la politica resultante es una tabla Q inicializada a cero y actualizada mediante Q-learning, con capacidad para los 500 estados discretos y 6 acciones del entorno `Taxi-v3`. Su relevancia es pedagogica y de verificacion: permite reproducir una referencia de rendimiento (retorno medio 7,56 sobre 100 semillas oficiales) sin necesidad de GPU.

El repositorio ocupa 0,0 GB, no registra descargas ni likes y no declara licencia ni idiomas. Es un ejemplo minimo de trazabilidad de experimentos de RL, no un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (politica derivada de una Q-table de 500 estados x 6 acciones) |
| Parametros totales | 3.000 entradas de la tabla Q (500 estados x 6 acciones); no son parametros de red neuronal |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (entorno episodico con limite de 99 pasos por episodio) |
| Tipos de cuantizacion | no disponible (tabla de valores discretos; no requiere cuantizacion) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (libreria declarada: `q-learning`; no se especifica el formato del checkpoint) |

## Arquitectura y entrenamiento

La politica se entrena con Q-learning tabular clasico partiendo de una Q-table inicializada a cero, sin red neuronal ni funcion de aproximacion. El bucle de entrenamiento ejecuta 25.000 episodios sobre `Taxi-v3` siguiendo la receta oficial de la Unidad 2 del curso Deep RL de Hugging Face, con semilla 42 y el limite estandar de 99 pasos por episodio. Se desconoce el valor exacto de hiperparametros como la tasa de aprendizaje o la politica epsilon-greedy porque la model card no los detalla.

La evaluacion se realiza de forma greedy sobre las 100 semillas oficiales del entorno. El autor reporta que el checkpoint se recargo y reprodujo la evaluacion, lo que da cierta garantia de reproducibilidad frente a un simple guardado sin verificacion. Se indica tambien que se uso asistencia de codigo para adaptar el notebook oficial a un script reproducible.

## Capacidades

- Resolucion del entorno `Taxi-v3` de Gymnasium: recoger y dejar pasajeros en una cuadricula 5x5 con 4 destinos posibles, dentro de un horizonte de 99 pasos.
- Politica determinista derivada de la tabla Q (seleccion greedy de la accion con mayor valor en cada estado).
- Soporte de inferencia discreta: dado un estado entero de 0 a 499, devuelve una de las 6 acciones del espacio de acciones.
- No soporta generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio ni tool calling.
- No es multilingue por naturaleza: no procesa lenguaje.
- No implementa agentes con razonamiento multi-paso ni planificacion de horizonte largo mas alla del episodio del entorno.

## Casos de uso

- Reproduccion pedagogica del curso: sirve como checkpoint de referencia para comprobar que un script propio de Q-learning alcanza alrededor de 7,56 de retorno medio en `Taxi-v3`; es util porque la semilla y el numero de episodios estan fijados.
- Linea base (baseline) en investigacion de RL: permite comparar algoritmos mas complejos (DQN, PPO, tabulares con distinto esquema de exploracion) contra un punto de partida simple y sin GPU.
- Pruebas de regresion de pipelines de RL: al ser un artefacto pequeno y determinista, encaja en tests de integracion que verifiquen que el entorno `Taxi-v3` y el cargador de checkpoints funcionan tras actualizar dependencias de Gymnasium.
- Demostraciones y talleres: muestra de forma tangible la diferencia entre entrenamiento y evaluacion greedy, y el efecto de la varianza entre semillas (desviacion tipica de 2,71 sobre el retorno medio).
- Ensenanza de evaluacion estadistica en RL: el par media/desviacion (7,56 +/- 2,71) y el calculo de media menos desviacion (4,85) son un caso concreto para explicar por que no basta reportar un unico episodio.
- Verificacion de entornos simulados: util en equipos que integran entornos de Gymnasium para validar el espacio de estados, el limite de 99 pasos y la politica de recompensas antes de escalar a modelos neuronales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados externamente):

| Metrica | Valor | Tarea | Dataset | Verificado |
|---|---|---|---|---|
| Mean Reward | 7,56000000 +/- 2,70673235 | Reinforcement Learning | Taxi-v3 | no |

El autor indica ademas que la evaluacion greedy se realizo sobre las 100 semillas oficiales, con una media menos desviacion tipica de 4,8533, y que el checkpoint se recargo y reprodujo los resultados. El maximo teorico de `Taxi-v3` es 20 de retorno con 0 pasos (recoger y dejar en un solo paso con el pasajero ya en el taxi); no hay en la informacion proporcionada un objetivo de referencia declarado por el autor para comparar.

## Requisitos de hardware

- VRAM: 0 GB; el artefacto es una tabla Q de 3.000 entradas y el repositorio ocupa 0,0 GB.
- No requiere GPU: se ejecuta en CPU, incluida cualquier maquina portatil o contenedor de CI.
- GPU recomendadas: no aplica; ninguna GPU de A100, H100 o RTX 4090 aporta ventaja para una tabla de 500 estados.
- Cabe en cualquier hardware, incluidos entornos sin acelerador.
- Despliegue: no se indica soporte en vLLM, llama.cpp, Ollama o TGI porque no son aplicables; el uso esperado es cargar el checkpoint desde un script de Python con la libreria `q-learning` declarada y la dependencia de Gymnasium (`Taxi-v3`).
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza tabular del modelo, la inferencia se reduce a una consulta indexada en la tabla Q.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tabla | Contexto | Rendimiento en Taxi-v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `clementkao1/deep-rl-course-taxi-v3` | Q-learning tabular | 3.000 entradas (500 x 6) | no aplica | 7,56 +/- 2,71 (100 semillas oficiales, no verificado) | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otros checkpoints de la receta oficial del curso | Q-learning tabular | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible | no disponible |
| Baseline aleatorio en `Taxi-v3` | Politica uniforme | 0 parametros | no aplica | no disponible en la informacion proporcionada | no disponible | entorno Gymnasium |
| Politicas neuronales (DQN) sobre `Taxi-v3` | Deep Q-Network | no disponible en la informacion proporcionada | no aplica | no disponible en la informacion proporcionada | no disponible | no disponible |

No se dispone de datos de comparativas publicadas en la informacion proporcionada mas alla de las filas indicadas; las alternativas neuronales y los baselines se listan como categorias, no como resultados verificados.

## Limitaciones y advertencias

- Sesgo de entorno: la politica solo es valida para `Taxi-v3` con su configuracion concreta (cuadricula 5x5, 4 destinos, limite de 99 pasos); trasladarla a una variante del entorno no es valido sin reentrenar.
- Dependencia de la rejilla de estados: al ser tabular, cualquier cambio en el espacio de observaciones o acciones invalida la tabla Q.
- Riesgo de sobreajuste al conjunto de evaluacion: el autor evalua sobre las 100 semillas oficiales que suelen usarse como referencia en el curso, de modo que el retorno reportado no es una medida independiente en semillas nuevas.
- Varianza alta: la desviacion tipica de 2,71 frente a una media de 7,56 indica un rendimiento muy irregular entre episodios; el retorno minimo esperado ronda 4,85 (media menos desviacion), lejos de una ejecucion consistente.
- Rendimiento absoluto: un retorno medio de 7,56 esta por debajo de una politica optima en `Taxi-v3`; el checkpoint es una referencia de curso, no un agente de calidad de produccion.
- Proceso de entrenamiento no verificado: los resultados del `model-index` figuran con `verified: false` y no hay evaluacion independiente publicada.
- Licencia no declarada: no se especifica licencia en el repositorio, por lo que no hay permiso explicito para uso comercial; conviene contactar con el autor antes de reutilizarlo en un producto.
- Hiperparametros incompletos: la model card no documenta tasa de aprendizaje, factor de descuento, politica de exploracion ni semilla de evaluacion, lo que limita la reproduccion exacta fuera del notebook oficial.
- Ausencia de validacion frente a deriva: no hay pruebas de robustez ante perturbaciones de recompensas ni de calidad de la politica de desempate cuando hay valores Q iguales (empates frecuentes con inicializacion a cero).
- El repositorio no incluye idiomas ni metadatos de despliegue; su uso esta pensado para scripts de Python, no para servicios gestionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clementkao1/deep-rl-course-taxi-v3
- Receta oficial del curso (Unidad 2): https://huggingface.co/learn/deep-rl-course/en/unit2/hands-on
