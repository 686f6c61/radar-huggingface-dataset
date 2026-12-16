# mobilint/DeiT3_Large_Patch16_224

## Resumen

DeiT3_Large_Patch16_224 es una versión cuantizada y empaquetada del modelo de clasificación de imágenes DeiT III (Data-efficient image Transformer v3) en su variante Large con parches de 16x16 píxeles y resolución de entrada de 224x224. El modelo original procede de la librería `timm` (PyTorch Image Models) de Hugging Face, entrenado sobre ImageNet-1k (`fb_in1k`), y ha sido convertido por Mobilint al formato propietario MXQv7 para su despliegue en la plataforma de aceleración Aries-RB.

El artefacto publicado no contiene pesos en safetensors ni ONNX estándar, sino un fichero MXQv7 de 318 MB (SHA-256 `df11c04f...`) destinado a los modos de ejecución `single`, `multi`, `global4` y `global8` del runtime de Mobilint. La evaluación de release (versión 1.5.1, run `20261205T091501Z-fe1c5f2d`) reporta una precisión top-1 de 0,84754 sobre las 50 000 muestras de validación de ImageNet, con una retención del 99,97 % respecto al modelo de referencia.

Su relevancia es acotada: no es un modelo nuevo ni un checkpoint entrenable, sino un binario de inferencia optimizado para hardware concreto. Resulta útil para equipos que despliegan clasificadores ViT en aceleradores Aries-RB y necesitan una referencia reproducible con métricas verificadas, pero no para fine-tuning ni para inferencia en GPU estándar sin el toolchain de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT III), patch 16x16, resolución 224x224 |
| Parametros totales | no disponible en la informacion proporcionada (la variante DeiT III Large de timm ronda los 304 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos soportados: single, multi, global4, global8 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (fichero de 318 029 824 bytes); tag ONNX en metadatos, sin fichero ONNX estandar publicado |
| Modelo base | timm/deit3_large_patch16_224.fb_in1k |
| Tamano del repositorio | 4,7 GB |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo base es un Vision Transformer de la familia DeiT III, que emplea parches de 16x16 píxeles sobre entradas de 224x224 y un encoder transformer estándar con atención multi-cabeza. DeiT III se caracteriza por su receta de entrenamiento data-efficient: aumento de datos agresivo, destilación y regularización específica para ViT, lo que permite alcanzar precisiones competitivas con menos datos etiquetados que los ViT originales. El checkpoint `fb_in1k` de `timm` está entrenado sobre ImageNet-1k.

Sobre esa base, Mobilint ha aplicado un proceso de cuantización y compilación a su formato MXQv7, orientado a la plataforma Aries-RB. La model card no detalla el esquema de cuantización (bits, granularidad por canal o por tensor, calibración) ni los datos de entrenamiento originales más allá de la referencia a ImageNet-1k. Tampoco se documenta si hubo destilación adicional durante la conversión. La innovación técnica relevante es la propia cadena de herramientas de Mobilint: el fichero MXQv7 incluye metadatos de release check con hashes de anotaciones y listas de muestras, lo que permite reproducir la evaluación.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (top-1 de 0,84754 sobre el conjunto de validación).
- Extracción de características visuales mediante el encoder ViT subyacente (no documentado explícitamente en la ficha, pero inherente a la arquitectura).
- Inferencia en cuatro modos de ejecución del runtime de Mobilint: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas ni tool calling: es un clasificador puro.
- No tiene capacidades multilingües ni de agentes.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores Aries-RB: el modelo está compilado específicamente para el runtime de Mobilint, por lo que se integra directamente en pipelines de visión que ya usen esa plataforma, con métricas de precisión verificadas (top-1 0,84754) para validar el despliegue.
- Etiquetado automático de catálogos de producto: con 1000 clases de ImageNet, puede servir como primer filtro para categorizar imágenes de inventario antes de un modelo más especializado, aprovechando su tamaño reducido (318 MB) y su baja latencia esperada en hardware dedicado.
- Moderación de contenido visual de primera línea: como clasificador rápido de categorías genéricas, puede descartar o marcar imágenes antes de pasar a modelos más costosos, reduciendo el cómputo total del pipeline.
- Extracción de features para búsqueda visual: el encoder ViT puede alimentar índices de similitud o sistemas de recuperación de imágenes, aunque la ficha no documenta la exponibilidad del embedding.
- Benchmarking y validación de toolchains: el release check incluido (hashes de anotaciones, lista de muestras y retention_percent del 99,97 %) lo convierte en una referencia útil para verificar que una nueva versión del compilador de Mobilint no degrada la precisión.
- Control de calidad en líneas de fabricación: clasificación de defectos o categorías visuales en inspección automatizada, siempre que las clases relevantes estén cubiertas por las 1000 de ImageNet o se acepte un mapeo aproximado.
- Investigación en cuantización: comparar el comportamiento de MXQv7 frente al checkpoint original de `timm` en términos de retención de precisión.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet (val, 50 000 muestras) | Top-1 accuracy | 0,84754 | Release check 1.5.1, run `20261205T091501Z-fe1c5f2d` |
| ImageNet (val) | Retencion top-1 | 99,9717 % | Respecto al modelo de referencia |
| Protocolo | imagenet/imagenet-top1@1 | — | Evaluation set: imagenet/val/all-50000 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU estándar; el artefacto está pensado para el acelerador Aries-RB de Mobilint. El fichero MXQv7 ocupa 318 MB, por lo que la huella de memoria en el dispositivo es del orden de cientos de MB, sin cifra oficial.
- GPU recomendadas: no aplica; el modelo no se distribuye en safetensors ni ONNX estándar, por lo que no es directamente ejecutable en A100, H100 o RTX 4090 sin el toolchain de Mobilint.
- Cabe en GPU consumer: no disponible (no hay ruta de despliegue documentada en GPU consumer).
- Opciones de despliegue: runtime de Mobilint con modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM y no aplican a este clasificador).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/DeiT3_Large_Patch16_224 (MXQv7) | no disponible (base DeiT III Large) | Imagen 224x224 | 0,84754 | Apache 2.0 | Hugging Face, formato MXQv7 |
| timm/deit3_large_patch16_224.fb_in1k | no disponible en la ficha | Imagen 224x224 | no disponible en la ficha | Apache 2.0 | Hugging Face / timm, safetensors |
| Otros ViT Large de ImageNet-1k (p. ej. ViT-L/16, Swin-L) | no disponible | Imagen 224x224 | no disponible | variable | Hugging Face / timm |

