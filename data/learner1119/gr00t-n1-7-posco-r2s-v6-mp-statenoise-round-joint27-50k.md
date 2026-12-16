# learner1119/gr00t-n1.7-posco-r2s-v6-mp-statenoise-round-joint27-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-mp-statenoise-round-joint27-50k` es un checkpoint de política robótica de una sola tarea derivado de GR00T N1.7 (NVIDIA, 3B parámetros), publicado por el usuario `learner1119`. La tarea consiste en coger con el brazo y la mano izquierdos el saggar redondo (una bandeja/recipiente) y depositarlo sobre la bandeja izquierda, en el contexto de una tarea POSCO v6 (comparativa TP vs MP vs GRP). No es un modelo de lenguaje generalista, sino un modelo de visión-lenguaje-acción (VLA) ajustado para control de manipulador.

El entrenamiento se realizó sobre episodios generados en MuJoCo mediante planificación de movimiento (motion planning) en un modelo real2sim, partiendo de los mismos layouts y estados iniciales reales. Se añadió ruido gaussiano (sigma 0,005 rad) sobre las articulaciones del brazo en el estado, fuera de las fases de agarre y colocación, re-renderizando las imágenes en la pose ruidosa sin modificar la acción. El resultado es un checkpoint de 50.000 pasos con horizonte de acción 30, entrenado en una NVIDIA B200 con el VLM congelado.

