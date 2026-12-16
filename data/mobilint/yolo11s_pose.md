# mobilint/YOLO11s_pose

## Resumen

YOLO11s_pose es una versión cuantizada y compilada del modelo de estimación de pose Ultralytics YOLO11 (variante "s", small), publicada por Mobilint para su plataforma de aceleración ARIES-RB. No es un modelo de lenguaje, sino un detector de puntos clave (keypoint detection) orientado a estimación de pose humana sobre imágenes, empaquetado en formato propietario MXQv7 para su despliegue en el hardware de Mobilint.

El modelo parte del checkpoint oficial de Ultralytics y ha sido recompilado y evaluado mediante el pipeline de "release check" de Mobilint (versión 1.5.1). Sobre el conjunto COCO val2017 (5000 muestras) alcanza un mAP@50-95 de 0,56998, con una retención del 98,47 % respecto al modelo original, lo que indica una pérdida mínima de precisión tras la cuantización.

Su relevancia es acotada: no está pensado para uso general en GPU convencionales, sino como artefacto de despliegue específico para el acelerador ARIES-RB de Mobilint, con modos de ejecución single, multi, global4 y global8. El repositorio de Hugging Face ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante small) para detección de keypoints, compilada a MXQv7 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | cuantización incluida en el formato MXQv7 (detalles no disponibles) |
| Idiomas soportados | no aplica (visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el modelo base Ultralytics/YOLO11 está en formato PyTorch/ONNX |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO11 en su variante "s" (small), una red convolucional de detección en una sola etapa adaptada a la tarea de estimación de pose mediante la predicción de mapas de calor de keypoints. Mobilint no entrena el modelo desde cero: toma el checkpoint oficial de Ultralytics/YOLO11, lo cuantiza y lo compila a su formato MXQv7 para ejecutarse sobre el acelerador ARIES-RB.

La información disponible no detalla el dataset de entrenamiento original (más allá de que la evaluación se realiza sobre COCO), ni el número de tokens o imágenes, ni si hubo ajuste fino posterior. La innovación técnica destacable es el propio proceso de compilación y cuantización de Mobilint, que preserva el 98,47 % del mAP@50-95 del modelo original según su protocolo de release check (protocolo coco/coco-keypoint-map@1, evaluación sobre coco/val2017/all).

## Capacidades

- Detección de puntos clave (keypoints) sobre imágenes, típicamente para estimación de pose humana.
- Salida compatible con el pipeline `keypoint-detection` de Hugging Face.
- Ejecución en cuatro modos de núcleo: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelización en el acelerador ARIES-RB.
- No soporta generación de texto, razonamiento, código, matemáticas ni capacidades multilingües: es un modelo exclusivamente de visión.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio.

## Casos de uso

- Análisis de pose en vídeo para aplicaciones de fitness o rehabilitación: el modelo detecta keypoints corporales por fotograma y permite calcular ángulos articulares y contar repeticiones en tiempo real sobre el acelerador ARIES-RB.
- Control de calidad ergonómico en entornos industriales: se usa para detectar posturas de riesgo de los operarios en cámaras fijas, aprovechando los modos `multi` y `global4`/`global8` para procesar varios flujos en paralelo.
- Animación y captura de movimiento de bajo coste: extracción de esqueletos 2D a partir de vídeo monocámara para alimentar rigs de personajes en pipelines de producción.
- Análisis deportivo automatizado: seguimiento de la postura de atletas en grabaciones para métricas de zancada, ángulo de lanzamiento o posición de brazos, con la ventaja de una latencia baja al ejecutarse compilado en hardware dedicado.
- Interacción humano-máquina sin contacto: reconocimiento de gestos y posturas para controlar interfaces en kioscos o paneles, usando los keypoints de manos y brazos que YOLO11-pose proporciona.
- Validación de modelos en el ecosistema Mobilint: el artefacto sirve como referencia reproducible (SHA-256 y run_id documentados) para verificar el correcto funcionamiento de la toolchain de compilación MXQv7 antes de desplegar modelos propios.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP@50-95 | 0,56998 | COCO val2017 (5000 muestras) | Release check 1.5.1, run `20261205T091500Z-e397baac`, toolchain `2ce0bc8a4676` |
| Retención de mAP@50-95 | 98,47 % | COCO val2017 | Respecto al modelo base Ultralytics/YOLO11 |

No se han publicado en la información disponible resultados adicionales (mAP@50, velocidad, latencia) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- El artefacto está compilado para el acelerador ARIES-RB de Mobilint; no se indica compatibilidad con GPU convencionales (NVIDIA, AMD) ni con CPU.
- VRAM estimada: no disponible. El tamaño del fichero MXQ es de 12.583.588 bytes (aproximadamente 12 MB), lo que sugiere un modelo muy ligero, pero no se especifica el consumo de memoria en el acelerador.
- GPU recomendadas: no aplica; el despliegue previsto es sobre ARIES-RB. No se indica si el modelo base Ultralytics/YOLO11 puede ejecutarse en RTX 4090, A100 o H100, aunque por su tamaño (variante "s") cabría en cualquier GPU consumer.
- Opciones de despliegue: la librería `mobilint` y la toolchain de Mobilint para el formato MXQv7. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11s_pose (Mobilint) | no disponible | no aplica | mAP@50-95 0,56998 en COCO val2017 | AGPL-3.0 | Hugging Face (mobilint/YOLO11s_pose) |
| Ultralytics/YOLO11 (base) | no disponible | no aplica | referencia del 98,47 % de retención | AGPL-3.0 | Hugging Face / GitHub Ultralytics |
| Otras variantes YOLO11-pose (n, m, l, x) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Ultralytics |

La comparativa se limita a la familia YOLO11 porque la información proporcionada no incluye datos de modelos alternativos de estimación de pose (por ejemplo, MediaPipe Pose o RTMPose).

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en producción que implique distribución o servicio en red obliga a liberar el código fuente derivado; es una restricción relevante para uso comercial cerrado.
- El modelo está compilado en formato propietario MXQv7 y depende de la librería `mobilint` y del hardware ARIES-RB; no es portable a otros entornos sin recompilación.
- No se documentan sesgos del modelo base ni el dominio de entrenamiento original; el rendimiento fuera de COCO (poses no humanas, condiciones de iluminación extremas, oclusiones severas) no está verificado.
- Riesgo de falsos positivos y keypoints mal localizados en escenas con múltiples personas solapadas o resoluciones bajas, inherente a los detectores de una etapa.
- El repositorio no registra descargas ni likes, y la fecha de creación es posterior a la de esta consulta (2026-12-16), lo que indica que el artefacto es muy reciente y carece de validación comunitaria.
- No hay información sobre el proceso exacto de cuantización (bits, calibración) ni sobre el impacto en precisión por tipo de keypoint.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO11s_pose
- Repositorio de artefactos Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLO11s_pose
- Código fuente Ultralytics: https://github.com/ultralytics/ultralytics
