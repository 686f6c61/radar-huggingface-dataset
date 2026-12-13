# Alvarome/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo tabular basado en Q-Learning, entrenado sobre el entorno `Taxi-v3` de Gymnasium. Lo desarrolla el usuario Alvarome y se publica en Hugging Face como un artefacto de investigacion y demostracion, no como un modelo de lenguaje. No emplea una arquitectura neuronal ni parametros en el sentido habitual de los transformers: la "politica" aprendida es una tabla Q serializada en un fichero pickle.

El modelo resuelve la tarea clasica de Taxi-v3, un entorno discreto con 500 estados y 6 acciones en el que un taxi debe recoger y dejar pasajeros en cuatro ubicaciones. El agente se entrena durante 25.000 episodios y se evalua en 100 episodios, obteniendo una recompensa media de 7,46 con una desviacion tipica de 2,76. Es relevante como referencia didactica de Q-Learning tabular y como baseline reproducible para comparar con variantes de deep reinforcement learning.

Al tratarse de un algoritmo tabular, su interes practico se limita al entorno Taxi-v3 y a entornos discretos de tamano similar. No soporta texto, codigo, vision ni ningun otro tipo de modalidad, y su licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q, sin red neuronal) |
| Parametros totales | no disponible (tabla de 500 estados x 6 acciones como maximo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno Markoviano de un solo paso) |
| Tipos de cuantizacion | no aplica (pesos en pickle de Python) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

La arquitectura es Q-Learning tabular clasico. El agente mantiene una tabla Q que asigna un valor a cada par estado-accion del entorno Taxi-v3, que cuenta con 500 estados discretos y 6 acciones (moverse al norte, sur, este, oeste, recoger pasajero y dejar pasajero). La actualizacion sigue la regla de Bellman con una tasa de aprendizaje y un factor de descuento no especificados en la model card, y la exploracion se realiza presumiblemente con una politica epsilon-greedy cuyo esquema de decaimiento tampoco se documenta.

El entrenamiento consistio en 25.000 episodios sobre el entorno Taxi-v3. No se menciona el uso de redes neuronales, DQN, Double Q-Learning ni ninguna tecnica de estabilizacion adicional. Tampoco se detalla la composicion del dataset (al ser un entorno sintetico, no hay dataset externo) ni si hubo ajuste de hiperparametros mas alla del numero de episodios. La evaluacion se realizo sobre 100 episodios, reportando una recompensa media de 7,46 y una desviacion tipica de 2,76.

## Capacidades

- Resolucion del entorno Taxi-v3 mediante politica Q tabular.
- Seleccion de accion discreta en funcion del estado observado.
- Aprendizaje por refuerzo offline: la tabla Q ya esta entrenada y se carga directamente.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle episodico del entorno Taxi-v3.
- No tiene capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo minimo de Q-Learning tabular para explicar la actualizacion de Bellman y la exploracion epsilon-greedy en un entorno discreto.
- Baseline de comparacion: permite contrastar el rendimiento de algoritmos mas complejos (DQN, PPO, A2C) sobre Taxi-v3 con una referencia sencilla y reproducible.
- Validacion de pipelines de RL: util para comprobar que un entorno Gymnasium, un bucle de evaluacion y una carga de politica funcionan de extremo a extremo antes de escalar a modelos neuronales.
- Pruebas de integracion de `huggingface_hub`: el snippet de carga con `hf_hub_download` y `pickle` sirve para verificar el flujo de descarga de artefactos en CI.
- Demostraciones interactivas: se puede integrar en un notebook o demo web que muestre al agente jugando episodios de Taxi-v3 en tiempo real.
- Estudio de estabilidad de politica: la desviacion tipica de 2,76 en 100 episodios permite analizar la varianza del retorno y discutir la robustez de la politica aprendida.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7,46 (desv. tip. 2,76) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la tabla Q se carga en memoria RAM como objeto Python.
- GPU: no necesaria; la inferencia es una consulta a un diccionario o array.
- Consumer GPU: irrelevante, funciona en cualquier CPU.
- Despliegue: carga directa con `pickle` y `huggingface_hub`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una busqueda en tabla, la latencia por paso es del orden de microsegundos en CPU.
- Tamano del repositorio: 0,0 GB, lo que confirma que el artefacto es minimo.

## Comparativa con modelos similares

| Modelo | Enfoque | Entorno | Recompensa media | Licencia |
|---|---|---|---|---|
| q-Taxi-v3 | Q-Learning tabular | Taxi-v3 | 7,46 | no disponible |
| DQN sobre Taxi-v3 | Deep Q-Network | Taxi-v3 | no disponible | no disponible |
| PPO sobre Taxi-v3 | Policy gradient | Taxi-v3 | no disponible | no disponible |

No se dispone de resultados publicados de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- El modelo solo funciona en Taxi-v3; no generaliza a otros entornos ni a tareas continuas.
- La tabla Q esta acoplada a la definicion exacta de estados y acciones de Taxi-v3; cualquier cambio en el entorno invalida la politica.
- La recompensa media de 7,46 con desviacion tipica de 2,76 indica una politica funcional pero con varianza notable entre episodios.
- El resultado esta marcado como no verificado (`verified: false`) en el model-index.
- No se declara licencia, por lo que el uso comercial queda sin marco legal explicito.
- No se documentan hiperparametros, semilla ni procedimiento de evaluacion, lo que dificulta la reproducibilidad exacta.
- El formato pickle puede suponer riesgos de seguridad al deserializar ficheros de origen no confiable.
- Al no ser un modelo de lenguaje, no aplican consideraciones de sesgo, alucinacion o contexto linguistico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alvarome/q-Taxi-v3
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de `huggingface_hub`: https://huggingface.co/docs/huggingface_hub
