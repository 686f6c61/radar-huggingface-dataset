# fastforks/dfine-x-coco-fp16

## Resumen

`fastforks/dfine-x-coco-fp16` es una conversión a float16 del modelo de detección de objetos D-FINE-XLarge entrenado sobre COCO, desarrollado originalmente por el grupo USTC (ustc-community). No se trata de un modelo nuevo ni de un reentrenamiento: es un artefacto de pesos optimizado por el proyecto fastforks que pliega las capas BatchNorm en las convoluciones o capas lineales precedentes y convierte a float16 únicamente los tensores que no alteran la salida del modelo. El resultado reduce el tamaño del fichero de 251,6 MB a 182,9 MB manteniendo, según el autor, resultados bit-idénticos en los tensores que el runner calcula.

El modelo base D-FINE (Dynamic FINE-grained) es un detector de objetos de la familia DETR que emplea un decodificador con refinamiento iterativo de las cajas y una formulación de distribución de probabilidad para la regresión de coordenadas. La variante XLarge es la de mayor capacidad de la familia y está entrenada sobre el dataset COCO, por lo que detecta las 80 clases estándar de COCO.

La relevancia de esta ficha es acotada: se trata de un peso cuantizado para inferencia en producción con menor huella de memoria, útil para despliegues en GPU con VRAM limitada o para pipelines de detección donde el ahorro de ~27 % en tamaño de pesos importa. No aporta capacidades nuevas respecto al modelo base y no está pensado para generación de texto ni para tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector DETR con decodificador de refinamiento iterativo y regresión por distribución); backbone encoder multi-escala con FPN/PAN |
| Parametros totales | no disponible (el repo ocupa 0,2 GB; el fichero de pesos son 182,9 MB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float16 (114 de 707 tensores flotantes convertidos; el resto permanece en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`dfine-x-coco-fp16.safetensors`, 182.855.056 bytes) |

## Arquitectura y entrenamiento

El modelo base es D-FINE-XLarge, un detector de la familia DETR. La arquitectura combina un backbone convolucional multi-escala (con etapas `stages.0` a `stages.3` y módulos de agregación por bloque) con un encoder que fusiona características mediante bloques FPN y PAN, y un decodificador transformer de 6 capas (`model.decoder.layers.0` a `layers.5`) con atención cruzada hacia el encoder. D-FINE introduce un mecanismo de refinamiento iterativo de las cajas y una regresión de coordenadas formulada como distribución de probabilidad, lo que mejora la localización fina respecto a DETR clásico. Está entrenado sobre COCO para las 80 clases estándar.

La conversión de fastforks no reentrena ni modifica la arquitectura: pliega 222 capas BatchNorm en la convolución o capa lineal precedente en float32 con la fórmula `w' = w * gamma / sqrt(var + eps)`, `b' = (b - mean) * gamma / sqrt(var + eps) + beta`, y elimina los tensores BatchNorm del fichero (quedan registrados en los metadatos `fastforks_folded_bn`). Después convierte a float16 solo los tensores que no cambian la salida de forma apreciable: se mantienen en float32 las estadísticas de normalización, embeddings de posición/token, tensores 0-d/1-d, matrices con valores fuera de rango fp16 (|x| > 65504) o error relativo > 1e-3, y todos los tensores bajo las rutas del backbone y del encoder que el runner calcula en float32. El script `tools/fp16_autokeep.py` verifica que cada plegado deja los tensores bit-idénticos y conserva la copia más pequeña entre la plegada y la sin plegar.

## Capacidades

- Detección de objetos en imágenes sobre las 80 clases de COCO (persona, vehículo, animal, utensilio, comida, etc.).
- Localización precisa de cajas delimitadoras mediante refinamiento iterativo del decodificador.
- Inferencia en float16 con menor huella de memoria que el modelo original en float32.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión-lenguaje, audio ni otras capacidades multimodales más allá de la detección visual.

## Casos de uso

- Detección de objetos en tiempo real en pipelines de vídeo: el modelo procesa fotogramas y devuelve cajas y clases COCO; el fp16 reduce el ancho de banda de memoria y permite mayor throughput en GPUs con VRAM ajustada.
- Moderación de contenido visual: detección de personas, armas u objetos sensibles en imágenes subidas por usuarios, aprovechando las clases COCO y la licencia Apache-2.0 para uso comercial.
- Análisis de imágenes en aplicaciones móviles o edge: los 182,9 MB de pesos fp16 permiten empaquetar el modelo en dispositivos con almacenamiento limitado, aunque la compatibilidad con runtimes edge depende del soporte de la arquitectura D-FINE.
- Automatización de inventario y logística: conteo y localización de objetos (cajas, vehículos, productos) en imágenes de almacén o cámaras de seguridad.
- Preetiquetado para anotación de datasets: generar cajas candidatas sobre imágenes nuevas para que anotadores humanos las revisen, acelerando la creación de datasets propietarios.
- Investigación en visión por computador: servir como baseline D-FINE-XLarge en fp16 para experimentos de detección con menor coste de memoria, comparando contra la versión float32 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de mAP, latencia ni throughput; solo documenta el proceso de conversión y los tamaños de fichero (182,9 MB fp16 frente a 251,6 MB float32 original).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 182,9 MB, por lo que la VRAM necesaria para los pesos es de al menos ~0,2 GB, más activaciones y buffers de inferencia (no cuantificados en la información disponible).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de pesos, cualquier GPU con ≥2 GB de VRAM debería poder cargar los pesos, aunque el rendimiento depende de la implementación del runner.
- Cabe en GPU de consumo: sí, por tamaño de pesos (182,9 MB) cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) dispone de VRAM suficiente; la compatibilidad real depende del soporte del runtime fastforks y de la arquitectura D-FINE.
- Opciones de despliegue: el modelo se distribuye para el runner `fastforks` (librería `fastforks`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos). La conversión se generó con CUDA y el script `tools/fp16_autokeep.py` de fastforks.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/dfine-x-coco-fp16 | no disponible (182,9 MB fp16) | no aplica | Detección COCO | Apache-2.0 | Hugging Face |
| ustc-community/dfine-xlarge-coco (base) | no disponible (251,6 MB fp32) | no aplica | Detección COCO | Apache-2.0 | Hugging Face |
| D-FINE variantes S/M/L | no disponible | no aplica | Detección COCO | Apache-2.0 | Hugging Face (ustc-community) |

