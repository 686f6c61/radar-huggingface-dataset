# handsome-potato/q-Taxi-v4

## Resumen

q-Taxi-v4 es un agente de aprendizaje por refuerzo basado en Q-learning, publicado en Hugging Face por el usuario handsome-potato. El modelo resuelve el entorno Taxi-v3/v4 de Gymnasium, un problema clasico de control discreto en el que un taxi debe recoger y dejar pasajeros en una cuadricula de 5x5 con 4 posibles destinos. No es un modelo de lenguaje ni una red neuronal profunda: se trata de una tabla Q almacenada en un fichero pickle (`q-learning.pkl`) que se carga mediante `load_from_hub` y se usa directamente con `gym.make`.

El interes de esta ficha es limitado desde el punto de vista de IA generativa, ya que el artefacto es un agente tabular de juguete con un rendimiento modesto (recompensa media de 7,56 +/- 2,71). Es relevante unicamente como ejemplo de publicacion de agentes de RL en el Hub de Hugging Face y como referencia para pipelines de `reinforcement-learning` con `model-index`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (sin red neuronal) |
| Parametros totales | no disponible (tabla Q discreta, no se reporta numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente utiliza Q-learning, un algoritmo de diferencias temporales off-policy que aprende una funcion de valor accion-estado Q(s, a) de forma tabular. El espacio de estados del entorno Taxi-v3/v4 es discreto (500 estados) y el espacio de acciones tambien (6 acciones: norte, sur, este, oeste, recoger y dejar). No hay red neuronal, ni capas, ni embeddings; el "modelo" es una tabla de valores almacenada en un diccionario serializado con pickle.

La model card no documenta hiperparametros de entrenamiento (tasa de aprendizaje, factor de descuento, politica epsilon-greedy, numero de episodios) ni detalles sobre el proceso de entrenamiento. Tampoco se indica si se utilizo alguna variante como Q-learning con trazas de elegibilidad o Double Q-learning. La unica informacion disponible es el resultado declarado en el `model-index`: recompensa media de 7,56 +/- 2,71 en Taxi-v4.

## Capacidades

- Control discreto en el entorno Taxi-v3/v4 de Gymnasium.
- Seleccion de acciones (movimiento y recogida/entrega de pasajeros) a partir del estado observado.
- Carga directa desde el Hub mediante `load_from_hub(repo_id="handsome-potato/q-Taxi-v4", filename="q-learning.pkl")`.
- Integracion con `gym.make(model["env_id"])` para ejecutar episodios.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso fuera del bucle de RL.
- No tiene capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Docencia de Q-learning: el agente sirve como ejemplo minimo y reproducible para explicar el algoritmo tabular en un curso introductorio de RL, cargandolo desde el Hub y ejecutando episodios en Taxi-v3.
- Pruebas de integracion de pipelines de RL en Hugging Face: util para validar el flujo `load_from_hub` + `gym.make` en entornos de CI antes de publicar agentes mas complejos.
- Benchmark de referencia para entornos Taxi-v3/v4: permite comparar rapidamente nuevas implementaciones de Q-learning contra una linea base publicada, aunque con recompensa media baja (7,56).
- Experimentos de evaluacion de robustez: al tener una recompensa media con desviacion estandar alta (2,71), puede usarse para estudiar la varianza de la politica aprendida en distintos episodios.
- Reproduccion de resultados de la model card: util para verificar el `model-index` declarado y comprobar que la carga del pickle funciona en distintas versiones de Gymnasium.
- Prototipado de agentes tabulares en entornos discretos: como plantilla para adaptar el codigo de carga a otros entornos discretos de Gymnasium con espacio de estados y acciones finitos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7,56 +/- 2,71 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el artefacto es una tabla Q en pickle de tamano despreciable (el repo ocupa 0,0 GB).
- GPU recomendadas: no se requiere GPU; el agente se ejecuta en CPU.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna, incluso en entornos sin aceleracion.
- Opciones de despliegue: carga directa con `huggingface_hub.load_from_hub` y ejecucion con `gymnasium`; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; al ser una consulta a una tabla discreta, la latencia por paso es del orden de microsegundos en CPU, aunque no se reporta medicion oficial.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables publicados en el Hub para el mismo entorno Taxi-v3/v4 con los que establecer una comparativa rigurosa.

## Limitaciones y advertencias

- La model card menciona Taxi-v3 en el titulo y el cuerpo, pero el `model-index` declara Taxi-v4; existe una inconsistencia entre ambos que conviene verificar antes de usar el agente.
- La recompensa media declarada (7,56 +/- 2,71) es baja para Taxi-v3/v4, donde una politica bien entrenada suele alcanzar valores cercanos a 0 o positivos altos; el agente probablemente no ha convergido.
- El resultado esta marcado como `verified: false` en el `model-index`; no ha sido validado de forma independiente.
- La licencia no esta disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- El formato de pesos es pickle, lo que implica riesgos de seguridad al deserializar ficheros de origen no confiable.
- No hay documentacion de hiperparametros ni de reproducibilidad del entrenamiento.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para tareas de generacion.
- La ausencia de idiomas declarados es coherente con un agente de RL, pero impide cualquier evaluacion multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/handsome-potato/q-Taxi-v4
- Repositorio del autor en Hugging Face: https://huggingface.co/handsome-potato
- Entorno Taxi-v3/v4 de Gymnasium (referencia del entorno): https://gymnasium.farama.org/environments/toy_text/taxi/
