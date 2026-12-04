# akshitgupta9162/smolvla-c-lora-r8

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, orientado a control robótico mediante aprendizaje por imitación. Este repositorio concreto, `akshitgupta9162/smolvla-c-lora-r8`, es un adaptador LoRA de rango 8 entrenado sobre el modelo base `lerobot/smolvla_base`, lo que permite un ajuste fino ligero para una tarea robótica específica sin replicar todos los pesos del modelo original.

El adaptador se ha entrenado sobre el conjunto de datos `lerobot/libero`, un benchmark estándar de manipulación robótica con 1693 episodios y 273.465 frames a 10 FPS, sobre un robot tipo Franka Panda con dos cámaras. El resultado es una política que consume dos imágenes de 256x256, un vector de estado de 8 dimensiones y produce acciones de 7 dimensiones, adecuada para tareas de pick-and-place en entornos tipo cocina.

Su relevancia radica en que demuestra el flujo de trabajo de ajuste fino eficiente de un VLA compacto sobre hardware de consumo, con licencia Apache 2.0 y total integración con las herramientas CLI de LeRobot 0.7.1. Al ser un adaptador LoRA, el coste de almacenamiento y entrenamiento es muy reducido comparado con el ajuste completo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, ajuste LoRA de rango 8 sobre SmolVLA |
| Parametros totales | no disponible (adaptador LoRA; el modelo base SmolVLA es compacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a acciones robóticas, no a texto libre) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que combina un codificador visual, un componente de lenguaje y una cabeza de acciones, diseñado para ser compacto y desplegable en hardware de consumo. Este repositorio contiene un adaptador LoRA (rango 8) sobre el modelo base `lerobot/smolvla_base`, entrenado con LeRobot 0.7.1 durante 9012 pasos, con batch size 64, optimizador AdamW, learning rate 0.001 y semilla 1000.

El entrenamiento se realizó sobre el dataset `lerobot/libero`, compuesto por 1693 episodios y 273.465 frames a 10 FPS, con 40 tareas de manipulación distintas (colocar tazas, abrir cajones, encender la vitrocerámica, colocar objetos en cestas, etc.). La política consume dos vistas de cámara de 256x256 píxeles (`observation.images.image` y `observation.images.image2`), un vector de estado de 8 dimensiones (`observation.state`) y produce un vector de acción de 7 dimensiones (`action`), típico de un brazo robótico de 6-7 grados de libertad más pinza.

## Capacidades

- Control robótico por imitación: genera acciones de 7 dimensiones a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa dos flujos de imagen RGB de 256x256 de forma simultánea.
- Ejecución de tareas de manipulación: pick-and-place, apertura de cajones, colocación de objetos en cestas, encendido de electrodomésticos.
- Integración con el ecosistema LeRobot: compatible con los comandos `lerobot-rollout` y los flujos de entrenamiento de LeRobot 0.7.1.
- Ajuste fino ligero: al ser un adaptador LoRA de rango 8, permite adaptar el modelo base a nuevas tareas con coste reducido.
- No soporta tool calling, agentes multi-paso ni generación de texto libre: es una política de acciones, no un modelo conversacional.

## Casos de uso

- Manipulación robótica en laboratorio: desplegar la política sobre un Franka Panda para reproducir las tareas del benchmark LIBERO y evaluar la calidad del ajuste fino del adaptador.
- Investigación en aprendizaje por imitación: usar el adaptador como punto de partida para comparar estrategias de LoRA frente a ajuste completo sobre SmolVLA.
- Prototipado rápido de políticas: gracias al reducido tamaño del adaptador, iterar sobre nuevas tareas sin reentrenar el modelo base completo.
- Automatización de tareas de pick-and-place: colocar objetos en cestas o sobre platos en entornos controlados de cocina simulada o real.
- Docencia y formación: servir como ejemplo didáctico de flujo completo LeRobot (grabación de datos, entrenamiento, despliegue) con hardware asequible.
- Evaluación de robustez multi-cámara: estudiar cómo afecta la fusión de dos vistas de 256x256 al rendimiento en tareas de manipulación.
- Base para fine-tuning posterior: utilizar el adaptador como inicialización para nuevas tareas del mismo robot o de robots similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser un adaptador LoRA sobre un VLA compacto, se espera que quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, aunque la model card del modelo base SmolVLA indica que está diseñado para hardware de consumo.
- Opciones de despliegue: LeRobot 0.7.1 mediante `lerobot-rollout` con robot tipo `panda` y dos cámaras OpenCV.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| akshitgupta9162/smolvla-c-lora-r8 | Adaptador LoRA r8 sobre SmolVLA | no disponible | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | SmolVLA compacto | no disponible | apache-2.0 | Hugging Face |
| OpenVLA | no disponible | no disponible | no disponible | Hugging Face |
| RT-2 (Google DeepMind) | no disponible | no disponible | no disponible (no público) | No público |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base `lerobot/smolvla_base` para funcionar.
- Entrenado exclusivamente sobre el dataset LIBERO con robot `panda` y dos cámaras: no se garantiza su transferencia a otros robots, configuraciones de cámara o entornos.
- Sin datos de benchmarks publicados: no es posible evaluar su rendimiento frente a alternativas.
- Sin información sobre sesgos, alucinación o robustez fuera del dominio de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones que deben verificarse.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akshitgupta9162/smolvla-c-lora-r8
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Dataset LIBERO: https://huggingface.co/datasets/lerobot/libero
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lerobot/libero
