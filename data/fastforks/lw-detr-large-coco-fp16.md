# fastforks/lw-detr-large-coco-fp16

## Resumen

`lw-detr-large-coco-fp16` es una conversión a FP16 del checkpoint LW-DETR Large entrenado durante 60 épocas sobre COCO, originalmente publicado por AnnaZhang y desarrollado por el equipo Atten4Vis (Chen et al.). LW-DETR (Lightweight DETR) es un detector de objetos de la familia DETR que combina un backbone ligero con un encoder Transformer y un decoder de queries aprendidas, pensado para obtener precisión competitiva con menor coste computacional que los DETR clásicos.

El modelo no ha sido reentrenado: FastForks ha convertido los pesos del checkpoint original `AnnaZhang/lwdetr_large_60e_coco` a FP16 manteniendo en FP32 los vectores y tensores sensibles a la precisión. El resultado reduce el tamaño del fichero de pesos de 187,41 MB a 118,33 MB, lo que facilita la descarga y el almacenamiento en despliegues CUDA FP16.

Su relevancia es práctica: ofrece una versión ligera y de licencia Apache-2.0 de un detector DETR moderno, validada contra el checkpoint original (mismos tensores materializados y salidas de referencia idénticas en RTX 5060 Ti), lista para integrarse en pipelines de detección de objetos en imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LW-DETR (Lightweight DETR): backbone + encoder Transformer + decoder DETR con queries |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (pesos convertidos); FP32 para vectores y tensores sensibles a precisión |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16, 118,33 MB) |

## Arquitectura y entrenamiento

LW-DETR es un detector de objetos end-to-end basado en la familia DETR: un backbone de extracción de características alimenta un encoder Transformer y un decoder que predice conjuntos de cajas y clases mediante queries aprendidas, sin necesidad de NMS posterior. La variante "large" corresponde a un backbone de mayor capacidad dentro de la familia LW-DETR, entrenada durante 60 épocas sobre COCO.

El entrenamiento original utilizó los datasets COCO y Objects365, según indica la model card. Esta versión concreta es una conversión de precisión sin reentrenamiento: FastForks transformó el checkpoint `model.safetensors` original a FP16 conservando en FP32 los vectores y tensores seleccionados por su sensibilidad a la precisión (por ejemplo, `model.backbone.projector.`). La conversión está validada: en una NVIDIA RTX 5060 Ti, los modos `portable` (478 tensores, 1 llamada de referencia) y `kernels` (478 tensores, 2 llamadas de referencia) produjeron tensores materializados y salidas de referencia idénticos al cargar el checkpoint fuente y el convertido para inferencia CUDA FP16.

## Capacidades

- Detección de objetos en imagen (predicción de cajas delimitadoras y clases) sobre las 80 categorías de COCO.
- Inferencia end-to-end sin post-procesado NMS, propia de la arquitectura DETR.
- Ejecución en CUDA FP16 con precisión equivalente al checkpoint original según la validación del autor.
- Compatibilidad con el ecosistema FastForks (librería `fastforks`), que descarga automáticamente esta copia FP16 en modo CUDA FP16.
- No dispone de capacidades de generación de texto, tool calling, agentes, razonamiento multilingüe ni visión-lenguaje: es exclusivamente un detector de objetos.

## Casos de uso

