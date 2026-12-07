# fastforks/pe-core-l14-336-fp16

## Resumen

pe-core-l14-336-fp16 es una conversión a float16 del checkpoint `vit_pe_core_large_patch14_336.fb` de timm, un Vision Transformer (ViT) de tipo Perception Encoder (PE) con parche de 14x14 y resolución de entrada de 336x336. Lo publica el proyecto fastforks, que no tiene relación con los autores originales del modelo, y no implica reentrenamiento: cada valor float16 es el redondeo del float32 original. El objetivo es ofrecer una versión a mitad de tamaño (636 MB frente a 1268 MB) que cargue más rápido y ocupe menos VRAM en inferencia sobre CUDA.

El modelo subyacente es un encoder visual de la familia Perception Encoder de Meta (publicada como `facebook/PE-Core-L14-336`), reempaquetado por timm como checkpoint listo para usar. Se emplea como extractor de características visuales (`features`), no como modelo generativo: produce embeddings de imagen para tareas de clasificación, recuperación, detección o como torre visual en sistemas multimodales.

La relevancia de esta ficha es acotada: es un artefacto de cuantización, no un modelo nuevo. Resulta útil para quien quiera el PE-Core-L14-336 en fp16 con verificación de equivalencia numérica documentada, pero no aporta capacidades adicionales ni datos de entrenamiento propios. El repo es de 0,6 GB, tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) tipo Perception Encoder, patch 14, resolución 336 |
| Parametros totales | no disponible (repo de 636,2 MB en fp16; el original fp32 es de 1268,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin ventana de texto) |
| Tipos de cuantizacion | float16 (104 de 310 tensores en fp16; el resto se mantiene en float32) |
| Idiomas soportados | no disponible (encoder visual, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`pe-core-l14-336-fp16.safetensors`) |

## Arquitectura y entrenamiento

El checkpoint base es un Vision Transformer con parches de 14x14 píxeles y resolución de entrada de 336x336, perteneciente a la familia Perception Encoder. La model card de esta conversión no detalla el número de capas, dimensión de embedding ni cabezas de atención; esos datos corresponden al modelo original de timm/Meta y no se reproducen aquí. No hay información sobre el dataset de entrenamiento, el número de tokens de imagen vistos ni si hubo fases de alineación con texto, más allá de la denominación "PE" (Perception Encoder).

La conversión realizada por fastforks es determinista y conserva nombres de claves, formas y tensores enteros. Solo 104 de los 310 tensores en coma flotante pasan a float16; se mantienen en float32 las estadísticas de normalización, los embeddings de posición y de tokens, los tensores 0-d y 1-d, y cualquier matriz que float16 alteraría de forma apreciable (valores con |x| > 65504 o error relativo > 1e-3). La verificación documentada compara la salida `last_hidden_state` contra la referencia: en modo portable el error medio/máximo es 0,01344/0,08204 (límite 0,021/0,13) y en modo kernels 0,05329/0,3266 (límite 0,08/0,49), idénticos a los del original fp32, con resultado PASS en ambos modos sobre una RTX 5060 Ti con torch 2.14.1+cu130.

## Capacidades

- Extracción de características visuales: genera embeddings de imagen (`last_hidden_state`) utilizables para clasificación, recuperación o clustering.
- Vision Transformer sin cabecera generativa: no produce texto ni razonamiento.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y multi-step reasoning: no aplica.
- Capacidades multilingües: no aplica.
- Capacidad especial: conversión fp16 con equivalencia numérica verificada frente al checkpoint fp32 original.

## Casos de uso

