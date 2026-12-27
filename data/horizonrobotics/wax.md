# HorizonRobotics/WAX

## Resumen

WAX es un modelo de accion y mundo ("world-action model") desarrollado por HorizonRobotics para aprendizaje robotic cross-embodiment. Aprende una representacion compartida del movimiento del efector final a partir de demostraciones humanas y roboticas, y despues se adapta a los controles articulares de cada robot concreto. Para ello utiliza el contexto visual para predecir como evoluciona la escena y emplea esas predicciones para guiar sus acciones.

El modelo es relevante porque ataca uno de los cuellos de botella clasicos de la robotica basada en aprendizaje: la enorme heterogeneidad de morfologias roboticas, que obliga a reentrenar politicas para cada plataforma. Al abstraerse en el espacio del efector final y usar predicciones de cambio de escena, WAX trabaja como una politica comun con adaptacion por robot.

La informacion publica es escasa: el repositorio de Hugging Face ocupa 81 GB, pesa en formato safetensors, usa el pipeline `robotics` y se distribuye sin licencia ni idiomas declarados. No hay datos de parametros, contexto ni configuraciones de cuantizacion en la model card. Las unicas referencias tecnicas disponibles son el paper (arXiv:2612.06185) y los checkpoints de evaluacion para los benchmarks RoboDojo y Bench2Dex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | world-action model (no disponible detalle interno) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Tamano del repositorio | 81,0 GB |
| Benchmarks incluidos | RoboDojo, Bench2Dex |

## Arquitectura y entrenamiento

WAX se presenta como un world-action model: combina la prediccion de la evolucion de la escena a partir de observaciones visuales con la generacion de acciones para el robot. La representacion de las acciones se define en el espacio del efector final, de modo que el modelo pueda aprovechar conjuntamente demostraciones humanas y roboticas (cross-embodiment) y proyectarlas despues a los controles articulares especificos del robot objetivo.

No se dispone en la model card de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones de inferencia como decodificacion especulativa. Tampoco se indica el backbone visual ni si existe un modulo de prediccion de video separado; esos detalles deben consultarse en el paper arXiv:2612.06185.

## Capacidades

- Prediccion de cambio visual y uso de esa prediccion para guiar la accion (world-action modeling).
- Aprendizaje cross-embodiment a partir de demostraciones humanas y roboticas.
- Adaptacion a controles articulares de distintos robots mediante una representacion compartida en el espacio del efector final.
- Evaluacion publicada contra los benchmarks RoboDojo y Bench2Dex con checkpoints suministrados.
- Soporte de tool calling: no disponible.
- Capacidades de agente o razonamiento multi-paso en lenguaje natural: no disponible.
- Capacidades multilingues: no aplicables / no disponibles (modelo orientado a robotica, no a texto).
- Capacidades especiales (vision, audio, etc.): vision como entrada, segun la descripcion del modelo; sin mas detalles.

## Casos de uso

- Manipulacion robotica de proposito general en laboratorio: el modelo parte de una representacion comun de movimiento del efector final, por lo que puede desplegarse en distintos brazos roboticos adaptando solo la proyeccion a los controles articulares de cada robot.
- Transferencia desde datos humanos a robot: el aprendizaje sobre demostraciones humanas permite reutilizar teleoperacion y videos de humanos como fuente de datos para tareas de manipulacion.
- Politica de manipulacion cero-shot o con ajuste minimo en brazos nuevos: utilidad en entornos donde cada robot requiere una politica distinta y no se dispone de grandes datasets propios.
- Prediccion de evolucion de escena para planificacion de agarre: usar la prediccion visual de cambio de escena para decidir trayectorias antes de mover el efector final.
- Benchmarking controlado con RoboDojo y Bench2Dex: los checkpoints publicados permiten reproducir las evaluaciones del paper y comparar configuraciones.
- Investigacion en world-action models: base para experimentar con prediccion de video y accion conjunta en tareas de manipulacion.
- Prototipado en laboratorio robotico de investigacion: el modelo es de reciente publicacion (diciembre de 2026) y con pocas descargas, adecuado para experimentacion mas que para produccion.

## Benchmarks y rendimiento

La model card no publica cifras numericas de los benchmarks incluidas en el repositorio; solo enlaza instrucciones de descarga y evaluacion para RoboDojo y Bench2Dex. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio: 81,0 GB de pesos en safetensors, lo que orienta a hardware de clase centro de datos.
- VRAM estimada para inferencia: no disponible con precision; con 81 GB de checkpoints, en precision completa el modelo no cabe en GPUs consumer.
- GPU recomendadas: no disponibles en la informacion; por tamano del repositorio, como referencia orientativa cabria esperar A100 80 GB, H100 80 GB o configuraciones multi-GPU, aunque el autor no lo indica.
- ¿Cabe en GPU consumer (RTX 4090, etc.)?: no hay datos publicados; el tamano del repo lo hace poco probable sin cuantizacion, y no se listan formatos de cuantizacion.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI no estan documentadas en la model card. Como referencia general, llama.cpp y Ollama estan orientados a LLM y no aplican directamente a modelos roboticos; la integracion debe hacerse desde el codigo de evaluacion de RoboDojo/Bench2Dex.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables con datos publicados en esta ficha. La categoria (world-action models para robotica cross-embodiment) es de reciente aparicion y la informacion disponible solo menciona los benchmarks RoboDojo y Bench2Dex como marcos de evaluacion, sin listar modelos rivales.

| Modelo | Parametros | Contexto | Licencia | Verfügbilidad |
|---|---|---|---|---|
| WAX | no disponible | no disponible | no disponible | Hugging Face, 41 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay licencia declarada en Hugging Face: el uso comercial queda en incertidumbre y debe verificarse con HorizonRobotics o en el paper antes de cualquier despliegue.
- No se especifican idiomas ni naturaleza multimodal textual; no se debe asumir capacidad de dialogo ni de generacion de texto.
- No se han publicado parametros, contexto ni cuantizaciones; planificar hardware esta condicionado a la informacion del paper.
- Modelo reciente (publicado el 21 de diciembre de 2026) con solo 41 descargas y 0 likes: aun sin adopcion ni validacion extena amplia.
- El repositorio de 81 GB pesa sobre el despliegue en entornos con recursos limitados y no se ofrece version cuantizada.
- La ausencia de datos de entrenamiento y de evaluaciones numericas en la model card obliga a consultar el paper para cualquier afirmacion sobre sesgos, alucinacion o fiabilidad.
- Riesgo de alucinacion en el sentido de predicciones visuales inexactas en entornos no vistos: no hay datos publicados sobre robustez fuera de distribution.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/WAX
- Paper (arXiv:2612.06185): https://arxiv.org/abs/2612.06185
- Instrucciones de benchmark RoboDojo: https://huggingface.co/HorizonRobotics/WAX/blob/main/RoboDojo/README.md
- Instrucciones de benchmark Bench2Dex: https://huggingface.co/HorizonRobotics/WAX/blob/main/Bench2Dex/README.md
