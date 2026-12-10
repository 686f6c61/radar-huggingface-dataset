# fastforks/dfine-m-coco-fp16

## Resumen

dfine-m-coco-fp16 es una conversión a float16 del modelo de detección de objetos D-FINE Medium entrenado sobre COCO, publicado por el usuario fastforks. No se trata de un modelo nuevo ni de un reentrenamiento: es el checkpoint original `ustc-community/dfine-medium-coco` (float32) al que se le han plegado las capas BatchNorm en las convoluciones o lineales precedentes y se ha convertido parcialmente a float16, sin reentrenar. El objetivo es reducir el peso del checkpoint (de 78,7 MB a 51,3 MB) manteniendo la salida bit a bit idéntica a la del modelo original en el runner de fastforks.

D-FINE es una familia de detectores de objetos basada en DETR con refinamiento iterativo de las cajas (Fine Distribution Refinement) y destilación de conocimiento, que compite con modelos como YOLOv8 o RT-DETR en la frontera precisión/latencia. Este repositorio concreto solo contiene los pesos convertidos; la librería de inferencia es fastforks, un runtime propio del mismo autor, no transformers ni torchvision.

La relevancia de esta ficha es acotada: es un artefacto de despliegue de un modelo de visión ya existente, útil para quien quiera servir D-FINE Medium en un entorno con fastforks y ahorrar memoria, pero no aporta capacidades nuevas ni datos de rendimiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (DETR con refinamiento de distribuciones y destilación), backbone convolucional |
| Parametros totales | no disponible (checkpoint de 51,3 MB en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float16 parcial (90 de 537 tensores en fp16; resto en float32); BatchNorm plegadas |
| Idiomas soportados | no aplica (detección de objetos sobre imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un único archivo `dfine-m-coco-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es D-FINE Medium, un detector de la familia DETR que incorpora un mecanismo de refinamiento iterativo de las distribuciones de las cajas (Fine Distribution Refinement) y utiliza destilación de conocimiento desde un modelo de mayor capacidad para acelerar la convergencia y mejorar la precisión. El backbone es convolucional (estilo CSP/RepVGG con etapas y bloques `csp_rep`), seguido de un encoder con FPN y PAN y un decoder Transformer de 4 capas con atención cruzada sobre las características del encoder. El entrenamiento original se realizó sobre el dataset COCO, pero esta ficha no dispone de detalles sobre número de tokens, composición exacta ni si hubo RLHF/DPO (no aplica a un detector).

La conversión de fastforks no reentrena nada. Aplica un plegado de 133 capas BatchNorm en la convolución o capa lineal precedente en float32 con la fórmula `w' = w * gamma / sqrt(var + eps)`, `b' = (b - mean) * gamma / sqrt(var + eps) + beta`, elimina los tensores BatchNorm del archivo y deja constancia de ellos en los metadatos `fastforks_folded_bn` y `fastforks_folded_from`. Después convierte selectivamente a float16 solo los tensores que no cambian de forma apreciable (90 de 537 tensores), dejando en float32 las estadísticas de normalización, embeddings de posición y token, tensores 0-d/1-d y cualquier matriz que float16 alteraría con error relativo > 1e-3 o magnitud > 65504. El script verifica que la salida en modo portable y kernels sea bit a bit idéntica a la del original antes de aceptar el plegado.

## Capacidades

- Detección de objetos genérica sobre imágenes en formato COCO (80 clases: personas, vehículos, animales, objetos cotidianos, etc.).
- Localización de cajas delimitadoras con refinamiento iterativo de distribuciones (D-FINE).
- Inferencia en float16 parcial con salida bit a bit idéntica al modelo original en el runtime fastforks.
- No soporta generación de texto, razonamiento, código, matemáticas, visión multimodal ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta capacidades multilingües (no procesa lenguaje).
- No incluye modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Detección de objetos en pipelines de visión por computador: el modelo identifica las 80 clases de COCO en imágenes estáticas, útil para anotación automática o preetiquetado de datasets.
- Moderación de contenido visual: detección de personas, vehículos u objetos sensibles en imágenes subidas por usuarios, con un checkpoint de 51 MB que se puede cargar en memoria con holgura.
- Análisis de imágenes en el borde (edge): el tamaño reducido del checkpoint permite desplegarlo en dispositivos con poca memoria o en contenedores ligeros, siempre que se use el runtime fastforks.
- Sistemas de videovigilancia o conteo: detección de personas y vehículos fotograma a fotograma, aprovechando la arquitectura DETR que evita NMS posterior.
- Automatización de inventario o control de calidad industrial: detección de objetos en imágenes de cámara fija, con la ventaja de que el modelo ya está entrenado sobre COCO y sirve como base para fine-tuning.
- Prototipado rápido de aplicaciones de visión: al ser un checkpoint pequeño y con licencia Apache-2.0, se puede integrar en demos o pruebas de concepto sin coste de licencia.
- Evaluación comparativa de runtimes: útil para medir el rendimiento de fastforks frente a PyTorch o ONNX Runtime con el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de mAP, latencia ni throughput para este checkpoint convertido, y la información proporcionada tampoco incluye los resultados del modelo base D-FINE Medium en COCO.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a unos pocos cientos de MB incluyendo activaciones, dado que el checkpoint pesa 51,3 MB y el modelo base es un detector Medium (no un LLM).
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 1-2 GB de VRAM; una RTX 4090, A100 o H100 es sobredimensionada para este modelo, que está pensado para despliegue ligero.
- Cabe en cualquier GPU de consumo (GTX 1650, RTX 3060, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el runtime propietario fastforks (librería `fastforks`, con modos portable y kernels). No se indica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni transformers, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dfine-m-coco-fp16 (este) | 51,3 MB (fp16 parcial) | no aplica | no disponible | Apache-2.0 | Hugging Face, runtime fastforks |
| ustc-community/dfine-medium-coco | 78,7 MB (fp32) | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| YOLOv8m (Ultralytics) | ~25,9 M parametros | no aplica | no disponible en esta ficha | AGPL-3.0 (o comercial) | Ultralytics / Hugging Face |
| RT-DETR (varios tamanos) | variable | no aplica | no disponible en esta ficha | Apache-2.0 (segun variante) | Hugging Face / PaddleDetection |

La comparativa es orientativa: no se dispone de métricas de mAP ni latencia para este checkpoint en la información proporcionada, por lo que no se puede afirmar cuál es mejor en precisión. La diferencia principal frente al original es el tamaño (51,3 MB frente a 78,7 MB) y la compatibilidad exclusiva con fastforks.

## Limitaciones y advertencias

- Solo detecta las 80 clases de COCO; cualquier otro objeto requerirá fine-tuning.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- El checkpoint está pensado exclusivamente para el runtime fastforks; no se garantiza que cargue en transformers, torchvision, ONNX Runtime u otros frameworks sin conversión adicional.
- La conversión a float16 es selectiva y verifica identidad bit a bit solo en el runner de fastforks; otros runtimes podrían obtener resultados ligeramente distintos.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí puede producir falsos positivos o cajas imprecisas en imágenes fuera de la distribución de COCO.
- Sesgos: heredados del dataset COCO (posible sesgo hacia ciertas categorías, contextos urbanos y objetos occidentales); la model card no documenta evaluaciones de sesgo.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y del runtime fastforks por separado.
- El autor de la conversión no está afiliado a los autores originales de D-FINE; no hay garantía de soporte ni mantenimiento.
- No se documentan limitaciones de idioma porque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dfine-m-coco-fp16
- Modelo base: https://huggingface.co/ustc-community/dfine-medium-coco
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Script de plegado BatchNorm (referencia en la model card): `fastforks.shared.bn_fold.fold_conv_bn`