- Recuperación de imágenes (image retrieval): usar los embeddings de `last_hidden_state` como representación vectorial para indexar y buscar imágenes por similitud en un motor vectorial; el modelo está pensado como extractor de features y el fp16 reduce el coste de almacenamiento de la torre visual.
- Clasificación de imágenes con cabecera lineal: congelar el encoder y entrenar una capa lineal sobre los embeddings para tareas de clasificación; el checkpoint fp16 acelera la extracción en GPU sin pérdida numérica apreciable según la verificación del autor.
- Torre visual en pipelines multimodales: integrar el encoder como componente de visión en un sistema VLM que combine estos embeddings con un modelo de lenguaje; el formato safetensors con nombres de claves del autor permite cargarlo con `load_state_dict`.
- Detección y segmentación como backbone: emplear las features del ViT como backbone congelado para cabezas de detección o segmentación en investigación, aprovechando la ventana de parches de 14x14 a 336x336.
- Filtrado y moderación de contenido visual: calcular embeddings de imágenes entrantes y compararlos contra un conjunto de referencia para detectar contenido similar a casos etiquetados; el tamaño reducido (636 MB) facilita el despliegue en nodos de inferencia modestos.
- Prototipado rápido en GPU de consumo: cargar el modelo en fp16 en una GPU consumer para experimentar con features visuales sin necesidad de los 1268 MB del checkpoint fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica documentada es la verificación de equivalencia numérica frente al checkpoint fp32 original:

| Modo | Error medio / máximo (este archivo) | Error medio / máximo (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,01344 / 0,08204 (límite 0,021 / 0,13) | 0,01344 / 0,08204 (límite 0,021 / 0,13) | idéntica | PASS |
| kernels | 0,05329 / 0,3266 (límite 0,08 / 0,49) | 0,05329 / 0,3266 (límite 0,08 / 0,49) | idéntica | PASS |

Medición realizada el 2026-12-07 sobre NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 636,2 MB; en fp16 sobre CUDA se necesita espacio para pesos más activaciones, típicamente por debajo de 2-3 GB para lotes pequeños, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU CUDA con al menos ~3 GB de VRAM; la verificación se hizo en una RTX 5060 Ti. Para lotes grandes o entrenamiento de cabeceras, A100 o H100.
- Cabe en GPU consumer: sí, en la mayoría de GPU consumer modernas con 4 GB o más de VRAM.
- Opciones de despliegue: el autor indica que el archivo se usa directamente con fastforks en fp16 sobre CUDA; sin fastforks es un safetensors estándar que se carga con `load_state_dict` y se castea al dtype del modelo. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un encoder visual de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pe-core-l14-336-fp16 (este) | no disponible (636 MB fp16) | imagen 336x336, patch 14 | safetensors fp16 | Apache-2.0 | Hugging Face, 0 descargas |
| timm/vit_pe_core_large_patch14_336.fb (original) | no disponible (1268,6 MB fp32) | imagen 336x336, patch 14 | safetensors fp32 | Apache-2.0 | Hugging Face (timm) |
| timm/vit_pe_core_small_patch16_384.fb | no disponible | imagen 384x384, patch 16 | safetensors | Apache-2.0 | Hugging Face (timm) |

Los benchmarks comparativos entre estas variantes no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier uso en ese sentido es un error de categoría.
- Sesgos conocidos: no documentados en la model card; al ser un encoder visual hereda los sesgos del dataset de entrenamiento original, que no se detalla.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir recuperaciones erróneas si se usan sin umbral de similitud.
- Limitaciones de contexto o idioma: sin ventana de texto; la entrada es una imagen de 336x336 con parches de 14x14.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el copyright permanece con los autores originales; la conversión fp16 es de los mantenedores de fastforks, que no están afiliados a los autores.
- Caveat de producción: el repo tiene 0 descargas y 0 likes, sin pipeline declarado; conviene validar la equivalencia numérica en el hardware objetivo antes de desplegar, y tener en cuenta que la verificación publicada se hizo solo en una RTX 5060 Ti con una versión concreta de torch.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/fastforks/pe-core-l14-336-fp16
- Modelo base en timm: https://huggingface.co/timm/vit_pe_core_large_patch14_336.fb/tree/e63206c8e3a0e9b699e40f31080eebd78fd2258e
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión (commit 8041d39f4): `tools/convert_fp16.py` del repositorio fastforks
- Referencia de licencia en timm: https://huggingface.co/timm/vit_pe_core_small_patch16_384.fb
