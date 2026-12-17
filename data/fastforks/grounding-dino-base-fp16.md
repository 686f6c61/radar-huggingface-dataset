# fastforks/grounding-dino-base-fp16

## Resumen

`fastforks/grounding-dino-base-fp16` es una conversión a precisión FP16 del checkpoint `IDEA-Research/grounding-dino-base`, un modelo de detección de objetos abierta (open-set detection) basado en texto desarrollado originalmente por IDEA Research. El modelo permite localizar objetos mediante descripciones en lenguaje natural, sin necesidad de un vocabulario cerrado de clases predefinidas, lo que lo convierte en una herramienta versátil para tareas de grounding visual.

Esta variante concreta no introduce cambios de arquitectura ni reentrenamiento: se trata de una conversión de pesos realizada por el autor `fastforks` el 17 de diciembre de 2026, que reduce el tamaño del checkpoint de 933,40 MB a 688,41 MB manteniendo en FP32 los tensores sensibles a la precisión (vectores, text tower y proyección de texto). El modelo base es un transformer multimodal que combina un backbone visual con un codificador de texto para alinear regiones de imagen con consultas textuales.

Su relevancia radica en el ahorro de almacenamiento y ancho de banda de descarga para despliegues en inferencia FP16 sobre CUDA, manteniendo equivalencia numérica verificada con el checkpoint original. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone visual + text tower + text projection + bbox_embed) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (con tensores sensibles en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Grounding DINO, una arquitectura de detección de objetos abierta que fusiona un backbone visual con un codificador de texto para realizar grounding de consultas en lenguaje natural sobre regiones de imagen. Incluye componentes específicos como `text_backbone`, `text_projection` y `bbox_embed`, que en esta conversión permanecen en FP32 para preservar la precisión numérica. El checkpoint convertido conserva 1248 tensores en modo portable y 1320 en modo kernels.

No se ha realizado reentrenamiento ni ajuste fino: la conversión es puramente de precisión. Según la model card, los datos de entrenamiento originales tienen términos separados y no se redistribuyen imágenes ni anotaciones. No se dispone de información sobre el número de tokens, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Detección de objetos abierta (open-set detection) guiada por texto en lenguaje natural.
- Localización de regiones mediante consultas textuales (grounding visual).
- Inferencia en FP16 sobre CUDA con equivalencia numérica verificada frente al checkpoint original.
- Integración con el ecosistema FastForks para descarga automática de la variante FP16.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas.

## Casos de uso

- Detección de objetos en imágenes de producción: el modelo permite localizar objetos descritos en texto sin reentrenar, útil en pipelines de visión por computador donde las clases cambian con frecuencia.
- Anotación asistida de datasets: generar cajas delimitadoras a partir de descripciones textuales para acelerar el etiquetado manual en proyectos de visión.
- Búsqueda visual por descripción: localizar elementos concretos en catálogos de imágenes mediante consultas en lenguaje natural.
- Moderación de contenido visual: identificar objetos o escenas descritas por políticas textuales sin necesidad de un clasificador cerrado.
- Robótica y automatización: localizar objetos señalados por instrucciones textuales en entornos controlados.
- Despliegue con restricciones de almacenamiento: la variante FP16 reduce el tamaño del checkpoint un 26,3 % (de 933,40 MB a 688,41 MB), adecuada para entornos con ancho de banda o almacenamiento limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta una validación de equivalencia numérica: en una NVIDIA RTX 5060 Ti, ambos modos (portable y kernels) produjeron tensores materializados idénticos y salidas de referencia idénticas al cargar los checkpoints original y convertido para inferencia CUDA FP16.

| Modo | Tensores | Llamadas de referencia |
|---|---:|---:|
| portable | 1248 | 1 |
| kernels | 1320 | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint en FP16 ocupa 688,41 MB en disco, por lo que la huella en VRAM es del orden de 1-2 GB incluyendo activaciones, aunque no se confirma en la documentación.
- GPU recomendadas: la validación se realizó en una NVIDIA RTX 5060 Ti; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, según la validación en RTX 5060 Ti.
- Opciones de despliegue: FastForks (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/grounding-dino-base-fp16 | no disponible | no disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| IDEA-Research/grounding-dino-base | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base original) |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: hereda todas las limitaciones del modelo base `IDEA-Research/grounding-dino-base`.
- Los tensores sensibles a la precisión (vectores, text tower, text projection, bbox_embed) permanecen en FP32; para precisión completa debe usarse el checkpoint original.
- Los datos de entrenamiento originales tienen términos separados de la licencia Apache-2.0 del modelo; no se redistribuyen imágenes ni anotaciones.
- Requiere una versión de FastForks que liste este archivo en la model card; la descarga CUDA FP16 selecciona esta copia automáticamente, pero FastForks obtiene los archivos compañeros originales por separado.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas especificados, lo que indica una validación comunitaria muy limitada.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/grounding-dino-base-fp16
- Modelo base: https://huggingface.co/IDEA-Research/grounding-dino-base
- Repositorio GroundingDINO: https://github.com/IDEA-Research/GroundingDINO/tree/856dde20aee659246248e20734ef9ba5214f5e44
- Conversor FastForks: https://github.com/kleinicke/fastforks/blob/41615d216a64c6692268d61e4db7f10fc5137f86/tools/convert_fp16.py
