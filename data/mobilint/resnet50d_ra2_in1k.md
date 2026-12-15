# mobilint/resnet50d_ra2_in1k

## Resumen

`mobilint/resnet50d_ra2_in1k` es una conversión y compilación del checkpoint `timm/resnet50d.ra2_in1k` de la librería `pytorch-image-models` (timm), publicada por Mobilint en formato propietario MXQv7 para su toolchain de inferencia. Se trata de una red convolucional ResNet-50D (variante "deep" con bloques de tres convoluciones en el stem y downsample mejorado) entrenada con el esquema de aumento de datos RandAugment v2 sobre ImageNet-1k, y destinada a clasificación de imágenes en 1.000 clases.

El modelo no es una arquitectura nueva: es un artefacto de despliegue. Su interés radica en que Mobilint publica junto al binario los resultados de su release check 1.5.1, con una precisión top-1 de 0,81284 sobre las 50.000 imágenes de validación de ImageNet, lo que supone una retención del 99,91 % respecto al checkpoint original de timm. El repositorio ocupa 0,0 GB, con un único fichero de 26.832.993 bytes (aproximadamente 25,6 MiB), y soporta los modos de compilación `single`, `multi`, `global4` y `global8`.

Es relevante para desarrolladores que integren modelos de visión en hardware o runtimes de Mobilint, y como ejemplo de trazabilidad de licencias y evaluación reproducible: la model card documenta hashes SHA-256 del binario, del conjunto de evaluación y de la lista de muestras, además de la cadena de licencias desde timm (Apache-2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50D (CNN con bloques residuales, variante "deep" de ResNet-50) |
| Parametros totales | No disponible en la informacion proporcionada (ResNet-50D estandar de timm: ~25,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye compilado en formato MXQv7 |
| Idiomas soportados | No disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 (checkpoint de timm; codigo timm Apache-2.0) |
| Formato de pesos | MXQv7 (fichero `aries-rb/`, 26.832.993 bytes, SHA-256 `bdaf88aed15b224914bf4656ff75329fbc23c40c662010a81ca814a289f79cd7`) |
| Entrada | Imagen (clasificacion en 1.000 clases de ImageNet-1k) |
| Modos de compilacion soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de evaluacion | ImageNet val, 50.000 muestras |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet-50D, la variante de ResNet-50 introducida en el repositorio timm que modifica el bloque inicial (stem) para usar tres convoluciones en lugar de una y aplica un downsample con average pooling antes de la convolución 1x1 en los atajos. El checkpoint `ra2_in1k` de timm corresponde a un entrenamiento sobre ImageNet-1k con RandAugment v2 como política de aumento de datos. No se documentan en la model card el número exacto de épocas, el optimizador, la composición del dataset ni si hubo fases de ajuste fino adicionales.

El artefacto publicado por Mobilint no contiene los pesos en safetensors ni en GGUF, sino el resultado de compilar el grafo para su toolchain (release 1.5.1, toolchain hash `2ce0bc8a4676`, run `20261205T111608Z-a940adb5`). La compilación usa el esquema de inferencia `all` y genera variantes para los modos `single`, `multi`, `global4` y `global8`, que corresponden a distintas configuraciones de paralelismo o agrupación de ejecución en el runtime de Mobilint. No se describe en la información disponible ninguna innovación técnica adicional (destilación, poda, cuantización específica) más allá de la propia compilación.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 de 0,81284 sobre 50.000 muestras de validación).
- Extracción de características visuales mediante el backbone convolucional, utilizable como encoder para tareas downstream (detección, segmentación, recuperación de imágenes) si se reutilizan las capas intermedias.
- Inferencia en los cuatro modos de compilación declarados (`single`, `multi`, `global4`, `global8`), pensados para distintos esquemas de ejecución en el runtime de Mobilint.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de visión, no un modelo generativo.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en producción con el runtime de Mobilint: el modelo se carga desde el directorio `aries-rb/` en formato MXQv7 y se ejecuta con los modos `single` o `multi` según el paralelismo disponible en el dispositivo. Es adecuado porque el binario ya está compilado y validado con una precisión top-1 de 0,81284.
- Filtrado y moderación de contenido visual: clasificar imágenes entrantes en categorías de ImageNet para descartar o etiquetar contenido antes de almacenarlo. La ventaja es el coste computacional bajo de una CNN de ~25 M de parámetros frente a modelos de visión-lenguaje.
- Etiquetado automático de catálogos de producto: usar las 1.000 clases de ImageNet como taxonomía aproximada para preetiquetar imágenes de inventario y reducir el trabajo manual de anotación.
- Extracción de embeddings para búsqueda visual: eliminar la capa de clasificación y usar la salida del pooling global como vector de características para indexar y recuperar imágenes similares.
- Baseline de referencia en evaluación de hardware: al publicarse con hashes de binario, de anotaciones y de lista de muestras, sirve para verificar la reproducibilidad de la precision top-1 en un dispositivo concreto frente al valor declarado de 0,81284.
- Componente de un pipeline de visión en edge: por su tamaño (25,6 MiB compilado) y su naturaleza convolucional, encaja en dispositivos con memoria limitada donde no caben modelos transformer de visión.
- Preentrenamiento inicial para fine-tuning en dominios específicos: el checkpoint de timm subyacente se usa habitualmente como inicialización para tareas de clasificación con pocos datos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,81284 | val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-a940adb5`, toolchain `2ce0bc8a4676` |
| Retencion frente al original | Top-1 accuracy | 99,9115 % | — | Respecto al checkpoint de timm |

No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones con modelos alternativos dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El fichero compilado ocupa 26.832.993 bytes (~25,6 MiB), por lo que el peso en memoria es del orden de decenas de MiB; el pico de memoria depende del tamaño de lote y de las activaciones intermedias.
- GPU recomendadas: no disponible. El artefacto está compilado para el runtime de Mobilint (etiqueta `aries-rb`), no para PyTorch/CUDA genérico, por lo que las GPU compatibles dependen del soporte de dicho runtime.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no se confirma en la información disponible qué GPU consumer están soportadas por el runtime.
- Opciones de despliegue: runtime de Mobilint con el formato MXQv7 (modos `single`, `multi`, `global4`, `global8`). No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de clasificación de imágenes. Para usar el checkpoint original en PyTorch se dispone de `timm/resnet50d.ra2_in1k`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnet50d_ra2_in1k | No disponible (~25,6 M en ResNet-50D estandar) | Imagen, 1.000 clases | Top-1 0,81284 en ImageNet val | Apache-2.0 | Formato MXQv7 en Hugging Face |
| timm/resnet50d.ra2_in1k | ~25,6 M | Imagen, 1.000 clases | Checkpoint de origen; la retencion declarada es del 99,91 % | Apache-2.0 | Pesos PyTorch en Hugging Face |
| Otras CNN de la familia ResNet-50 en timm | ~25,6 M | Imagen, 1.000 clases | No disponible en esta ficha | Apache-2.0 (codigo timm) | Pesos PyTorch en Hugging Face |

La comparación se limita al checkpoint de origen porque la model card no incluye referencias a otros modelos ni a resultados de terceros. Cualquier comparación con arquitecturas más recientes (ViT, ConvNeXt) requeriría datos que no están en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo discriminativo de 1.000 clases fijas de ImageNet-1k: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Riesgo de sesgo heredado del dataset ImageNet-1k: las clases y su distribución reflejan la composición del conjunto de entrenamiento, con desequilibrios conocidos entre categorías.
- Riesgo de error en clases visualmente próximas y en imágenes fuera de dominio (ilustraciones, dominios médicos, satélite), donde la precisión top-1 caerá por debajo del 0,81284 declarado.
- El artefacto está compilado para el toolchain de Mobilint (formato MXQv7, etiqueta `aries-rb`): no es portable a otros runtimes sin volver al checkpoint original de timm.
- La model card advierte de que la licencia del código de timm es Apache-2.0 y que el checkpoint declara Apache-2.0, pero no se registró una comprobación de términos del dataset de entrenamiento (ImageNet-1k); para uso comercial conviene revisar los términos de ImageNet por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación declarada (2026-12-15) es posterior a la del run de evaluación (20261205), lo que conviene verificar antes de adoptarlo en producción.
- No se documentan requisitos de hardware, latencia ni compatibilidad de dispositivos, por lo que el despliegue exige validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/resnet50d_ra2_in1k
- Checkpoint de origen en Hugging Face (timm): https://huggingface.co/timm/resnet50d.ra2_in1k/tree/ea1a9b5ed97c7ca1b1401a81bbf9a19c9044797b
- README del checkpoint de origen: https://huggingface.co/timm/resnet50d.ra2_in1k/blob/ea1a9b5ed97c7ca1b1401a81bbf9a19c9044797b/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet50d_ra2_in1k
