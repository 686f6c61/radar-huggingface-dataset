# HanningLiu/q-Taxi-v4

## Resumen

q-Taxi-v4 es un agente de aprendizaje por refuerzo basado en Q-Learning tabular, entrenado para resolver el entorno Taxi-v4 de Gymnasium. Lo publica el usuario HanningLiu en Hugging Face y no es un modelo de lenguaje ni una red neuronal profunda: se trata de un artefacto serializado (un fichero `q-learning.pkl`) que contiene la tabla Q aprendida junto con los metadatos del entorno. Su proposito es servir como referencia reproducible de un agente que resuelve la tarea de recoger y dejar pasajeros en una cuadricula de 5x5 con cuatro ubicaciones de recogida y entrega.

El entorno Taxi-v4 es un clasico de control discreto con 500 estados posibles y 6 acciones; el agente debe aprender una politica que maximice la recompensa acumulada, penalizando cada paso con -1 y premiando la entrega correcta con +20. Este tipo de artefactos se usa sobre todo en docencia, pruebas de infraestructura de RL y como baseline minimo en pipelines de evaluacion.

La relevancia de esta ficha es acotada: no hay arquitectura transformer, no hay parametros en el sentido habitual ni contexto de tokens, y el repositorio ocupa 0.0 GB. La model card es la plantilla automatica generada por el entrenador de Hugging Face y no aporta informacion adicional sobre hiperparametros, semillas o regimen de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q sobre estados y acciones discretos) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones como maximo; el autor no declara el numero de entradas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (no aplica; los valores Q se almacenan en el pickle) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | fichero `q-learning.pkl` (pickle de Python) |
| Entorno | Gymnasium Taxi-v4 |
| Espacio de estados | discreto, 500 estados |
| Espacio de acciones | discreto, 6 acciones |
| Metodo de carga | `load_from_hub(repo_id="HanningLiu/q-Taxi-v4", filename="q-learning.pkl")` |

## Arquitectura y entrenamiento

La arquitectura es Q-Learning tabular, un algoritmo de diferencias temporales off-policy que estima el valor de pares (estado, accion) mediante actualizaciones de la forma Q(s,a) <- Q(s,a) + alpha * (r + gamma * max_a' Q(s',a') - Q(s,a)). No hay red neuronal, ni funcion de aproximacion, ni descenso de gradiente. El estado se representa de forma discreta y la politica resultante es greedy respecto a la tabla Q aprendida.

La model card no documenta el numero de episodios, la tasa de aprendizaje (alpha), el factor de descuento (gamma), la politica de exploracion (epsilon-greedy u otra), la semilla ni la composicion del dataset de entrenamiento. Tampoco se indica si el agente se entreno con el entorno estocastico por defecto o con `is_slippery=False`, un detalle que la propia model card advierte comprobar antes de reutilizar el modelo. No consta RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Resolucion del entorno Taxi-v4: aprende una politica que recoge al pasajero y lo entrega en el destino correcto dentro de una cuadricula de 5x5.
- Control discreto con recompensa dispersa: maneja la senal de recompensa +20 por entrega y -1 por paso.
- Inferencia determinista: dada una observacion discreta, devuelve la accion de mayor valor Q.
- Serializacion portable: el artefacto se carga con `load_from_hub` y se integra directamente en Gymnasium.
- No soporta tool calling, function calling, agentes multi-paso en el sentido de LLM, ni capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo minimo y reproducible de Q-Learning tabular para explicar diferencias temporales, exploracion y convergencia de la tabla Q en un entorno de juguete.
- Baseline en pipelines de evaluacion de RL: se puede comparar la recompensa media de nuevos algoritmos (DQN, PPO, etc.) contra este agente en Taxi-v4 para detectar regresiones.
- Pruebas de integracion de infraestructura: al cargarse con `load_from_hub` y un pickle, es util para validar el flujo de descarga, deserializacion y ejecucion de agentes en un sistema de serving de RL.
- Reproduccion de experimentos docentes: permite a un alumno cargar un agente ya entrenado y analizar la politica resultante sin repetir el entrenamiento.
- Verificacion de compatibilidad de Gymnasium: util para comprobar que la version del entorno Taxi-v4 instalada coincide con la esperada por el agente (`model["env_id"]`).
- Demostraciones de agentes en entornos discretos: para articulos o tutoriales que necesiten un agente funcional de bajo coste computacional y sin dependencias de GPU.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index (no verificados) son los siguientes:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7.54 +/- 2.69 |

No se han publicado otros resultados de benchmarks en la informacion disponible. No se aportan datos de MMLU, HumanEval, GSM8K ni de ninguna otra tarea de lenguaje, ya que no aplican a este artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (no requiere GPU; la tabla Q se resuelve en CPU).
- GPU recomendadas: ninguna; cualquier CPU es suficiente.
- Cabe en GPU de consumo: si, pero es innecesario; el cuello de botella es la deserializacion del pickle y la busqueda en la tabla.
- Opciones de despliegue: script Python con `huggingface_hub` y `gymnasium`; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del hardware y del bucle de interaccion con el entorno, no del modelo en si.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HanningLiu/q-Taxi-v4 | Q-Learning tabular | Taxi-v4 | 7.54 +/- 2.69 (no verificado) | no disponible | Hugging Face |
| Agentes DQN sobre Taxi-v4 | Red neuronal profunda | Taxi-v4 | no disponible en la informacion proporcionada | no disponible | no disponible |
| Agentes PPO sobre Taxi-v4 | Policy gradient | Taxi-v4 | no disponible en la informacion proporcionada | no disponible | no disponible |

No se dispone de datos comparativos verificables de otros agentes publicados para Taxi-v4 en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que el uso comercial queda en un limbo legal hasta que el autor la especifique.
- El resultado de recompensa media (7.54 +/- 2.69) esta marcado como no verificado y procede unicamente del model-index del autor.
- No se documentan hiperparametros, semilla ni numero de episodios, lo que impide reproducir el entrenamiento.
- La model card advierte que puede ser necesario ajustar atributos del entorno (por ejemplo `is_slippery=False`); si el agente se entreno con una configuracion distinta a la usada en evaluacion, el rendimiento puede degradarse.
- El artefacto es un pickle de Python: cargarlo ejecuta codigo de deserializacion, por lo que solo debe hacerse desde fuentes de confianza.
- No generaliza fuera de Taxi-v4; no es un modelo de lenguaje y no admite prompts, contexto ni instrucciones en lenguaje natural.
- No hay informacion sobre sesgos, alucinacion ni limitaciones idiomaticas porque no procesa lenguaje.
- El repositorio ocupa 0.0 GB, lo que sugiere que el fichero `q-learning.pkl` puede no estar realmente subido o es de tamano despreciable; conviene verificarlo antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HanningLiu/q-Taxi-v4
- Documentacion de Gymnasium Taxi-v4: https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de `load_from_hub` (huggingface_hub): https://huggingface.co/docs/huggingface_hub
- No se han encontrado papers, blogs, repos ni demos adicionales en la informacion proporcionada.
