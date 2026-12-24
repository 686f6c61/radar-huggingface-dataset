# bubba-fit/kinedet

## Resumen

KineDet (`kd-gym-tiny-640`) es un detector de objetos especializado en equipamiento de gimnasio —barras, discos, mancuernas y bancos— desarrollado por Bubba Fit. Está construido sobre la arquitectura YOLOX-Tiny a resolución de entrada de 640 px y se distribuye en formato ONNX con 5,03 M de parámetros y un peso de 20,18 MB, lo que permite inferencia en dispositivo (edge) sin subir vídeo a la nube.

El modelo cubre 8 clases de equipamiento y está pensado para aplicaciones de fitness, deportes y biomecánica en móvil y dispositivos embebidos. Su relevancia radica en que combina una licencia permisiva (Apache-2.0) con una latencia muy baja (5,74 ms de modelo en una RTX 3080 en FP32 y 7,59 ms en Core ML sobre Apple M4), algo poco habitual en detectores afinados para un dominio tan específico.

La evaluación publicada por el autor muestra un rendimiento muy alto en datos sintéticos (mAP@0.50 de 91,25 %) pero mucho más modesto en imágenes reales de gimnasio (27,85 % en el holdout v2 y 31,51 % en el holdout legacy), lo que indica una brecha de dominio importante entre el generador sintético y el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX-Tiny (detector de objetos denso, una etapa) |
| Parametros totales | 5,03 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX FP32; existe exportación a Core ML) |
| Idiomas soportados | no aplica (modelo de visión); la model card declara `en` para la documentación |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`kd-gym-tiny-640.onnx`, 20,18 MB); exportación Core ML disponible en el repositorio GitHub |

## Arquitectura y entrenamiento

KineDet se basa en YOLOX-Tiny, un detector de una etapa con cabeza desacoplada (decoupled head) y asignación de etiquetas tipo SimOTA, característico de la familia YOLOX. La entrada es de 640 px y la salida son cajas delimitadoras con puntuación de confianza para 8 clases de equipamiento de gimnasio. El modelo se distribuye como grafo ONNX, con paridad numérica verificada frente a PyTorch FP32 (error absoluto máximo de 8,45e-6 y error absoluto medio de 3,00e-7).

El entrenamiento combina datos sintéticos generados de forma procedural con Blender 5.2 (motor Cycles) y datos reales de gimnasio. La model card menciona dos holdouts reales bloqueados ("Real-Gym v2" con 79 escenas y 371 cajas, y "Legacy Real-Gym" con 18 escenas y 31 cajas) y un holdout sintético de 397 escenas y 1490 cajas. No se detalla en la información disponible el número total de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino supervisado adicionales. Tampoco se documenta el uso de destilación desde el modelo profesor OWLv2-base que aparece en la comparativa de benchmarks.

## Capacidades

- Detección de objetos en imágenes y vídeo para 8 clases de equipamiento de gimnasio (la model card cita explícitamente `dumbbell`, `bench` y `pull_up_bar`; el resto de clases no se enumeran en la información disponible).
- Inferencia en dispositivo (edge) con el script `infer_onnx.py` incluido en el repositorio de Hugging Face.
- Procesamiento de imágenes estáticas (`photo.jpg`) y de vídeo en formatos `.mp4`, `.mov`, `.avi` y `.mkv`.
- Exportación a Core ML para Apple Silicon con `ComputeUnit.ALL`.
- Integración con el pipeline de seguimiento de Bubba (superposición de trayectoria de barra en los ejemplos de la model card).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión generalista, tool calling ni agentes; es exclusivamente un detector de objetos.

## Casos de uso

