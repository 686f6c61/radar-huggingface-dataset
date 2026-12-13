# IVY-Hackathon/act-prealign-franka

## Resumen

ACT-prealign-franka es una política robótica basada en la arquitectura ACT (Action Chunking Transformer) desarrollada durante el hackathon Forgis x NVIDIA Physical AI, celebrado los días 11 y 12 de diciembre de 2026. El modelo resuelve una tarea concreta de manipulación: extraer un extremo de cable (módulo SFP o conector SC) de su soporte y aproximarlo hasta unos 10 mm de su puerto, emitiendo además una señal de "handoff" que indica cuándo ha terminado su parte del proceso. Se entrenó y validó sobre una célula de simulación en Isaac Sim equipada con un brazo Franka.

La relevancia del modelo es doble. Por un lado, documenta con transparencia un caso de uso realista de robótica industrial de precisión (inserción de cables en puertos) y muestra que la política aprendida funciona bien como etapa de agarre pero no como solución completa: sola, deja los conectores a entre 5 y 40 mm del puerto y no consigue asentar ninguno en 13 episodios. El pipeline que sí funciona combina ACT para el agarre, un movimiento scriptado hasta el puerto conocido y una etapa final de inserción guiada por fuerza. Por otro, es un checkpoint histórico: la célula actual emplea un KUKA LBR iisy, por lo que este modelo no puede controlar el montaje vigente.

El repositorio es pequeño (0,1 GB) e incluye el checkpoint en PyTorch, el registro de pérdidas de validación y el código de modelo, dataset y entrenamiento. No se especifican parámetros, contexto ni idiomas, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión nativa) |
| Idiomas soportados | no aplica (modelo de robótica) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | PyTorch (`.pt`) |
| Entradas | dos cámaras + pose de la mano |
| Salidas | acciones de control + señal de handoff |
| Tamano del repositorio | 0,1 GB |
| Hardware de entrenamiento | Isaac Sim (simulación) |
| Brazo objetivo | Franka (célula simulada, primera versión) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT, un transformer de imitación que predice secuencias de acciones (chunks) a partir de observaciones visuales y propioceptivas. En este caso, las entradas son dos cámaras y la pose de la mano, y la salida incluye las acciones de control junto con una señal de handoff que indica la finalización de la fase de prealineación. El entrenamiento se realizó sobre datos recogidos en la célula de cableado simulada en Isaac Sim, con el cable presente y la evaluación del asentamiento basada en la verdad de referencia del simulador.

No se detallan en la información disponible el número de episodios de entrenamiento, la composición del dataset, el número de parámetros del transformer ni si se aplicaron técnicas de refinamiento como RLHF o DPO (no aplicables en este contexto). El repositorio incluye el código de entrenamiento (`train.py`), el dataset (`dataset.py`) y el modelo (`model.py`), lo que permite reproducir o adaptar el pipeline.

## Capacidades

- Agarre de extremos de cable: selecciona y extrae módulos SFP y conectores SC de sus soportes.
- Prealineación: transporta el conector hasta aproximadamente 10 mm del puerto objetivo.
- Señal de handoff: emite una salida que indica cuándo ha completado su fase, permitiendo encadenar etapas posteriores.
- Percepción multimodal: utiliza dos cámaras más la pose de la mano como observación.
- Control de brazo robótico: genera acciones para un brazo Franka en simulación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Investigación en manipulación de precisión: sirve como punto de partida reproducible para estudiar agarres de conectores pequeños (SFP, SC) en entornos simulados, con código de entrenamiento incluido.
- Etapa de agarre dentro de un pipeline híbrido: el modelo se usa únicamente para seleccionar y extraer el conector, delegando el transporte y la inserción a scripts guiados por fuerza, que es la combinación que logró asentar conectores en la evaluación del autor.
- Benchmark de políticas de imitación: permite comparar variantes de ACT frente a otros métodos en la misma célula de Isaac Sim, con métricas de asentamiento por tipo de conector.
- Generación de datos sintéticos: el checkpoint y el código pueden emplearse para producir trayectorias de prealineación que alimenten el entrenamiento de políticas posteriores.
- Estudio de robustez ante variaciones: los resultados con soportes desplazados y rotados (3 de 12 episodios) ofrecen una base para analizar la sensibilidad al error de posicionamiento inicial.
- Docencia y prototipado rápido: un repositorio de 0,1 GB con código completo facilita montar un entorno de prácticas sobre robótica de inserción en simulación.
- Integración en células de cableado simuladas: como módulo de prealineación dentro de un flujo mayor validado en Isaac Sim antes de trasladarlo a hardware real.

