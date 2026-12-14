# jongbob1918/groot-task655-graspnet-15fps-letterbox-step150000

## Resumen

GR00T N1.7-3B es un modelo fundacional de visión-lenguaje-acción (VLA) desarrollado por NVIDIA para robótica, y este checkpoint concreto es un ajuste fino realizado por el usuario jongbob1918 para una tarea específica de manipulación robótica. El modelo base combina un backbone de visión y lenguaje con un cabezal de difusión que genera secuencias de acciones motoras, partiendo de la arquitectura Cosmos-Reason2-2B para la comprensión multimodal. Este ajuste está orientado a la tarea de recogida de botellas con el robot FFW-SG2 Rev1, un brazo con tres cámaras (cabeza izquierda y dos muñecas).

El checkpoint se entrenó sobre 310 episodios y 81.561 fotogramas a 15 FPS, congelando los backbones de visión y lenguaje y ajustando únicamente el proyector y el modelo de difusión de acciones. Se guardó en el paso 150.000 del optimizador con una pérdida de entrenamiento registrada de 0,0022. La relevancia de esta ficha es acotada: no es un modelo generalista sino un artefacto de investigación muy especializado, sin evaluación en simulación ni hardware real y sin métricas de éxito reportadas.

El modelo incorpora una corrección importante respecto a versiones anteriores del mismo autor: el letterboxing por cámara se calcula de forma independiente según las dimensiones reales de cada vista (`geometry_mode: per_view`), en lugar del relleno compartido usado en checkpoints previos. Con 3.144.016.000 parámetros y 9,5 GB de pesos en safetensors, requiere un runtime GR00T N1.7 compatible para su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en NVIDIA GR00T N1.7 con backbone Cosmos-Reason2-2B y cabezal de difusion de acciones |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el entrenamiento uso BF16 AMP y pesos congelados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Modelo base | nvidia/GR00T-N1.7-3B (finetune) |
| Dataset de entrenamiento | jongbob1918/cyclo-lerobot-task655-graspnet-15fps (310 episodios, 81.561 fotogramas, 15 FPS) |
| Camaras de entrada | cam_left_head, cam_left_wrist, cam_right_wrist |
| Embodiment | new_embodiment |
| Resolucion de imagen | 256x256 |
| Paso del optimizador guardado | 150.000 |
| Perdida de entrenamiento registrada | 0,0022 |
| Tamano del repositorio | 9,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7 de NVIDIA, un sistema de visión-lenguaje-acción que combina un backbone de comprensión multimodal (Cosmos-Reason2-2B) con un proyector y un modelo de difusión que genera acciones motoras continuas. En este ajuste fino se congelaron los backbones de visión y lenguaje en BF16, mientras que el proyector y el modelo de difusión de acciones se entrenaron en FP32. El entrenamiento usó batch size 8, precisión mixta BF16 (AMP) y el optimizador fused AdamW.

El ajuste se realizó sobre el dataset Cyclo-Lerobot de la tarea 655, con 310 episodios y 81.561 fotogramas capturados a 15 FPS desde tres cámaras. El pipeline de datos usa ReplayCompose con recorte aleatorio fraccional de 0,95 y color jitter durante el entrenamiento, y un Compose por vista con recorte central de 0,95 en inferencia. La innovación técnica destacable de este checkpoint es el letterboxing por cámara (`letter_box_transform: true`, `geometry_mode: per_view`), que calcula el relleno de forma independiente según las dimensiones reales de cada vista, corrigiendo el enfoque de relleno compartido de modelos anteriores. Los fotogramas de muñeca del dataset ya incluyen la rotación de cámara aplicada en el momento de la grabación.

## Capacidades

- Generación de acciones motoras para manipulación robótica: el modelo produce secuencias de acciones a partir de observaciones visuales de tres cámaras y de una instrucción de tarea.
- Comprensión visión-lenguaje heredada del backbone Cosmos-Reason2-2B, aunque en este checkpoint los backbones están congelados y no se reajustaron.
- Control de brazo robótico para la tarea específica de recogida de botellas con el robot FFW-SG2 Rev1.
- Procesamiento multimodal con tres vistas simultáneas (cabeza izquierda, muñeca izquierda, muñeca derecha).
- Preprocesamiento de imagen integrado mediante letterboxing por vista y recorte central, con resolución final de 256x256.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni capacidades multilingües en la información disponible.

## Casos de uso

