# aia-k5-t005-grasp-transfer/checkpoint-smolvla_franka_shelf_20k

## Resumen
SmolVLA es una política robótica de tipo vision-language-action (VLA) construida sobre el modelo vision-language SmolVLM2-500M-Video-Instruct de HuggingFaceTB. Este checkpoint concreto, publicado por el usuario aia-k5-t005-grasp-transfer, es un ajuste fino de 20.000 pasos orientado a una tarea de recogida de objetos en una estantería (shelf picking) con un brazo Franka FR3 equipado con pinza Franka Hand.

El modelo resuelve el problema de mapear observaciones visuales (cámaras frontal y de muñeca) más un estado propioceptivo de 8 dimensiones y una instrucción en lenguaje natural a una acción de 8 dimensiones para el robot. Se distribuye en formato LeRobot con pesos safetensors y un total de 450.046.176 parámetros, lo que lo sitúa en la gama ligera y permite su despliegue en hardware modesto.

Su relevancia es fundamentalmente práctica y de validación de infraestructura: el autor lo describe explícitamente como un checkpoint de primera generación con baja tasa de éxito, pensado como referencia para probar el flujo de importación y evaluación de políticas en la plataforma GraspTransfer, no como la mejor política del proyecto. La licencia Apache 2.0 facilita su reutilización y experimentación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política vision-language-action de LeRobot) sobre VLM SmolVLM2-500M-Video-Instruct |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (recibe instrucciones en lenguaje natural; idioma de entrenamiento no especificado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (estructura LeRobot: `config.json`, `model.safetensors`, `train_config.json`, procesadores) |

## Arquitectura y entrenamiento
La política sigue el diseño SmolVLA de LeRobot: un modelo vision-language SmolVLM2 de 500M de parámetros que actúa como columna vertebral para procesar las imágenes de las cámaras `front` y `wrist` junto con la instrucción en lenguaje natural, y que se combina con una cabeza de acción que produce vectores de 8 dimensiones. El estado del robot también es de 8 dimensiones, correspondiente al robot Franka FR3 con pinza Franka Hand (identificador `franka_fr3_gripper_isaac@1`).

El ajuste fino se realizó durante 20.000 pasos sobre el dataset `aia-k5-t005-grasp-transfer/shelf-local-pool2000`, compuesto por 1.727 episodios de los cuales 965 se usaron para entrenamiento y el resto para validación. No se dispone de información sobre el número total de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor califica el checkpoint como de primera generación con baja tasa de éxito.

## Capacidades
- Generación de acciones robóticas de 8 dimensiones a partir de observaciones visuales y estado propioceptivo.
- Comprensión de instrucciones en lenguaje natural para especificar el objeto a recoger (tarea de shelf picking).
- Procesamiento multimodal de dos cámaras simultáneas (`front` y `wrist`).
- Ejecución de una política de manipulación entrenada específicamente para el robot Franka FR3 con pinza.
- Integración con el ecosistema LeRobot para carga, normalización de entradas/salidas y tokenización de instrucciones.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni otras modalidades (audio, thinking mode).

## Casos de uso
- Validación de pipelines de importación de políticas: sirve como checkpoint de referencia para comprobar que una plataforma (en este caso GraspTransfer) verifica correctamente la estructura de archivos, el tipo de política y la compatibilidad de dimensiones de estado, acción y cámaras con el robot del dataset.
- Pruebas de extremo a extremo de evaluación robótica: permite ejecutar el flujo completo de importación y evaluación sin necesidad de entrenar una política desde cero, útil para desarrolladores que construyen infraestructura de evaluación.
- Reproducción de experimentos de manipulación con Franka FR3: dado que el dataset y la configuración de robot están fijados, facilita la comparación de resultados frente a otros checkpoints del mismo proyecto.
- Docencia y formación en VLA: su tamaño reducido (450M parámetros, repo de 0,9 GB) lo hace adecuado para demostrar cómo funciona una política vision-language-action en entornos controlados.
- Base para ajuste fino posterior: al estar bajo Apache 2.0 y partir de SmolVLM2-500M, puede servir como punto de partida para entrenar políticas más capaces sobre el mismo dataset o tareas similares.
- Benchmark interno de tasas de éxito: el autor lo propone como muro de referencia (checkpoint de baja calidad) contra el que medir mejoras de futuras versiones del proyecto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indica únicamente que es un checkpoint de primera generación con tasa de éxito baja, sin cifras concretas.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de 450M parámetros, los pesos en precisión completa ocupan aproximadamente 1,8 GB (FP32) o 0,9 GB (FP16/BF16); con overhead de activaciones y procesadores, se estima un consumo de 2-4 GB de VRAM, aunque no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería ser suficiente; se recomiendan RTX 3060/4060 o superiores para inferencia cómoda, y A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs consumer modernas con 4 GB o más.
- Opciones de despliegue: librería LeRobot (formato nativo del checkpoint); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son aplicables a políticas robóticas de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| checkpoint-smolvla_franka_shelf_20k | 450M | no disponible | Manipulación robótica (shelf picking, Franka FR3) | apache-2.0 | Hugging Face (0 descargas) |
| SmolVLA base (LeRobot) | ~450M (VLM 500M) | no disponible | Política VLA general | no disponible en la información | Hugging Face |
| SmolVLM2-500M-Video-Instruct | ~500M | no disponible | Vision-language (vídeo e imagen) | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- El propio autor advierte que es un checkpoint de primera generación con tasa de éxito baja; no debe usarse como política de producción.
- Entrenado exclusivamente para un robot y una tarea concretos (Franka FR3 con pinza, shelf picking); no generaliza a otros robots, morfologías o tareas sin reentrenamiento.
- Las dimensiones de estado y acción (8) y las cámaras (`front`, `wrist`) están fijadas; cualquier robot con otra configuración requerirá adaptación.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre un dataset limitado (965 episodios de entrenamiento) es probable que presente sobreajuste al entorno específico.
- Riesgo de alucinación no aplicable en el sentido textual, pero sí de acciones erróneas o inseguras en entornos reales; requiere supervisión y medidas de seguridad físicas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y la baja calidad del checkpoint desaconsejan su uso en producción.
- No hay información sobre idiomas de las instrucciones ni sobre el rendimiento multilingüe.

## Enlaces
- Hugging Face: https://huggingface.co/aia-k5-t005-grasp-transfer/checkpoint-smolvla_franka_shelf_20k
- Dataset de entrenamiento: https://huggingface.co/datasets/aia-k5-t005-grasp-transfer/shelf-local-pool2000
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- LeRobot (librería): no disponible en la información proporcionada
