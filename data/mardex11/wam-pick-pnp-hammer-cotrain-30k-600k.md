# mardex11/wam-pick-pnp-hammer-cotrain-30k-600k

## Resumen

wam-pick-pnp-hammer-cotrain-30k-600k es un modelo de mundo-accion (world-action model, WAM) de 0,8 mil millones de parametros publicado por el usuario mardex11 en Hugging Face. No es un modelo de lenguaje: es un policy de robotica entrenado para controlar un brazo UR5 equipado con una mano diestra Tesollo DG5F, ejecutando tareas de pick, pick-and-place y manejo de martillo en el simulador SimToolReal. El modelo forma parte del codigo `wam/` del repositorio purdue-mars/SimToolReal-mars y se distribuye como checkpoint de entrenamiento, no como modelo conversacional.

El modelo se entrena sobre tres conjuntos de datos co-train de 10.000 episodios cada uno (pick, pick-and-place y hammer), sumando 30.000 episodios en total, con estado y accion de 26 dimensiones, dos camaras (head_front y wrist_right), frecuencia de 20 Hz y chunks de 16 pasos. Cada episodio lleva su propia instruccion en lenguaje natural, lo que lo convierte en un VLA (vision-language-action) de facto, aunque el autor lo etiqueta como WAM.

La relevancia actual es doble: por un lado, es un ejemplo reproducible de co-entrenamiento multi-tarea en robotica simulada con datos publicados; por otro, el checkpoint se publica mientras el entrenamiento sigue en marcha (se incluyen pasos de 410.000 a 600.000), lo que permite estudiar la evolucion del policy y reutilizar los pesos para inicializar otros experimentos. El repo pesa 64,1 GB e incluye solo pesos, sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (WAM) sobre transformer; implementacion en `wam/` de purdue-mars/SimToolReal-mars |
| Parametros totales | 0,8B (segun model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (chunks de 16 pasos de accion, 20 Hz) |
| Tipos de cuantizacion | no disponible (se publican pesos en precision de entrenamiento) |
| Idiomas soportados | no disponible (instrucciones por episodio; idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | checkpoints por paso (`checkpoints/step_XXXXXX/`); formato de fichero no especificado en la model card |

## Arquitectura y entrenamiento

La model card describe un world-action model de 0,8B integrado en el paquete `wam/` del proyecto SimToolReal-mars. La entrada combina observaciones visuales de dos camaras (head_front y wrist_right) con un estado articular de 26 dimensiones, y la salida es una secuencia de 16 acciones a 20 Hz sobre el mismo espacio de 26 dimensiones. Cada episodio incluye su propia instruccion en lenguaje natural, lo que implica un componente de condicionamiento por lenguaje dentro del policy. La model card no detalla el backbone exacto (capsulas de atencion, numero de capas, dimension oculta) ni el tokenizador de instrucciones.

El entrenamiento usa los tres datasets de co-train de 10.000 episodios cada uno publicados por el mismo autor: simtoolreal-pick-lmh-10k, simtoolreal-pnp-lmh-10k y simtoolreal-hammer-lmh-10k. El autor indica que los episodios de validacion del WAM (5 % por chunk) se excluyen tambien de los datos de las lineas base VLA, de modo que todos los modelos se entrenan con los mismos episodios. El checkpoint se sube periodicamente durante el entrenamiento mediante `vast_vla/hf_push.py`; el repo contiene unicamente pesos, sin estado del optimizador. No se documentan numero total de tokens, composicion exacta del dataset, ni si hubo RLHF, DPO o aprendizaje por imitacion puro (aunque por la naturaleza del pipeline de robotica se trata de imitation learning sobre demostraciones).

## Capacidades

- Control de robot manipulador UR5 con mano Tesollo DG5F en simulacion (SimToolReal).
- Ejecucion de tareas pick, pick-and-place y manejo de martillo a partir de instrucciones por episodio.
- Percepcion multimodal: dos camaras (head_front y wrist_right) mas estado articular de 26 dimensiones.
- Generacion de acciones en chunks de 16 pasos a 20 Hz sobre un espacio de accion de 26 dimensiones.
- Condicionamiento por lenguaje natural (una instruccion por episodio).
- Capacidad de world model: al ser un WAM, se infiere que modela la dinamica del entorno ademas de la politica, aunque la model card no detalla la interfaz exacta de prediccion del mundo.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni thinking mode.

## Casos de uso

- Investigacion en imitation learning: reutilizar los checkpoints (410k-600k) para estudiar la evolucion del policy y comparar curvas de aprendizaje en tareas de pick.
- Baseline para VLA en robotica simulada: el autor ha alineado los splits de validacion con las lineas base VLA, por lo que el modelo sirve como referencia reproducible en experimentos comparativos.
- Co-entrenamiento multi-tarea: inicializar un policy con estos pesos y afinarlo para una tarea nueva (por ejemplo, ensamblaje) aprovechando las representaciones compartidas de pick, pnp y hammer.
- Manipulacion con mano antropomorfa: usar el modelo como punto de partida para tareas que requieran destreza con dedos, dado que el espacio de accion cubre 26 articulaciones incluyendo la mano DG5F.
- Simulacion a gran escala: integrar el policy en pipelines de evaluacion en Isaac Sim o SimToolReal para generar rollouts y medir tasas de exito antes de transferir a hardware.
- Estudio de world models en robotica: analizar la componente de prediccion del entorno del WAM frente a policies puramente reactivos en las mismas tareas.
- Docencia y reproduccion: el repo incluye pesos y referencias a los datasets, lo que facilita reproducir el setup en cursos o talleres de robotica con simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito, MMLU, HumanEval ni metricas de robotica comparables; solo lista los checkpoints disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,8B parametros, en fp16 serian aproximadamente 1,6 GB de pesos mas overhead de activaciones y buffers de vision, pero el consumo real depende del backbone de vision y del entorno de simulacion.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU consumer de 8-16 GB (RTX 3060/4060/4070) deberia ser suficiente para inferencia en fp16; para entrenamiento se necesitarian GPUs de mayor memoria (A100/H100) segun el tamano de batch y el simulador.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 0,8B, aunque no hay confirmacion oficial.
- Opciones de despliegue: no se documentan (no hay mencion a vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un policy de robotica). El despliegue esperado es mediante el codigo `wam/` del repo SimToolReal-mars.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (WAM/VLA de robotica simulada) ni sus especificaciones, por lo que no es posible construir una tabla comparativa fiable sin inventar datos.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Modelo de robotica, no de lenguaje: no es adecuado para generacion de texto, codigo ni tareas conversacionales.
- Entrenado exclusivamente en simulacion (SimToolReal) con un robot concreto (UR5 + Tesollo DG5F); la transferencia a hardware real o a otras morfologias no esta validada.
- Checkpoints intermedios de entrenamiento (410k-600k): no se indica cual es el mejor ni si el entrenamiento ha finalizado, por lo que el rendimiento puede variar entre pasos.
- Sin estado del optimizador: no se puede reanudar el entrenamiento de forma exacta desde estos pesos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de exito ni de robustez.
- Sin informacion sobre sesgos, alucinacion o limitaciones de contexto; al ser un policy, el riesgo principal es el fallo silencioso en tareas fuera de distribucion.
- El repo ocupa 64,1 GB, lo que implica requisitos de almacenamiento considerables para descargar todos los checkpoints.
- Idiomas soportados no documentados: no se sabe si las instrucciones por episodio estan solo en ingles ni como generaliza a otras lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mardex11/wam-pick-pnp-hammer-cotrain-30k-600k
- Dataset pick: https://huggingface.co/datasets/mardex11/simtoolreal-pick-lmh-10k
- Dataset pick-and-place: https://huggingface.co/datasets/mardex11/simtoolreal-pnp-lmh-10k
- Dataset hammer: https://huggingface.co/datasets/mardex11/simtoolreal-hammer-lmh-10k
- Repositorio de codigo referenciado: purdue-mars/SimToolReal-mars (rama `data-vla-pick-isaac-render`, directorio `vast_vla/`); URL exacta no disponible en la informacion proporcionada.