Su relevancia es acotada: se trata de un artefacto experimental de investigación con 0 descargas y 0 likes, sin model card pública más allá de la descripción técnica, y sin licencia declarada. Es útil como referencia para reproducir pipelines de entrenamiento de GR00T N1.7 con datos sintéticos real2sim y ruido de estado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLM congelado + cabeza de acción), acción continua en espacio articular |
| Parametros totales | 3B (modelo base `nvidia/GR00T-N1.7-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto general) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado/acción | joint27: 7 articulaciones del brazo activo + 20 articulaciones de la mano activa, objetivos articulares absolutos |
| Horizonte de acción | 30 |
| Cámaras de entrada | cabeza + muñeca del brazo activo (render MuJoCo) |
| Tamaño del repositorio | 27,8 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo de visión-lenguaje-acción de 3B parámetros. En este ajuste el VLM se mantiene congelado y se entrena la cabeza de acción con configuración `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y un `modality.json` colocado en `meta/` del dataset. La salida es un vector de 27 dimensiones de objetivos articulares absolutos (7 del brazo izquierdo + 20 de la mano izquierda) con horizonte de predicción de 30 pasos.

Los datos provienen de `posco_square_round_tray_mp_real2sim_mujoco_v6`: episodios planificados por movimiento en un modelo MuJoCo real2sim construido a partir de los layouts reales (`layout_real_v6.json`, sha256 `961b7a1b...`) y de los estados iniciales reales. Cada mano se planifica con su propio brazo. Se añade ruido gaussiano de sigma 0,005 rad a las articulaciones del brazo en el estado, excluyendo las fases de agarre y colocación, y se re-renderizan las imágenes en la pose ruidosa manteniendo la acción original; esto actúa como aumento de datos para robustez frente a error de estado. Se usan los episodios redondos de los layouts compartidos de entrenamiento (`meta/episodes.jsonl`, campo `real_episode`) y se reservan 10 layouts reales por tarea como conjunto de evaluación.

Hiperparámetros: semilla 42, 50.000 pasos, learning rate 1e-4, batch 32, checkpoint cada 10.000 pasos, entrenado en una NVIDIA B200. No se menciona RLHF, DPO ni decodificación especulativa; no aplica en un modelo de acción.

## Capacidades

- Generación de trayectorias de acción continua en espacio articular para un brazo de 7 grados de libertad y una mano de 20 articulaciones.
- Control de una única tarea: agarrar el saggar redondo con brazo y mano izquierdos y colocarlo en la bandeja izquierda.
- Condicionamiento multimodal: imágenes de cámara de cabeza y de muñeca (render MuJoCo) más estado articular.
- Predicción con horizonte de 30 pasos, lo que permite ejecutar bloques de acción antes de replanificar.
- Robustez parcial a perturbaciones de estado gracias al entrenamiento con ruido gaussiano (sigma 0,005 rad) en las articulaciones del brazo.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: es una política de control, no un asistente conversacional.
- No dispone de modo de pensamiento ni capacidades de visión semántica general más allá de la percepción necesaria para la tarea.

## Casos de uso

- Validación de pipelines real2sim: el checkpoint sirve para comprobar que un flujo de planificación de movimiento en MuJoCo sobre layouts reales produce políticas ejecutables en el simulador antes de trasladarlas a hardware.
- Estudio de robustez frente a error de estado: al haberse entrenado con ruido de 0,005 rad en las articulaciones del brazo, permite medir la degradación de la tasa de éxito al aumentar la incertidumbre de estado en el simulador.
- Comparativa TP vs MP vs GRP en la tarea POSCO v6: el modelo actúa como una de las variantes (MP, motion planning) para comparar estrategias de generación de datos de entrenamiento.
- Reproducción de ajustes de GR00T N1.7 con VLM congelado: la configuración (`gr00t_ffw_sh5_posco_task_joint27_h30_config.py`, `modality.json`, lr 1e-4, batch 32, 50k pasos) sirve de plantilla para entrenar políticas de una sola tarea con espacio joint27 y horizonte 30.
- Generación de datos sintéticos etiquetados: los episodios con ruido de estado y acción sin modificar pueden reutilizarse como aumento de datos para otros modelos de la misma tarea.
- Evaluación con layouts reservados: los 10 layouts reales por tarea apartados permiten medir generalización a configuraciones no vistas del saggar y la bandeja.
- Referencia para integración en bucle cerrado en MuJoCo: el horizonte de 30 pasos y las cámaras de cabeza y muñeca permiten montar un bucle percibir-planificar-ejecutar con replanificación periódica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, ni métricas de error de posición, ni comparaciones cuantitativas con otras variantes (TP, GRP).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 27,8 GB en safetensors, lo que sugiere pesos en precisión alta (el modelo base es de 3B parámetros más la cabeza de acción); una estimación razonable sería del orden de 8-12 GB en fp16/bf16, pero no está confirmada por el autor.
- GPU de entrenamiento declarada: una NVIDIA B200 para 50.000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponibles. Por tamaño del modelo base (3B), cabría esperar ejecución en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) en fp16, pero no hay confirmación.
- Opciones de despliegue: no disponibles. Al ser un checkpoint de GR00T N1.7, el despliegue esperado sería mediante el stack de GR00T de NVIDIA, no mediante vLLM, llama.cpp u Ollama, que no aplican a políticas de acción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-mp-statenoise-round-joint27-50k` | 3B (base GR00T N1.7) | no disponible | Política de una tarea (saggar redondo, brazo izquierdo) | no disponible | Público en Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | Modelo VLA base, propósito general | no disponible en la información proporcionada | Público en Hugging Face |
| Otras variantes POSCO v6 (TP, GRP) | no disponible | no disponible | Misma tarea, distinta estrategia de datos | no disponible | No referenciadas con identificador en la información disponible |

No se dispone de datos comparativos de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo brazo (izquierdo); no generaliza a otras tareas, objetos ni brazos sin reentrenamiento.
- Entrenado íntegramente en MuJoCo (real2sim); el gap sim-a-real no está cuantificado en la información disponible.
- Sin licencia declarada: no se puede asumir uso comercial permitido; además, hereda las condiciones del modelo base `nvidia/GR00T-N1.7-3B`, que deben verificarse por separado.
- Sin model card pública más allá de la descripción técnica: no hay información sobre sesgos, límites de seguridad ni evaluación cualitativa.
- 0 descargas y 0 likes: artefacto sin validación por parte de la comunidad.
- El ruido de estado se aplica solo a las articulaciones del brazo y solo fuera de agarre y colocación; la robustez en esas fases no está garantizada.
- El conjunto de evaluación se limita a 10 layouts reales por tarea, lo que da una estimación de generalización con poca potencia estadística.
- Riesgo de sobreajuste a los layouts de entrenamiento y a las condiciones de render de MuJoCo (iluminación, texturas, cámara de cabeza y muñeca).
- No apto para despliegue en producción sin validación adicional en hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-statenoise-round-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Resultado de búsqueda web sin relación con el modelo: https://3x.media/ (no relevante; único resultado devuelto por la búsqueda)
