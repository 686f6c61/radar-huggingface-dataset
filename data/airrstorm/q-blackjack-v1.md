# AirrStorm/q-Blackjack-v1

## Resumen

q-Blackjack-v1 es un agente de aprendizaje por refuerzo basado en Q-learning tabular, entrenado para jugar al entorno Blackjack-v1 de Gymnasium. Lo publica el usuario AirrStorm en Hugging Face y no es un modelo de lenguaje: no contiene una red neuronal ni pesos en el sentido habitual, sino una tabla Q serializada en un fichero pickle. Su relevancia es, por tanto, didáctica y de referencia: sirve como ejemplo mínimo reproducible de un agente de RL clásico y como artefacto listo para cargar en un pipeline de Gymnasium.

El agente se ha evaluado sobre 20.000 manos con una recompensa media de -0,058 +/- 0,951, lo que indica un comportamiento prácticamente equivalente al de una política de referencia neutra en Blackjack-v1 (recompensa esperada cercana a cero con las reglas natural=False, sab=False). No se trata de un agente optimizado para maximizar ganancias, sino de un resultado de entrenamiento tabular estándar.

Al no disponer de arquitectura transformer, parámetros, contexto ni capacidades generativas, esta ficha adapta la estructura habitual para describir con rigor qué es y qué no es el artefacto, y para evitar que se confunda con un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q indexada por estado discreto) |
| Parametros totales | no disponible (no es una red neuronal; el tamano depende de la tabla Q serializada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno Blackjack-v1 con estado discreto) |
| Tipos de cuantizacion | no disponible (no aplica; pesos en pickle) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente implementa Q-learning tabular sobre el entorno Blackjack-v1 de Gymnasium con las opciones `natural=False` y `sab=False`. La tabla Q mapea cada estado discreto del entorno (suma del jugador, carta visible del crupier y si el jugador tiene un as usable) a los valores Q de las acciones disponibles (pedir o plantarse). La política resultante es greedy: en cada paso se selecciona `argmax` sobre la fila de la tabla correspondiente al estado actual.

No se especifican en la informacion disponible hiperparámetros de entrenamiento (tasa de aprendizaje, factor de descuento, política de exploración, número de episodios) ni la composición del dataset, ya que el entorno genera las transiciones de forma estocástica. Tampoco se documenta el uso de RLHF, DPO ni técnicas de optimización adicionales, que no aplican a este tipo de agente.

## Capacidades

- Selección de acción discreta (pedir o plantarse) en el entorno Blackjack-v1.
- Política greedy derivada de una tabla Q entrenada.
- Carga directa mediante `pickle` y `huggingface_hub.hf_hub_download`.
- Integración con Gymnasium a través de `gym.make(model["env_id"], natural=..., sab=...)`.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle del entorno.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo mínimo y reproducible de Q-learning tabular para ilustrar la construcción de una tabla Q y la extracción de una política greedy.
- Verificación de pipelines de RL: permite comprobar que un entorno Gymnasium, la carga desde Hugging Face y la selección de acciones funcionan de extremo a extremo.
- Baseline en experimentos de Blackjack: al tener una recompensa media cercana a cero, puede usarse como referencia frente a agentes con redes neuronales o métodos de Monte Carlo.
- Pruebas de integración de `huggingface_hub`: el flujo de descarga y deserialización con `pickle` es un caso sencillo para validar conectividad y permisos.
- Reproducción de resultados: el autor declara la evaluación sobre 20.000 manos, lo que facilita replicar la métrica en un entorno controlado.
- Material de comparación entre algoritmos tabulares: útil para contrastar Q-learning con SARSA u otros métodos sobre el mismo entorno discreto.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Blackjack-v1 | mean_reward | -0,06 +/- 0,95 |

La evaluacion se realizo sobre 20.000 manos segun la model card.

## Requisitos de hardware

- No requiere GPU: la inferencia consiste en una consulta a un diccionario o array en memoria.
- Cabe en cualquier CPU moderna y en entornos con pocos cientos de MB de RAM.
- No aplica VRAM estimada para inferencia con cuantizacion, al no ser una red neuronal.
- No requiere A100, H100 ni RTX 4090; cualquier equipo de desarrollo es suficiente.
- Despliegue mediante Python con `gymnasium`, `numpy`, `huggingface_hub` y `pickle`.
- No aplican vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput no disponibles; en la practica la seleccion de accion es prácticamente instantánea.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q-Blackjack-v1 (AirrStorm) | Q-learning tabular | Blackjack-v1 | -0,06 +/- 0,95 | no disponible | Hugging Face |
| Agentes Q-learning tabulares de la comunidad | Q-learning tabular | Blackjack-v1 | no disponible | variable | Hugging Face |
| Agentes de policy gradient (p. ej. PPO) | Red neuronal | Blackjack-v1 | no disponible | variable | Repositorios de RL |

No se dispone de datos comparativos verificados con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- La recompensa media cercana a cero sugiere un agente sin ventaja clara frente a una política neutra; no debe presentarse como un jugador optimizado.
- Los resultados declarados por el autor no estan verificados (`verified: false`).
- La licencia no esta especificada, lo que impide confirmar si se permite el uso comercial.
- El artefacto se distribuye como `pickle`; la deserializacion de ficheros pickle de origen no confiable conlleva riesgos de seguridad.
- La tabla Q esta acoplada al entorno Blackjack-v1 con `natural=False` y `sab=False`; cambiar esas opciones invalida la politica.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes.
- No se documentan sesgos, alucinaciones ni limitaciones idiomáticas porque no procesa lenguaje; cualquier afirmacion en ese sentido carece de base.

## Enlaces

- Hugging Face: https://huggingface.co/AirrStorm/q-Blackjack-v1
- Entorno Blackjack-v1 de Gymnasium: https://gymnasium.farama.org/environments/toy_text/blackjack/
- Documentacion de `huggingface_hub`: https://huggingface.co/docs/huggingface_hub
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
