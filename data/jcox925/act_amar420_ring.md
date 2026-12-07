# Jcox925/act_amar420_ring

## Resumen

ACT amar420 ring es una política de imitación robótica basada en la arquitectura ACT (Action Chunking with Transformers) y entrenada con la librería LeRobot 0.6.2. La desarrolla el usuario Jcox925 en el contexto académico del curso AMAR 420 (Robotics for Advanced Manufacturing) de la Universidad Estatal de Chico. Resuelve una tarea de manipulación muy concreta: recoger un anillo verde y colocarlo sobre una clavija amarilla con un brazo seguidor SO-101, partiendo de seis posiciones de inicio marcadas.

El modelo no es un LLM ni un modelo de lenguaje: es una política visomotora que mapea observaciones de dos cámaras (una cenital a 640x480 y otra en la muñeca a 480x640) a secuencias de acciones articulares. Con 51.668.614 parámetros y un repositorio de 0,2 GB, es un modelo compacto entrenado desde cero, sin fine-tuning previo, sobre un conjunto de 42 episodios (7 por posición, 18.931 fotogramas a 30 fps) grabados con un brazo líder.

Su relevancia es fundamentalmente didáctica y de referencia: muestra el flujo completo de captura de datos, entrenamiento de una política ACT y despliegue en hardware real con LeRobot, incluyendo los problemas típicos de generalización posicional que aparecen en robótica de imitación con datasets pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; chunk size de 100 acciones) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no aplica; entrada visomotora, tarea en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer que combina un codificador visual (procesa las imágenes de las cámaras cenital y de muñeca) con un decodificador que genera "chunks" de acciones futuras de forma conjunta, en lugar de predecir una acción por paso. Esta predicción por bloques reduce el error de acumulación y suaviza el comportamiento. El modelo se entrenó desde cero (sin inicialización preentrenada) durante 100.000 pasos con batch size 8 y chunk size 100, sobre una RTX 4060 de portátil, con un tiempo total de aproximadamente 8 horas y 13 minutos. La pérdida L1 final fue de 0,061.

Los datos provienen del dataset Jcox925/amar420_cox_ring_train: 42 episodios (7 por cada una de las seis posiciones de inicio), 18.931 fotogramas a 30 fps, grabados con un brazo líder sobre un seguidor SO-101. No se documenta uso de RLHF, DPO ni aumentación de datos. La innovación práctica del despliegue es el uso de ensamblado temporal (temporal ensembling) con coeficiente 0,01 y un único paso de acción, que fue la configuración con mejor tasa de éxito en el brazo real.

## Capacidades

- Generación de trayectorias de acción continua para un brazo SO-101 de un solo brazo (6 grados de libertad, según el robot objetivo).
- Percepción visomotora a partir de dos cámaras simultáneas (cenital y de muñeca).
- Ejecución de una única tarea de pick-and-place: anillo verde sobre clavija amarilla.
- Generalización limitada a seis posiciones de inicio marcadas.
- Soporte de ensamblado temporal para suavizar y promediar predicciones de acción.
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modo de pensamiento. Es una política puramente reactiva.

## Casos de uso

- Docencia y prácticas de robótica de imitación: sirve como ejemplo completo y reproducible del ciclo captura-entrenamiento-despliegue con LeRobot, útil en asignaturas de fabricación avanzada.
- Reproducción de la tarea pick-and-place en un banco de laboratorio: con las seis posiciones marcadas y las cámaras en la configuración exacta, el modelo ejecuta la colocación del anillo sobre la clavija.
- Base para experimentos de sensibilidad posicional: permite estudiar cómo una política ACT memoriza la posición de un objeto (la clavija) como pista visual y cómo afecta un desplazamiento de ~1 cm.
- Punto de partida para fine-tuning con más datos: un equipo puede ampliar el dataset con más posiciones y reentrenar para mejorar la generalización.
- Evaluación de técnicas de despliegue (ensamblado temporal, número de pasos de acción): útil para comparar configuraciones de inferencia sobre el mismo checkpoint.
- Prototipado de automatización de ensamblaje en manufactura ligera: como prueba de concepto de colocación de piezas sobre pivotes antes de escalar a un sistema con más variabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor reporta únicamente resultados cualitativos en el brazo real: éxito fiable en 3 de las 6 posiciones de entrenamiento (posiciones 2, 3 y 4), con una pérdida L1 final de 0,061 durante el entrenamiento. No se aportan tasas de éxito numéricas ni métricas agregadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer moderna (estimación orientativa inferior a 1 GB en precisión de entrenamiento, sin contar el codificador visual).
- GPU de entrenamiento documentada: RTX 4060 de portátil, ~8 h 13 min para 100.000 pasos.
- GPU recomendadas para entrenamiento: cualquier GPU consumer con al menos 8 GB de VRAM es suficiente para este tamaño de modelo y batch 8.
- Cabe en GPU consumer: sí, en RTX 4060 y superiores; también en GPUs de gama media.
- Opciones de despliegue: LeRobot con el comando `lerobot-rollout` y la estrategia base; requiere el robot SO-101 follower y dos cámaras (Logitech C930e cenital e Innomaker U20CAM de muñeca).
- Latencia y throughput: no disponibles; dependen del hardware, del ensamblado temporal y de la frecuencia de control a 30 fps de las cámaras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jcox925/act_amar420_ring | 51.668.614 | no disponible | Pick-and-place anillo sobre clavija (SO-101) | no disponible | Hugging Face |
| Políticas ACT de LeRobot (referencia) | variable | no disponible | Manipulación genérica con ACT | según checkpoint | Hugging Face / LeRobot |
| Políticas Diffusion Policy (referencia) | variable | no disponible | Manipulación visomotora | según checkpoint | Hugging Face / LeRobot |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparación se limita a categoría, tamaño y disponibilidad.

## Limitaciones y advertencias

- Generalización muy limitada: solo funciona de forma fiable en 3 de las 6 posiciones de entrenamiento (2, 3 y 4).
- Alta sensibilidad a la posición de la clavija: un desplazamiento de aproximadamente 1 cm en la imagen cenital provoca fallos, porque el modelo aprendió la posición de la clavija como pista.
- Dataset pequeño (42 episodios, 18.931 fotogramas), lo que favorece el sobreajuste a las condiciones de grabación.
- Dependencia estricta de la configuración de cámaras (resolución, orientación y colocación); cambiar la cámara de muñeca o su rotación puede degradar el comportamiento.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución; al ser una política reactiva, los fallos se manifiestan como acciones incorrectas o bloqueos, no como texto inventado.
- Entrenado para una única tarea y un único robot; no es reutilizable directamente en otras tareas sin reentrenamiento.
- El aviso de la model card indica que el contenido citado es material de referencia del autor y no debe interpretarse como instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jcox925/act_amar420_ring
- Dataset de entrenamiento: https://huggingface.co/datasets/Jcox925/amar420_cox_ring_train
- Librería LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot
