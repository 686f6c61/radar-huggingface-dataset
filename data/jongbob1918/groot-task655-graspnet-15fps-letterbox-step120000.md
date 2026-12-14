# jongbob1918/groot-task655-graspnet-15fps-letterbox-step120000

## Resumen

Este repositorio contiene un ajuste fino (fine-tune) del modelo fundacional de robotica NVIDIA GR00T N1.7-3B, especializado en una tarea concreta de manipulacion: la recogida de botellas con el robot FFW-SG2 Rev1 equipado con tres camaras. El autor, jongbob1918, parte de los pesos base de NVIDIA y entrena sobre un dataset propio de imitacion (imitation learning) de 310 episodios y 81.561 fotogramas grabados a 15 FPS, orientado a la tarea interna denominada "Task 655".

El checkpoint se guarda en el paso de optimizacion 120000 y se distingue de ejecuciones anteriores del mismo autor por corregir el letterboxing por camara (cada vista calcula su propio relleno segun sus dimensiones reales, en lugar de compartir padding). Esta es la innovacion practica mas relevante del repositorio, ya que el preprocesado geometrico afecta directamente a la calidad de las politicas de accion.

El modelo tiene 3.144.016.000 parametros (~3,14 B) y se distribuye en formato safetensors con un tamano de repositorio de 9,5 GB. Es un modelo de investigacion sin evaluacion publicada en simulacion ni en hardware fisico, con cero descargas y cero likes en el momento de la consulta, por lo que debe tratarse como un artefacto experimental y no como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de robotica GR00T N1.7; vision-lenguaje-accion con modelo de difusion de acciones) |
| Parametros totales | 3.144.016.000 (~3,14 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16; pesos entrenables en FP32 durante el entrenamiento) |
| Idiomas soportados | no disponible (no se declaran idiomas; el componente linguistico hereda del modelo base) |
| Licencia | nvidia-open-model-license (etiquetada como "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint NVIDIA GR00T-N1.7-3B, un modelo vision-lenguaje-accion (VLA) construido sobre NVIDIA Cosmos. La estrategia de entrenamiento congela los backbones de vision y lenguaje y entrena unicamente el proyector y el modelo de difusion de acciones, lo que reduce el coste computacional y preserva las representaciones preentrenadas. Se usa BF16 AMP con AdamW fusionado, tamano de lote de 8, pesos congelados en BF16 y pesos entrenables en FP32.

Los datos provienen del dataset jongbob1918/cyclo-lerobot-task655-graspnet-15fps (revision 678efa6e), con 310 episodios y 81.561 fotogramas a 15 FPS capturados por tres camaras (`cam_left_head`, `cam_left_wrist`, `cam_right_wrist`). El embodiment se registra como `new_embodiment`. En entrenamiento se aplica ReplayCompose con recorte aleatorio fraccional de 0,95 y color jitter; en inferencia, Compose por vista con recorte central de 0,95, dejando las imagenes finales en 256x256. El detalle tecnico clave es que el letterboxing se calcula por camara (`geometry_mode: per_view`) en lugar de compartir padding entre vistas. La perdida de entrenamiento registrada es 0,0034, aunque el propio autor advierte que no equivale a tasa de exito.

## Capacidades

- Generacion de acciones motoras para manipulacion robotica: el modelo predice trayectorias de accion a partir de observaciones visuales y de la instruccion de tarea.
- Percepcion multi-camara: procesa tres flujos de imagen simultaneos (cabeza y dos munecas) con preprocesado geometrico independiente por vista.
- Aprendizaje por imitacion: politica entrenada sobre demostraciones de teleoperacion, adecuada para tareas de picking repetitivas.
- Integracion vision-lenguaje-accion: hereda del modelo base la capacidad de condicionar la accion por instrucciones en lenguaje natural, aunque no se detalla su alcance en este ajuste.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible para este ajuste especifico.
- Capacidades multilingues: no declaradas en la model card.
- Modo thinking, vision general o audio: no disponible como capacidades documentadas de este checkpoint.

## Casos de uso

- Recogida de botellas en linea de envasado: el modelo esta entrenado exactamente para la tarea de picking de botellas del robot FFW-SG2 Rev1 con tres camaras, por lo que su uso mas directo es sustituir la politica de control en esa celda de trabajo.
- Investigacion en aprendizaje por imitacion: sirve como punto de partida reproducible para comparar estrategias de preprocesado (letterboxing por vista frente a padding compartido) sobre un mismo dataset.
- Prototipado de politicas VLA en laboratorio: al congelar los backbones y entrenar solo proyector y difusion, permite iterar sobre el dataset sin reentrenar los 3,14 B parametros completos.
- Evaluacion de robustez geometrica: el ajuste con recorte central y letterboxing por vista es util para estudiar como afectan las transformaciones de imagen a la precision de la accion.
- Base para fine-tuning en tareas similares: el repositorio incluye configuracion de procesador, estadisticas de normalizacion y mapeo de embodiment, lo que facilita adaptarlo a otras celdas con el mismo robot.
- Reproduccion de experimentos de robotica: con el runtime GR00T N1.7 y las versiones fijadas (Torch 2.9.0, Transformers 4.57.3, Albumentations 1.4.18) se puede replicar el pipeline de inferencia de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint no ha sido evaluado en un nuevo rollout de simulacion ni en hardware fisico, y que no se hace ninguna afirmacion de tasa de exito o generalizacion. La unica metrica reportada es la perdida de entrenamiento (0,0034), que no constituye una medida de rendimiento de la tarea.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de ~3,14 B parametros en BF16 requiere del orden de 6-7 GB solo para pesos; en FP32 ascendaria a unos 12-13 GB. A ello hay que sumar el coste de los backbones de vision y del procesador Cosmos-Reason2-2B.
- GPU recomendadas: no especificadas por el autor. Por tamano, seria viable en GPUs de datacenter (A100, H100) y, con cuantizacion o precision reducida, en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB).
- Cabe en GPU de consumo: probablemente si en modelos con 16-24 GB de VRAM, aunque no hay confirmacion oficial ni pruebas publicadas.
- Opciones de despliegue: runtime GR00T N1.7 (revision de Isaac-GR00T 83485ee4), con Torch 2.9.0, Transformers 4.57.3 y Albumentations 1.4.18. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje y no a politicas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jongbob1918/groot-task655-graspnet-15fps-letterbox-step120000 | ~3,14 B | no disponible | VLA ajustado para picking de botellas | nvidia-open-model-license | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B (base) | ~3 B | no disponible | VLA fundacional generalista | nvidia-open-model-license | Hugging Face |
| Otros fine-tunes del mismo autor (Task 655 shared-padding) | no disponible | no disponible | VLA con padding compartido | nvidia-open-model-license | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para este checkpoint ni datos de tasa de exito frente al modelo base o a las variantes anteriores.

