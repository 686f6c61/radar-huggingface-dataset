# fecasado/giava-kitchen-toasts-multi

## Resumen

Giava kitchen toasts multi es una política robótica (policy) entrenada con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica. El modelo, publicado por el usuario fecasado, implementa una arquitectura denominada gaze_flow_matching y está especializado en una tarea concreta de manipulación doméstica: trasladar tostadas a un plato en un entorno de cocina. No es un modelo de lenguaje generalista, sino un controlador de acciones que mapea observaciones visuales y de estado del robot a comandos motores.

El repositorio contiene 235.899.950 parámetros en formato safetensors (aproximadamente 0,9 GB), lo que lo sitúa en la gama de políticas de visión-lenguaje-acción de tamaño medio, manejables en GPU de consumo. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y se apoya en el dataset fecasado/toasts-to-plate-v2-320x240, con observaciones a resolución 320x240.

Su relevancia radica en que ejemplifica el flujo actual de políticas robóticas open source entrenadas de extremo a extremo con datos de teleoperación, integrables en robots de bajo coste como el SO-100/SO-101 mediante el ecosistema LeRobot. La model card es mínima y no documenta benchmarks ni detalles de entrenamiento, por lo que buena parte de las especificaciones habituales no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gaze_flow_matching (política de robótica sobre LeRobot; flow matching con señal de mirada) |
| Parametros totales | 235.899.950 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no aplica; modelo de acciones robóticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura declarada es gaze_flow_matching, una variante de flow matching aplicada a políticas de imitación. El nombre sugiere el uso de información de mirada (gaze) como señal auxiliar o condicionante durante el entrenamiento, combinada con un generador de acciones basado en flow matching, técnica que modela la distribución de acciones mediante un campo de velocidades en lugar de regresión directa. No se dispone de la model card de detalles sobre el backbone visual, el número de capas, la dimensión de las observaciones ni la composición exacta de las entradas (cámaras, estado de las articulaciones, etc.).

El entrenamiento se realizó con LeRobot sobre el dataset fecasado/toasts-to-plate-v2-320x240, que contiene episodios de teleoperación de la tarea de trasladar tostadas a un plato, con imágenes a 320x240 píxeles. No hay información publicada sobre número de episodios, tokens o muestras, ni sobre si se aplicó RLHF, DPO u otras fases de ajuste. La fecha de creación del repositorio (noviembre de 2026) y la ausencia de documentación adicional impiden verificar innovaciones técnicas más allá de lo que sugiere el nombre de la arquitectura.

## Capacidades

- Control robótico de manipulación: genera secuencias de acciones motoras para un brazo robótico a partir de observaciones visuales y de estado.
- Ejecución de una tarea específica de pick-and-place: recoger tostadas y depositarlas en un plato en un entorno de cocina.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones teleoperadas.
- Integración con LeRobot: compatible con los comandos lerobot-train y lerobot-record para entrenamiento y evaluación.
- Despliegue en robots de bajo coste: diseñado para el ecosistema SO-100/SO-101 (referenciado so100_follower en la model card).
- No soporta tool calling, agentes multi-paso, razonamiento textual ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Automatización de tareas de cocina en laboratorio: el modelo puede ejecutar la secuencia de recogida y colocación de tostadas en un plato, sirviendo como base para experimentos de manipulación doméstica con robots de bajo coste.
- Investigación en aprendizaje por imitación: útil como punto de partida para estudiar variantes de flow matching con señal de mirada y comparar su eficacia frente a políticas ACT o diffusion policy.
- Prototipado de pipelines de robótica con LeRobot: permite validar el flujo completo de entrenamiento, evaluación y despliegue (lerobot-train, lerobot-record) en un caso concreto y reproducible.
- Docencia y demostraciones: ejemplo didáctico de política robótica open source para cursos de robótica o aprendizaje automático, con licencia permisiva.
- Base para fine-tuning en tareas similares: al estar bajo Apache 2.0, puede reentrenarse con nuevos datasets de manipulación de alimentos u objetos pequeños.
- Evaluación de robustez visual: el dataset a 320x240 permite estudiar el comportamiento del modelo ante cambios de iluminación, posición de objetos o ángulos de cámara en entornos de cocina.
- Integración en bancos de pruebas de robot learning: útil para comparar políticas de imitación en tareas de pick-and-place con hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 235,9 millones de parámetros en safetensors, los pesos ocupan aproximadamente 0,9 GB en FP32; en FP16 o BF16 bajaría a unos 0,5 GB, y en cuantizaciones de 8 bits a unos 0,25 GB, aunque no se publican variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería poder cargar el modelo; se recomienda NVIDIA RTX 3060/4060 o superiores para inferencia en tiempo real con cámaras.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas (RTX 20xx en adelante) e incluso en GPUs integradas con suficiente memoria compartida, aunque el rendimiento en tiempo real puede verse limitado.
- Opciones de despliegue: LeRobot (lerobot-record con --policy.path), con soporte para CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles; dependen del hardware, la resolución de las cámaras y la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| giava-kitchen-toasts-multi | 235,9 M | no aplica | Pick-and-place de tostadas | Apache 2.0 | Hugging Face (LeRobot) |
| ACT (Action Chunking Transformer) | ~50-80 M (según configuración) | no aplica | Políticas de imitación generales | MIT (implementación LeRobot) | Hugging Face / GitHub |
| Diffusion Policy | ~100-300 M (según backbone) | no aplica | Manipulación robótica | MIT (implementación original) | GitHub / Hugging Face |
| OpenVLA | ~7 B | 2.048 tokens (visión-lenguaje) | Manipulación generalista | Apache 2.0 (con restricciones de uso) | Hugging Face |

La comparación es aproximada: no se dispone de métricas de éxito del modelo evaluado, y las alternativas citadas son arquitecturas o modelos de propósito más general. Giava kitchen toasts multi destaca por su especialización y su tamaño reducido, pero carece de la documentación y los benchmarks que acompañan a ACT, Diffusion Policy u OpenVLA.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado únicamente para la tarea de trasladar tostadas a un plato; no generaliza a otras tareas sin reentrenamiento.
- Sesgos de dominio: el comportamiento depende de la distribución del dataset de entrenamiento (posición de objetos, iluminación, cámara, robot concreto), por lo que puede fallar fuera de esas condiciones.
- Riesgo de alucinación motora: como toda política de imitación, puede generar acciones erráticas o inseguras ante observaciones fuera de distribución.
- Documentación insuficiente: la model card está incompleta (incluye el aviso "Model type not recognized"), sin detalles de entrenamiento, evaluación ni métricas de éxito.
- Sin benchmarks publicados: no es posible verificar su rendimiento frente a alternativas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el usuario asume la responsabilidad del despliegue en entornos reales.
- Idiomas y contexto: no aplica, al no ser un modelo de lenguaje; no debe evaluarse con métricas de NLP.
- Seguridad física: su uso en robots reales requiere supervisión y protocolos de parada de emergencia, especialmente en entornos de cocina con objetos calientes.

## Enlaces

- Hugging Face: https://huggingface.co/fecasado/giava-kitchen-toasts-multi
- Dataset: https://huggingface.co/datasets/fecasado/toasts-to-plate-v2-320x240
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
