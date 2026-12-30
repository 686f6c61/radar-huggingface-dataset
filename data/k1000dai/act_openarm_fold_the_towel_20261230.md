# k1000dai/act_openarm_fold_the_towel_20261230

## Resumen

`act_openarm_fold_the_towel_20261230` es una política de control robótico basada en ACT (Action Chunking Transformer) y entrenada con la librería LeRobot de Hugging Face para el robot bimanual OpenArm v2.0. La publica el usuario k1000dai y está diseñada para una única tarea: doblar una toalla. Recibe como entrada el estado de las articulaciones de ambos brazos y tres cámaras RGB (cabeza y una muñeca por brazo) y genera comandos de posición articular en bloques de 100 acciones a 30 fps.

El modelo se entrenó sobre 25 episodios teleoperados con éxito (31.396 fotogramas, unos 17,4 minutos) procedentes del dataset `k1000dai/openarm_fold_the_towel_20261230_act`, una versión redimensionada a 480x300 del dataset original. Con 51.689.104 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo pequeño de imitación que se ejecuta en una sola GPU y sirve como referencia para validar pipelines de manipulación bimanual con LeRobot.

Su relevancia radica en que documenta de forma detallada las curvas de entrenamiento y los errores en bucle abierto por checkpoint, lo que facilita evaluar la convergencia y la reproducibilidad. No obstante, el propio autor indica que aún no se ha evaluado en el robot real, por lo que debe tratarse como un artefacto de entrenamiento validado solo sobre datos de demostración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone de visión ResNet-18, variante con VAE (kl_weight=10.0) |
| Parametros totales | 51.689.104 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: ventana de observación corta y acciones en bloques de 100 pasos (`chunk_size=100`, `n_action_steps=100`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de control robótico, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio LeRobot) |

Especificaciones adicionales de entrada y salida:

| Parametro | Valor |
|---|---|
| Entrada de estado | `observation.state`, 16 dimensiones float32 en radianes (brazo derecho 7 articulaciones + pinza derecha; brazo izquierdo 7 articulaciones + pinza izquierda) |
| Entrada de imagen | Tres cámaras RGB 480x300: `observation.images.head`, `observation.images.wrist_left`, `observation.images.wrist_right` |
| Salida | `action`, 16 posiciones articulares comandadas (mismo orden que la entrada) |
| Frecuencia de control | 30 fps |
| Librería | LeRobot 0.6.1 |
| Backend de vídeo | pyav |
| Estadísticas de normalización | `use_imagenet_stats=true` |

## Arquitectura y entrenamiento

ACT es un transformer con encoder de visión compartido (ResNet-18 con pesos `IMAGENET1K_V1`) que codifica las tres cámaras y las concatenaciones de estado, más un decoder que predice bloques completos de acciones futuras en lugar de una sola. La configuración incluye componente VAE con `use_vae=true` y `kl_weight=10.0`, lo que introduce una variable latente estilo CVAE para diversidad en la imitación. El optimizador emplea `lr=1e-5` tanto para la política como para el backbone de visión.

El entrenamiento se realizó durante 150.000 pasos con `batch_size=32` (4,80 millones de muestras, equivalentes a 152,9 épocas) en una NVIDIA GH200 de 120 GB, a unos 11,5 pasos por segundo y 3,6 horas de cómputo. La pérdida final fue 0,039 (L1 = 0,039, KL = 0,000). La curva de pérdida descendió de forma monótona: 0,141 en el paso 10.000, 0,070 en el 40.000, 0,046 en el 100.000 y 0,039 en el 150.000.

## Capacidades

- Control robótico bimanual en espacio articular: genera 16 posiciones comandadas a partir de estado y visión.
- Planificación de acciones por bloques: predice hasta 100 acciones por inferencia (`n_action_steps=100`), lo que reduce la frecuencia de consulta a la política.
- Política de imitación multimodal: fusiona estado propioceptivo y tres vistas RGB (cabeza + dos muñecas).
- Segmentación temporal mediante modelado generativo con VAE (`use_vae=true`), orientado a la varianza natural de las demostraciones.
- Especialización en una única tarea de manipulación: "fold the towel".
- No dispone de generación de texto, razonamiento simbólico, tool calling ni capacidades multilingües.

## Casos de uso

- Validación offline de políticas: reproducción de los episodios de entrenamiento en bucle abierto con `scripts/policy_server.py --eval-dataset` para medir el error de predicción a distintos horizontes antes de tocar hardware.
- Referencia de convergencia en experimentos ACT: usar las curvas de pérdida y los errores por checkpoint (50.000, 80.000, 100.000, 120.000, 150.000) como línea base de hiperparámetros para nuevas tareas en LeRobot 0.6.1.
- Punto de partida de fine-tuning: reentrenar o adaptar la política a variantes de la tarea de doblado (toallas de distinto tamaño, posición inicial distinta) con nuevos episodios teleoperados.
- Integración en sistemas bimanuales OpenArm v2.0: servir la política desde `scripts/policy_server.py` de `xreal-robot-control` y conectarla a un bucle de control a 30 fps.
- Pruebas de infraestructura de inferencia robótica: medir latencia por fotograma (18,7 ms/fotograma registrados en GH200 en evaluación offline) para dimensionar máquinas de despliegue.
- Docencia y reproducibility en robótica de imitación: ejemplo completo y trazable de pipeline LeRobot con dataset, hiperparámetros, checkpoint y código de servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros). El autor proporciona errores en bucle abierto sobre los datos de entrenamiento (`|predicted - recorded|` en radianes, 300 fotogramas con `stride=100` sobre los 25 episodios, 18,7 ms/fotograma en GH200).

