# mobilint/resnetv2_34_ra4_e3600_r224_in1k

## Resumen

`mobilint/resnetv2_34_ra4_e3600_r224_in1k` es una conversión del modelo de clasificación de imágenes ResNetV2-34 con entrenamiento RandAugment (ra4), etiquetas suavizadas (e3600) y resolución de entrada de 224 píxeles, originalmente publicado en la librería `timm` de Hugging Face. El repositorio lo redistribuye la empresa Mobilint como un artefacto en formato propietario MXQv7 orientado a su plataforma de aceleración `aries-rb`, no como pesos estándar de PyTorch o safetensors.

El modelo resuelve el problema de clasificación de imágenes en 1.000 clases de ImageNet-1k y está pensado para despliegue en hardware de inferencia de Mobilint. Su relevancia es limitada fuera de ese ecosistema: el repositorio no contiene pesos universales, sino un binario compilado de 22.590.270 bytes (aproximadamente 21,5 MiB) con SHA-256 `903e4b0880aa48f05595976e82535790b127503f785d9aedd71a685e7e200c2f`, validado con la versión de release check 1.5.1.

La única métrica publicada es una precisión top-1 de 0,78948 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,85 % respecto al modelo de referencia. No hay información sobre el número exacto de parámetros en el repositorio ni sobre el proceso completo de entrenamiento más allá de la referencia a `imagenet-1k`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNetV2 (red convolucional residual con preactivación), variante 34 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye como MXQv7 con modos de ejecución `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés de ImageNet-1k) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); no se incluyen safetensors, GGUF ni ONNX pese a la etiqueta `onnx` del repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNetV2 de 34 capas con bloques residuales de preactivación (BatchNorm y ReLU antes de las convoluciones), tal como se implementa en `timm`. El sufijo `ra4_e3600_r224_in1k` indica el recetario de entrenamiento de `timm`: RandAugment con 4 operaciones, etiquetas suavizadas con factor 0,1 (e3600 en la nomenclatura de timm), resolución de entrada de 224 píxeles y entrenamiento sobre ImageNet-1k.

No se dispone de información detallada sobre el número de épocas, el optimizador, la composición exacta del dataset más allá de ImageNet-1k, ni sobre si se aplicó destilación o recorte de modelos. La model card únicamente enlaza al README original de `timm` y a la licencia del código. El artefacto distribuido por Mobilint es una compilación a MXQv7 con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) generada por su toolchain con hash `2ce0bc8a4676`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre imágenes de 224x224 píxeles en formato estándar de visión.
- Ejecución en cuatro modos de compilación (`single`, `multi`, `global4`, `global8`) seleccionables según el objetivo de rendimiento o precisión en la plataforma `aries-rb`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modos de pensamiento (es un clasificador de visión puro).
- No incluye cabecera de detección, segmentación ni extracción de características documentada; solo clasificación top-1.

## Casos de uso

- Clasificación automática de imágenes en pipelines de visión por computador sobre hardware Mobilint `aries-rb`: el modelo se carga como MXQv7 y devuelve la clase ImageNet-1k más probable, adecuado para entornos embebidos donde no se quiere depender de PyTorch en tiempo de ejecución.
- Etiquetado masivo de datasets internos con categorías compatibles con ImageNet-1k: útil para preetiquetar lotes de imágenes antes de una revisión humana, aprovechando la precisión top-1 de 0,78948.
- Filtrado de contenido en aplicaciones de moderación: clasificación rápida de imágenes entrantes en categorías amplias (animales, objetos, escenas) para derivar a revisión o descarte.
- Clasificación en dispositivos de borde con acelerador Mobilint: el formato MXQv7 y los modos `global4`/`global8` están pensados para reducir el coste computacional en hardware específico.
- Benchmark interno de la plataforma `aries-rb`: el propio repositorio se publica como resultado de un release check, por lo que sirve para validar el toolchain y comparar la retención de precisión frente al modelo original de `timm`.
- Componente base en sistemas de recuperación de imágenes: usar la clase predicha como etiqueta débil para indexar y filtrar un corpus antes de aplicar modelos más costosos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | top-1 accuracy | 0,78948 | Release check 1.5.1, run `20261205T111608Z-7c59bd73` |
| ImageNet-1k (retención) | top-1 retention | 99,85 % | Respecto al modelo de referencia |
| Otras metricas (top-5, throughput, latencia) | no disponible | no disponible | No publicadas en la informacion disponible |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El artefacto MXQv7 ocupa 22.590.270 bytes (aproximadamente 21,5 MiB), por lo que el peso en memoria es reducido, pero no se especifica el consumo de activaciones ni el formato de ejecución.
- GPU recomendadas: el repositorio está orientado a la plataforma `aries-rb` de Mobilint, no a GPUs convencionales. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el formato MXQv7 no es directamente ejecutable en GPUs estándar sin el runtime de Mobilint.
- Opciones de despliegue: runtime de Mobilint para `aries-rb` con modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet-1k | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnetv2_34_ra4_e3600_r224_in1k | no disponible | 224x224 | 0,78948 (release check) | Apache-2.0 | MXQv7, repo Mobilint |
| timm/resnetv2_34.ra4_e3600_r224_in1k | no disponible en la informacion | 224x224 | no disponible en la informacion | Apache-2.0 | Pesos timm/PyTorch |
| Otras variantes ResNetV2-34 de timm | no disponible | 224x224 | no disponible | Apache-2.0 | Pesos timm/PyTorch |

La comparativa se limita al modelo original de `timm` del que deriva este artefacto. No se dispone de datos de otros clasificadores comparables (EfficientNet, ConvNeXt, ViT) en la información proporcionada, por lo que no se incluyen cifras que no estén respaldadas por la model card.

## Limitaciones y advertencias

- El repositorio no contiene pesos en formato estándar (safetensors, PyTorch, ONNX); solo un binario MXQv7 ejecutable con el runtime de Mobilint. No es utilizable directamente con `transformers`, `timm` o `torchvision` sin conversión.
- La etiqueta `onnx` aparece en los tags del repositorio, pero el formato declarado en la model card es MXQv7; existe una discrepancia entre metadatos y contenido real.
- La precisión top-1 de 0,78948 corresponde a una ejecución concreta del release check 1.5.1 y toolchain `2ce0bc8a4676`; puede variar con otras versiones del toolchain o del hardware.
- El modelo está entrenado exclusivamente sobre ImageNet-1k, por lo que hereda los sesgos de ese dataset (clases desbalanceadas, etiquetas de origen anglosajón, ausencia de categorías fuera de las 1.000 clases).
- No hay información sobre sesgos demográficos, robustez frente a dominios fuera de distribución ni comportamiento con imágenes de alta resolución o relaciones de aspecto distintas de 224x224.
- La licencia Apache-2.0 del código de `timm` y la declaración apache-2.0 del checkpoint son compatibles con uso comercial, pero la model card advierte que "la licencia upstream sigue siendo aplicable; la publicación no otorga derechos adicionales" y no se registraron términos específicos del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de uso en producción.
- No se documenta el número de parámetros del modelo, lo que dificulta estimar requisitos de memoria sin ejecutar el binario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/resnetv2_34_ra4_e3600_r224_in1k
- Modelo original en timm (commit referenciado): https://huggingface.co/timm/resnetv2_34.ra4_e3600_r224_in1k/blob/b5fee0d3863afeb237337a605bfbdb04c4afa445/README.md
- Repositorio pytorch-image-models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnetv2_34_ra4_e3600_r224_in1k
