# alexhegit/microduck-roller-sprint

## Resumen

Microduck roller sprint es un controlador de robot caminante (policy) publicado por el usuario alexhegit en Hugging Face bajo el identificador `alexhegit/microduck-roller-sprint`. Se trata de un modelo de aprendizaje por refuerzo destinado a controlar un robot cuadrúpedo tipo Microduck en la modalidad `roller-sprint-2m` de la Microduck Arena de Pollen Robotics, una competición de robots simulados. El modelo recibe 61 observaciones y emite 14 objetivos de posición articular a una frecuencia de control de 50 Hz.

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes, ocupa 0.0 GB y fue creado en diciembre de 2026. Según la propia model card, el artefacto publicado es un bootstrap verificado que reutiliza el ONNX público de `cdeplanne/microduck-roller` con atribución, sobre el rig de rollers, con un tiempo declarado de 3.527 s y una puntuación de 5/5 en pruebas locales. El autor indica que planea sustituirlo por un reemplazo entrenado con ROCm sobre `microduck_roller_sprint_flat`.

No se dispone de información sobre arquitectura de red, número de parámetros, contexto, idiomas ni datos de entrenamiento detallados. El modelo no es un modelo de lenguaje: es una policy de robótica exportada a ONNX, por lo que muchas de las categorías habituales de esta ficha (contexto, cuantización, benchmarks de NLP) no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (policy de control para robot caminante, exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 61 observaciones) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de control robótico, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red neuronal (número de capas, tipo de capas, función de activación ni tamaño de la misma). Lo que sí se explicita es la interfaz de control: 61 observaciones de entrada, 14 objetivos de posición articular de salida, con una frecuencia de 50 Hz. El modelo se entrenó con PPO (Proximal Policy Optimization) sobre MuJoCo, utilizando el entorno `microduck_rl_unilab` del repositorio de rocPAI-Forge, y el entrenamiento se ejecutó en una GPU AMD con ROCm.

El artefacto publicado no es, según la propia model card, el resultado del entrenamiento ROCm mencionado, sino un bootstrap que reutiliza el ONNX público de `cdeplanne/microduck-roller` con atribución, validado en el rig de rollers. El autor declara un reemplazo entrenado con ROCm sobre `microduck_roller_sprint_flat` como trabajo planificado. No se documentan número de tokens, composición del dataset, ni fases de RLHF o DPO, que no aplican a este tipo de policy.

## Capacidades

- Control de locomoción de un robot caminante tipo Microduck en la modalidad roller-sprint.
- Política de control reactiva a 50 Hz: mapea 61 observaciones a 14 objetivos de posición articular.
- Ejecución en formato ONNX, apta para despliegue en inferencia ligera.
- Entrada y salida puramente numéricas; no procesa texto, imagen ni audio.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente en el sentido de los LLM.
- No dispone de capacidades multilingües.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Participación en la Microduck Arena: el modelo está diseñado específicamente para la modalidad `roller-sprint-2m` y puede registrarse como entrada en dicha competición para medir su tiempo de recorrido.
- Evaluación de políticas de locomoción en simulación: sirve como baseline de referencia para comparar nuevas policies entrenadas sobre el mismo entorno MuJoCo.
- Pruebas de integración ONNX en pipelines de robótica: al estar exportado a ONNX, puede cargarse con ONNX Runtime en un bucle de control a 50 Hz para validar latencia y estabilidad.
- Punto de partida para fine-tuning: el autor lo plantea como bootstrap antes de sustituirlo por un modelo entrenado con ROCm, por lo que es útil como referencia inicial en ese flujo de trabajo.
- Validación de entornos de entrenamiento: permite comprobar que el entorno `microduck_rl_unilab` y el rig de rollers funcionan correctamente antes de invertir cómputo en entrenamientos largos.
- Reproducibilidad de resultados de arena: al estar atribuido a `cdeplanne/microduck-roller`, facilita reproducir el tiempo declarado de 3.527 s y 5/5 en pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica declarada en la model card es el resultado local en el rig de rollers: 3.527 s con una puntuación de 5/5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una policy pequeña exportada a ONNX, es previsible que quepa en cualquier GPU consumer, pero no se documenta el tamaño del modelo.
- GPU recomendadas: no disponibles. El entrenamiento se realizó en una GPU AMD con ROCm; para inferencia no se especifica hardware.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio (0.0 GB), pero no está confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime (formato nativo); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el único dato temporal es el tiempo de recorrido de 3.527 s en la prueba local, no una medida de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| alexhegit/microduck-roller-sprint | Policy ONNX (bootstrap) | 61 obs / 14 articulaciones a 50 Hz | Apache 2.0 | Hugging Face, 0 descargas |
| cdeplanne/microduck-roller | Policy ONNX (origen atribuido) | no disponible | no disponible | Hugging Face |
| Otras policies de la Microduck Arena | Policies de control | no disponible | no disponible | Hugging Face Spaces |

No se dispone de datos de rendimiento comparables entre estas entradas más allá del resultado local declarado por el autor.

## Limitaciones y advertencias

- El artefacto publicado es un bootstrap que reutiliza un ONNX de terceros con atribución, no un modelo entrenado desde cero por el autor; el reemplazo entrenado con ROCm está solo planificado.
- No se documenta la arquitectura ni el número de parámetros, lo que dificulta evaluar su robustez y generalización.
- El rendimiento declarado (3.527 s, 5/5) proviene de pruebas locales del autor y no de una evaluación independiente.
- El modelo está especializado en una única modalidad de la arena (`roller-sprint-2m`) y en un rig concreto de rollers; no se espera que generalice a otros robots o tareas.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución; en robótica, el riesgo principal es la inestabilidad del control fuera del entorno de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un ONNX de terceros conviene verificar la licencia y atribución del modelo original `cdeplanne/microduck-roller`.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/microduck-roller-sprint
- Modelo de origen atribuido: https://huggingface.co/cdeplanne/microduck-roller
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Entorno de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