- Detección de objetos en pipelines de visión por computador: el modelo predice cajas y clases COCO directamente, lo que permite integrarlo como etapa de detección en sistemas de análisis de imagen sin necesidad de NMS.
- Procesamiento en dispositivos con VRAM limitada: al ocupar 118,33 MB en FP16, cabe holgadamente en GPUs consumer como la RTX 5060 Ti empleada en la validación, lo que facilita prototipado local.
- Sistemas de conteo y localización de objetos: al detectar las 80 clases de COCO, sirve para tareas de inventario visual, conteo de personas o vehículos en imágenes fijas.
- Preprocesado para pipelines de reconocimiento: las cajas detectadas pueden recortar regiones de interés que alimenten modelos posteriores de clasificación, OCR o segmentación.
- Evaluación y reproducción de investigación: al incluir el script de conversión y los hashes SHA-256, permite reproducir exactamente la conversión FP16 para experimentos comparativos de precisión.
- Despliegue en entornos de almacenamiento restringido: la reducción de 187,41 MB a 118,33 MB facilita distribuir el checkpoint en contenedores o edge devices con cuotas de disco ajustadas.
- Integración en aplicaciones de análisis de imágenes con licencia permisiva: la licencia Apache-2.0 permite uso comercial sin restricciones copyleft, siempre que se respeten los avisos de LICENSE y NOTICE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es de equivalencia numérica: en una NVIDIA RTX 5060 Ti, los modos `portable` y `kernels` produjeron tensores materializados y salidas de referencia idénticos entre el checkpoint fuente y el convertido para inferencia CUDA FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 118,33 MB en FP16, por lo que el consumo de memoria es bajo y apto para GPUs consumer.
- GPU recomendadas: el autor validó la inferencia en una NVIDIA RTX 5060 Ti; no se especifican otras GPU.
- Cabe en GPU consumer: sí, según la validación en RTX 5060 Ti.
- Opciones de despliegue: librería `fastforks` (descarga automática de esta copia FP16 en CUDA FP16); el checkpoint original se distribuye para Transformers vía AnnaZhang. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/lw-detr-large-coco-fp16 | no disponible | no aplica (visión) | equivalencia numérica con el checkpoint fuente en CUDA FP16 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| AnnaZhang/lwdetr_large_60e_coco | no disponible | no aplica (visión) | checkpoint fuente de referencia | no disponible en la información | Hugging Face |
| xbsu/LW-DETR (pesos originales de Atten4Vis) | no disponible | no aplica (visión) | pesos originales publicados por los autores | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de parámetros para establecer una comparativa cuantitativa con otras variantes de DETR.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo reentrenado: cualquier limitación del checkpoint original `AnnaZhang/lwdetr_large_60e_coco` se hereda.
- La cuantización a FP16 puede introducir diferencias numéricas en tensores no protegidos; para precisión completa debe usarse el checkpoint original.
- Entrenado con COCO y Objects365: la licencia de los pesos no otorga derechos sobre los datasets, y no se incluyen imágenes ni anotaciones de entrenamiento.
- Solo detecta las clases de COCO; no cubre categorías fuera de ese conjunto.
- No es un modelo de lenguaje: no soporta generación de texto, agentes, tool calling ni capacidades multilingües.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la detección puede producir falsos positivos o cajas imprecisas en escenarios fuera de distribución.
- Restricciones de licencia: Apache-2.0 permite uso comercial; deben conservarse LICENSE y NOTICE.
- El repositorio registra 0 descargas y 0 likes, y la librería `fastforks` es específica del autor de la conversión; la integración con otros frameworks no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/lw-detr-large-coco-fp16
- Modelo base: https://huggingface.co/AnnaZhang/lwdetr_large_60e_coco
- Checkpoint fuente (safetensors): https://huggingface.co/AnnaZhang/lwdetr_large_60e_coco/resolve/1a96e2659a637027892e987104556b8a7ec7aac9/model.safetensors
- Pesos originales de LW-DETR: https://huggingface.co/xbsu/LW-DETR/tree/449a4679fefcc3d8321fa4e4695cf8970c81cb18
- Repositorio LW-DETR (Atten4Vis): https://github.com/Atten4Vis/LW-DETR/tree/d5e6e6c4add2d24dafb965ced8b50163c50b9788
- Script de conversión FP16 de FastForks: https://github.com/kleinicke/fastforks/blob/687875142dbe1084af60cbc97b5eaf37354d4d9f/tools/convert_fp16.py
- Metadatos de conversión (config.json): https://huggingface.co/fastforks/lw-detr-large-coco-fp16/blob/main/config.json
