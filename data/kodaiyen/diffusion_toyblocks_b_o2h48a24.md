# kodaiyen/diffusion_toyblocks_B_o2h48a24

## Resumen

`kodaiyen/diffusion_toyblocks_B_o2h48a24` es una política de control visuomotor entrenada con el algoritmo Diffusion Policy y publicada en el Hub mediante la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un modelo de robótica que trata el control motor como un proceso generativo de difusión, produciendo trayectorias de acción multimodales y suaves, especialmente adecuadas para tareas de manipulación con contacto rico (ensamblaje, apilado, inserción de piezas).

El modelo está especializado en una tarea concreta de manipulación de bloques de juguete, entrenado sobre el dataset `taica-physical-ai-2026fw/toy-blocks-demos-B`. Su tamaño es de 266.802.560 parámetros (unos 267 millones) y ocupa 1,1 GB en el repositorio, lo que lo sitúa en el rango de políticas de imitación ligeras que pueden ejecutarse en tiempo real sobre hardware de consumo.

Es relevante como ejemplo reproducible de Diffusion Policy aplicada a un robot de bajo coste (la model card menciona el robot SO-100 follower), y como artefacto de referencia para quien quiera evaluar o reentrenar políticas de imitación con LeRobot. No dispone de descargas ni likes, y su fecha de creación es de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora basada en difusión, según paper arXiv:2303.04137) |
| Parametros totales | 266.802.560 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje; la observación es una secuencia de imágenes y estados del robot) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica: modelo de robótica, sin entrada/salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

Diffusion Policy modela la política de control como un proceso de difusión generativo: en lugar de predecir una única acción de forma determinista, aprende a generar una secuencia de acciones (chunk de acciones) mediante un proceso de denoising iterativo condicionado por las observaciones visuales y el estado del robot. Esto permite representar distribuciones multimodales de comportamiento (por ejemplo, múltiples formas válidas de agarrar un bloque) y produce trayectorias más suaves y estables que los enfoques de regresión directa, lo que se traduce en mejor rendimiento en tareas de manipulación con contacto.

El entrenamiento se realizó con LeRobot sobre el dataset de demostraciones `taica-physical-ai-2026fw/toy-blocks-demos-B`, que contiene episodios teleoperados de la tarea de bloques de juguete. No se especifican en la información disponible el número de episodios, el número de tokens o pasos de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO (no aplica en este tipo de política). La configuración de entrenamiento documentada en la model card emplea el comando `lerobot-train` con `--policy.type=act` como ejemplo genérico, aunque el modelo publicado corresponde a una política de tipo diffusion; conviene revisar el repositorio para conocer la configuración exacta de la política.

## Capacidades

- Generación de trayectorias de acción visuomotoras para manipulación robótica, con salida de chunks de acciones suaves y multimodales.
- Control de robots de bajo coste tipo SO-100 follower (mencionado en los comandos de evaluación de la model card).
- Ejecución de tareas de manipulación con contacto rico: apilado, ensamblaje y colocación de bloques.
- Aprendizaje por imitación a partir de demostraciones teleoperadas (behavior cloning con difusión).
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y evaluación/ejecución (`lerobot-record`).
- No soporta tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Manipulación de bloques en laboratorio educativo: el modelo se ejecuta sobre un SO-100 follower para apilar o colocar bloques, sirviendo como práctica reproducible de imitación con Diffusion Policy en cursos de robótica.
- Punto de partida para reentrenamiento: usar el checkpoint como inicialización y afinar con `lerobot-train` sobre un dataset propio de demostraciones para adaptar la política a una nueva tarea de ensamblaje.
- Evaluación comparativa de políticas de imitación: comparar el rendimiento de Diffusion Policy frente a ACT u otras políticas de LeRobot sobre la misma tarea y dataset de demostraciones.
- Investigación en control generativo: estudiar el comportamiento multimodal de las trayectorias generadas por difusión en tareas con múltiples soluciones válidas de agarre.
- Despliegue en hardware de consumo: al tener 267 millones de parámetros y 1,1 GB de pesos, puede ejecutarse en una GPU de consumo para experimentación en tiempo real con el robot.
- Generación de datos sintéticos de trayectorias: usar las trayectorias generadas por la política como referencia para analizar la distribución de acciones o para aumentar un dataset de demostraciones.
- Docencia y demostraciones de LeRobot: ejemplo mínimo de flujo completo train → eval con `lerobot-train` y `lerobot-record` sobre un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1-2 GB en precisión completa (fp32) para los 267 millones de parámetros; menos de 1 GB si se convierte a fp16, aunque no se documentan conversiones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o RTX 4090 es suficiente para inferencia en tiempo real.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas (GTX 1660 en adelante).
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), que es la vía documentada; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada. La latencia real dependerá del número de pasos de denoising configurados en la política y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kodaiyen/diffusion_toyblocks_B_o2h48a24 | Diffusion Policy (visuomotor) | 266,8 M | no aplica | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT de LeRobot | Action Chunking Transformer | no disponible | no aplica | Apache 2.0 (típicamente) | Hugging Face (LeRobot) |
| Otras políticas Diffusion Policy en LeRobot | Diffusion Policy | variable | no aplica | variable | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a tipo de arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada para una tarea y un entorno concretos (bloques de juguete); no generaliza a otras tareas sin reentrenamiento.
- Dependencia del dataset de demostraciones: la calidad y diversidad de `toy-blocks-demos-B` condicionan el comportamiento; no se documenta su composición.
- Sin datos de benchmarks: no hay evidencia publicada de tasa de éxito ni de robustez ante variaciones de iluminación, posición de cámara u objetos.
- Riesgo de sobreajuste al setup físico: cambios en el robot, la cámara o la mesa pueden degradar el rendimiento.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento simbólico.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda conservar los avisos de licencia y citar el paper de Diffusion Policy.
- La model card incluye un comando de entrenamiento con `--policy.type=act` como ejemplo genérico; verificar la configuración real de la política antes de reentrenar.
- Sin descargas ni validación comunitaria: el modelo no tiene histórico de uso que respalde su funcionamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kodaiyen/diffusion_toyblocks_B_o2h48a24
- Paper Diffusion Policy (arXiv:2303.04137): https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot en GitHub: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/taica-physical-ai-2026fw/toy-blocks-demos-B
