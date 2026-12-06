# a-emre-ergun/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo entrenado con Q-Learning tabular sobre el entorno Taxi-v3 de Gymnasium. Lo desarrolla a-emre-ergun como ejercicio practico de la Unidad 2 del curso Deep RL de Hugging Face, con una implementacion de Q-Learning escrita desde cero usando NumPy. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una tabla Q serializada que mapea pares estado-accion a valores de recompensa esperada.

El entorno Taxi-v3 es un problema clasico de planificacion discreta con 500 estados posibles y 6 acciones (moverse en cuatro direcciones, recoger y dejar pasajero). El agente aprende una politica que maximiza la recompensa acumulada evitando penalizaciones por pasos innecesarios y por recogidas o entregas invalidas. El resultado declarado es una recompensa media de 7.56 con desviacion tipica de 2.71 sobre 100 episodios.

Su relevancia es fundamentalmente didactica y de referencia: sirve como ejemplo reproducible de Q-Learning tabular, como baseline para comparar algoritmos mas avanzados (DQN, PPO) sobre el mismo entorno y como material de estudio del flujo de publicacion de modelos de RL en Hugging Face. El repositorio ocupa 0.0 GB y contiene un unico artefacto `q-learning.pkl`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q implementada con NumPy, sin red neuronal) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones como maximo; el autor no publica el numero exacto de entradas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de RL sobre entorno discreto, sin contexto textual) |
| Tipos de cuantizacion | no disponible (no aplica; pesos en pickle sin cuantizar) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | pickle (`.pkl`) con un diccionario que contiene `env_id` y `qtable` |

## Arquitectura y entrenamiento

La arquitectura es Q-Learning tabular clasico. El agente mantiene una tabla Q indexada por estado y accion, inicializada a ceros o valores arbitrarios, y la actualiza mediante la regla de Bellman con una tasa de aprendizaje alfa y un factor de descuento gamma. La exploracion se gestiona tipicamente con una politica epsilon-greedy con decaimiento. El entorno Taxi-v3 tiene 500 estados discretos y 6 acciones, de modo que la tabla Q tiene como maximo 3000 entradas. La implementacion es propia, escrita con NumPy, sin dependencias de frameworks de deep learning.

No se dispone de informacion sobre el numero de episodios de entrenamiento, los hiperparametros exactos (alfa, gamma, epsilon inicial y final, tasa de decaimiento), la semilla aleatoria ni la composicion del dataset, porque la model card no los detalla. Tampoco se documenta el uso de tecnicas como Double Q-Learning, SARSA o experience replay, que no aplican a un agente tabular basico. La evaluacion declarada se realizo sobre 100 episodios y no esta verificada por el hub (`verified: false`).

## Capacidades

- Resolucion del entorno Taxi-v3: el agente aprende una politica que recoge al pasajero y lo deja en el destino con la recompensa acumulada maxima.
- Toma de decisiones discreta en 500 estados y 6 acciones.
- Aprendizaje por refuerzo off-policy con actualizacion de tabla Q.
- Serializacion y carga via `pickle` y `huggingface_hub`.
- No soporta generacion de texto, razonamiento linguistico, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso en el sentido de LLM; el bucle de decision es el del propio entorno de RL.
- No tiene capacidades multilingues ni modo thinking.
- No dispone de vision, audio ni ninguna modalidad adicional.

## Casos de uso