La comparación directa con el checkpoint original de `timm` es la más relevante: misma arquitectura y mismos datos de entrenamiento, pero distinto formato y toolchain. No se dispone de cifras de benchmarks de los alternativos en la información proporcionada.

## Limitaciones y advertencias

- El artefacto es un binario cuantizado propietario (MXQv7): no permite fine-tuning ni inspección de pesos, y su uso queda ligado al runtime de Mobilint.
- La model card no documenta el esquema de cuantización (bits, granularidad, calibración), lo que dificulta evaluar el impacto en dominios distintos de ImageNet.
- La precisión reportada (0,84754 top-1) corresponde a ImageNet-1k; el rendimiento en dominios fuera de distribución (imágenes médicas, industriales, satelitales) no está medido y puede degradarse.
- Sesgos conocidos: no documentados en la ficha; hereda los sesgos de ImageNet-1k en cuanto a distribución de clases y representación de personas y objetos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea con alta confianza en clases no representadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el formato MXQv7 y el runtime asociado pueden tener condiciones propias no detalladas en la ficha.
- El repositorio ocupa 4,7 GB frente a los 318 MB del fichero MXQv7 principal, lo que sugiere artefactos adicionales no descritos; conviene revisar el contenido antes de desplegar.
- El tag `onnx` aparece en los metadatos, pero no se publica un fichero ONNX estándar: no asumir compatibilidad con ONNX Runtime.
- Los datos de evaluación incluyen hashes de anotaciones y de lista de muestras, pero no se detalla el protocolo de preprocesado de imagen, lo que puede afectar a la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/DeiT3_Large_Patch16_224
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Repositorio de artefactos de Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/DeiT3_Large_Patch16_224
