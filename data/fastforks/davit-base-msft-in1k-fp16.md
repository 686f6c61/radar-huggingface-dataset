# fastforks/davit-base-msft-in1k-fp16

## Resumen

davit-base-msft-in1k-fp16 es una conversión a float16 del modelo DaViT-Base preentrenado en ImageNet-1k por Microsoft y redistribuido por el proyecto timm. El modelo original, timm/davit_base.msft_in1k, es una red neuronal convolucional y transformer híbrida para clasificación de imágenes, y esta variante se limita a reducir el peso de los pesos de punto flotante de 32 a 16 bits sin reentrenar ni alterar la arquitectura. El resultado es un archivo safetensors de 176,3 MB frente a los 351,9 MB del original, con el mismo conjunto de claves, formas y tensores enteros.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un modelo de lenguaje, sino de un artefacto de pesos empaquetado por fastforks para su uso con su propia librería de inferencia. No hay pipeline declarado, no hay idiomas declarados y el repositorio no incluye model card más allá de la nota de conversión. Cualquier evaluación de capacidades debe remitirse al modelo base de timm, del que aquí solo se documenta la conversión.

La conversión es determinista y selectiva: 149 de los 404 tensores de punto flotante se almacenan en float16, mientras que las estadísticas de normalización, los embeddings de posición y de tokens, los tensores de dimensión 0 y 1 y cualquier matriz que float16 alteraría de forma apreciable se mantienen en float32. El autor verifica que la salida es idéntica a la del original en modo portable y en modo kernels sobre una RTX 5060 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DaViT (convolutional y transformer híbrido, clasificación de imágenes) |
| Parametros totales | no disponible (el repo pesa 0,2 GB; el safetensors 176,3 MB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto de texto) |
| Tipos de cuantizacion | float16 (149 de 404 tensores en fp16; el resto en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (davit-base-msft-in1k-fp16.safetensors) |

## Arquitectura y entrenamiento

El modelo base, timm/davit_base.msft_in1k, es un DaViT-Base entrenado por Microsoft sobre ImageNet-1k para clasificación de imágenes a 224x224 píxeles. DaViT combina bloques convolucionales con atención multi-cabeza en una jerarquía de etapas, de modo que el modelo alterna procesamiento local (convolución) y global (atención). Esta conversión no modifica la arquitectura ni el entrenamiento: solo cambia el tipo de dato de un subconjunto de tensores.

La conversión aplica redondeo float32 a float16 tensor a tensor. Se conservan en float32 las estadísticas de normalización, los embeddings de posición y de tokens, los tensores de dimensión 0 y 1 y las matrices cuyo valor absoluto supere 65504 o cuya error relativo al pasar a fp16 supere 1e-3. Las claves, las formas y los tensores enteros quedan intactos. El script es convert_fp16.py del repositorio fastforks (commit ab4505eba) y la operación es determinista.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales mediante el modelo base, útil como backbone en tareas posteriores.
- Inferencia en float16 sobre CUDA con la librería fastforks, con salida byte a byte idéntica a la del modelo original en fp32.
- Carga como safetensors estándar mediante load_state_dict, que convierte los tensores fp16 al dtype del modelo.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo thinking, visión generativa, audio ni ninguna capacidad multimodal más allá de la clasificación visual.

## Casos de uso

- Clasificación de imágenes en producción con restricciones de memoria: al ocupar 176,3 MB en lugar de 351,9 MB, el modelo cabe con holgura en GPU de gama baja y en entornos con presupuesto de VRAM ajustado, manteniendo la precisión del original según la verificación del autor.
- Etiquetado automático de catálogos de producto: el modelo asigna una de las 1000 clases de ImageNet a cada imagen, lo que permite un primer filtrado o categorización masiva antes de una revisión humana.
- Backbone para transfer learning: los pesos fp16 pueden cargarse y convertirse al dtype deseado para ajustar una cabeza de clasificación sobre un dataset propio, reduciendo el coste de almacenamiento del checkpoint base.
- Moderación de contenido visual preliminar: clasificación rápida de imágenes en pipelines de subida para detectar categorías evidentes antes de aplicar modelos más costosos.
- Prototipado en estaciones de trabajo con una sola GPU consumer: la verificación del autor se realizó en una RTX 5060 Ti, lo que confirma que el artefacto es utilizable en hardware de gama media sin infraestructura dedicada.
- Evaluación comparativa de precisión fp16 frente a fp32: el repositorio incluye la tabla de errores mean y max contra la referencia, lo que sirve para validar que la conversión no degrada la salida antes de desplegarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la verificación numérica de la conversión frente al original:

| Modo | Este archivo: error medio / maximo | Original: error medio / maximo | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | logits: 0,001179 / 0,004786 (cota 0,0026 / 0,011) | logits: 0,001179 / 0,004786 (cota 0,0026 / 0,011) | idéntica | PASS |
| kernels | logits: 0,001253 / 0,005355 (cota 0,0026 / 0,011) | logits: 0,001253 / 0,005355 (cota 0,0026 / 0,011) | idéntica | PASS |

No hay datos de precisión top-1 ni top-5 sobre ImageNet en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el checkpoint en fp16 (176,3 MB de pesos más activaciones y buffers), aunque la cifra exacta no está publicada.
- GPU recomendadas: cualquier GPU CUDA con soporte de fp16; el autor verificó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos unos pocos GB de VRAM, incluidas gamas de entrada.
- Opciones de despliegue: la librería fastforks (modo portable y modo kernels); como safetensors estándar puede cargarse con load_state_dict en PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación visual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/davit-base-msft-in1k-fp16 | no disponible (176,3 MB en fp16) | no aplica | Clasificación de imágenes | Apache-2.0 | Hugging Face |
| timm/davit_base.msft_in1k | no disponible (351,9 MB en fp32) | no aplica | Clasificación de imágenes | Apache-2.0 | Hugging Face |
| Otros backbones de timm (ResNet, ViT, ConvNeXt) | no disponible | no aplica | Clasificación de imágenes | variable por checkpoint | Hugging Face |

La comparación relevante es con el modelo base del que deriva: misma arquitectura, mismas claves y misma salida verificada, con la mitad de tamaño en disco. No se dispone de datos de benchmarks para comparar con otras familias de backbones.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso en esos escenarios es un error de categoría.
- Solo clasifica en las 1000 clases de ImageNet-1k; fuera de ese vocabulario su utilidad es la de un extractor de características.
- La conversión a fp16 puede introducir diferencias numéricas en tensores no verificados individualmente; el autor solo garantiza la identidad de salida en los modos y el hardware probados.
- Los sesgos del modelo base (ImageNet-1k) se heredan sin cambios: el dataset tiene una distribución demográfica y de categorías concreta que condiciona las predicciones.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Licencia Apache-2.0 permite uso comercial, pero la copyright permanece con los autores originales; el repositorio incluye LICENSE y NOTICE que describen el cambio.
- fastforks no está afiliado a los autores del modelo base; la verificación la realiza el propio publicador de la conversión.
- No hay pipeline declarado en Hugging Face ni idiomas declarados, lo que complica el descubrimiento y la integración automática.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/davit-base-msft-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/davit_base.msft_in1k/tree/67a8d7bc5f9c24978590dffab45c4bec6bcacef9
- Referencia de licencia en timm: https://huggingface.co/timm/davit_tiny.msft_in1k
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: tools/convert_fp16.py del repositorio fastforks (commit ab4505eba)
