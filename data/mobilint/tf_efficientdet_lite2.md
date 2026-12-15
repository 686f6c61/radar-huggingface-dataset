# mobilint/tf_efficientdet_lite2

## Resumen

`mobilint/tf_efficientdet_lite2` es una exportación del detector de objetos EfficientDet-Lite2 de TensorFlow, convertida al formato propietario MXQv7 de Mobilint y validada mediante su proceso de "release check". El modelo original proviene del repositorio `rwightman/efficientdet-pytorch` y se distribuye bajo licencia Apache 2.0. No es un modelo de lenguaje, sino un detector de objetos de tipo one-stage basado en la familia EfficientDet, diseñado para ser ligero y eficiente en inferencia.

La relevancia de esta ficha radica en que el artefacto publicado no contiene pesos en safetensors ni GGUF, sino un fichero MXQ de 12.149.609 bytes (aproximadamente 11,6 MiB) destinado al runtime de Mobilint (`aries-rb`), con soporte declarado para los modos de ejecución `single`, `multi`, `global4` y `global8`. El rendimiento reportado en el release check 1.5.1 sobre COCO val2017 (5000 muestras) es de mAP@[0.50:0.95] = 0.35499, con una retención del 98,92 % respecto al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-Lite2 (detector one-stage con feature pyramid network y compound scaling) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en formato MXQv7 propietario) |
| Idiomas soportados | no disponible (no aplica; salida de detección de objetos) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (fichero MXQ, 12.149.609 bytes); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

EfficientDet-Lite2 es un detector de objetos de una sola etapa que emplea un backbone EfficientNet-Lite2 y una feature pyramid network (BiFPN) con fusión ponderada de características. La familia EfficientDet-Lite está optimizada para dispositivos con recursos limitados mediante compound scaling, que escala de forma conjunta profundidad, anchura y resolución de entrada. El modelo original fue entrenado sobre el dataset COCO y publicado en el ecosistema de `efficientdet-pytorch`.

La versión aquí publicada no es un reentrenamiento, sino una compilación del modelo a MXQv7 mediante la toolchain de Mobilint (hash `2ce0bc8a4676`) y verificada en el release check 1.5.1 (run `20261205T101854Z-f44c1d7f`). El fichero incluye metadatos de evaluación con hashes SHA-256 del conjunto de anotaciones y de la lista de muestras, lo que permite reproducibilidad de la medición. No se documenta en la información disponible el número de tokens, la composición exacta del dataset de entrenamiento ni si hubo etapas de ajuste adicionales; estos datos deben consultarse en el repositorio original de `efficientdet-pytorch`.

## Capacidades

- Detección de objetos en imágenes con cajas delimitadoras (bounding boxes) y clases COCO.
- Inferencia en cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de compilación y paralelización en el runtime `aries-rb`.
- Evaluación reproducible mediante protocolo `coco/coco-bbox-map@1` sobre `coco/val2017/all` con 5000 muestras.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No dispone de tool calling, function calling ni capacidades de agentes.
- No es multilingüe en sentido lingüístico: su salida son etiquetas de clase COCO en inglés.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Detección de objetos en dispositivos edge con acelerador Mobilint: el modelo se ejecuta en el runtime `aries-rb` con los modos `single`, `multi`, `global4` o `global8`, lo que permite desplegar inferencia de detección en hardware específico de Mobilint con un artefacto ya compilado y verificado.
- Validación de pipelines de compilación: al incluir hashes SHA-256, run_id y toolchain_hash, el artefacto sirve como referencia para comprobar que una toolchain produce resultados equivalentes (retención del 98,92 % en mAP@[0.50:0.95]).
- Sistemas de videovigilancia o conteo de objetos: al ser un detector ligero, puede procesar fotogramas en tiempo real en entornos con presupuesto computacional reducido, siempre que el hardware objetivo sea compatible con MXQv7.
- Automatización de inventario o control de calidad visual: detección de clases COCO (personas, vehículos, objetos cotidianos) en imágenes capturadas por cámaras industriales.
- Módulo de preprocesado en pipelines de visión: usar las cajas detectadas como entrada para etapas posteriores de segmentación, seguimiento o clasificación.
- Benchmark de referencia para comparar exportaciones: el valor mAP@[0.50:0.95] = 0.35499 sobre COCO val2017 permite comparar variantes de compilación o cuantización del mismo modelo.
- Investigación en eficiencia de detectores: como punto de comparación frente a otros detectores ligeros (YOLO, SSD, EfficientDet estándar) en términos de precisión y tamaño de artefacto (11,6 MiB).

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Protocolo | Conjunto |
|---|---|---|---|---|
| COCO | mAP@[0.50:0.95] | 0.35499 | coco/coco-bbox-map@1 | coco/val2017/all (5000 muestras) |
| COCO | Retención mAP@[0.50:0.95] | 98,92 % | release check 1.5.1 | coco/val2017/all |

No se han publicado en la información disponible resultados adicionales (mAP@0.50, mAP@0.75, latencia, throughput) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del artefacto es de 12.149.609 bytes (aproximadamente 11,6 MiB), lo que sugiere un modelo muy ligero, pero no se especifica el consumo de memoria del runtime.
- GPU recomendadas: no disponible. El artefacto está orientado al runtime `aries-rb` de Mobilint, no a GPU convencionales; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 es propietario y no se indica que pueda ejecutarse en CUDA estándar.
- Opciones de despliegue: runtime `aries-rb` de Mobilint con soporte para los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un detector de objetos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tf_efficientdet_lite2 (este) | Detector de objetos | no disponible | no aplica | mAP@[0.50:0.95] = 0.35499 en COCO val2017 | Apache 2.0 | MXQv7 en Hugging Face (mobilint) |
| EfficientDet-Lite2 (original, TensorFlow) | Detector de objetos | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 | TensorFlow Hub / repositorio original |
| EfficientDet-D2 (estándar) | Detector de objetos | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 | Repositorio original |
| YOLOv8n / YOLOv8s | Detector de objetos | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 / comercial | Ultralytics |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; solo se conoce el valor de mAP@[0.50:0.95] de este artefacto concreto.

## Limitaciones y advertencias

- El artefacto está en formato MXQv7, propietario de Mobilint, y solo es ejecutable en el runtime `aries-rb`; no es directamente utilizable con PyTorch, ONNX Runtime, TensorFlow ni llama.cpp.
- No se distribuyen pesos en safetensors, GGUF ni ONNX, lo que limita la portabilidad y la inspección del modelo.
- El modelo está entrenado sobre COCO y, por tanto, su vocabulario de clases se limita a las 80 categorías de COCO; no detecta clases fuera de ese conjunto.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos propios de un detector con mAP@[0.50:0.95] de 0.35499, moderado para detección genérica.
- Sesgos conocidos: no disponibles en la información proporcionada; los detectores entrenados en COCO heredan sesgos de ese dataset (desbalance de clases, predominio de escenas cotidianas).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; debe revisarse el cumplimiento de la licencia del modelo original de `efficientdet-pytorch`.
- El repositorio en Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni de soporte comunitario.
- No se documenta el esquema de cuantización ni la precisión numérica del artefacto MXQv7, lo que impide estimar el impacto de la compilación sobre la precisión más allá de la retención reportada (98,92 %).
- La fecha de creación del repositorio (2026-12-15) y el run_id del release check (20261205) indican un artefacto muy reciente; conviene verificar la estabilidad de la toolchain asociada.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientdet_lite2
- Repositorio de referencia del modelo original: https://github.com/rwightman/efficientdet-pytorch
- Carpeta del artefacto en el repositorio de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/tf_efficientdet_lite2
