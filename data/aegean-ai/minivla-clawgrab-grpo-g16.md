# aegean-ai/minivla-clawgrab-grpo-g16

## Resumen

MiniVLA-clawgrab-grpo-g16 es un modelo de politica visomotora (vision-language-action, VLA) de escala minima desarrollado por el colectivo aegean-ai. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) con G = 16 sobre una politica base entrenada por imitacion (behavioral cloning), optimizada contra una recompensa dispersa de reparto ("sparse delivery reward") durante 400.000 pasos de entorno. El objetivo es resolver tareas de manipulacion robotica donde la senal de recompensa solo aparece al completar el objetivo, un escenario tipico de aprendizaje por refuerzo en robotica.

El modelo es notable por su tamano: el fichero de pesos en safetensors declara 915.853 parametros totales, lo que lo situa tres ordenes de magnitud por debajo de los VLA habituales (que suelen moverse entre 100M y varios miles de millones de parametros). Esto lo convierte en un candidato para experimentacion en hardware muy limitado, prototipado rapido de politicas y estudios de ablacion sobre tecnicas de RL aplicadas a VLA. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de redactar esta ficha.

La relevancia actual del modelo es metodologica mas que de rendimiento: documenta una receta concreta (BC inicial + GRPO con grupo de 16 muestras + recompensa dispersa) sobre una arquitectura VLA compacta. No obstante, la informacion publica es extremadamente escasa: la model card solo incluye una tabla con la metrica "history" descrita como "list of 9 values", sin cifras de exito, sin detalles de la arquitectura interna y sin datos de entrenamiento mas alla del numero de pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLA, vision-language-action; detalles internos no publicados) |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el proceso de entrenamiento pero no la arquitectura interna. Se sabe que el modelo parte de una politica entrenada por behavioral cloning (imitacion de demostraciones) y que se ajusta con GRPO (Group Relative Policy Optimization) con un tamano de grupo G = 16 durante 400.000 pasos de entorno. La recompensa utilizada es una "sparse delivery reward", es decir, una senal binaria o casi binaria que solo se concede al completar la tarea de reparto, lo que hace el problema de credit assignment especialmente dificil y justifica el uso de RL con grupos de muestras para estimar ventajas relativas.

El nombre "clawgrab" sugiere una tarea de agarre con pinza (claw) en un entorno de manipulacion, aunque no se detalla el simulador, el espacio de observacion ni el espacio de accion. No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset de imitacion, el uso de RLHF/DPO adicional ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica metrica declarada es una "history" de 9 valores, presumiblemente la curva de recompensa o de exito a lo largo del entrenamiento, pero los valores concretos no se incluyen en la informacion disponible.

## Capacidades

- Generacion de acciones motoras a partir de observaciones visuales y, presumiblemente, instrucciones en lenguaje natural, dado que se trata de un modelo VLA.
- Ejecucion de una politica de manipulacion entrenada especificamente para una tarea de agarre/reparto ("clawgrab").
- Aprendizaje por refuerzo con recompensa dispersa: la politica ha sido optimizada para maximizar una senal de exito tardia.
- No hay evidencia publicada de soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes de lenguaje.
- No hay evidencia publicada de capacidades multilingues, vision general, audio ni modo de razonamiento explicito (thinking mode).
- El alcance funcional parece limitado a la tarea concreta de control robotico para la que fue entrenado.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para robotica: el modelo sirve como banco de pruebas reproducible de la receta BC + GRPO con recompensa dispersa, permitiendo estudiar la estabilidad del entrenamiento con G = 16 y 400.000 pasos.
- Prototipado de politicas de agarre en simulacion: util para validar pipelines de evaluacion de tareas clawgrab antes de escalar a modelos VLA mayores.
- Ablaciones de hiperparametros de GRPO: al ser un modelo de menos de un millon de parametros, se pueden lanzar barridos de tamano de grupo, tasas de aprendizaje y formas de recompensa con coste computacional minimo.
- Educacion y docencia: ejemplo compacto para explicar la diferencia entre behavioral cloning y optimizacion por politica en entornos con recompensa dispersa.
- Despliegue en hardware embebido o de bajo consumo: 915.853 parametros caben holgadamente en microcontroladores o GPUs integradas, lo que permite experimentar con inferencia en el borde.
- Baseline para comparativas: sirve como referencia inferior de rendimiento frente a VLA de mayor escala en la misma tarea de reparto, aislando el efecto del tamano del modelo.
- Reproduccion de resultados: dado que la licencia es Apache 2.0, otros grupos pueden reentrenar y comparar curvas de recompensa frente a la "history" de 9 valores publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica mencionada es una "history" de 9 valores sin cifras concretas ni comparacion con lineas base.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precision completa (fp32) para los 915.853 parametros, mas el coste del codificador visual y del preprocesado, que no se detalla.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; una GTX 1650, una Jetson Nano o incluso CPU son suficientes para los pesos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en aceleradores integrados.
- Opciones de despliegue: no se documentan; al ser safetensors, requeriria cargar los pesos con PyTorch o transformers si la arquitectura subyacente es compatible. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniVLA-clawgrab-grpo-g16 | 915.853 | no disponible | VLA, agarre/reparto | Apache 2.0 | Hugging Face |
| OpenVLA | ~7B | no disponible en esta ficha | VLA generalista | no disponible en esta ficha | Hugging Face |
| RT-2 (Google DeepMind) | no disponible | no disponible | VLA generalista | propietaria | no publica |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a escala y disponibilidad.

## Limitaciones y advertencias

- Informacion publica minima: no se documentan arquitectura, contexto, datos de entrenamiento ni resultados numericos, lo que impide evaluar su calidad de forma rigurosa.
- El modelo esta especializado en una unica tarea ("clawgrab"); no se espera generalizacion a otras tareas de manipulacion sin reentrenamiento.
- Riesgo de sobreajuste al simulador o entorno de entrenamiento concreto, no especificado.
- No hay informacion sobre sesgos, pero al ser un modelo visomotor, puede heredar sesgos de los datos de demostracion utilizados en la fase de behavioral cloning.
- Riesgo de alucinacion no aplica en el sentido de lenguaje, pero si de acciones erroneas o inseguras en entornos fisicos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion tecnica hace arriesgado desplegarlo en produccion sin validacion propia.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia de validacion por parte de la comunidad.
- No se especifican limitaciones de idioma porque no se declaran idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-grpo-g16
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