Checkpoint final (150.000 pasos):

| Horizonte | Brazo derecho | Pinza derecha | Brazo izquierdo | Pinza izquierda | Peor articulación |
|---|---:|---:|---:|---:|---|
| +1 paso | 0,0087 | 0,0069 | 0,0064 | 0,0079 | `openarm_right_joint4` (0,0114) |
| +10 pasos | 0,0078 | 0,0062 | 0,0057 | 0,0081 | `openarm_right_joint4` (0,0107) |
| +30 pasos | 0,0081 | 0,0064 | 0,0056 | 0,0089 | `openarm_right_joint4` (0,0119) |
| +60 pasos | 0,0084 | 0,0073 | 0,0057 | 0,0073 | `openarm_right_joint4` (0,0131) |
| +100 pasos | 0,0092 | 0,0073 | 0,0065 | 0,0083 | `openarm_right_joint4` (0,0144) |

Progresión por checkpoint a +10 pasos (rad):

| Checkpoint | Brazo derecho | Pinza derecha | Brazo izquierdo | Pinza izquierda |
|---:|---:|---:|---:|---:|
| 50.000 | 0,0133 | 0,0129 | 0,0110 | 0,0178 |
| 80.000 | 0,0110 | 0,0087 | 0,0081 | 0,0116 |
| 100.000 | 0,0090 | 0,0087 | 0,0068 | 0,0116 |
| 120.000 | 0,0084 | 0,0062 | 0,0065 | 0,0089 |
| 150.000 | 0,0078 | 0,0062 | 0,0057 | 0,0081 |

Advertencia del autor: el modelo aún no se ha evaluado en el robot real.

## Requisitos de hardware

- Parámetros: 51,7 M; tamaño del repositorio 0,2 GB en safetensors. La huella de VRAM en inferencia es pequeña (backbone ResNet-18, tres cámaras 480x300 y decoder de acciones), pero no se publica un valor medido de VRAM.
- Entrenamiento publicado: 1x NVIDIA GH200 120 GB, ~11,5 pasos/s, 3,6 h para 150.000 pasos.
- GPU recomendadas: por el tamaño del modelo, cabe con holgura en cualquier GPU de consumo moderna (por ejemplo, RTX 4090, RTX 3080 o superiores), en GPU de centro de datos A100/H100/L40S y en GH200. No hay mediciones publicadas en GPU de consumo.
- Latencia registrada: 18,7 ms/fotograma en GH200 durante la evaluación offline; throughput de entrenamiento ~11,5 pasos/s con `batch_size=32`.
- Despliegue: servidor de política de LeRobot (`scripts/policy_server.py` de `xreal-robot-control`) y carga con la librería `lerobot` 0.6.1; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI (no aplicables a esta arquitectura).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada | Contexto/acción | Licencia | Evaluación real |
|---|---|---:|---|---|---|---|
| `act_openarm_fold_the_towel_20261230` | ACT (LeRobot) para OpenArm v2.0 | 51,7 M | estado 16-D + 3 cámaras 480x300 | bloques de 100 acciones a 30 fps | no disponible | no, solo bucle abierto |
| Políticas ACT genéricas de LeRobot (referencia del framework) | ACT | no disponible en la ficha | imágenes + estado | `chunk_size` configurable | MIT (código LeRobot) | no disponible |
| Políticas OpenArm de otros autores | seguridad robótica / control | no disponible | imágenes + estado | no disponible | no disponible | no disponible |

No se dispone de resultados comparativos publicados entre esta política y alternativas como Diffusion Policy o pi0 en el mismo robot y tarea; no disponible en la información proporcionada.

## Limitaciones y advertencias

- Tarea única: solo está entrenado para "fold the towel"; no generaliza a otras tareas sin reentrenamiento.
- Validación limitada: no se ha probado en el robot físico, por lo que el rendimiento real en hardware es desconocido.
- Dataset reducido: 25 episodios teleoperados con éxito (~17,4 min); la cobertura de variaciones (posición inicial, condición de la toalla, iluminación) es estrecha.
- Riesgo de deriva fuera de distribución: errores de seguimiento en bucle abierto, especialmente en `openarm_right_joint4`, con error creciente a horizontes largos (0,0114 rad a +1 paso, 0,0144 a +100 pasos).
- Licencia no disponible: antes de uso comercial o redistribución es imprescindible contactar con el autor o consultar los ficheros del repositorio.
- Dependencias de versión: requiere LeRobot 0.6.1 y coincidencia exacta de la configuración de cámaras (480x300, 30 fps) y del orden de las 16 dimensiones de estado/acción.
- Dependencia de hardware: los rangos articulares y la cinemática corresponden a OpenArm v2.0; usarlo en otro robot exige remapeo.
- Sin cuantizaciones publicadas ni datos de VRAM medidos, por lo que las estimaciones de despliegue deben verificarse in situ.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k1000dai/act_openarm_fold_the_towel_20261230
- Dataset de entrenamiento (ACT, 480x300): https://huggingface.co/datasets/k1000dai/openarm_fold_the_towel_20261230_act
- Dataset original (LeRobot): https://huggingface.co/datasets/k1000dai/openarm_fold_the_towel_20261230_lerobot
- LeRobot (framework): https://github.com/huggingface/lerobot
- OpenArm: https://github.com/enactic/openarm
- Código de despliegue: https://github.com/k1000dai/xreal-robot-control