## Benchmarks y rendimiento

| Escenario | Métrica | Resultado |
|---|---|---|
| ACT sola, prealineación completa | Conectores asentados | 0 de 13 episodios; se detiene a 5-40 mm del puerto |
| Pipeline híbrido, soportes nominales | Ambos extremos asentados | 5 de 6 episodios |
| Pipeline híbrido, soportes desplazados y rotados | Ambos extremos asentados | 3 de 12 episodios (SFP 8/12, SC 4/12) |
| Conectores que llegan a menos de 5 mm del puerto | Asentados en etapa de inserción | 21 de 22 |

El autor atribuye las pérdidas principalmente al agarre aprendido. No se publican resultados de benchmarks estándar de robótica (por ejemplo, éxito por episodio con métricas normalizadas) más allá de los recuentos indicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeño que probablemente cabe en GPUs de consumo, aunque no se confirma.
- GPU recomendadas: no especificadas por el autor; por el tamaño del checkpoint, una RTX 4090 o similar debería ser suficiente para inferencia, sin dato oficial.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, pero no confirmado.
- Despliegue: el checkpoint es PyTorch (`.pt`) y se ejecuta con el código incluido en `act/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Entorno de simulación: requiere Isaac Sim para reproducir la célula de cableado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT-prealign-franka | ACT | 2 cámaras + pose de mano | Prealineación de cables (Franka, simulación) | other | Hugging Face |
| ACT original (Zhao et al.) | ACT | Cámaras + propiocepción | Imitación general de manipulación | no disponible en esta ficha | Paper y código públicos |
| Políticas de difusión (Diffusion Policy) | Diffusion | Cámaras + propiocepción | Imitación de manipulación | no disponible en esta ficha | Paper y código públicos |

No se dispone de datos de rendimiento comparables entre estos modelos en la misma célula, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El checkpoint no controla la célula actual: fue entrenado para un brazo Franka en la primera versión de la célula simulada, que ahora emplea un KUKA LBR iisy.
- ACT sola no completa la tarea: no asienta ningún conector y se detiene a 5-40 mm del puerto; requiere etapas scriptadas posteriores.
- Baja robustez ante variaciones: solo 3 de 12 episodios con soportes desplazados y rotados, frente a 5 de 6 en condiciones nominales.
- El cuello de botella es el agarre aprendido, según el propio autor; los fallos se concentran en esa fase.
- Entrenado y evaluado únicamente en simulación (Isaac Sim); no hay evidencia de transferencia a hardware real.
- Licencia "other": no se detallan los términos exactos, por lo que el uso comercial requiere consultar al autor antes de cualquier despliegue en producción.
- Sin datos publicados sobre sesgos, alucinación o comportamiento fuera de distribución más allá de los escenarios evaluados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni comunidad verificable.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento simbólico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IVY-Hackathon/act-prealign-franka
- Código de modelo, dataset y entrenamiento: carpeta `act/` dentro del repositorio (`model.py`, `dataset.py`, `train.py`)
- Checkpoint: `act_prealign.pt`
- Registro de pérdidas de validación: `act_prealign_log.json`
- Hackathon: Forgis x NVIDIA Physical AI Hackathon (11-12 de diciembre de 2026)
- Paper de ACT original: no disponible en la información proporcionada
- Documentación de Isaac Sim: no disponible en la información proporcionada