- Investigación en imitación robótica: servir como punto de partida o referencia para estudiar cómo el ajuste fino de un VLA de 3B parámetros se comporta en una tarea de manipulación concreta, comparando el efecto del letterboxing por vista frente al relleno compartido.
- Reproducción de experimentos de agarre: el checkpoint permite reproducir la tarea de recogida de botellas con el robot FFW-SG2 Rev1 usando el dataset y la configuración de embodiment incluidas, útil para validar pipelines de entrenamiento.
- Evaluación de pipelines de preprocesamiento: al incluir `inference_preprocessing.yaml` con `geometry_mode: per_view`, sirve para probar cómo afectan distintas estrategias de letterboxing y recorte al rendimiento de un VLA.
- Base para ajustes posteriores: al estar entrenado sobre un dataset acotado, puede usarse como inicialización para nuevas tareas de manipulación con el mismo robot o configuraciones de cámara similares.
- Docencia y divulgación: ejemplo práctico de flujo completo de ajuste fino de un modelo fundacional de robótica, desde la descarga del dataset hasta la configuración de inferencia.
- Integración en entornos de simulación robótica: para probar el modelo en un simulador compatible con GR00T N1.7 antes de llevarlo a hardware físico, dado que el autor no ha evaluado el checkpoint en ninguna de las dos modalidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el checkpoint no ha sido evaluado en un nuevo rollout de simulación ni en hardware físico, y que no se hace ninguna afirmación sobre tasa de éxito o generalización. La pérdida de entrenamiento de 0,0022 no constituye una métrica de éxito de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 3.144.016.000 parámetros y pesos en safetensors de 9,5 GB, la inferencia en BF16 requeriría del orden de 6-7 GB solo para pesos, más el estado del runtime, los buffers de imagen y el cabezal de difusión; una estimación conservadora sitúa el total por encima de 10-12 GB, aunque no hay cifra confirmada.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 4090, RTX 3090), pero el autor no especifica requisitos.
- Cabe en GPU consumer: probablemente en GPUs con 16 GB o más de VRAM, aunque no está confirmado.
- Opciones de despliegue: runtime GR00T N1.7 compatible, preferiblemente la revisión del código fuente `83485ee431d67abd90f3d7032e917df368bef05f` con Torch 2.9.0, Transformers 4.57.3 y Albumentations 1.4.18. También deben estar accesibles o cacheados localmente los assets del procesador/tokenizer de `nvidia/Cosmos-Reason2-2B`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GR00T N1.7-3B finetune tarea 655) | 3.144.016.000 | no disponible | Manipulacion robotica especifica (recogida de botellas) | nvidia-open-model-license | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (modelo base) | ~3B | no disponible | VLA generalista para robotica | nvidia-open-model-license | Hugging Face (NVIDIA) |
| Checkpoints previos del mismo autor (Task 655 shared-padding) | ~3B | no disponible | Misma tarea con relleno compartido | nvidia-open-model-license | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de evaluación: el autor declara que el checkpoint no se ha probado ni en simulación ni en hardware físico, por lo que no hay evidencia de que funcione en la tarea objetivo.
- Especialización extrema: el modelo está ajustado para una única tarea (recogida de botellas) con un robot concreto (FFW-SG2 Rev1) y una configuración de tres cámaras; no es un modelo generalista.
- La pérdida de entrenamiento de 0,0022 no debe interpretarse como tasa de éxito ni como indicador de generalización.
- Dependencia estricta del preprocesamiento: es imprescindible mantener `inference_preprocessing.yaml` junto al modelo y usar `geometry_mode: per_view`; forzar el override de compatibilidad de relleno compartido degradaría o invalidaría el comportamiento esperado.
- El cargador de checkpoints upstream puede ignorar algunas sobreescrituras de configuración de imagen; hay que usar los ajustes guardados del procesador.
- Requiere un runtime específico (GR00T N1.7 con versiones concretas de Torch, Transformers y Albumentations) y los assets de `nvidia/Cosmos-Reason2-2B` accesibles.
- Licencia NVIDIA Open Model License: conviene revisar sus términos antes de cualquier uso comercial, ya que impone condiciones específicas sobre atribución y redistribución.
- Riesgo de alucinación y sesgos: no documentados por el autor; al tratarse de un modelo de acciones con backbones congelados, los riesgos se trasladan al backbone de lenguaje y visión subyacente.
- Idiomas soportados no especificados, aunque la tarea es de manipulación y no depende del idioma de la instrucción de forma crítica.
- Repositorio con 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jongbob1918/groot-task655-graspnet-15fps-letterbox-step150000
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/jongbob1918/cyclo-lerobot-task655-graspnet-15fps
- Repositorio NVIDIA Isaac-GR00T (revision usada): https://github.com/NVIDIA/Isaac-GR00T/tree/83485ee431d67abd90f3d7032e917df368bef05f
- Procesador/tokenizer Cosmos-Reason2-2B: https://huggingface.co/nvidia/Cosmos-Reason2-2B