- Docencia de Q-Learning: usar el agente como ejemplo ejecutable para explicar la regla de actualizacion de Bellman, la exploracion epsilon-greedy y el concepto de politica optima en un entorno discreto y de bajo coste computacional.
- Baseline de comparacion: servir como referencia de rendimiento (recompensa media 7.56) frente a algoritmos mas avanzados como DQN o PPO entrenados sobre Taxi-v3, para medir la mejora que aporta el aprendizaje profundo.
- Verificacion de pipelines de RL: integrar la carga del `.pkl` en un script de evaluacion automatizada que compruebe que el agente alcanza el umbral de recompensa esperado antes de desplegar variantes mas complejas.
- Reproducibilidad de experimentos: reutilizar el artefacto para validar que un entorno Gymnasium concreto se comporta igual en distintas maquinas, ya que la tabla Q es determinista una vez cargada.
- Material de formacion en Hugging Face Hub: ilustrar el flujo completo de publicacion de un modelo de RL (model card, model-index, artefacto pickle) para quienes siguen el curso Deep RL.
- Pruebas de integracion de `huggingface_hub`: usar `hf_hub_download` con este repositorio pequeno para validar la descarga y deserializacion en entornos de CI sin coste de ancho de banda.
- Simulacion de planificacion de rutas discretas: adaptar la logica de la tabla Q a problemas de navegacion en rejilla con recogida y entrega, como prototipo de planificadores simples.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados por el hub):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7.56 +/- 2.71 (100 episodios) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. La tabla Q es un artefacto pickle de tamano despreciable (el repositorio completo ocupa 0.0 GB) y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente. Funciona igualmente en A100, H100 o RTX 4090, pero no se aprovecha el hardware.
- Cabe en cualquier GPU consumer y en cualquier CPU, incluidos entornos embebidos y contenedores ligeros.
- Opciones de despliegue: script Python con `gymnasium`, `pickle` y `huggingface_hub`. No aplica vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles de forma publicada. Por la naturaleza tabular, la inferencia por paso es una consulta a diccionario o array de NumPy, del orden de microsegundos; el cuello de botella real es el paso del entorno Gymnasium.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|---|
| q-Taxi-v3 (este) | Q-Learning tabular | Taxi-v3 | tabla Q de hasta 500x6 | no aplica | mean_reward 7.56 +/- 2.71 | no disponible |
| Agentes Q-Learning tabulares de referencia del curso Deep RL | Q-Learning tabular | Taxi-v3 | tabla Q de hasta 500x6 | no aplica | no disponible en esta busqueda | no disponible |
| DQN sobre Taxi-v3 | Red neuronal profunda | Taxi-v3 | variable segun implementacion | no aplica | no disponible en esta busqueda | no disponible |
| PPO sobre Taxi-v3 | Policy gradient | Taxi-v3 | variable segun implementacion | no aplica | no disponible en esta busqueda | no disponible |

No se dispone de resultados numericos publicados de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- El resultado de recompensa media (7.56 +/- 2.71) no esta verificado por Hugging Face (`verified: false`); procede unicamente de la declaracion del autor.
- La desviacion tipica de 2.71 es alta respecto a la media, lo que indica una politica con varianza considerable entre episodios y margen de mejora.
- El agente solo funciona en Taxi-v3; no generaliza a otros entornos ni a variantes con distinto numero de estados o acciones.
- No es un modelo de lenguaje: no procesa texto, no responde a prompts y no debe presentarse como tal en ningun pipeline de NLP.
- La licencia no esta declarada, por lo que el uso comercial queda sin marco legal explicito y requiere contactar con el autor.
- El formato pickle implica riesgo de seguridad al deserializar archivos de origen no confiable; conviene cargarlo solo desde fuentes verificadas o en entornos aislados.
- No se documentan los hiperparametros de entrenamiento ni la semilla, lo que dificulta la reproducibilidad exacta del resultado.
- No hay informacion sobre sesgos, pero al tratarse de un entorno sintetico y determinista el concepto de sesgo de datos no aplica de la forma habitual en modelos entrenados con corpus reales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/a-emre-ergun/q-Taxi-v3
- Curso Deep RL de Hugging Face (Unidad 2, contexto del entrenamiento): https://huggingface.co/learn/deep-rl-course/unit2/introduction
- Entorno Taxi-v3 en Gymnasium: https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de `huggingface_hub` para descarga de artefactos: https://huggingface.co/docs/huggingface_hub
