# IgnatiosBekis/smolvla-libero-spatial-10demos

## Resumen

SmolVLA Libero-Spatial 10demos es un ajuste fino supervisado (SFT) del modelo base `lerobot/smolvla_base` de Hugging Face, especializado en control robótico dentro del entorno de simulacion LIBERO-Spatial. Lo desarrolla el usuario IgnatiosBekis como punto de partida (denominado "E0") de un proyecto de aprendizaje por refuerzo online sobre politicas vision-language-action (VLA). El modelo resuelve tareas de manipulacion robotica a partir de observaciones visuales multimodales y una instruccion en lenguaje natural, y su relevancia radica en que demuestra que un ajuste fino con tan solo 10 demostraciones por tarea (100 episodios en total) alcanza una tasa de exito del 72 % en el protocolo de evaluacion congelado de LIBERO-Spatial.

Arquitectura VLA compacta con 450 millones de parametros totales, empaquetada en formato safetensors y compatible con la libreria LeRobot. El repositorio ocupa 0,9 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su reutilizacion tanto en investigacion como en prototipos comerciales. El contexto de entrenamiento se limita al conjunto de datos `lerobot/libero`, con una seleccion fija de demostraciones (semilla 1000) y entrenamiento exclusivo del experto de accion.

Su interes actual reside en ser una linea base reproducible y ligera para experimentos de RL online en robotica simulada: permite arrancar desde una politica ya funcional en lugar de entrenar desde cero, reduciendo coste computacional y tiempo de iteracion. No obstante, su alcance es acotado: solo cubre tareas de LIBERO-Spatial y no se han publicado datos sobre generalizacion fuera de ese benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA), derivada de SmolVLA; ajuste fino solo del experto de accion |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, una politica VLA que combina un codificador visual, un modelo de lenguaje y un experto de accion. En este ajuste fino solo se entrena el experto de accion, manteniendo congelado el resto del backbone, lo que reduce drasticamente el coste de entrenamiento y el numero de parametros actualizados. El entrenamiento se realizo sobre el dataset `lerobot/libero`, usando 10 demostraciones por tarea de LIBERO-Spatial (100 demostraciones en total), un subconjunto fijo con semilla 1000, batch de 8 y 20.000 pasos de optimizacion.

No se especifica en la model card el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de su origen en LIBERO. Tampoco se documenta el uso de RLHF o DPO; se trata de un ajuste supervisado puro (SFT). La innovacion principal es metodologica: servir como punto de partida "E0" para un pipeline de RL online, con un protocolo de evaluacion reproducible (replanificacion cada 10 acciones) y mapeo explicito de camaras (image a camera1, image2 a camera2, una camara vacia).

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales y una instruccion en lenguaje natural, en el entorno de simulacion LIBERO-Spatial.
- Manipulacion de objetos en tareas de tipo spatial (relaciones espaciales entre objetos).
- Procesamiento multimodal: dos camaras activas mas una camara vacia, segun el mapeo documentado.
- Ejecucion con replanificacion periodica cada 10 acciones.
- Compatibilidad con el ecosistema LeRobot para carga, evaluacion y despliegue en simulacion.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Linea base para investigacion en RL online: el modelo sirve como politica inicial "E0" desde la que arrancar experimentos de refuerzo, evitando entrenar desde cero y reduciendo el coste de exploracion en simulacion.
- Evaluacion reproducible de politicas VLA: gracias al protocolo congelado (10 tareas x 10 estados iniciales) y al script `evaluate.sh`, permite comparar variantes de forma controlada.
- Estudio de eficiencia de datos en robotica: con solo 10 demostraciones por tarea, sirve para analizar cuantas demos son necesarias para alcanzar un rendimiento util en LIBERO-Spatial.
- Prototipado rapido de tareas de manipulacion espacial: util para validar pipelines de percepcion-accion en simulacion antes de trasladarlos a un robot real.
- Docencia y formacion: modelo ligero (450 M parametros, 0,9 GB) adecuado para cursos de VLA y aprendizaje por imitacion en entornos simulados.
- Benchmarking de tecnicas de ajuste fino: permite comparar estrategias de congelacion de capas, tamano de batch o numero de pasos sobre una base comun.
- Integracion en pipelines de LeRobot: al ser compatible con la libreria, se puede incorporar en flujos de entrenamiento y evaluacion automatizados.

## Benchmarks y rendimiento

| Evaluacion (replanificacion cada 10 acciones) | Exito |
|---|---|
| Protocolo congelado: 10 tareas x 10 estados iniciales | 72 % [63, 80] |
| 500 episodios emparejados (10 tareas x 10 estados x 5) | 71,2 % [67,1, 75,0] |

No se han publicado en la informacion disponible resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos VLA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M parametros en fp32 el peso ronda 1,8 GB, y en fp16/bf16 unos 0,9 GB, mas memoria para activaciones y buffers visuales.
- GPU recomendadas: no especificadas; por tamano, cabe en GPUs consumer modernas (RTX 3060 12 GB o superiores) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: LeRobot (libreria nativa) y el script `simulation/scripts/libero/evaluate.sh`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA Libero-Spatial 10demos (este) | 450 M | no disponible | 72 % en LIBERO-Spatial (protocolo congelado) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros VLA de LIBERO (p. ej. OpenVLA, pi0) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Alcance limitado: solo evaluado en LIBERO-Spatial; no hay evidencia de generalizacion a otras suites de LIBERO ni a robots reales.
- Entrenado con solo 100 demostraciones (10 por tarea), lo que puede limitar la robustez ante variaciones no vistas.
- No se documentan sesgos, pero al ser un modelo de accion en simulacion, su comportamiento depende del entorno y del mapeo de camaras especificado.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de acciones erroneas o inseguras fuera de las condiciones de entrenamiento.
- No se especifican idiomas soportados para las instrucciones de lenguaje natural.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Requiere el protocolo de evaluacion y mapeo de camaras concretos; un uso distinto puede degradar el rendimiento.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IgnatiosBekis/smolvla-libero-spatial-10demos
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/lerobot/libero
- Repositorio del proyecto: https://github.com/IgnatiosDalampekis/smolvla-soarm
- LeRobot: https://github.com/huggingface/lerobot
