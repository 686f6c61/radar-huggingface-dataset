# mobilint/regnetx_064_pycls_in1k

## Resumen

`regnetx_064_pycls_in1k` es un clasificador de imágenes basado en la arquitectura RegNetX-6.4GF, originalmente entrenado por el equipo de `pytorch-image-models` (timm) sobre ImageNet-1k y redistribuido por Mobilint como un artefacto ONNX/MXQ listo para su compilador y runtime `aries-rb`. No es un modelo de lenguaje: es un backbone convolucional de visión pensado para tareas de clasificación de imagen a 224x224 con 1.000 clases.

El modelo resuelve el problema de clasificación de imagen genérica en entornos de despliegue con aceleradores de Mobilint, ofreciendo un checkpoint ya compilado y verificado (release check 1.5.1) con una precisión top-1 de 0,78986 sobre las 50.000 muestras de validación de ImageNet. Su relevancia radica en que permite reproducir el rendimiento del checkpoint original de timm (retención del 99,91 % de la precisión top-1) dentro del ecosistema `aries-rb`, con modos de ejecución `single`, `multi`, `global4` y `global8`.

La ficha cubre tanto el modelo upstream (RegNetX-6.4GF, entrenado con receta `pycls` sobre ImageNet-1k) como el artefacto redistribuido por Mobilint en formato MXQv7, que es el que realmente se descarga desde Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX (red convolucional de la familia RegNet, diseño X) |
| Parametros totales | no disponible (el repo ocupa 0,1 GB; el binario MXQ pesa 119.394.321 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 precompilado; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (no aplica; clasificación de imagen) |
| Licencia | MIT (checkpoint); código timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX/MXQ para runtime `aries-rb`); el checkpoint upstream de timm está en formato PyTorch/safetensors |
| Tarea | image-classification (ImageNet-1k, 1.000 clases) |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `2776ae29003aa310b393e3c23c7d1bfefdf54c54f4df46cbd118ec1344b17e6c` |

## Arquitectura y entrenamiento

RegNetX es una familia de redes convolucionales descubierta mediante búsqueda de diseño (Design Space Design) por Facebook AI Research, publicada en «Designing Network Design Spaces» (Radosavovic et al., 2020). A diferencia de ResNet o EfficientNet, RegNet parametriza el ancho y la profundidad de cada etapa con una función lineal cuantizada, lo que produce arquitecturas más simples y regulares. La variante `regnetx_064` corresponde a un presupuesto de ~6,4 GFLOPs, con bloques residuales de tipo bottleneck y activaciones ReLU.

El entrenamiento upstream sigue la receta `pycls` de timm sobre ImageNet-1k: aumento de datos estándar (RandomResizedCrop, flipping, color jitter), optimizador SGD con momentum, cosine decay y regularización con weight decay y label smoothing. No se documenta en la información disponible el número exacto de épocas, tokens ni si hubo técnicas de destilación o entrenamiento adicional. El artefacto de Mobilint se obtiene compilando el checkpoint de timm al formato MXQv7 mediante su toolchain (`2ce0bc8a4676`), con un esquema de inferencia `all` y verificación de retención de precisión (99,91 % respecto al original).

## Capacidades

- Clasificación de imagen en 1.000 clases de ImageNet-1k.
- Extracción de características visuales (backbone convolucional) para tareas downstream como detección, segmentación o recuperación de imagen, si se reutiliza el checkpoint upstream de timm.
- Ejecución en runtime `aries-rb` de Mobilint con cuatro modos de compilación (`single`, `multi`, `global4`, `global8`), orientados a distintos esquemas de paralelismo o batching del acelerador.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo «thinking» ni de entrada multimodal más allá de la imagen.

## Casos de uso

