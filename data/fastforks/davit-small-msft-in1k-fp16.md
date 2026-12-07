# fastforks/davit-small-msft-in1k-fp16

## Resumen

`fastforks/davit-small-msft-in1k-fp16` es una conversión a float16 del modelo de visión `timm/davit_small.msft_in1k`, un clasificador de imágenes basado en la arquitectura DaViT (Dual Attention Vision Transformer) preentrenado por Microsoft en ImageNet-1k. El modelo original forma parte de la colección de pesos de referencia de la librería `timm` y se distribuye con licencia Apache-2.0. Esta variante no introduce reentrenamiento ni cambios arquitectónicos: únicamente reduce la precisión de los tensores de punto flotante de float32 a float16 para disminuir el tamaño del artefacto de 199,0 MB a 99,8 MB.

El modelo resuelve la tarea de clasificación de imágenes en 1.000 categorías de ImageNet, y su interés práctico radica en servir como backbone ligero para tareas de visión por computador en producción, especialmente cuando el espacio de almacenamiento o el ancho de banda de carga de pesos es una restricción. La conversión es determinista y verificada contra la salida del modelo original, lo que la hace adecuada para pipelines que ya dependen de DaViT-small y quieren reducir el peso del checkpoint.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un modelo generativo, sino un artefacto de pesos cuantizados derivado de un clasificador de imágenes. No se dispone de información sobre parámetros totales, longitud de contexto ni idiomas porque no aplican a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DaViT (Dual Attention Vision Transformer), según el modelo base `timm/davit_small.msft_in1k` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto de texto) |
| Tipos de cuantizacion | float16 (conversión parcial: 149 de 404 tensores en float16; el resto permanece en float32) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`davit-small-msft-in1k-fp16.safetensors`, 99.815.096 bytes) |

## Arquitectura y entrenamiento

El modelo base es DaViT-small, un transformer de visión que combina atención espacial y atención por canales en bloques duales, diseñado para procesar imágenes con un coste computacional menor que los ViT clásicos a igualdad de precisión. Fue preentrenado por Microsoft en ImageNet-1k y redistribuido por `timm` como checkpoint de referencia. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino adicionales más allá del preentrenamiento en ImageNet-1k.

La conversión realizada por fastforks no modifica la arquitectura: mantiene nombres de claves, formas e tensores enteros. Solo convierte a float16 aquellos tensores donde la pérdida de precisión es aceptable; conservan float32 las estadísticas de normalización, los embeddings de posición y de tokens, los tensores 0-d y 1-d, y cualquier matriz que float16 alteraría de forma notable (valores absolutos superiores a 65.504 o error relativo superior a 1e-3). El script de conversión es determinista y se ejecuta con `python convert_fp16.py model.safetensors davit-small-msft-in1k-fp16.safetensors`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales como backbone para tareas posteriores (detección, segmentación, recuperación de imágenes).
- Inferencia en float16 sobre CUDA, con verificación de que la salida es idéntica a la del modelo original en float32.
- Carga directa con `load_state_dict`, que castea los tensores float16 al dtype del modelo.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes en 1.000 categorías con un checkpoint de 99,8 MB, lo que reduce el tiempo de carga y el uso de memoria frente al original de 199 MB.
- Backbone para visión en pipelines de CI/CD: al ser un safetensors estándar con las claves originales de `timm`, se integra sin cambios en flujos existentes que ya usan DaViT-small.
- Prototipado en entornos con GPU de consumo: la variante float16 permite cargar el modelo en GPUs con poca VRAM, como una RTX 5060 Ti, tal como se documenta en la verificación.
- Extracción de embeddings visuales: las representaciones intermedias sirven para búsqueda por similitud o clustering de imágenes en catálogos y datasets.
- Filtrado automático de contenido visual: clasificación rápida de imágenes en aplicaciones de moderación o etiquetado semiautomático.
- Evaluación comparativa de cuantización: sirve como caso de estudio para medir el impacto de float16 en la precisión de un clasificador, dado que la model card incluye métricas de error frente a la referencia.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de precisión (top-1, top-5) sobre ImageNet. Sí documenta la verificación numérica de la conversión frente al original:

| Modo | Este archivo: error medio / máximo | Original: error medio / máximo | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | logits: 0,001317 / 0,005842 (límite 0,0026 / 0,011) | logits: 0,001317 / 0,005842 (límite 0,0026 / 0,011) | idéntica | PASS |
| kernels | logits: 0,001713 / 0,006126 (límite 0,0026 / 0,011) | logits: 0,001713 / 0,006126 (límite 0,0026 / 0,011) | idéntica | PASS |

No se han publicado resultados de benchmarks de precisión en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 99,8 MB, por lo que la inferencia en float16 requiere un margen bajo de memoria, aunque el tamaño exacto depende del batch y de las activaciones.
- GPU recomendadas: la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con CUDA y torch 2.14.1+cu130; el modelo base es lo bastante pequeño para GPUs de consumo.
- Cabe en GPU de consumo: sí, según la verificación documentada en una RTX 5060 Ti.
- Opciones de despliegue: carga mediante `timm` y `load_state_dict`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/davit-small-msft-in1k-fp16` | no disponible | no aplica | Apache-2.0 | safetensors (float16 parcial) | Hugging Face |
| `timm/davit_small.msft_in1k` (original) | no disponible | no aplica | Apache-2.0 | safetensors (float32) | Hugging Face |
| Otros clasificadores de `timm` (p. ej. ViT, ResNet) | variable | no aplica | variable según checkpoint | safetensors | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y su uso se limita a visión por computador.
- La conversión es parcial: 149 de 404 tensores están en float16 y el resto permanece en float32, por lo que el ahorro de memoria es menor que una cuantización completa.
- La precisión de clasificación frente al original no se documenta en la model card; solo se verifica la equivalencia numérica de los logits dentro de los límites establecidos.
- Riesgo de sesgos heredados del dataset ImageNet-1k y del preentrenamiento original de Microsoft, no evaluados en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; el aviso `NOTICE` describe el cambio realizado.
- fastforks no está afiliado a los autores del modelo base; la variante no debe presentarse como un modelo oficial de Microsoft ni de `timm`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/davit-small-msft-in1k-fp16
- Modelo base: https://huggingface.co/timm/davit_small.msft_in1k
- Repositorio del modelo base (commit referenciado): https://huggingface.co/timm/davit_small.msft_in1k/tree/34eef293500352e8dbf7eee82b1c55cb146bfd6e
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` del repositorio fastforks (commit `ab4505eba`)
- Referencia de licencia del modelo base: https://huggingface.co/timm/davit_tiny.msft_in1k
