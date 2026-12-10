# liam-huggingface/hf_act_recordpolicy0

## Resumen

`hf_act_recordpolicy0` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), publicada por el usuario liam-huggingface en el Hub de Hugging Face y entrenada con la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un policy de control visuomotor que consume el estado articular de un robot y dos flujos de imagen (cámara cenital y de muñeca) para producir comandos de acción de 6 dimensiones. Su propósito es ejecutar una tarea física concreta aprendida por demostración: "Grab the red lego and place in clear container".

El modelo tiene 51.668.614 parámetros (unos 51,7 millones) y un repositorio de 0,2 GB en formato safetensors. Se entrenó durante 20.000 pasos con batch size 16, optimizador AdamW y learning rate 1e-5 sobre un dataset propio de 60 episodios y 39.758 fotogramas a 30 FPS, capturado con un robot de tipo `so_follower` (SO-100/SO-101 de LeRobot) equipado con dos cámaras a 640x480.

Es relevante como ejemplo reproducible del flujo completo de imitación en LeRobot: grabación de datos teleoperados, entrenamiento de un policy ACT y despliegue en robot real mediante `lerobot-rollout`. No obstante, se trata de un artefacto de prueba (descargas 0, sin evaluación publicada, licencia sin especificar), por lo que su valor es principalmente didáctico y de referencia, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de chunks de acción |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación definida por el chunk de acciones, no por tokens de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones para este policy) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la tarea se especifica en inglés como cadena de texto) |
| Licencia | no disponible (la model card indica "[More Information Needed]") |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones (varios pasos futuros de forma conjunta) en lugar de una sola acción por inferencia, lo que reduce el error de acumulación y suaviza el control. La arquitectura combina un backbone visual (procesa las dos cámaras de 3x480x640), un encoder del estado articular de 6 dimensiones y un transformer que genera el chunk de acciones de 6 dimensiones por paso. La innovación central del paper (arXiv:2304.13705) es el *action chunking* junto con una técnica de regularización tipo CVAE para modelar la variabilidad de las demostraciones humanas.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `liam-huggingface/record-test_20261209_183646`: 60 episodios teleoperados, 39.758 fotogramas a 30 FPS, una única tarea ("Grab the red lego and place in clear container"), robot `so_follower` y cámaras `top` y `wrist`. Configuración: 20.000 pasos, batch 16, AdamW, lr 1e-5, semilla 1000. No se documenta composición adicional del dataset, aumento de datos ni etapas de RLHF/DPO (no aplicables a imitación supervisada).

## Capacidades

