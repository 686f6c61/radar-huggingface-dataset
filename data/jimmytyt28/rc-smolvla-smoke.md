# jimmytyt28/rc-smolvla-smoke

## Resumen

rc-smolvla-smoke es un ajuste fino (fine-tuning) del modelo base SmolVLA de LeRobot, desarrollado por el usuario jimmytyt28 en el contexto del hackathon Reality Check. Se trata de una política de visión-lenguaje-acción (VLA) orientada a robótica manipulativa, entrenada para controlar un brazo robótico Universal Robots UR12e equipado con pinza Robotiq 2F-140. El modelo parte de `lerobot/smolvla_base` y se ha entrenado con la librería LeRobot 0.7.0 sobre un dataset específico de demostraciones teleoperadas.

La relevancia de esta ficha es acotada: se trata de un checkpoint experimental de tipo "smoke test" (prueba de humo), con solo 2000 pasos de entrenamiento, sin métricas de evaluación publicadas y con cero descargas en el momento de la consulta. No es un modelo de propósito general ni un modelo de lenguaje: es una política robótica que consume observaciones visuales y de estado articular para producir comandos de acción. Su interés es principalmente como ejemplo de flujo de trabajo de fine-tuning de VLA con LeRobot y como artefacto reproducible para investigación en manipulación robótica.

El modelo integra un VLM de 500M de parámetros (SmolVLM2-500M-Video-Instruct de HuggingFaceTB) como backbone perceptivo, y genera acciones absolutas de articulación con un chunk de 50 pasos. El repositorio ocupa 2,9 GB e incluye tanto el checkpoint de política como los pesos del VLM, empaquetados para carga completamente offline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en SmolVLA; backbone VLM SmolVLM2-500M-Video-Instruct |
| Parámetros totales | no disponible (backbone VLM de 500M; total de la política no especificado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors sin cuantización declarada) |
| Idiomas soportados | no disponible (instrucciones de tarea en lenguaje natural; idioma no declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot) |
| Modelo base | lerobot/smolvla_base |
| Checkpoint | paso 2000 |
| Entradas | 3 imágenes 360x640 (left, right, wrist) + estado 7D + instrucción de tarea |
| Salidas | acción 7D (6 articulaciones UR en rad + comando de pinza), chunk_size 50 |
| Tamaño del repositorio | 2,9 GB |

## Arquitectura y entrenamiento

La arquitectura es una política SmolVLA de LeRobot, que combina un modelo visión-lenguaje (SmolVLM2-500M-Video-Instruct, fijado en el commit `4cde9d208e19519c36917aa170fffc7e381aa0ad`) con un cabezal de acción que produce comandos motores. La política consume tres cámaras (izquierda, derecha y muñeca) a resolución 360x640 en formato float [0,1], un vector de estado de 7 dimensiones (6 articulaciones del UR en radianes más apertura de pinza) y una cadena de instrucción de tarea. La salida es un chunk de 50 acciones, cada una compuesta por 7 valores: objetivos absolutos de articulación y comando de pinza (apertura ~0,8 para "open").

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `w3joe/reality-check-dataset` (revisión v3.0), con 58 episodios seleccionados, batch size 64, 2000 pasos, seed 1000 y aumentos de imagen activados. Se aplicó parafraseo de instrucciones con probabilidad 0,5 (`--rc.paraphrase_p=0.5`) usando un fichero de paráfrasis, lo que introduce variabilidad lingüística en las órdenes de tarea. No se declara uso de RLHF ni DPO; el entrenamiento es de imitación supervisada sobre demostraciones. No hay innovaciones técnicas destacadas más allá del propio pipeline de SmolVLA.

## Capacidades

- Control robótico manipulativo: genera comandos de articulación absolutos para un UR12e con pinza Robotiq 2F-140.
- Percepción visual multi-cámara: procesa tres vistas simultáneas (izquierda, derecha y muñeca).
- Condicionamiento por instrucción en lenguaje natural: acepta una cadena de tarea que describe el objetivo.
- Predicción de acciones en chunks de 50 pasos, lo que permite ejecución con menor frecuencia de inferencia.
- Robustez parcial a variaciones de instrucción gracias al parafraseo durante el entrenamiento.
- Carga offline completa desde `/weights` (política y VLM empaquetados).
- No se declaran capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en manipulación robótica: servir como punto de partida reproducible para experimentar con fine-tuning de SmolVLA sobre un brazo UR12e y pinza Robotiq, usando el pipeline de LeRobot documentado.
- Pruebas de humo de pipelines VLA: validar el flujo completo de entrenamiento, carga offline y ejecución de una política VLA antes de invertir en entrenamientos largos.
- Evaluación de condicionamiento lingüístico: medir cómo afecta el parafraseo de instrucciones (p=0,5) al comportamiento de la política en tareas de pick-and-place.
- Benchmarking de infraestructura: comparar latencia y throughput de inferencia de una política VLA de 500M de backbone en distintas GPUs.
- Docencia y divulgación: ilustrar de forma concreta qué es un modelo VLA y cómo se entrena con datos de teleoperación.
- Reproducibilidad de hackathons: replicar exactamente el entrenamiento documentado (comando, dataset, seed) para verificar resultados.
- Base para ablaciones: comparar checkpoints a 1000 y 2000 pasos para estudiar la curva de aprendizaje en imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito en tareas, métricas de evaluación en entorno real ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un backbone VLM de 500M y tres flujos de imagen a 360x640, se requiere una GPU con al menos 8-16 GB en FP16 para operar con holgura, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no declaradas. Por tamaño del backbone, una RTX 4090, A100 o H100 son opciones razonables; una GPU consumer de gama media podría ser suficiente para inferencia.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del VLM (500M), pero no confirmado.
- Opciones de despliegue: LeRobot (`SmolVLAPolicy.from_pretrained("/weights/policy")`) con carga offline desde `/weights`; el autor no menciona vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-smolvla-smoke | no disponible (VLM 500M) | no disponible | VLA robótica (UR12e + Robotiq) | Apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible (VLM 500M) | no disponible | VLA robótica general | Apache-2.0 | Hugging Face |
| OpenVLA | 7B | no disponible | VLA robótica general | no disponible en esta ficha | Hugging Face |
| RT-2 (Google) | no disponible | no disponible | VLA robótica | propietaria | no público |

La comparación cuantitativa no es posible con la información disponible; las alternativas se citan por categoría y no por rendimiento medido.

## Limitaciones y advertencias

- Checkpoint de "smoke test" con solo 2000 pasos: no debe considerarse un modelo listo para producción.
- Sin métricas de evaluación publicadas: se desconoce la tasa de éxito real en tareas.
- Específico de hardware: entrenado para UR12e con pinza Robotiq 2F-140; no es transferible directamente a otros robots sin reentrenamiento.
- Dependencia de calibración de cámaras y de la definición del espacio de estados (6 articulaciones + apertura de pinza).
- Riesgo de sobreajuste al dataset de 58 episodios y a las condiciones de iluminación y escena del mismo.
- El parafraseo de instrucciones puede no cubrir toda la variabilidad lingüística real; el idioma de las instrucciones no está declarado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el VLM subyacente deben verificarse por separado (SmolVLM2 tiene su propia licencia).
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.
- No apto para tareas de lenguaje general, razonamiento, código o visión fuera del dominio robótico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jimmytyt28/rc-smolvla-smoke
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- VLM backbone: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/w3joe/reality-check-dataset
- Run de W&B: https://forge.coreweave.com/wandb/wamh3/rc-smolvla/runs/u43pn0t3
- Librería LeRobot: https://github.com/huggingface/lerobot
