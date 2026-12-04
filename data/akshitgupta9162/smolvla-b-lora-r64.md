# akshitgupta9162/smolvla-b-lora-r64

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar brazos robóticos a partir de observaciones visuales y del estado de las articulaciones. Este repositorio concreto (`akshitgupta9162/smolvla-b-lora-r64`) no es el modelo base, sino un adaptador LoRA de rango 64 entrenado sobre `lerobot/smolvla_base` mediante aprendizaje por imitación supervisada.

El adaptador está especializado en el benchmark LIBERO, un conjunto de tareas de manipulación robótica de mesa con un brazo Franka Panda y dos cámaras. El modelo consume dos imágenes de 256x256 píxeles y un vector de estado de 8 dimensiones, y produce un vector de acción de 7 dimensiones (posición y orientación del efector final más apertura del gripper). La relevancia de SmolVLA radica en que demuestra que es posible obtener políticas VLA competitivas con un coste computacional reducido, ejecutables en hardware de consumo.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0.0 GB (compatible con un adaptador LoRA de pequeño tamaño) y se distribuye bajo licencia Apache 2.0. La información disponible sobre arquitectura interna, número de parámetros y datos de benchmarks es limitada en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en SmolVLA; adaptador LoRA de rango 64 sobre `lerobot/smolvla_base` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base SmolVLA no especifica cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de política robótica, no de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: modelo de control robótico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 entrenado sobre el modelo base `lerobot/smolvla_base`, que implementa la arquitectura SmolVLA descrita en el paper arXiv:2506.01844. SmolVLA es un modelo de visión-lenguaje-acción compacto que combina un codificador visual con un modelo de lenguaje para generar acciones motoras. La model card no detalla la composición interna del backbone ni el número de parámetros del modelo base.

El entrenamiento se realizó mediante aprendizaje por imitación sobre el dataset `lerobot/libero`, compuesto por 1693 episodios y 273.465 fotogramas a 10 FPS, cubriendo 40 tareas de manipulación distintas (colocar tazas, abrir cajones, encender la cocina, apilar objetos, etc.). La configuración reportada incluye 9012 pasos de entrenamiento, batch size de 64, optimizador AdamW con learning rate 0.001, semilla 1000 y LeRobot versión 0.7.1. No se menciona el uso de RLHF ni DPO, lo cual es coherente con un pipeline de imitación supervisada para robótica.

## Capacidades

- Control robótico de manipulación: genera acciones de 7 dimensiones (posición, orientación y gripper) para un brazo Franka Panda a partir de dos vistas de cámara y el estado de las articulaciones.
- Percepción visual multimodal: procesa dos imágenes RGB de 256x256 píxeles simultáneamente.
- Ejecución de tareas de instrucción en lenguaje natural: el dataset de entrenamiento incluye 40 instrucciones textuales distintas, lo que sugiere capacidad de condicionamiento por lenguaje (aunque la model card no detalla el mecanismo exacto de entrada de texto).
- Aprendizaje por imitación: política entrenada para reproducir demostraciones humanas en tareas de mesa.
- Despliegue en hardware de consumo: según la descripción del paper, SmolVLA está diseñado para ejecutarse en hardware asequible.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Manipulación robótica en laboratorio: el adaptador puede desplegarse en un brazo Franka Panda para ejecutar las 40 tareas de LIBERO (colocar objetos en cestas, abrir cajones, encender la cocina) usando `lerobot-rollout` con dos cámaras OpenCV.
- Investigación en aprendizaje por imitación: sirve como punto de partida para comparar estrategias de fine-tuning LoRA (rango 64) frente a entrenamiento completo sobre el mismo dataset y modelo base.
- Prototipado rápido de políticas VLA: al ser un adaptador ligero, permite iterar sobre el modelo base sin reentrenar todos los pesos, útil en entornos académicos con recursos limitados.
- Evaluación de generalización en robótica de mesa: las 40 tareas de LIBERO cubren distintos objetos y disposiciones, lo que permite medir la robustez del adaptador ante variaciones de escena.
- Reproducción de experimentos: la configuración de entrenamiento documentada (9012 pasos, batch 64, lr 0.001, semilla 1000) facilita la replicación del fine-tuning en LeRobot 0.7.1.
- Educación y demos: al ejecutarse en hardware de consumo según el paper, es adecuado para demostraciones docentes de políticas VLA en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador LoRA sobre SmolVLA, el requisito vendrá determinado por el modelo base (descrito como desplegable en hardware de consumo en el paper).
- GPU recomendadas: no disponible de forma específica; el paper indica que SmolVLA puede desplegarse en hardware de consumo, lo que sugiere GPUs tipo RTX 3090/4090 como candidatas, pero no se confirma en la información.
- Cabe en GPU de consumo: sí, según la descripción del paper («can be deployed on consumer-grade hardware»); no se especifica el modelo concreto.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de cámaras OpenCV; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de política robótica).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-b-lora-r64 (este) | no disponible (LoRA r64) | no aplica | no disponible | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no aplica | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Alternativas VLA (p. ej. OpenVLA, π0) | no disponible en la informacion | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado únicamente sobre el dataset LIBERO con un robot `panda` y dos cámaras específicas; no se espera que generalice a otros robots, configuraciones de cámara o entornos sin reentrenamiento.
- Dependencia del modelo base: requiere cargar `lerobot/smolvla_base` junto con el adaptador LoRA; el rendimiento final depende del modelo base.
- Sesgos de datos: el dataset LIBERO contiene escenas de mesa controladas con objetos concretos; el modelo puede fallar ante iluminación, fondos u objetos fuera de distribución.
- Riesgo de alucinación motora: como política de imitación, puede generar acciones no válidas o inseguras fuera de las condiciones de entrenamiento; requiere supervisión en entornos reales.
- Idiomas: no se documenta soporte multilingüe; las instrucciones del dataset están en inglés.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Sin benchmarks publicados: no hay métricas de éxito en las tareas de LIBERO en la información disponible, lo que impide evaluar su calidad objetiva.
- Repositorio sin tracción: 0 descargas y 0 likes; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/akshitgupta9162/smolvla-b-lora-r64
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Dataset LIBERO: https://huggingface.co/datasets/lerobot/libero
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lerobot/libero
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
