# brandneu/smolvla_so101_stack_red_on_blue

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales y estado propioceptivo. Esta ficha concreta, `brandneu/smolvla_so101_stack_red_on_blue`, es un ajuste fino del checkpoint base `lerobot/smolvla_base` sobre un dataset propio de 30 episodios para la tarea "apilar el cubo rojo sobre el cubo azul" con un robot SO-101 (brazo tipo follower de 6 grados de libertad).

El modelo resuelve el problema de la política de imitación extremo a extremo para robótica de bajo coste: dado un estado de 6 dimensiones y hasta tres cámaras RGB de 256x256, predice un vector de acción de 6 dimensiones. Con unos 450 millones de parámetros, está pensado para desplegarse en hardware de consumo, lo que lo hace relevante para laboratorios y aficionados que trabajan con brazos SO-101 sin acceso a clústeres de GPU.

Se trata de un ajuste fino muy específico (una única tarea, un único robot, una única configuración de cámara frontal), no de un modelo generalista. Su interés radica en servir como ejemplo reproducible del flujo de entrenamiento de LeRobot y como política base para tareas de apilado simples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, según paper SmolVLA (arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea son texto libre, pero no se especifican idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Tipo de robot | `so_follower` (SO-101) |
| Cámaras de entrada | `front` (hasta 3 vistas RGB 3x256x256) |
| Dimensión de estado | 6 |
| Dimensión de acción | 6 |
| Tamaño del repo | 0.9 GB |
| Modelo base | `lerobot/smolvla_base` |

## Arquitectura y entrenamiento

SmolVLA es una política de imitación que combina un codificador visual, un codificador de lenguaje para la instrucción de tarea y un decodificador de acciones, todo en un modelo de unos 450 millones de parámetros. El modelo consume tres tensores de imagen de 3x256x256 (aunque esta ficha solo declara la cámara `front` como activa), un vector de estado de 6 dimensiones y una instrucción textual ("Stack the red cube on the blue cube."), y produce un vector de acción de 6 dimensiones por paso de control.

El ajuste fino se realizó con LeRobot 0.7.1 sobre el dataset `brandneu/so101_stack_red_on_blue_little_variation_20261208_160555_20261208_160628`: 30 episodios, 7486 fotogramas a 30 FPS, una única tarea. La configuración de entrenamiento fue de 20 000 pasos, batch size 16, optimizador AdamW, learning rate 1e-4 y semilla 1000. No se documenta en la información disponible si hubo RLHF, DPO ni innovaciones de decodificación específicas; el paper de SmolVLA describe el método general, pero esta ficha no aporta detalles adicionales sobre el entrenamiento más allá de los hiperparámetros citados.

## Capacidades

- Control robótico de manipulación: predice acciones de 6 dimensiones para un brazo SO-101 a partir de observaciones visuales y de estado.
- Ejecución de una tarea concreta de apilado: "Stack the red cube on the blue cube."
- Condicionamiento por instrucción textual: la tarea se pasa como cadena de texto en el rollout.
- Entrada multimodal: estado propioceptivo de 6 dimensiones más hasta tres cámaras RGB de 256x256.
- Despliegue en hardware de consumo: el tamaño de 450 M de parámetros y el repo de 0.9 GB permiten inferencia en GPU de gama media.
- Integración con el ecosistema LeRobot: comandos `lerobot-rollout` y `lerobot-train`.
- No dispone de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento extendido; su alcance es estrictamente la política de imitación.

## Casos de uso

- Demostración reproducible de apilado de cubos: entrenar y ejecutar la política sobre un SO-101 real para validar el pipeline completo de LeRobot (grabación, entrenamiento, rollout) con una tarea de dificultad baja.
- Base para ajustes finos en tareas de pick-and-place: partir de este checkpoint y reentrenar con un dataset propio de objetos y posiciones distintas para tareas de manipulación simples.
- Docencia e investigación en imitación visual: usar el modelo como ejemplo de política VLA compacta en cursos de robótica, comparando el efecto de hiperparámetros y número de episodios.
- Pruebas de infraestructura de inferencia robótica: medir latencia y throughput de un VLA de 450 M en GPUs de consumo antes de escalar a políticas mayores.
- Benchmark interno de generalización: evaluar cuánto se degrada la política ante cambios de iluminación, posición de objetos o cámara, dado que el dataset de entrenamiento es de "poca variación".
- Prototipado de automatización de laboratorio: usar el apilado como subrutina en flujos de clasificación de piezas pequeñas, siempre con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 450 M de parámetros en safetensors, la inferencia en fp32 ronda 1,8 GB de pesos, y en fp16/bf16 unos 0,9 GB, más el overhead de activaciones y del codificador visual.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; se espera funcionamiento en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque no hay cifras oficiales.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; la latencia real a 30 FPS no está documentada.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial) con `--policy.path=brandneu/smolvla_so101_stack_red_on_blue`; integración con el stack LeRobot. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `brandneu/smolvla_so101_stack_red_on_blue` | 450 M | estado 6D + hasta 3 cámaras 256x256 | Apilado cubo rojo sobre azul (SO-101) | apache-2.0 | Hugging Face (LeRobot) |
| `lerobot/smolvla_base` | ~450 M (según base) | multimodal VLA general | Base para ajuste fino VLA | apache-2.0 | Hugging Face |
| Políticas de imitación tipo ACT / Diffusion Policy en LeRobot | no disponible | estado + cámaras | Manipulación general | apache-2.0 (típicamente) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Política de una sola tarea: solo se ha entrenado para "Stack the red cube on the blue cube."; no generaliza a otras instrucciones sin reentrenamiento.
- Dataset muy reducido y de "poca variación": 30 episodios y 7486 fotogramas, lo que probablemente limita la robustez ante cambios de iluminación, posición o distractores.
- Configuración de robot y cámara fija: entrenada para `so_follower` con cámara `front`; usar otra configuración puede degradar el rendimiento.
- Sin resultados de evaluación publicados: no hay tasa de éxito medida, por lo que no debe asumirse un rendimiento en producción.
- Riesgo de sobreajuste al entorno de grabación y a la posición concreta de los cubos.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No es un modelo de lenguaje: no debe usarse para generación de texto, código, matemáticas ni conversación.
- Sesgos: no disponibles en la información proporcionada; en robótica, los sesgos provienen del dataset de demostración y pueden reflejar posiciones o velocidades concretas del operador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brandneu/smolvla_so101_stack_red_on_blue
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/brandneu/so101_stack_red_on_blue_little_variation_20261208_160555_20261208_160628
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=brandneu/so101_stack_red_on_blue_little_variation_20261208_160555_20261208_160628
