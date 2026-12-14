# hums1207/smolvla_policy

## Resumen

SmolVLA es un modelo vision-lenguaje-accion (VLA) compacto desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales y estado proprioceptivo. La variante `hums1207/smolvla_policy` es un fine-tuning del modelo base `lerobot/smolvla_base` sobre un dataset propio de tareas de manipulacion textil, concretamente el conjunto `organize_cloth_grasp`, que implica agarrar objetos, deslizar un rodillo por trayectorias y plegar mangas de una prenda.

El modelo resuelve el problema de la politica de imitacion end-to-end: dado un estado articular de 6 dimensiones y tres vistas de camara a 256x256, predice un vector de accion de 14 dimensiones para un robot dual SO-102. Con aproximadamente 450 millones de parametros, esta pensado para inferencia en hardware de consumo, lo que lo hace accesible para laboratorios con presupuesto limitado frente a alternativas VLA de mayor tamano.

Su relevancia actual radica en que demuestra el flujo completo de LeRobot: captura de datos, entrenamiento de una politica VLA y despliegue en robot real con un unico comando. Es un ejemplo practico de como adaptar un modelo fundacional de robotica a una tarea especifica con solo 47 episodios y 104.781 frames.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en transformer, derivada de SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA combina un codificador visual, un codificador de lenguaje y un decodificador de acciones en una arquitectura transformer unificada. El modelo consume tres imagenes de 256x256 (camara superior y dos munecas) junto con el estado articular de 6 dimensiones, y produce un vector de accion de 14 dimensiones que corresponde a las articulaciones del robot dual SO-102. La model card no detalla el numero exacto de capas ni la dimension oculta, pero el recuento de parametros (450M) situa al modelo en la gama compacta de los VLA.

El fine-tuning se realizo sobre el dataset `hums1207/organize_cloth_grasp`, compuesto por 47 episodios y 104.781 frames a 30 FPS, con una unica tarea descrita en lenguaje natural: agarrar un rotulador rojo con la mano derecha y un mango amarillo con la izquierda, deslizar por tres trayectorias verdes, colocar el rodillo en la esquina derecha, plegar las mangas azules hacia dentro y volver a la posicion inicial. El entrenamiento uso 20.000 pasos, batch size 8, optimizador AdamW con learning rate 1e-4 y semilla 1000, sobre LeRobot 0.6.0. No se especifica si hubo RLHF, DPO ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de acciones motoras para robot manipulador dual SO-102 a partir de observaciones visuales y de estado.
- Percepcion visual multi-camara: procesa tres vistas simultaneas (superior y dos munecas) a 256x256.
- Ejecucion de tareas de manipulacion textil: agarre, deslizamiento, plegado y colocacion.
- Control condicionado por instruccion en lenguaje natural (task prompt).
- Inferencia en tiempo real a 30 FPS, compatible con el bucle de control del robot.
- Integracion con el ecosistema LeRobot para rollout y reentrenamiento.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM; su "razonamiento" es la prediccion directa de acciones.

## Casos de uso

- Automatizacion de tareas de plegado de ropa en laboratorio: el modelo ejecuta la secuencia completa de agarre, deslizamiento y plegado sobre una prenda concreta, adecuado porque fue entrenado especificamente sobre esa tarea y ese objeto.
- Investigacion en imitacion end-to-end: sirve como punto de partida para estudiar como un VLA compacto generaliza (o no) a variaciones de posicion, iluminacion o distracciones, ya que la model card advierte de que no se han reportado evaluaciones.
- Prototipado rapido de politicas roboticas: con `lerobot-train` y el modelo base se puede reentrenar sobre un dataset propio en pocas horas, util para equipos que quieren validar una tarea antes de invertir en hardware mayor.
- Docencia y formacion en robotica: el flujo completo (grabar datos, entrenar, desplegar con `lerobot-rollout`) es reproducible en hardware de consumo, lo que lo hace idoneo para cursos practicos.
- Benchmark de referencia para comparar VLA compactos: al ser un fine-tuning publico con configuracion documentada, permite reproducir experimentos y comparar con otras politicas sobre el mismo dataset.
- Despliegue en robots de bajo coste: el tamano de 450M parametros y el formato safetensors permiten ejecucion en GPUs de consumo, adecuado para laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450M parametros en fp32 el peso ronda 1,8 GB, por lo que en fp16 cabria en aproximadamente 1 GB mas overhead de activaciones y vision.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; una RTX 3060 o superior es suficiente para inferencia.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de CUDA via `--policy.device=cuda`; no se documentan vLLM, llama.cpp ni Ollama para este tipo de modelo.
- Latencia y throughput: el dataset y el control estan a 30 FPS, lo que sugiere que el modelo debe inferir en menos de 33 ms por paso; no se confirma latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hums1207/smolvla_policy | 450M | no disponible | VLA robotica (tarea textil) | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA robotica general | apache-2.0 | Hugging Face |
| OpenVLA | 7B (aprox.) | no disponible | VLA robotica general | no disponible en la informacion | no disponible en la informacion |
| pi0 (Physical Intelligence) | no disponible | no disponible | VLA robotica general | no disponible en la informacion | no disponible en la informacion |

La comparacion con OpenVLA y pi0 es orientativa: SmolVLA se posiciona como alternativa compacta (450M frente a varios miles de millones) con el objetivo de reducir coste computacional manteniendo rendimiento competitivo, segun la model card. No se dispone de numeros de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea y un unico entorno: el prompt de tarea esta fijado a la secuencia de plegado descrita y el dataset solo cubre 47 episodios, por lo que la generalizacion a otros objetos o disposiciones es muy limitada.
- Sin resultados de evaluacion publicados: no hay tasa de exito medida en robot real, lo que impide estimar su fiabilidad en produccion.
- Dependencia del hardware exacto: entrenado para el robot `dual_so102_client` con tres camaras concretas; cambiar de robot o de configuracion de camaras invalida la politica.
- Riesgo de sobreajuste al dataset pequeno (47 episodios), con posible degradacion ante cambios de iluminacion, posicion de objetos o distracciones.
- Sesgos conocidos: no documentados, pero al ser un modelo de imitacion hereda los sesgos de las demostraciones humanas (trayectorias, velocidades, estilo de agarre).
- Riesgo de alucinacion en el sentido de acciones incoherentes o fuera de distribucion cuando la observacion difiere de los datos de entrenamiento.
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento fisico del robot recae en el desplegador; no hay garantias de seguridad.
- Idiomas: no aplica como modelo de texto; el condicionamiento linguistico se limita al prompt de tarea en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hums1207/smolvla_policy
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/hums1207/organize_cloth_grasp
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=hums1207/organize_cloth_grasp
