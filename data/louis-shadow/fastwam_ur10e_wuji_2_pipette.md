# louis-shadow/fastwam_ur10e_wuji_2_pipette

## Resumen

FastWAM es una política robótica de tipo World Action Model (WAM) desarrollada en el ecosistema LeRobot de Hugging Face. El modelo mantiene el modelado de mundo en vídeo durante el entrenamiento, pero en inferencia predice acciones directamente, lo que elimina la necesidad de generar fotogramas sintéticos en el bucle de control. Sus componentes de world-model visual se inicializan a partir del stack de difusión de vídeo Wan2.2, lo que aporta un prior visual potente al aprendizaje de políticas.

Este checkpoint concreto (`louis-shadow/fastwam_ur10e_wuji_2_pipette`) es un fine-tuning del modelo base `lerobot/fastwam_base` sobre un conjunto de datos de demostraciones reales de una tarea de laboratorio: agarrar una pipeta, introducirla en un tubo de ensayo y presionar el émbolo. El robot empleado es un UR10e con mano Wuji de dos dedos, con tres cámaras (dos fijas y una en la muñeca) y un vector de estado de 49 dimensiones que produce acciones de 29 dimensiones.

Con 6.020.923.613 parámetros y un repositorio de 12 GB en safetensors, se trata de un modelo grande para el estándar de políticas de imitación, lo que refleja la carga del componente de difusión de vídeo heredado de Wan2.2. Es relevante ahora porque ejemplifica la tendencia de reutilizar modelos generativos de vídeo como inicialización para políticas robóticas, reduciendo el coste de entrenamiento desde cero y mejorando la generalización visual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | World Action Model (WAM) con componentes de difusión de vídeo inicializados desde Wan2.2; política de imitación LeRobot |
| Parámetros totales | 6.020.923.613 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin procesamiento de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | ur10e_wuji_hand2 |
| Cámaras de entrada | fixed_1, fixed_2, wrist (3×224×224 cada una) |
| Dimensión de estado | 49 |
| Dimensión de acción | 29 |
| Librería | lerobot 0.7.0 |
| Modelo base | lerobot/fastwam_base |
| Dataset de entrenamiento | louis-shadow/ur10e_wuji_2_pipette_better_subset_rel40 |

## Arquitectura y entrenamiento

FastWAM combina un modelado de mundo en vídeo con una cabeza de predicción de acciones. Durante el entrenamiento, el modelo aprende a modelar la dinámica visual del entorno (world modeling), aprovechando la inicialización de sus componentes visuales desde Wan2.2, un stack de difusión de vídeo. En inferencia, sin embargo, no genera vídeo: predice directamente el vector de acción de 29 dimensiones a partir de las tres vistas de cámara y el estado del robot de 49 dimensiones. Esta separación entre entrenamiento (con world modeling) e inferencia (acción directa) es la innovación central del método descrito en el paper arXiv:2603.16666.

El fine-tuning se realizó sobre 66 episodios y 39.801 fotogramas a 50 FPS de la tarea de pipeteo, con 60.000 pasos de entrenamiento, batch size de 2, optimizador AdamW, learning rate 0,0001 y semilla 1000, usando LeRobot 0.7.0. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en políticas de imitación robótica).

## Capacidades

- Control robótico de imitación para la tarea específica de agarre de pipeta, inserción en tubo de ensayo y presión del émbolo.
- Percepción multimodal: procesa tres flujos visuales (dos cámaras fijas y una en la muñeca) más el estado proprioceptivo del robot.
- Predicción directa de acciones de 29 dimensiones sin generación de vídeo en el bucle de inferencia.
- World modeling durante entrenamiento (no expuesto en inferencia).
- Ejecución de políticas en robots UR10e con mano Wuji de dos dedos mediante `lerobot-rollout`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento simbólico ni procesamiento de lenguaje natural, al tratarse de una política robótica y no de un LLM.

## Casos de uso

