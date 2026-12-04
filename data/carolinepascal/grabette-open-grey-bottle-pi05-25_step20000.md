# CarolinePascal/grabette-open-grey-bottle-pi05-25_step20000

## Resumen

`grabette-open-grey-bottle-pi05-25_step20000` es un modelo de vision-lenguaje-accion (VLA) especializado en una unica tarea robotica: abrir una botella gris. Lo desarrolla la usuaria CarolinePascal y se distribuye como un fine-tuning del modelo base `lerobot/pi05_base`, que a su vez implementa la arquitectura pi05 (π₀.₅) de Physical Intelligence dentro del ecosistema LeRobot de Hugging Face. El modelo no genera texto ni codigo: consume observaciones visuales y de estado del robot y emite directamente un vector de acciones de 22 dimensiones para el control del manipulador.

El modelo resuelve un problema de imitation learning acotado: dada la tarea "open the grey bottle", aprende una politica de control a partir de 99 episodios y 25.118 fotogramas grabados a 30 FPS con dos camaras (left_cam0 y right_cam0) sobre un robot de tipo grabette. Con 4.143.404.816 parametros (aproximadamente 4,1 mil millones), es un modelo de tamano medio que hereda el conocimiento visual y semantico del pi05 preentrenado y lo adapta mediante fine-tuning supervisado con AdamW durante 20.000 pasos.

Su relevancia es practica y acotada: sirve como ejemplo reproducible de como adaptar un VLA preentrenado a una tarea concreta de manipulacion usando LeRobot 0.6.1, y como artefacto listo para desplegar en un robot grabette con la CLI `lerobot-rollout`. No es un modelo de proposito general ni un chatbot: es una politica de robot entrenada para un entorno, una tarea y una configuracion de camaras especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (pi05, π₀.₅), implementacion LeRobot de OpenPI |
| Parametros totales | 4.143.404.816 (aprox. 4,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robotico, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del VLA pi05 (π₀.₅) de Physical Intelligence, adaptado a LeRobot desde el repositorio OpenPI. La arquitectura combina un codificador visual y de lenguaje con un cabezal de acciones que produce un vector de 22 dimensiones a partir de dos imagenes de 3x360x480 y un estado de 4 dimensiones. No se detalla en la informacion disponible la composicion exacta del backbone, el numero de capas ni el mecanismo de atencion, mas alla de su naturaleza vision-lenguaje-accion.

El entrenamiento se realizo sobre el dataset `local/open-grey-bottle-norm_graspproj` (99 episodios, 25.118 fotogramas, 30 FPS, tarea "open the grey bottle") con 20.000 pasos, batch size 16, optimizador AdamW, learning rate 2,5e-05 y semilla 1000, usando LeRobot 0.6.1. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO; se trata de imitation learning supervisado sobre demostraciones. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Control robotico de manipulacion: genera acciones de 22 dimensiones para el robot grabette a partir de observaciones visuales y de estado.
- Percepcion visual binocular: procesa simultaneamente dos camaras (`left_cam0` y `right_cam0`) con resolucion de entrada 3x360x480.
- Ejecucion de una tarea especifica: "open the grey bottle" (abrir la botella gris).
- Politica de imitation learning: reproduce comportamientos aprendidos de 99 episodios de demostracion.
- Integracion con LeRobot: compatible con `lerobot-rollout` para ejecucion en robot y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso, generacion de texto, codigo, matematicas ni capacidades multilingues: es un modelo exclusivamente robotico.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales documentadas.

## Casos de uso

- Automatizacion de apertura de botellas en linea de manipulacion: el modelo ejecuta la tarea "open the grey bottle" sobre un robot grabette con dos camaras, sustituyendo la programacion manual por una politica aprendida de demostraciones.
- Base para fine-tuning de tareas similares: partiendo de `lerobot/pi05_base` y de este checkpoint, se puede reentrenar con `lerobot-train` sobre un dataset propio para tareas de desenroscado o apertura de otros envases.
- Prototipado rapido de politicas VLA: sirve como referencia reproducible de un pipeline completo (grabacion, entrenamiento, rollout) con LeRobot 0.6.1 para equipos que evaluan VLA en robotica real.
- Evaluacion de generalizacion de pi05: permite medir como se comporta un fine-tuning de pi05 ante variaciones de posicion, iluminacion o distractores en la tarea de apertura.
- Demostraciones y docencia: util para mostrar en un laboratorio como un VLA preentrenado se adapta a una tarea concreta con menos de 100 episodios.
- Benchmark interno de infraestructura robotica: al tener pesos safetensors y comandos de rollout documentados, se puede usar para validar latencia y throughput de un stack de inferencia robotica antes de escalar a tareas mas complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion para esta politica y sugiere una tabla de exitos por tarea que no esta rellenada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,1 mil millones de parametros, en precision completa (fp32) el peso ronda los 16,6 GB, en fp16/bf16 unos 8,3 GB y en cuantizacion de 8 bits unos 4,1 GB, sin contar activaciones ni buffers de vision.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU con 16-24 GB (RTX 4090, A100 40 GB, H100) cubre la inferencia en fp16 con margen.
- Cabe en GPU de consumo: previsiblemente si en tarjetas de 16 GB o mas en fp16, y en 8-12 GB con cuantizacion, aunque no hay datos oficiales de cuantizacion para este checkpoint.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), y por herencia del ecosistema, potencialmente vLLM o llama.cpp no estan documentados para este modelo; el flujo oficial es la CLI de LeRobot.
- Latencia y throughput estimados: no disponibles; dependen del robot, las camaras y la GPU, y el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grabette-open-grey-bottle-pi05-25_step20000 | 4,14 mil millones | no disponible | Abrir botella gris (grabette) | apache-2.0 | Hugging Face (26 descargas) |
| lerobot/pi05_base | no disponible | no disponible | VLA general preentrenado | no disponible | Hugging Face |
| Politicas ACT/DP de LeRobot | no disponible | no disponible | Imitation learning generico | no disponible | Hugging Face / LeRobot |

La comparacion cuantitativa con alternativas no esta disponible: no hay benchmarks publicados de este checkpoint ni datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo se ha entrenado para "open the grey bottle"; no generaliza a otras tareas sin reentrenamiento.
- Dependencia de configuracion exacta: espera dos camaras concretas (`left_cam0`, `right_cam0`) con resolucion 3x360x480 y un estado de 4 dimensiones; cualquier desviacion en nombres, indices o calibracion puede degradar el comportamiento.
- Sin resultados de evaluacion publicados: no hay tasas de exito medidas, por lo que su fiabilidad real en produccion es desconocida.
- Dataset pequeno: 99 episodios y 25.118 fotogramas implican riesgo de sobreajuste al entorno, iluminacion y posiciones de la grabacion original.
- Riesgo de alucinacion en el sentido de acciones erroneas: al ser una politica aprendida, puede producir movimientos no deseados ante situaciones fuera de distribucion.
- Sesgos conocidos: no documentados; al entrenarse con un unico operador y entorno, puede heredar sesgos de las demostraciones.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base `lerobot/pi05_base` y de pi05.
- Tamano del repositorio elevado (489,7 GB), lo que complica la descarga y el almacenamiento en entornos con recursos limitados.
- Idiomas: no aplica, al no ser un modelo linguistico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CarolinePascal/grabette-open-grey-bottle-pi05-25_step20000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/local/open-grey-bottle-norm_graspproj
- Blog de pi05 (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot en GitHub: https://github.com/huggingface/lerobot
- Guia de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=local/open-grey-bottle-norm_graspproj
