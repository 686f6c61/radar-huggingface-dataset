# fastforks/efficientformer-l7-snap-dist-in1k-fp16

## Resumen

`fastforks/efficientformer-l7-snap-dist-in1k-fp16` es una conversión a precisión reducida del checkpoint `timm/efficientformer_l7.snap_dist_in1k` de la librería `timm`. Se trata de un clasificador de imágenes EfficientFormer-L7 preentrenado en ImageNet-1k y distribuido en formato float16 mixto con las capas BatchNorm plegadas en las capas precedentes. Lo publica el proyecto fastforks (repositorio `kleinicke/fastforks`), que no está afiliado a los autores originales del modelo.

El valor del paquete está en el tamaño y en la preparación para inferencia: el checkpoint original en float32 ocupa 329,5 MB y esta versión 238,6 MB (-27,6 %), con 65 capas BatchNorm eliminadas del grafo y solo 61 de las 316 matrices en punto flotante convertidas a float16. El resto se mantiene en float32 para evitar pérdida apreciable de precisión.

Es relevante porque demuestra una práctica útil de cuantización selectiva: en lugar de convertir todo a float16 a ciegas, se conserva en float32 todo tensor que cambiaría de forma notable (valores absolutos superiores a 65504 o error relativo superior a 1e-3), incluidas estadísticas de normalización, embeddings y las proyecciones `mlp.fc2` y `token_mixer.proj` de las etapas superiores. El resultado es un archivo listo para CUDA en float16 con verificación byte a byte frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormer (vision transformer con ventanas reducidas y etapas conv), checkpoint `efficientformer_l7.snap_dist_in1k` |
| Parametros totales | no disponible (el checkpoint pesa 238,6 MB en float16 mixto; el original 329,5 MB en float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | float16 selectivo (61 de 316 tensores en float16; resto en float32); BatchNorm plegadas |
| Idiomas soportados | no disponible (clasificación de imágenes, sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es EfficientFormer-L7 de la librería `timm`, una red de visión híbrida que combina etapas tipo transformer con mecanismos de atención local en ventanas y reducción de tokens en el backbone, orientada a un equilibrio entre latencia y precisión en clasificación de imágenes. El checkpoint está entrenado en ImageNet-1k con la receta `snap_dist_in1k` de `timm`. No se dispone en la información proporcionada de detalles sobre número de tokens de imagen, composición del dataset más allá de ImageNet-1k, ni si se aplicó destilación o entrenamiento con distribución de modelos.

La conversión aplicada por fastforks no reentrena pesos: pliega 65 capas BatchNorm en la capa anterior en float32 (con la fórmula del runner de fastforks) y elimina sus tensores del archivo, registrando la lista de canales en la metadata `fastforks_folded_bn`. Después convierte a float16 solo los tensores seguros, manteniendo en float32 estadísticas de normalización, embeddings de posición y de token, tensores 0-d y 1-d, y las matrices con valores fuera de rango o error relativo superior a 1e-3, además de los prefijos `stages.*.mlp.fc2.` y `stages.3.*.token_mixer.proj.`. La conversión es determinista mediante `convert_fp16.py` y se verifica byte a byte en CUDA (RTX 5060 Ti, torch 2.14.1+cu130, fastforks 0.5.1).

## Capacidades

- Clasificación de imágenes (ImageNet-1k, 1000 clases) como tarea principal del checkpoint.
- Extracción de características visuales para modelos con cabecera: los tensores intermedios mantienen los nombres y formas originales de `timm`, por lo que sirve de backbone.
- Inferencia en precisión reducida con plegado de BatchNorm, sin necesidad de recalibrar.
- Uso directo con la librería fastforks en CUDA en float16, o con `torch` estándar mediante `load_state_dict` (que castea los tensores float16 al dtype del modelo).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en el borde o en entornos con memoria limitada: el checkpoint de 238,6 MB en float16 mixto reduce la huella frente al original y puede cargarse en GPUs pequeñas y en algunos aceleradores embebidos, apropiado para etiquetado rápido de imágenes.
- Preprocesado de pipelines de visión: usar el modelo como extractor de características o filtro previo (por ejemplo, descartar imágenes de baja calidad o categorizar lotes) antes de un modelo mayor, aprovechando el menor coste de memoria del float16.
- Servicio de clasificación de baja latencia en CPU/GPU: al no requerir retraining ni recalibración tras el plegado de BatchNorm, el archivo se despliega directamente en un servicio REST con `fastforks` o `torch`.
- Benchmarking comparativo de precisión float32 frente a float16: el diseño "autokeep" permite medir el impacto real de la precisión reducida en tareas de visión sin tocar la arquitectura.
- Integración en sistemas de indexación o moderación de contenido: para clasificar grandes volúmenes de imágenes en categorías de ImageNet y alimentar un sistema de búsqueda o filtrado.
- Base para fine-tuning posterior: aunque la conversión no se entrenó de nuevo, el checkpoint conserva los nombres y formas originales de `timm`, por lo que puede servir como punto de partida en tareas de clasificación personalizadas, teniendo en cuenta que el plegado de BatchNorm elimina las estadísticas de normalización en esa capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única verificación numérica publicada es la firma SHA-256 del checkpoint original (`c497103536ff7d140713aea3d5122100f791e74c3f4fa132e471848b160b3d68`, 329.495.568 bytes) y del archivo convertido (`4c0b76d62712b8f0e3e2bbdc8593376183e560a3696f9f39bcef6d5b3266f3ce`, 238.557.704 bytes), además de la comprobación de que `portable` y `kernels` producen tensores idénticos byte a byte en CUDA.

## Requisitos de hardware

- VRAM estimada: no disponible. El archivo pesa 238,6 MB, por lo que la carga del checkpoint cabe holgadamente en cualquier GPU con más de 0,5 GB libre; el consumo real de activaciones depende de la resolución de entrada, no especificada.
- GPU recomendadas: no hay recomendación oficial en la información. La verificación se hizo en una NVIDIA GeForce RTX 5060 Ti; por tamaño, cabe en GPUs consumer de gama media y baja (por ejemplo, serie RTX 30/40/50 con al menos 2-4 GB).
- Opciones de despliegue: `fastforks` (modo `portable` o `kernels` en CUDA con float16) y `torch` estándar mediante `load_state_dict`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al ser un modelo de visión y no de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| `fastforks/efficientformer-l7-snap-dist-in1k-fp16` | no disponible (238,6 MB en fp16 mixto) | imagen, resolución configurable en `timm` | sin benchmarks publicados | Apache-2.0 | safetensors |
| `timm/efficientformer_l7.snap_dist_in1k` (original) | no disponible (329,5 MB en fp32) | imagen | sin benchmarks en la información | Apache-2.0 | safetensors |
| Otras variantes EfficientFormer de `timm` (L1, L3) | no disponible | imagen | no disponibles | Apache-2.0 | safetensors |
| Modelos comparables de visión clasificatoria (ResNet/MobileNet de `timm`) | no disponible | imagen | no disponibles en la información | predominantemente Apache-2.0 en `timm` | safetensors |

## Limitaciones y advertencias

- El modelo es un clasificador de imágenes: no genera texto, no tiene ventana de contexto lingüística y no soporta tool calling ni agentes.
- No se han publicado métricas de precisión tras la conversión; el autor solo garantiza equivalencia tensorial con el original cargado en float16, no una evaluación de Top-1 sobre ImageNet-1k.
- El plegado de BatchNorm es correcto en inferencia, pero cualquier intento de reentrenar o de usar el checkpoint en modo de entrenamiento requerirá restaurar las capas originales (el repository no incluye una función de restauración documentada).
- Los tensores mantenidos en float32 deben cargarse en float32 según la metadata `fastforks_keep`; si se fuerza todo a float16 manualmente, se pierde la garantía de equivalencia.
- La licencia Apache-2.0 se justifica por la metadata del re-host de `timm`; el repositorio original no contiene archivo de licencia, tal como advierte la model card.
- Riesgo de alucinación no aplicable (modelo discriminativo), pero sí existen sesgos de clasificación heredados del entrenamiento en ImageNet-1k.
- La model card indica que fastforks 0.5.0 y anteriores fijan por commit una versión anterior de este repositorio y seguirán usándola; conviene revisar la versión instalada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/efficientformer-l7-snap-dist-in1k-fp16
- Modelo base: https://huggingface.co/timm/efficientformer_l7.snap_dist_in1k
- Commit base referenciado: https://huggingface.co/timm/efficientformer_l7.snap_dist_in1k/tree/f9689bcd000eaeaf0d80ce3c5c353494af2d661a
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Evidencia de licencia (timm, efficientformer_l1): https://huggingface.co/timm/efficientformer_l1.snap_dist_in1k
