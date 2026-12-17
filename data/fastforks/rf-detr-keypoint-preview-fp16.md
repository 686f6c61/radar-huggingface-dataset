# fastforks/rf-detr-keypoint-preview-fp16

## Resumen

`fastforks/rf-detr-keypoint-preview-fp16` es una conversión a FP16 de los pesos del modelo RF-DETR Keypoint Preview de Roboflow, orientado a detección de objetos con estimación de puntos clave (keypoints). No es un modelo de lenguaje, sino un modelo de visión por computador basado en la familia RF-DETR (Real-time Detection Transformer). El artefacto lo publica el usuario fastforks como copia optimizada para inferencia en CUDA con precisión reducida.

La conversión extrae los 740 tensores del checkpoint original `rf-detr-keypoint-preview-xlarge.pth` (163,70 MB) y transforma los pesos seleccionados a FP16, reduciendo el tamaño del fichero plano de 163,50 MB a 83,87 MB. No se ha realizado reentrenamiento: se trata de una transformación de formato y precisión. Algunos valores permanecen en FP32 para preservar los resultados de inferencia.

Su relevancia radica en que permite ejecutar el modelo con menor huella de memoria en GPUs modernas manteniendo salidas idénticas al checkpoint original, según la validación del autor en una NVIDIA RTX 5060 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-time Detection Transformer) para deteccion con keypoints |
| Parametros totales | no disponible (740 tensores en el checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 (algunos tensores permanecen en FP32) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero plano `rf-detr-keypoint-preview-fp16.safetensors`) |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos basado en arquitectura transformer (DETR, Detection Transformer) desarrollado por Roboflow. La variante "keypoint preview" añade la predicción de puntos clave sobre los objetos detectados, lo que la hace adecuada para tareas como pose estimation o localización de partes de objetos. La arquitectura concreta de la variante xlarge no se detalla en la información disponible.

El artefacto publicado no incluye entrenamiento adicional. El proceso consiste en: extracción de los 740 tensores del checkpoint original mediante un conversor fijado a un commit concreto del repositorio `kleinicke/fastforks`, verificación de SHA-256 del checkpoint fuente, y conversión selectiva a FP16 con `convert_fp16.py`. El SHA-256 esperado del fichero resultante es `5dd0ac507dfbacbbb348f6d29903efa60de511d0f4daa963327db0cf023a1dd1`. Los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Detección de objetos en imágenes mediante arquitectura transformer (DETR).
- Estimación de puntos clave (keypoints) sobre objetos detectados, capacidad propia de la variante "keypoint preview".
- Inferencia en precisión FP16 con resultados materializados idénticos al checkpoint original según la validación del autor.
- Dos modos de ejecución CUDA FP16 validados: `portable` y `kernels`, ambos con 690 tensores materializados y 1 llamada de referencia.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un modelo de visión.
- No se documentan capacidades de visión-lenguaje (VLM), audio ni thinking mode.

## Casos de uso

- Detección de objetos con localización de partes: el modelo permite identificar objetos en una imagen y predecir puntos clave sobre ellos, útil en inspección visual industrial donde se requiere localizar componentes concretos de una pieza.
- Estimación de pose en imágenes: la variante keypoint permite predecir articulaciones o puntos de referencia sobre sujetos detectados, aplicable en análisis de movimiento o ergonomía.
- Despliegue en GPUs con memoria limitada: al reducir el checkpoint de 163,50 MB a 83,87 MB en FP16, el modelo cabe con mayor holgura en GPUs consumer como la RTX 5060 Ti validada por el autor.
- Integración en pipelines de visión en producción: el formato safetensors plano y la licencia Apache 2.0 facilitan su inclusión en sistemas de inferencia CUDA existentes sin necesidad de reentrenamiento.
- Prototipado rápido de aplicaciones de detección con keypoints: al ser una conversión directa del checkpoint oficial de Roboflow, sirve como punto de partida para evaluar RF-DETR Keypoint Preview antes de adoptar los pesos en precisión completa.
- Validación reproducible de conversiones: el flujo documentado con SHA-256 verificado y scripts fijados a un commit permite auditar la integridad del artefacto en entornos de CI/CD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es de equivalencia funcional: en una NVIDIA RTX 5060 Ti, los modos CUDA FP16 `portable` y `kernels` produjeron tensores materializados y salidas de referencia idénticos usando los ficheros original y convertido.

| Modo | Tensores | Llamadas de referencia |
|---|---:|---:|
| portable | 690 | 1 |
| kernels | 690 | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint plano ocupa 83,87 MB en FP16, por lo que la huella de pesos es reducida y el consumo dominante vendrá de las activaciones y del tamaño de imagen de entrada.
- GPU recomendadas: NVIDIA RTX 5060 Ti (validada por el autor en modo CUDA FP16). No se documentan otras GPU.
- Cabe en GPU consumer: sí, al menos en RTX 5060 Ti según la validación reportada.
- Opciones de despliegue: FastForks (librería `fastforks`), con selección automática de esta copia en una descarga CUDA FP16 nueva. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/rf-detr-keypoint-preview-fp16 | no disponible (740 tensores) | no aplica | Equivalente al checkpoint original en FP16 (validado en RTX 5060 Ti) | Apache 2.0 | Hugging Face (fastforks) |
| rf-detr-keypoint-preview-xlarge (original Roboflow) | no disponible | no aplica | Referencia de precisión completa | Apache 2.0 (según model card) | repo.roboflow.com |
| Otros detectores DETR de Roboflow | no disponible | no aplica | no disponible | Términos variables según modelo | GitHub roboflow/rf-detr |

La comparativa se limita al checkpoint original del que deriva este artefacto, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: no se ha reentrenado y su comportamiento depende íntegramente del checkpoint original de Roboflow.
- Algunos tensores permanecen en FP32 para preservar resultados; no es una cuantización FP16 completa.
- La validación de equivalencia se realizó únicamente en una NVIDIA RTX 5060 Ti y en modos CUDA FP16; no hay garantía documentada en otras GPU o backends.
- La licencia Apache 2.0 aplica a este artefacto y a los scripts de conversión, pero la model card advierte de que otros modelos de Roboflow pueden tener términos distintos; conviene revisar LICENSE y NOTICE del repositorio.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma porque el modelo no es lingüístico; no obstante, no hay información sobre sesgos en la detección de objetos ni sobre clases o dominios cubiertos.
- El pipeline de Hugging Face no está disponible, lo que puede dificultar el uso con herramientas estándar que dependan de esa metainformación.
- Es un artefacto "preview": la propia denominación del checkpoint original indica que puede no ser una versión estable para producción.
- Requiere una versión de FastForks que liste este fichero en la model card; no se garantiza compatibilidad con versiones antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/rf-detr-keypoint-preview-fp16
- Checkpoint original: https://repo.roboflow.com/rfdetr/rf-detr-keypoint-preview-xlarge.pth
- Repositorio RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
- Índice de pesos de RF-DETR: https://raw.githubusercontent.com/roboflow/rf-detr/5b22dfc0940697ce1abdfa681a5f7392b3eddbfb/src/rfdetr/assets/model_weights.py
- Licencia original de RF-DETR: https://raw.githubusercontent.com/roboflow/rf-detr/2549a022d5f4eb60388379d60a5e425c309678d4/LICENSE
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Conversor fijado: https://github.com/kleinicke/fastforks/blob/47dd4043046cfa45de29d74bea052a6264776a14/tools/flatten_checkpoint.py
