# hjkim123123/connectailab-rl-aiworklab-v1-lunarlander

## Resumen

`connectailab-rl-aiworklab-v1-lunarlander` es un agente de aprendizaje por refuerzo entrenado con DQN (Deep Q-Network) para resolver el entorno LunarLander-v3 de Gymnasium, cuyo objetivo es controlar una nave y posarla suavemente en una plataforma lunar. Lo publica el usuario `hjkim123123` como material asociado a un curso de IA de refuerzo impartido por CONNECT AI LAB y AI CITY BUILDERS («강화학습 AI 5강»), y su autor lo describe como el «cerebro» entrenado manualmente durante la clase.

Técnicamente es un modelo muy pequeño: una red neuronal multicapa con arquitectura 8 → 128 → 128 → 4 con activaciones ReLU, que recibe 8 variables numéricas de estado (posición x e y, velocidades x e y, ángulo, velocidad angular y contacto de cada una de las dos patas) y produce 4 valores Q para las acciones (no hacer nada, encender motor izquierdo, central o derecho). La selección de acción es por `argmax` sobre las salidas.

Su relevancia es didáctica más que industrial: sirve como referencia reproducible de un pipeline clásico de DQN (hiperparámetros de entrenamiento incluidos, código de carga y comprobación de rendimiento) para quien quiera estudiar o comparar agente simples de refuerzo en entornos de control continuo discreto. El autor declara una recompensa media de 215,6 en 10 episodios no vistos, por encima del umbral de éxito de 200 habitualmente usado en LunarLander, aunque el resultado está marcado como no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected tipo DQN: 8 → 128 → 128 → 4 con activaciones ReLU |
| Parametros totales | No disponible de forma explicita (calculable: ~17.924 parametros con las capas indicadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible (politica por paso, estado de 8 valores) |
| Tipos de cuantizacion | No disponible (se distribuye el `state_dict` en precision nativa de PyTorch) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `model.pt` (state_dict de PyTorch) |

## Arquitectura y entrenamiento

El agente es una Deep Q-Network (DQN) compuesta por tres capas lineales (`nn.Linear(8, 128)`, `nn.Linear(128, 128)`, `nn.Linear(128, 4)`) con ReLU entre ellas, tal y como muestra el fragmento de código de carga que incluye la model card. La entrada son los 8 componentes de observación de LunarLander-v3 y la salida son los 4 valores Q correspondientes a las acciones discretas del entorno. La política en inferencia es simplemente tomar `argmax` sobre esas 4 salidas.

Según la tabla de hiperparámetros de la model card, el entrenamiento usó 200.000 pasos totales, 128 unidades ocultas, tasa de aprendizaje 0,0005, factor de descuento gamma de 0,99, un «기간 de exploración» (periodo de exploración) de 0,3, una periodicidad de actualización de la red objetivo de 500 pasos y un tamaño de lote de 128. La model card no detalla la composición del buffer de replay, el uso de Double DQN, Dueling DQN o mecanismos como priorización de experiencias; tampoco se mencionan algoritmos de RL basados en humanos (RLHF/DPO) ni técnicas de búsqueda o decodificación especulativa, que no aplican aquí.

## Capacidades

- Control de políticas discretas en el entorno LunarLander-v3: selecciona una de 4 acciones (nada, motor izquierdo, motor central, motor derecho) a partir de 8 variables de estado.
- Aprendizaje por refuerzo de tipo value-based (DQN) con entrenamiento registrado y reproductible a partir de los hiperparámetros publicados.
- Inferencia en CPU o GPU mediante PyTorch, cargando un `state_dict` ligero.
- Documentación operativa incluida: código Python de carga, definición del esquema de estado y acción, y un vídeo de repetición (`replay.mp4`) mencionado en la model card.
- No dispone de capacidades de lenguaje natural, visión, audio, tool calling, razonamiento multi-paso ni generación de código; no es un modelo de propósito general.

## Casos de uso

- Docencia y formación en refuerzo profundo: el repositorio ofrece un ejemplo autocontenido (red de 2 capas ocultas, hiperparámetros explícitos y código de carga) ideal para ilustrar el ciclo de DQN en un entorno clásico de Gymnasium.
- Reproducción de resultados en el aula o laboratorio: con los hiperparámetros publicados se puede entrenar de nuevo el agente o comparar variantes (Double DQN, Dueling, ajuste de epsilon) manteniendo LunarLander-v3 como banco de pruebas.
- Investigación comparativa de agentes ligeros: sirve como línea base de referencia (recompensa media 215,6 en 10 episodios no vistos) para contrastar con políticas más sofisticadas.
- Integración en pipelines de simulación: el agente puede insertarse como política de control en entornos simulados de aterrizaje o de control continuo discreto, al ser un módulo de PyTorch cargable en cualquier script.
- Pruebas de sistemas de RL en CI: por su tamaño reducido y dependencia mínima (PyTorch + Gymnasium), es útil como caso de prueba de infraestructura de entrenamiento o evaluación de entornos.
- Material para talleres sobre MLOps ligero: permite ilustrar el ciclo completo de subida y descarga de artefactos con `huggingface_hub` sin necesidad de infraestructura pesada.

## Benchmarks y rendimiento

| Tarea | Dataset / entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Reinforcement learning | LunarLander-v3 | mean_reward | 215,6 (media de 10 episodios no vistos; 200 o más = éxito) | No |

No se han publicado otros resultados de benchmarks en la informacion disponible. El valor 215,6 procede del `model-index` de la model card y está marcado como no verificado por la plataforma.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable (la red tiene del orden de 17.924 parámetros); unos pocos kilobytes en float32, cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no es necesario GPU. Puede ejecutarse en CPU de forma trivial; si se desea acelerar, cualquier GPU con soporte PyTorch (por ejemplo RTX 3060 o superior) es sobrada.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: carga directa con PyTorch mediante `huggingface_hub.hf_hub_download` y `torch.load`, tal como se documenta en la model card. No se mencionan exportaciones a ONNX, TorchScript ni a formatos GGUF; tampoco hace falta vLLM, TGI u Ollama para este tipo de artefacto.
- Latencia y throughput estimados: no disponibles en la información proporcionada, aunque por el tamaño de la red la inferencia es del orden de microsegundos por paso en CPU moderna.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `connectailab-rl-aiworklab-v1-lunarlander` | DQN (MLP 8→128→128→4) | LunarLander-v3 | ~17.924 (derivado) | No aplica | 215,6 de recompensa media en 10 episodios no vistos | No disponible | Hugging Face |
| Soluciones de referencia de Gymnasium / Stable-Baselines3 para LunarLander | PPO / A2C / DQN | LunarLander-v3 | Depende de la configuración | No aplica | No disponible en la información de esta ficha | No disponible | Repositorios de código abierto (no verificado en esta búsqueda) |
| Otros agentes DQN publicados para LunarLander | DQN | LunarLander-v3 | Variables | No aplica | No disponible | Variable | Hugging Face / GitHub |

Solo se dispone con detalle del modelo descrito; las alternativas se indican como categorías generales porque la información proporcionada no incluye sus datos verificados.

## Limitaciones y advertencias

- Especialización total: el agente solo resuelve LunarLander-v3; no generaliza a otros entornos ni tareas. Su entrada está fijada a 8 valores numéricos y su salida a una de 4 acciones.
- No es un modelo de lenguaje: no tiene capacidades de texto, visión, audio, razonamiento ni tool calling.
- Licencia no declarada: la model card no especifica una licencia, por lo que no hay garantía de uso comercial ni de redistribución; debe contactarse con el autor antes de cualquier uso más allá del estudio o la docencia.
- Resultado no verificado: la recompensa media de 215,6 está marcada con `verified: false`. No se documenta la semilla, el número de evaluaciones completas ni la varianza entre episodios, por lo que la cifra debe tomarse como declaración del autor.
- Infraestructura mínima en la card: no se publican detalles sobre buffer, aleatoriedad, regularización ni versiones de librerías, lo que dificulta la reproducción exacta.
- Riesgo de sesgo o alucinación: no aplica en el sentido habitual (no genera texto), pero una política entrenada con 200.000 pasos puede no ser robusta ante perturbaciones o cambios de versión del entorno.
- Documentación parcialmente en coreano: varios campos de la model card y la nomenclatura de métricas están en coreano, lo que puede dificultar su interpretación a lectores hispanohablantes.

## Enlaces

- Hugging Face: https://huggingface.co/hjkim123123/connectailab-rl-aiworklab-v1-lunarlander
- Repositorio CONNECT AI LAB: https://github.com/wonseokjung/connect-tycoon
- AI CITY BUILDERS (curso de refuerzo): https://www.aicitybuilders.com/robot
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