- Clasificación automática de imágenes en pipelines de producción sobre aceleradores Mobilint: el artefacto MXQv7 ya está compilado y verificado, por lo que se puede desplegar directamente en el runtime `aries-rb` sin recompilar, obteniendo ~78,99 % top-1 en ImageNet.
- Filtrado y moderación de contenido visual: usar el clasificador como primera etapa para etiquetar imágenes en categorías ImageNet y derivar reglas de moderación o enrutado.
- Etiquetado automático de datasets: generar pseudo-etiquetas ImageNet para conjuntos no anotados y acelerar la curación de datos de entrenamiento.
- Backbone para transfer learning: reutilizar el checkpoint upstream de timm (`regnetx_064.pycls_in1k`) y sustituir la cabeza de clasificación para tareas específicas de dominio (detección de defectos, clasificación médica, etc.).
- Benchmarking de hardware: emplear el modelo como carga de referencia para medir throughput y latencia de los aceleradores Mobilint en los distintos modos (`single`, `multi`, `global4`, `global8`).
- Sistemas de recuperación de imagen: extraer embeddings de la penúltima capa para búsqueda por similitud visual en catálogos o archivos fotográficos.
- Clasificación en el borde (edge): al ser un modelo convolucional de ~6,4 GFLOPs y 0,1 GB de artefacto, es apto para dispositivos con recursos limitados si el runtime `aries-rb` está disponible.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,78986 | val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-fabe41d3`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | retención top-1 | 99,91398284716776 % | val | Respecto al checkpoint original de timm |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas oficiales con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto MXQ pesa ~119 MB, por lo que la huella de memoria en inferencia es del orden de unos cientos de MB incluyendo buffers de activación.
- GPU recomendadas: el artefacto está compilado para el runtime `aries-rb` de Mobilint, por lo que el despliegue previsto es sobre aceleradores Mobilint; no se documenta compatibilidad con GPU NVIDIA/AMD genéricas.
- Cabe en GPU de consumo: el checkpoint upstream de timm (RegNetX-6.4GF) sí cabe en cualquier GPU consumer (RTX 3060 o superior) si se ejecuta con PyTorch, pero el artefacto MXQv7 redistribuido está orientado a `aries-rb`.
- Opciones de despliegue: runtime `aries-rb` de Mobilint para el MXQv7; PyTorch/timm para el checkpoint original; exportación a ONNX posible desde timm.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnetx_064_pycls_in1k (este) | no disponible (~6,4 GFLOPs) | Imagen 224x224 | 0,78986 (medido en MXQv7) | MIT (checkpoint) / Apache-2.0 (código timm) | Hugging Face (Mobilint y timm) |
| regnetx_032_pycls_in1k | no disponible | Imagen 224x224 | no disponible | MIT / Apache-2.0 | Hugging Face (timm) |
| resnet50 | ~25,6 M | Imagen 224x224 | ~0,76 (referencia pública) | BSD-3 / Apache-2.0 | Amplia |
| efficientnet_b0 | ~5,3 M | Imagen 224x224 | ~0,77 (referencia pública) | Apache-2.0 | Amplia |

Nota: los valores de ResNet-50 y EfficientNet-B0 son referencias públicas habituales y no provienen de la información proporcionada; se incluyen solo como orientación. No se dispone de comparativas oficiales del artefacto Mobilint frente a estas alternativas.

## Limitaciones y advertencias

- Es un clasificador de 1.000 clases de ImageNet: no generaliza a categorías fuera de ese vocabulario sin reentrenamiento o ajuste fino.
- Riesgo de sesgo heredado de ImageNet-1k (desequilibrios de clase, sesgos geográficos y culturales en las anotaciones).
- Riesgo de alucinación de etiquetas: el modelo siempre asigna una de las 1.000 clases, incluso ante imágenes fuera de distribución; conviene umbralizar la confianza.
- La licencia del checkpoint es MIT, pero el código de timm es Apache-2.0; la publicación de Mobilint no concede derechos adicionales. Verificar términos del dataset ImageNet-1k para uso comercial.
- El artefacto redistribuido está en formato MXQv7 y depende del runtime `aries-rb`; no es directamente ejecutable en PyTorch, ONNX Runtime estándar ni llama.cpp.
- No se documentan métricas de calibración, robustez a perturbaciones ni rendimiento en dominios distintos de ImageNet.
- El modelo no procesa texto ni audio; cualquier uso multimodal requiere combinar con otros componentes.

## Enlaces

- Hugging Face (Mobilint): https://huggingface.co/mobilint/regnetx_064_pycls_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/regnetx_064.pycls_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnetx_064_pycls_in1k
- Paper de RegNet (Designing Network Design Spaces): no disponible en la información proporcionada.
