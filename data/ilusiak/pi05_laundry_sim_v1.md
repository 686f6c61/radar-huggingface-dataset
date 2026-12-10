# Ilusiak/pi05_laundry_sim_v1

## Resumen

pi05_laundry_sim_v1 es un ajuste fino (fine-tuning) del modelo Vision-Language-Action pi05_base de Physical Intelligence, adaptado por el usuario Ilusiak para una tarea concreta de manipulacion robotica bimanual: sacar ropa de un cesto, extenderla sobre una mesa y doblarla. El modelo parte de la arquitectura pi05 (una evolucion de pi0 orientada a la generalizacion en entornos abiertos) y se ha entrenado mediante aprendizaje por imitacion sobre un unico dataset simulado de 50 episodios.

El modelo consume observaciones multimodales (estado articular de 16 dimensiones y cuatro camaras: dos frontales y dos en las munecas) y produce un vector de accion de 16 dimensiones para el robot openarm_bimanual. Con 4.143.404.816 parametros y un repositorio de 122,4 GB, es un modelo de gran tamano pensado para inferencia en hardware con GPU dedicada, no para despliegue en dispositivos de borde.

Su relevancia es acotada: se trata de una politica experimental de investigacion, sin resultados de evaluacion publicados y con cero descargas en el momento de redactar esta ficha. Resulta util como referencia de como se ajusta pi05 con LeRobot para tareas de manipulacion de ropa en simulacion, pero no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (pi05, adaptacion LeRobot de OpenPI) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica; la entrada es visual y de estado, no texto libre) |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de lerobot/pi05_base, la implementacion en LeRobot del modelo pi05 de Physical Intelligence. pi05 es una evolucion de pi0 disenada para generalizar a entornos y situaciones no vistos durante el entrenamiento; combina un backbone vision-lenguaje con un cabezal de acciones que emite comandos motores continuos. La implementacion concreta sigue el repositorio OpenPI adaptado a la libreria lerobot.

El ajuste fino se realizo sobre el dataset dunsqui/openarm-laundry-sim-recortado, compuesto por 50 episodios y 59.378 fotogramas a 30 FPS de una tarea unica en simulacion: "Take the clothes out of the basket, lay them on the table and fold them." La configuracion de entrenamiento fue de 5.000 pasos, batch de 32, optimizador AdamW, learning rate de 2,5e-05 y semilla 1000, con LeRobot 0.7.1. No se documenta el numero total de tokens ni si hubo etapas de RLHF o DPO; al tratarse de aprendizaje por imitacion supervisado, lo habitual es que no las haya.

Las entradas del modelo son `observation.state` de forma (16,), dos imagenes frontales de (3, 480, 640) y dos imagenes de muneca de (3, 600, 960). La salida es un vector `action` de (16,). El robot objetivo es `openarm_bimanual`.

## Capacidades

- Generacion de acciones motoras continuas para manipulacion robotica bimanual (16 dimensiones de accion).
- Percepcion visual multi-camara: dos vistas frontales y dos vistas de muneca a resoluciones distintas.
- Ejecucion de una tarea especifica de manipulacion de ropa: extraer prendas de un cesto, extenderlas y doblarlas.
- Aprendizaje por imitacion a partir de demostraciones (50 episodios simulados).
- Integracion con el ecosistema LeRobot para rollout y entrenamiento mediante CLI (`lerobot-rollout`, `lerobot-train`).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso explicito, capacidades multilingues ni modo thinking. Es un modelo de politica robotica, no un asistente conversacional.

## Casos de uso

- Investigacion en manipulacion de ropa: el modelo sirve como punto de partida para estudiar el doblado de prendas con robots bimanuales, una tarea de deformables especialmente dificil por la variabilidad de la forma de la ropa.
- Reproduccion de experimentos en simulacion: permite replicar el pipeline de entrenamiento de LeRobot con un dataset publico de 50 episodios y una configuracion documentada paso a paso.
- Base para nuevos ajustes finos: al derivar de lerobot/pi05_base, puede reutilizarse como inicializacion para otras tareas de manipulacion con el mismo robot openarm_bimanual.
- Evaluacion de generalizacion de pi05: util para medir como se comporta una politica ajustada con pocos datos en entornos simulados ligeramente distintos a los de entrenamiento.
- Docencia y formacion en robotica de imitacion: ejemplo completo de model card, dataset, configuracion de entrenamiento y comandos de rollout que sirve como plantilla didactica.
- Pruebas de integracion con hardware openarm: el modelo define exactamente los nombres y formas de las camaras y del estado, lo que facilita validar la configuracion de sensores del robot antes de entrenar politicas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion para esta politica ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 4.143 millones de parametros, en precision completa (fp32) los pesos ocuparian aproximadamente 16,6 GB, y en bf16 unos 8,3 GB, solo para los pesos; a ello hay que sumar las activaciones de las cuatro camaras de entrada, que elevan el consumo real.
- GPU recomendadas: no disponibles de forma especifica. Por tamano, se necesita una GPU con al menos 16-24 GB de VRAM para bf16, como A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) en bf16, aunque no hay confirmacion del autor. En GPUs con menos de 16 GB no es viable sin cuantizacion, y no se documentan tipos de cuantizacion.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=Ilusiak/pi05_laundry_sim_v1`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ilusiak/pi05_laundry_sim_v1 | 4.143.404.816 | no disponible | Manipulacion de ropa (openarm_bimanual) | gemma | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | Vision-Language-Action general | no disponible | Hugging Face (modelo base) |
| pi0 (Physical Intelligence) | no disponible | no disponible | Vision-Language-Action general | no disponible | OpenPI, codigo abierto |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion: el dataset es simulado, por lo que el rendimiento en un robot fisico real puede degradarse notablemente por la brecha sim-a-real.
- Dataset muy reducido: solo 50 episodios y una unica tarea, lo que limita la generalizacion y favorece el sobreajuste a las condiciones de la simulacion.
- Sin evaluacion publicada: no hay tasas de exito ni pruebas de robustez, de modo que no puede afirmarse que la politica funcione de forma fiable.
- Especifico de hardware: las formas de entrada y los nombres de camara estan fijados para openarm_bimanual; usarlo con otro robot requiere reentrenamiento.
- Licencia gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma, que impone restricciones y obligaciones adicionales; conviene revisarla antes de cualquier despliegue productivo.
- Riesgo de alucinacion: en el contexto de un modelo de accion, se traduce en movimientos incorrectos o inseguros; requiere supervision y limites de seguridad en el robot.
- Idiomas: no aplica ni se documenta; el modelo no procesa instrucciones en lenguaje natural como entrada en esta configuracion.
- Repositorio de gran tamano (122,4 GB): la descarga y el almacenamiento pueden ser costosos.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ilusiak/pi05_laundry_sim_v1
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/dunsqui/openarm-laundry-sim-recortado
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=dunsqui/openarm-laundry-sim-recortado
- Blog de pi05 (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
