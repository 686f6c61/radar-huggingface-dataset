# fastforks/mm-grounding-dino-large-fp16

## Resumen

`fastforks/mm-grounding-dino-large-fp16` es una conversión a FP16 del checkpoint `openmmlab-community/mm_grounding_dino_large_all`, una implementación de MM-Grounding-DINO (familia Grounding DINO) distribuida para la librería Transformers por la comunidad OpenMMLab. Se trata de un modelo de detección de objetos de vocabulario abierto (open-set detection) que combina un backbone visual con un tower de texto para localizar objetos descritos mediante prompts en lenguaje natural, sin necesidad de reentrenamiento por clase.

La aportación de `fastforks` no es arquitectónica ni de entrenamiento, sino de empaquetado: convierte los pesos del checkpoint original de precisión completa a FP16 sin reentrenar, manteniendo en FP32 los vectores y determinados tensores sensibles a la precisión (text backbone, text projection y bbox embed). El resultado reduce el tamaño del checkpoint de 1376,36 MB a 910,53 MB, lo que facilita la descarga y el almacenamiento en despliegues de inferencia en GPU.

Es relevante ahora porque permite ejecutar un detector open-vocabulary de la familia Grounding DINO con menor huella de memoria y descarga, con validación de equivalencia numérica frente al checkpoint original en inferencia CUDA FP16 sobre una NVIDIA RTX 5060 Ti. La licencia es Apache-2.0, aunque los datos de entrenamiento originales tienen términos separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MM-Grounding-DINO (detector open-set: backbone visual + text tower + fusion multimodal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (tensores sensibles en FP32); checkpoint original en precision completa |
| Idiomas soportados | no disponible (prompts de texto; el modelo base no declara lista de idiomas) |
| Licencia | Apache-2.0 (datos de entrenamiento con terminos separados) |
| Formato de pesos | safetensors (`mm-grounding-dino-large-fp16.safetensors`, 910,53 MB) |

## Arquitectura y entrenamiento

MM-Grounding-DINO es un detector de objetos de vocabulario abierto de la familia Grounding DINO, mantenido en el ecosistema MMDetection de OpenMMLab. La arquitectura combina un backbone de imagen con un text tower que codifica las categorías como texto libre, y un módulo de fusión cruzada que alinea las representaciones visuales y textuales para producir cajas delimitadoras con puntuaciones de similitud texto-imagen. El checkpoint base es `openmmlab-community/mm_grounding_dino_large_all`, una variante "large" entrenada sobre el conjunto agregado `all` de la comunidad OpenMMLab.

Esta ficha corresponde a una conversión de precisión, no a un modelo reentrenado. El proceso, ejecutado con el conversor `convert_fp16.py` de FastForks, transforma los tensores a FP16 salvo los prefijos `model.text_backbone.`, `model.text_projection.` y `bbox_embed.`, que permanecen en FP32 para preservar la precisión del tower de texto y de la cabeza de regresión de cajas. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Detección de objetos de vocabulario abierto: localiza categorías descritas mediante prompts de texto libre, sin clasificador cerrado.
- Localización con cajas delimitadoras y puntuaciones de similitud texto-imagen.
- Grounding de frases: asociación de descripciones textuales con regiones de la imagen.
- Inferencia en CUDA FP16 validada contra el checkpoint original (equivalencia de tensores materializados y salidas de referencia).
- Soporte de dos modos de ejecución en la validación del autor: `portable` (1261 tensores) y `kernels` (1333 tensores).
- No se declara soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües explícitas.
- No es un modelo generativo de texto; no produce respuestas conversacionales.

## Casos de uso

- Detección de objetos con categorías definidas por el usuario: en un pipeline de visión por computador, se pasa una lista de prompts (por ejemplo, "casco", "chaleco reflectante", "persona") y el modelo devuelve cajas y puntuaciones, útil cuando el catálogo de clases cambia con frecuencia sin reentrenar.
- Análisis de imágenes industriales o de seguridad: localización de elementos concretos en inspección visual donde las clases no están fijadas de antemano, aprovechando la naturaleza open-set del detector.
- Etiquetado asistido y preanotación de datasets: generar cajas candidatas sobre imágenes nuevas para acelerar la revisión humana antes de entrenar un detector supervisado específico.
- Búsqueda visual por descripción textual: indexar regiones de imagen mediante prompts y recuperar imágenes que contengan el objeto descrito, en aplicaciones de catálogo o archivo.
- Robótica y percepción en entornos cambiantes: grounding de instrucciones en lenguaje natural a regiones de la escena para tareas de manipulación o navegación, donde las categorías objetivo se especifican en tiempo de ejecución.
- Despliegue con restricciones de memoria: la versión FP16 reduce la descarga de 1376,36 MB a 910,53 MB, adecuada para entornos con ancho de banda o almacenamiento limitados y para GPUs de consumo con inferencia CUDA FP16.
- Integración en pipelines de Transformers/MMDetection: al estar distribuido para Transformers por `openmmlab-community`, puede incorporarse a flujos existentes de la comunidad OpenMMLab con los ficheros complementarios que FastForks descarga por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es de equivalencia numérica entre el checkpoint original y el convertido en inferencia CUDA FP16 sobre una NVIDIA RTX 5060 Ti:

| Modo | Tensores | Llamadas de referencia | Resultado |
|---|---:|---:|---|
| portable | 1261 | 1 | Tensores materializados y salidas idénticos al checkpoint original |
| kernels | 1333 | 1 | Tensores materializados y salidas idénticos al checkpoint original |

No se proporcionan métricas de precisión (AP, mAP) ni comparativas de rendimiento frente a otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint FP16 ocupa 910,53 MB en disco, por lo que la huella en GPU es del orden de 1-2 GB sumando activaciones, según resolución de imagen.
- GPU recomendadas: no disponible; el autor valida en una NVIDIA RTX 5060 Ti con CUDA FP16.
- Cabe en GPU de consumo: sí, según la validación del autor en RTX 5060 Ti; no se detallan otros modelos.
- Opciones de despliegue: inferencia CUDA FP16 mediante la librería FastForks (modos `portable` y `kernels`); el modelo base está distribuido para Transformers por `openmmlab-community` y el proyecto reside en MMDetection. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparativas en la información proporcionada para establecer una comparativa cuantitativa con alternativas. Como referencia cualitativa de la misma categoría (detección open-vocabulary), el modelo base pertenece a la familia Grounding DINO y su variante MM-Grounding-DINO de OpenMMLab; no obstante, no se aportan parámetros, contexto ni rendimiento de esos modelos en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/mm-grounding-dino-large-fp16 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| openmmlab-community/mm_grounding_dino_large_all | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base) |
| Alternativas de detección open-vocabulary | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: hereda todas las limitaciones del checkpoint base `openmmlab-community/mm_grounding_dino_large_all`.
- La conversión a FP16 puede introducir diferencias numéricas fuera de los modos validados; el autor solo verifica equivalencia en CUDA FP16 sobre RTX 5060 Ti con una llamada de referencia por modo.
- Para precisión completa debe usarse el checkpoint original; esta versión no está pensada para ese fin.
- Los tensores `model.text_backbone.`, `model.text_projection.` y `bbox_embed.` permanecen en FP32, por lo que el ahorro de memoria es parcial.
- Los datos de entrenamiento originales tienen términos separados de la licencia Apache-2.0 del código y los pesos; no se redistribuyen imágenes ni anotaciones.
- No se declaran idiomas soportados para los prompts de texto; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación en detección open-set: el modelo puede producir cajas para prompts sin objeto presente, con puntuaciones de similitud que deben filtrarse mediante umbrales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; se recomienda verificar la integridad del fichero mediante el SHA-256 esperado (`39ca2c1a28d03f8fc14786540d90e5fc63480175767b416467df14f14210eb46`).
- Requiere una versión de FastForks que liste este fichero en la model card; una descarga CUDA FP16 nueva lo selecciona automáticamente, y los ficheros complementarios se obtienen por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/mm-grounding-dino-large-fp16
- Modelo base: https://huggingface.co/openmmlab-community/mm_grounding_dino_large_all
- Model card del modelo base: https://huggingface.co/openmmlab-community/mm_grounding_dino_large_all/blob/0445d0a0ae5f0fa6be689cf7243d4d0ef4ba7de0/README.md
- Checkpoint original (safetensors): https://huggingface.co/openmmlab-community/mm_grounding_dino_large_all/resolve/0445d0a0ae5f0fa6be689cf7243d4d0ef4ba7de0/model.safetensors
- Proyecto MMDetection (OpenMMLab): https://github.com/open-mmlab/mmdetection/tree/cfd5d3a985b0249de009b67d04f37263e11cdf3d
- Conversor FastForks `convert_fp16.py`: https://github.com/kleinicke/fastforks/blob/b4c50e7a3b2d0773a4b055c273dc20f98d2e35f8/tools/convert_fp16.py
- Metadatos de conversión (`config.json`): https://huggingface.co/fastforks/mm-grounding-dino-large-fp16/blob/main/config.json