## Limitaciones y advertencias

- Sin evaluacion: no se ha medido tasa de exito ni generalizacion en simulacion ni en robot fisico; la perdida de entrenamiento no es un indicador de rendimiento real.
- Especificidad extrema: esta ajustado a una unica tarea (picking de botellas) y a un embodiment concreto (`new_embodiment`, robot FFW-SG2 Rev1); no se espera que generalice a otras tareas o robots sin reentrenamiento.
- Dependencia del preprocesado: exige `letter_box_transform: true` con `geometry_mode: per_view` y el archivo `inference_preprocessing.yaml` junto al modelo; forzar el padding compartido de versiones anteriores degradaria el resultado.
- Dependencia de assets externos: requiere acceso o cache local del procesador/tokenizer `nvidia/Cosmos-Reason2-2B` y del runtime GR00T N1.7 en versiones concretas.
- Riesgo de alucinacion: no aplica en el sentido linguistico habitual, pero una politica de accion puede generar trayectorias incorrectas o inseguras fuera de la distribucion de entrenamiento.
- Sesgos: no documentados; al derivar de un dataset propio y limitado (310 episodios), puede heredar sesgos de las condiciones de captura (iluminacion, posiciones, tipo de botella).
- Licencia: NVIDIA Open Model License, con terminos propios que deben revisarse antes de uso comercial; el autor incluye el NOTICE upstream.
- Madurez: repositorio con cero descargas y cero likes, creado y actualizado el mismo dia, sin comunidad ni soporte; tratarlo como artefacto experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jongbob1918/groot-task655-graspnet-15fps-letterbox-step120000
- Dataset de entrenamiento: https://huggingface.co/datasets/jongbob1918/cyclo-lerobot-task655-graspnet-15fps
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Repositorio Isaac-GR00T (revision usada): https://github.com/NVIDIA/Isaac-GR00T/tree/83485ee431d67abd90f3d7032e917df368bef05f
- Procesador/tokenizer Cosmos-Reason2-2B: https://huggingface.co/nvidia/Cosmos-Reason2-2B