No se dispone de datos de rendimiento (mAP, latencia) para establecer una comparación cuantitativa con alternativas como RT-DETR o YOLO; la comparación se limita a tamaño de pesos, licencia y tarea.

## Limitaciones y advertencias

- Solo detecta las 80 clases de COCO; no reconoce clases fuera de ese vocabulario sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La conversión a fp16 mantiene en float32 los tensores sensibles, pero no se han publicado métricas que confirmen la equivalencia de precisión (mAP) frente al modelo original; el autor solo afirma equivalencia bit-idéntica en los tensores que el runner calcula.
- El modelo depende del runner `fastforks`; no se documenta compatibilidad con otros frameworks de inferencia (PyTorch nativo, ONNX, TensorRT).
- Riesgo de sesgos heredados del dataset COCO (posibles sesgos de representación en personas y contextos).
- Riesgo de falsos positivos y negativos en escenas con oclusión, objetos pequeños o condiciones de iluminación adversas, inherente a los detectores COCO.
- Licencia Apache-2.0 permite uso comercial, pero el autor de la conversión (fastforks) no está afiliado a los autores originales; conviene citar ambos.
- No hay información sobre idiomas ni sobre rendimiento multilingüe porque no aplica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/dfine-x-coco-fp16
- Modelo base: https://huggingface.co/ustc-community/dfine-xlarge-coco
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
