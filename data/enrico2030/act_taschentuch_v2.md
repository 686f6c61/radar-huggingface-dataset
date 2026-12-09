# Enrico2030/act_taschentuch_v2

## Resumen

El modelo `Enrico2030/act_taschentuch_v2` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), un método publicado en el artículo arXiv 2304.13705 que predice secuencias cortas de acciones (action chunks) en lugar de pasos individuales. Ha sido desarrollado por el usuario Enrico2030 y entrenado con la librería LeRobot de Hugging Face, y su propósito concreto es controlar un robot seguidor de tipo `so_follower` (SO-100/SO-101) equipado con dos cámaras para ejecutar la tarea de recoger un paquete de pañuelos azul y depositarlo en un cuenco blanco.

A diferencia de los modelos de lenguaje, esta ficha describe una política robótica de visión-lenguaje-acción de pequeño tamaño: 51.668.614 parámetros (unos 51,7 millones), almacenados en formato safetensors con un repositorio de 0,2 GB. El modelo consume el estado articular de 6 dimensiones y dos imágenes RGB de 480×640 píxeles (cámaras frontal y lateral), y produce un vector de acción de 6 dimensiones a 30 FPS.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible que demuestra el flujo completo de LeRobot (grabación de datos, entrenamiento y despliegue en robot real), no un modelo de propósito general. No dispone de resultados de evaluación publicados ni de licencia declarada, por lo que su uso en producción requeriría validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de un solo paso con historial de acciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje natural; la tarea se especifica mediante un string fijo) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación robótica que combina un codificador visual (procesa las dos cámaras a 480×640) con un transformer que fusiona las observaciones visuales, el estado articular (6 dimensiones) y una representación de la tarea, y un decodificador que emite un chunk de acciones de 6 dimensiones. La innovación principal del método es la predicción de chunks de acción con un mecanismo de temporal ensembling, que suaviza las transiciones entre chunks y reduce la acumulación de error típica de las políticas paso a paso.

El entrenamiento se realizó sobre el dataset `Enrico2030/taschentuch_schale_sauber`, compuesto por 70 episodios y 56.912 fotogramas grabados a 30 FPS mediante teleoperación, con una única tarea: "Pick up the blue tissue pack and put it in the white bowl". La configuración reportada es de 30.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000 y LeRobot 0.7.1. No se documenta composición adicional del dataset, aumento de datos ni etapas de RLHF/DPO (no aplicables en aprendizaje por imitación).

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un robot `so_follower` a partir de observaciones visuales y propioceptivas.
- Percepción visual multi-cámara: procesa simultáneamente las vistas `front` y `side` a resolución 480×640.
- Ejecución de una tarea específica de pick-and-place: recoger un paquete de pañuelos azul y colocarlo en un cuenco blanco.
- Predicción de chunks de acción con temporal ensembling para movimientos más suaves.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni planificación de agentes.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del control visomotor.

## Casos de uso

- Reproducción de experimentos de imitación: sirve como referencia para validar el pipeline de LeRobot (grabación, entrenamiento y rollout) en un robot SO-100/SO-101 con dos cámaras, comparando la configuración reportada con réplicas propias.
- Automatización de una celda de pick-and-place acotada: el modelo puede desplegarse en una estación fija donde la tarea sea siempre recoger el paquete de pañuelos y soltarlo en el cuenco, con posiciones de objeto relativamente estables.
- Base para fine-tuning con nuevos datos: al ser una política ACT de 51,7 M de parámetros, es viable reentrenarla con un dataset propio de pocas decenas de episodios para adaptarla a otra tarea de manipulación.
- Docencia y formación en robótica de imitación: permite mostrar de extremo a extremo cómo se pasa de teleoperación a política autónoma con hardware de bajo coste.
- Pruebas de robustez frente a variaciones de iluminación y posicionamiento: útil para medir la degradación de una política ACT entrenada con 70 episodios cuando cambian las condiciones del entorno.
- Investigación en evaluación de políticas: al no haber resultados de éxito publicados, el modelo es un caso de estudio para diseñar protocolos de evaluación reproducibles (número de ensayos, tasa de éxito, condiciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 51,7 M de parámetros, más el coste de procesar dos imágenes de 480×640; en la práctica, cualquier GPU con 2-4 GB es suficiente.
- GPU recomendadas: no se especifican en la documentación; por tamaño, una RTX 3060, RTX 4090, A100 o H100 son sobradas. El cuello de botella real es la latencia de captura de cámaras y el bucle de control a 30 FPS.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso es viable en CPU para inferencia, aunque con mayor latencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=Enrico2030/act_taschentuch_v2`), integración con PyTorch y el stack de Hugging Face. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponibles; el sistema opera a 30 FPS según la frecuencia de grabación del dataset, pero no se publica latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/observación | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Enrico2030/act_taschentuch_v2 | 51,7 M | 2 cámaras 480×640 + estado 6D | Sin evaluación publicada | no disponible | Hugging Face (LeRobot) |
| Políticas ACT de referencia en LeRobot | ~50 M (configuración por defecto) | Configurable según dataset | Depende del dataset | Apache 2.0 (código LeRobot) | Hugging Face / GitHub |
| Políticas Diffusion Policy (LeRobot) | ~decenas de millones | Configurable | Depende del dataset | Apache 2.0 (código) | Hugging Face / GitHub |

No se dispone de datos comparativos de rendimiento entre estas políticas en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 70 episodios de un único operador y una única tarea, la política hereda los sesgos de posicionamiento, iluminación y estilo de teleoperación del dataset.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de generalización errónea ante objetos o configuraciones no vistas, con acciones que pueden resultar inseguras.
- Limitaciones de contexto o idioma: la tarea se especifica con un string fijo; no hay comprensión de instrucciones variables ni soporte multilingüe.
- Restricciones de licencia: la licencia no está declarada, lo que impide asumir permisos de uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Caveat para producción: sin resultados de evaluación publicados, no hay evidencia de tasa de éxito; se recomienda ejecutar un protocolo de validación propio (mínimo decenas de ensayos por condición) antes de considerar el modelo fiable.
- Dependencia de hardware específico: requiere un robot `so_follower` y dos cámaras con los nombres e índices exactos de las claves de observación; cualquier cambio de robot o calibración invalida la política.
- Fecha de creación del repositorio (2026-12-09) y ausencia de descargas y likes indican que es un artefacto reciente y no validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Enrico2030/act_taschentuch_v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Enrico2030/taschentuch_schale_sauber
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Enrico2030/taschentuch_schale_sauber
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