- Control visuomotor de un robot manipulador de 6 grados de libertad a partir de dos cámaras RGB y el estado articular.
- Predicción de chunks de acción para ejecución fluida y robusta frente a errores acumulados.
- Ejecución de una tarea física específica de pick-and-place: coger un ladrillo LEGO rojo y depositarlo en un contenedor transparente.
- Aprendizaje por imitación a partir de demostraciones teleoperadas (no requiere recompensa ni entorno simulado).
- Integración con el ecosistema LeRobot: entrenamiento (`lerobot-train`), despliegue (`lerobot-rollout`) y visualización de datasets.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, ni capacidades multilingües o de texto: es un policy de robótica, no un LLM.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el policy ejecuta la secuencia de coger el LEGO rojo y soltarlo en el contenedor sobre un SO-100/SO-101, útil como banco de pruebas de manipulación diestra.
- Prototipado rápido de imitación en robótica de bajo coste: sirve como plantilla para grabar 50-100 episodios con LeRobot y entrenar un policy ACT propio con `lerobot-train`.
- Docencia y formación: ejemplo completo y reproducible del pipeline teleoperación -> dataset -> entrenamiento -> despliegue, con comandos listos para usar.
- Investigación en aprendizaje por imitación: línea base para comparar variantes de ACT, número de episodios, resolución de cámara o chunk size.
- Validación de hardware y calibración: al ejecutar una tarea conocida, permite detectar desalineaciones de cámaras, latencias o problemas de cinemática del robot.
- Benchmark interno de infraestructura de inferencia robótica: mide latencia de un policy de ~52 M de parámetros en GPU de consumo y su comportamiento a 30 FPS.
- Generación de datos sintéticos de evaluación: ejecutar el policy repetidamente para recolectar trayectorias y analizar tasas de éxito o modos de fallo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación vacía con la nota "No evaluation results have been provided for this policy yet", por lo que no existen tasas de éxito, métricas de error de acción ni comparaciones numéricas verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~51,7 M de parámetros en fp32 los pesos ocupan aproximadamente 0,2 GB, y el cuello de botella real es el procesamiento de dos imágenes de 480x640, no el tamaño del modelo. Una GPU con 4-8 GB es suficiente en la práctica.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060/4060 en adelante); también funciona en CPU para pruebas, aunque a menor tasa de fotogramas. Para entrenamiento, una RTX 3090/4090 o A100 acelera los 20.000 pasos, pero el modelo es pequeño y cabe en GPUs de consumo.
- Cabe en GPU de consumo: sí, ampliamente (RTX 3050 8 GB o superior).
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), que internamente usa PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput estimados: no disponibles de forma oficial. El control se ejecuta a 30 FPS según la frecuencia del dataset, por lo que el policy debe inferir en menos de ~33 ms por paso en hardware adecuado; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf_act_recordpolicy0 (este) | 51,7 M | 2 cámaras 480x640 + estado (6,) | Pick-and-place LEGO | no disponible | Hugging Face (LeRobot) |
| ACT original (paper 2304.13705) | ~80 M (según paper, no verificado aquí) | Configurable por tarea | Imitación genérica | código MIT (repo del paper) | GitHub / paper |
| Diffusion Policy (Chi et al.) | variable según config | Observaciones visuales + estado | Imitación générica | MIT (repo oficial) | GitHub / paper |
| Políticas VLA tipo OpenVLA | ~7 B | Imagen + instrucción en lenguaje | Manipulación generalista | distinta según versión | Hugging Face |

La comparación numérica de rendimiento no está disponible porque este policy no publica evaluación. Frente a ACT original y Diffusion Policy, la diferencia principal es que este artefacto está entrenado para una única tarea y un único robot, mientras que aquellos son métodos generales. Frente a los VLA de miles de millones de parámetros, este policy es tres órdenes de magnitud más pequeño y no generaliza a instrucciones nuevas.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasa de éxito ni validación en robot real, por lo que no se puede afirmar que la tarea se complete de forma fiable.
- Licencia sin especificar ("[More Information Needed]"): no se puede garantizar uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Dataset muy pequeño (60 episodios, una sola tarea): alta probabilidad de sobreajuste y escasa robustez ante cambios de posición de objetos, iluminación, fondo o distractores.
- Dependencia fuerte del hardware: entrenado para `so_follower` con cámaras `top` y `wrist` a 640x480; cambios de robot, calibración o resolución degradan el comportamiento.
- Sin capacidades de lenguaje ni generalización semántica: no entiende instrucciones nuevas; la tarea se fija en el entrenamiento.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de "acciones erróneas": puede ejecutar movimientos plausibles pero incorrectos sin señal de incertidumbre.
- Artefacto de prueba: 0 descargas, creado y actualizado en el mismo minuto, nombre genérico (`recordpolicy0`); no debe tratarse como un modelo mantenido.
- Sin información sobre sesgos demográficos o de otro tipo; en robótica el sesgo relevante es la distribución de demostraciones (posiciones, objetos y entorno limitados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liam-huggingface/hf_act_recordpolicy0
- Dataset de entrenamiento: https://huggingface.co/datasets/liam-huggingface/record-test_20261209_183646
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=liam-huggingface/record-test_20261209_183646
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