- Seguimiento de series en aplicaciones de fitness móvil: el modelo detecta la barra y los discos en cada fotograma a 5,74 ms en GPU de escritorio o 7,59 ms en Apple M4, lo que permite contar repeticiones y estimar la trayectoria de la barra en tiempo real sin subir vídeo a la nube.
- Análisis biomecánico de levantamientos: al detectar la barra en vídeo, el pipeline de seguimiento de Bubba puede superponer la trayectoria y calcular desplazamientos, útil para revisar técnica de press de banca o sentadilla.
- Inventario automático de material de gimnasio: fotografiar una sala y obtener las cajas de mancuernas, bancos y barras para catalogar equipamiento con un modelo de 20 MB desplegable en un dispositivo local.
- Asistencia en directo en aplicaciones de entrenamiento: la inferencia local evita latencia de red y problemas de privacidad, ya que el vídeo del usuario no sale del dispositivo.
- Monitorización de ocupación de máquinas: procesar el vídeo de una cámara fija del gimnasio para saber qué equipamiento está en uso, con la ventaja de que el modelo tiene 0 falsos positivos en fotogramas vacíos en los holdouts evaluados.
- Prototipado rápido en edge con ONNX Runtime: el repositorio incluye el script de inferencia y el modelo en un único paquete descargable, lo que permite validar la detección en un portátil o en un dispositivo ARM antes de invertir en integración nativa.
- Filtro previo en pipelines de visión más complejos: usar KineDet como etapa de detección barata (5,03 M de parámetros) para recortar regiones de interés antes de pasar un modelo mayor, como el propio OWLv2-base que aparece en la comparativa.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false` en la model card):

| Modelo | Licencia | Params | RTX 3080 FP32 (modelo / pipeline) | Real v2 mAP@0.50 (79 escenas) | Legacy Real mAP@0.50 (18 escenas) | Falsos positivos en vacío (de 24, ≥0,45 / ≥0,30) |
|---|---|---:|---:|---:|---:|---:|
| `kd-gym-tiny-640` (fine-tuned) | Apache-2.0 | 5,03 M | 5,74 / 8,14 ms | 27,85 % | 31,51 % | 0 / 0 |
| `YOLOv8s-OIV7` (zero-shot, 3/8 clases) | AGPL-3.0 | 11,37 M | 6,13 / 7,51 ms | 11,33 % | 4,93 % | 0 / 0 |
| `OWLv2-base` (zero-shot teacher, 960 px) | Apache-2.0 | 154,97 M | 108,03 / 151,92 ms | 29,48 % | 52,14 % | 0 / 18 |

Métricas adicionales del model-index:

| Dataset | mAP@0.50 | mAP@0.50:0.95 | Falsos positivos en vacío (conf ≥ 0,30) |
|---|---:|---:|---:|
| Locked Real-Gym v2 Holdout (79 escenas, 371 cajas, 19 negativas) | 27,85 | 13,55 | 0 de 19 |
| Locked Legacy Real-Gym Holdout (18 escenas, 31 cajas, 5 negativas) | 31,51 | 21,13 | 0 de 5 |
| Procedural Blender 5.2 Cycles Holdout (397 escenas, 1490 cajas, 67 negativas) | 91,25 | 72,64 | 0 de 67 |

Rendimiento adicional en Apple Silicon Core ML (M4 de escritorio, FP32, `ComputeUnit.ALL`): latencia mediana de 7,59 ms, p95 de 7,72 ms y error máximo de paridad de 6,50e-6 frente a PyTorch FP32. En las 3 clases que YOLOv8s-OIV7 cubre (`dumbbell`, `bench`, `pull_up_bar`), KineDet obtiene 45,38 % frente a 30,22 % (1,50×). La propia model card advierte de que los baselines se evaluaron en modo zero-shot y que la comparativa responde a "qué se puede desplegar hoy con este tamaño y licencia", no a qué arquitectura es mejor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 5,03 M de parámetros y 20,18 MB de pesos ONNX FP32, el modelo cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM.
- GPU de escritorio: RTX 3080 medida en 5,74 ms de inferencia de modelo y 8,14 ms de pipeline completo en FP32.
- Apple Silicon: M4 de escritorio con Core ML a 7,59 ms de mediana (p95 7,72 ms). La model card indica que la latencia en NPU de teléfono debe medirse en el dispositivo objetivo.
- GPU consumer: sí, cualquier RTX moderna; el tamaño de 20 MB permite ejecutarlo incluso en CPU o en dispositivos móviles ARM.
- Opciones de despliegue: ONNX Runtime (script `infer_onnx.py` incluido), Core ML en Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no son aplicables a un detector de visión.
- Throughput y latencia: 5,74 ms de modelo en RTX 3080 FP32 (aproximadamente 174 FPS teóricos de modelo) y 7,59 ms en M4; no se publican cifras de throughput en CPU ni en móvil.

## Comparativa con modelos similares

| Modelo | Params | Licencia | Contexto / entrada | Rendimiento en el dominio | Disponibilidad |
|---|---:|---|---|---|---|
| `kd-gym-tiny-640` | 5,03 M | Apache-2.0 | 640 px | 27,85 % mAP@0.50 real v2; 91,25 % sintético | Hugging Face (`bubba-fit/kinedet`), ONNX + Core ML |
| `YOLOv8s-OIV7` | 11,37 M | AGPL-3.0 | no disponible | 11,33 % mAP@0.50 real v2 (zero-shot, 3/8 clases) | Ultralytics |
| `OWLv2-base` | 154,97 M | Apache-2.0 | 960 px | 29,48 % mAP@0.50 real v2; 52,14 % legacy | Hugging Face, pesos abiertos |

KineDet es entre 7 y 30 veces más pequeño que las alternativas y entre 14 y 19 veces más rápido en RTX 3080 que OWLv2-base, a costa de un mAP real inferior al de OWLv2-base y de una licencia permisiva que YOLOv8s-OIV7 no ofrece.

## Limitaciones y advertencias

- Brecha de dominio: el mAP@0.50 cae de 91,25 % en datos sintéticos a 27,85 % en el holdout real v2, lo que indica que el modelo generaliza mucho peor a imágenes reales de gimnasio de lo que sugieren los datos sintéticos.
- Solo 8 clases de equipamiento; no se enumeran todas en la información disponible, y la model card cita `dumbbell`, `bench` y `pull_up_bar` como las clases más fiables.
- Los resultados de benchmarks están marcados como `verified: false` en el model-index; son cifras declaradas por el autor y no verificadas de forma independiente.
- Los holdouts reales son privados y pequeños (79 escenas y 18 escenas), por lo que las métricas tienen alta varianza.
- No soporta tareas de lenguaje, razonamiento ni generación; es exclusivamente un detector de objetos.
- Riesgo de falsos negativos en condiciones de iluminación, oclusión o ángulos no representados en el entrenamiento; no se documentan análisis de sesgo.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los términos de los datasets de entrenamiento (Blender Cycles es sintético, pero los datos reales privados no se detallan).
- El script de inferencia depende de ONNX Runtime y OpenCV; no se documentan versiones mínimas ni plataformas soportadas más allá de las pruebas en RTX 3080 y Apple M4.

## Enlaces

- Hugging Face: https://huggingface.co/bubba-fit/kinedet
- Repositorio GitHub (scripts de entrenamiento, evaluación y exportación móvil): https://github.com/bubba-fit/kinedet
- BENCHMARK.md: https://huggingface.co/bubba-fit/kinedet/blob/main/BENCHMARK.md
- benchmark_results.json: https://huggingface.co/bubba-fit/kinedet/blob/main/benchmark_results.json
- apple_m4_coreml.json: https://huggingface.co/bubba-fit/kinedet/blob/main/apple_m4_coreml.json
- SHA256SUMS: https://huggingface.co/bubba-fit/kinedet/blob/main/SHA256SUMS
- Script de inferencia: https://huggingface.co/bubba-fit/kinedet/blob/main/infer_onnx.py
- Pesos ONNX: https://huggingface.co/bubba-fit/kinedet/blob/main/kd-gym-tiny-640.onnx