- Automatización de laboratorio: el modelo ejecuta la secuencia completa de pipeteo (agarre, inserción y presión del émbolo) en un UR10e, adecuado para tareas repetitivas de preparación de muestras donde se requiere precisión submilimétrica y consistencia entre ejecuciones.
- Investigación en políticas de imitación: sirve como punto de partida para estudiar el impacto del world modeling en vídeo sobre la calidad de la política final, comparando con políticas puramente reactivas.
- Fine-tuning sobre nuevas tareas de manipulación: al estar construido sobre `lerobot/fastwam_base`, permite reentrenar con `lerobot-train` sobre datasets propios de otras tareas de laboratorio o industria.
- Manipulación con múltiples cámaras: el uso de tres vistas (dos fijas y una en muñeca) lo hace adecuado para escenarios donde la oclusión es frecuente, como el interior de tubos o recipientes.
- Benchmark de referencia para tareas de precisión: puede emplearse como baseline en competiciones o estudios comparativos de políticas robóticas en tareas de pipeteo.
- Despliegue en entornos de investigación con hardware UR10e: integrable mediante la CLI de LeRobot (`lerobot-rollout`) en configuraciones de laboratorio existentes con ese brazo y mano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 6.020 millones de parámetros en safetensors (12 GB en fp32/bf16 según el repo), se requiere al menos una GPU con 16-24 GB de VRAM en bf16 para cargar los pesos, aunque este cálculo no está confirmado por el autor.
- GPU recomendadas: no especificadas por el autor; por tamaño del modelo, se sitúan en la gama A100, H100 o RTX 4090.
- ¿Cabe en GPU consumer?: probablemente en RTX 4090 (24 GB) en bf16, aunque no confirmado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para fine-tuning). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. La model card menciona que el modelo está diseñado para predecir acciones directamente en inferencia (sin generación de vídeo), lo que reduce la latencia frente a enfoques que sí generan vídeo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastwam_ur10e_wuji_2_pipette | 6.020.923.613 | Política de imitación WAM (fine-tune) | no disponible | Apache 2.0 | Hugging Face |
| lerobot/fastwam_base | no disponible | Política de imitación WAM (base) | no disponible | no disponible | Hugging Face |
| Políticas ACT / Diffusion Policy de LeRobot | no disponible | Políticas de imitación clásicas | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para una tarea concreta ("grasp the pipette then move it into the test tube and press the plunger") y un robot concreto (UR10e + mano Wuji de dos dedos); no generaliza a otras tareas sin fine-tuning.
- No se han publicado resultados de evaluación real, por lo que se desconoce la tasa de éxito de la política.
- El dataset de entrenamiento es pequeño (66 episodios, 39.801 fotogramas), lo que puede limitar la robustez ante variaciones de iluminación, posiciones de objetos o distracciones.
- No se documentan sesgos conocidos, pero al ser un modelo robótico entrenado con demostraciones humanas, puede heredar sesgos de las trayectorias del operador.
- Riesgo de alucinación no aplicable en el sentido de LLM, pero sí existe riesgo de predicciones de acción incorrectas o inseguras fuera de la distribución de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes Wan2.2 pueden tener sus propias condiciones que conviene verificar antes de un despliegue comercial.
- No se especifican limitaciones de idioma ni de contexto porque el modelo no procesa lenguaje natural.
- Requiere hardware específico (UR10e, mano Wuji, tres cámaras calibradas) y la CLI de LeRobot 0.7.0; la integración en producción exige verificar la compatibilidad de versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/louis-shadow/fastwam_ur10e_wuji_2_pipette
- Modelo base: https://huggingface.co/lerobot/fastwam_base
- Dataset de entrenamiento: https://huggingface.co/datasets/louis-shadow/ur10e_wuji_2_pipette_better_subset_rel40
- Paper FastWAM: https://arxiv.org/abs/2603.16666
- Guía LeRobot FastWAM: https://huggingface.co/docs/lerobot/main/en/fastwam
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=louis-shadow/ur10e_wuji_2_pipette_better_subset_rel40
