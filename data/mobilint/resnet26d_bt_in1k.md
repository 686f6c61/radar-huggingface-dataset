# mobilint/resnet26d_bt_in1k

## Resumen

`mobilint/resnet26d_bt_in1k` es una conversión y empaquetado del checkpoint `timm/resnet26d.bt_in1k`, una red neuronal convolucional ResNet de 26 capas con cuello de botella "d" (deep) entrenada sobre ImageNet-1k y publicada originalmente en la biblioteca `pytorch-image-models` (timm) de Hugging Face. El modelo se distribuye en formato MXQv7, un formato de pesos cuantizados propio de Mobilint, junto con el runtime `aries-rb` de la misma empresa, orientado a la ejecución del modelo en hardware de aceleración de Mobilint.

La relevancia de esta ficha es acotada: no se trata de un modelo fundacional de lenguaje, sino de un clasificador de imágenes de tamaño medio (16,8 MB en disco) destinado a despliegue en el ecosistema Aries de Mobilint. Su interés principal para desarrolladores es disponer de un clasificador ImageNet con licencia Apache-2.0, verificado con una precisión top-1 de 0,7712 sobre las 50.000 imágenes de validación de ImageNet, y con cuatro modos de ejecución soportados (`single`, `multi`, `global4`, `global8`).

El modelo se publica bajo licencia Apache-2.0 heredada del checkpoint original de timm, sin restricciones adicionales más allá de las del propio código de timm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-26d con cuello de botella (familia ResNet, convolucional) |
| Parámetros totales | no disponible (el tamaño del artefacto MXQv7 es de 16.812.680 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantización | MXQv7 (formato propietario de Mobilint); no se detallan niveles de cuantización |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (runtime `aries-rb`); checkpoint original en timm/PyTorch |

## Arquitectura y entrenamiento

La arquitectura corresponde a una ResNet de 26 capas con bloques de cuello de botella, variante "d" (deep) de la familia ResNet de timm. El checkpoint de origen, `timm/resnet26d.bt_in1k`, se entrenó sobre el conjunto ImageNet-1k (1.000 clases) y se publicó como parte de la colección de modelos preentrenados de `pytorch-image-models`. No se dispone en la información proporcionada de detalles sobre el número de épocas, la composición exacta del dataset, técnicas de aumento de datos ni si hubo fases de ajuste fino adicionales.

La contribución específica de esta publicación es el empaquetado en formato MXQv7 para el runtime `aries-rb`, generado mediante la release check 1.5.1 (run `20261205T111608Z-9d225254`, toolchain `2ce0bc8a4676`). El artefacto soporta cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`, que corresponden a esquemas de compilación/ejecución del runtime de Mobilint. El SHA-256 del archivo MXQ es `c4450ccd82ed56c4933591754609e4d51fdfcb644f5e06e9882c9fa4d7ddb623`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales mediante la red convolucional (útil como backbone congelado).
- Ejecución en los modos `single`, `multi`, `global4` y `global8` del runtime `aries-rb`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries: el modelo se carga en el runtime `aries-rb` y devuelve la etiqueta ImageNet más probable para cada imagen, con una precisión top-1 verificada de 0,7712. Es adecuado cuando se requiere un clasificador ligero (16,8 MB) en el ecosistema de aceleradores de Mobilint.
- Etiquetado automático de datasets: usar el modelo como anotador preliminar de imágenes para generar etiquetas ImageNet antes de una revisión humana, aprovechando su precisión conocida sobre el conjunto de validación.
- Backbone congelado para transferencia: extraer características de la penúltima capa para entrenar clasificadores lineales o cabezales ligeros en dominios específicos, dado el reducido coste computacional de una ResNet-26d.
- Filtrado y moderación de contenido visual: clasificar imágenes entrantes en categorías amplias de ImageNet para descartar o priorizar contenido antes de etapas más costosas.
- Validación de pipelines de despliegue: servir como modelo de referencia para comprobar la integración del runtime `aries-rb` y los cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) antes de desplegar modelos mayores.
- Benchmarking de cuantización: comparar la precisión del artefacto MXQv7 (top-1 0,7712) frente al checkpoint original de timm para evaluar la pérdida introducida por el empaquetado, usando el campo `retention_percent` (99,62 % de retención de top-1).

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,7712 | `imagenet/val/all-50000` | 50.000 |
| ImageNet-1k | Retención de top-1 | 99,62 % | `imagenet/val/all-50000` | 50.000 |

Los datos provienen de la release check 1.5.1 (run `20261205T111608Z-9d225254`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 16.812.680 bytes (≈16,8 MB), por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el runtime `aries-rb` está orientado a hardware de aceleración de Mobilint, y no se documenta compatibilidad con GPU convencionales en la información proporcionada.
- Cabe en GPU consumer: sí, por tamaño (16,8 MB), aunque la ejecución depende del soporte del runtime `aries-rb`.
- Opciones de despliegue: runtime `aries-rb` de Mobilint en los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje y no aplican a este clasificador).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Familia | Parámetros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/resnet26d_bt_in1k | ResNet-26d (MXQv7) | no disponible (16,8 MB en disco) | imagen | 0,7712 | Apache-2.0 | Hugging Face (mobilint) |
| timm/resnet26d.bt_in1k | ResNet-26d (PyTorch) | no disponible | imagen | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras ResNet de timm (p. ej. resnet34) | ResNet | no disponible | imagen | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita al checkpoint de origen de timm, del que este artefacto es una conversión. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no procesa texto ni mantiene conversaciones; no debe evaluarse como modelo de lenguaje.
- La precisión top-1 de 0,7712 implica un 22,88 % de errores top-1 sobre ImageNet-1k; no es adecuado para tareas que requieran alta exactitud sin verificación posterior.
- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado solo con ImageNet-1k, hereda los sesgos de clases y distribución de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea confiada en imágenes fuera de la distribución de ImageNet.
- Limitaciones de idioma: no aplica (sin componente lingüístico).
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial; la publicación no otorga derechos adicionales más allá de los del checkpoint original de timm. No se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un uso comercial.
- Dependencia del runtime `aries-rb` y del formato MXQv7: el artefacto no es directamente cargable en PyTorch, ONNX Runtime estándar ni otras herramientas convencionales; para usar el checkpoint original debe recurrirse a `timm/resnet26d.bt_in1k`.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es 0.0 GB, lo que sugiere una publicación muy reciente o de bajo uso; no hay evidencia de comunidad ni soporte.
- No se documentan métricas de latencia, throughput ni consumo energético, datos relevantes para planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnet26d_bt_in1k
- Checkpoint de origen (timm): https://huggingface.co/timm/resnet26d.bt_in1k/tree/56e8d0a94adb195dfff8525f3eac6b5f415d4444
- README del checkpoint de origen: https://huggingface.co/timm/resnet26d.bt_in1k/blob/56e8d0a94adb195dfff8525f3eac6b5f415d4444/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet26d_bt_in1k
