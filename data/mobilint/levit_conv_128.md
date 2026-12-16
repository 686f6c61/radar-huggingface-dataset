# mobilint/LeViT_Conv_128

## Resumen

LeViT_Conv_128 es un modelo de clasificación de imágenes basado en la arquitectura LeViT (Vision Transformer híbrido con convoluciones), originalmente publicado por Facebook AI Research dentro de la librería `timm` como `timm/levit_conv_128.fb_dist_in1k`. Esta ficha corresponde a la versión cuantizada y empaquetada por Mobilint en formato MXQv7 para su acelerador ARIES-RB, distribuida a través de Hugging Face con la librería `mobilint`.

El modelo resuelve la tarea de clasificación de imágenes sobre ImageNet (1000 clases) con un equilibrio entre precisión y eficiencia computacional. Es relevante porque permite desplegar un clasificador ViT compacto en hardware de borde o aceleradores dedicados, con un artefacto de solo 16 MB y una precisión top-1 de 0,78026 sobre las 50 000 imágenes de validación de ImageNet.

La versión publicada soporta los modos de ejecución `single`, `multi`, `global4` y `global8` del runtime de Mobilint, y mantiene el 99,43 % de la precisión top-1 respecto al modelo base, lo que indica una cuantización prácticamente sin pérdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeViT (Vision Transformer híbrido con etapas convolucionales) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint para ARIES-RB) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (artefacto de 16 077 082 bytes, SHA-256 `ed58f6078cdd8e9c3f6f621011727502d56973c881e0c04d5f09a0bc9ccfc219`) |

## Arquitectura y entrenamiento

LeViT_Conv_128 pertenece a la familia LeViT, una arquitectura híbrida que combina bloques convolucionales en las primeras etapas con atención multi-cabeza en las etapas posteriores, diseñada para clasificación de imágenes de alta eficiencia. El sufijo `conv` indica que la variante emplea convoluciones en la etapa inicial en lugar de los parches puramente transformer de otras variantes LeViT. El modelo base `timm/levit_conv_128.fb_dist_in1k` fue entrenado por Facebook AI Research mediante destilación (prefijo `dist`) sobre ImageNet-1k.

La versión distribuida por Mobilint es una cuantización del modelo base al formato MXQv7, generada con su toolchain (hash `2ce0bc8a4676`) y validada en la release check 1.5.1 (run `20261205T091500Z-377a756e`). No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento ni detalles de la cuantización más allá del formato y de la retención de precisión reportada. El modelo soporta los esquemas de inferencia `single`, `multi`, `global4` y `global8`, que corresponden a modos de ejecución del acelerador ARIES-RB.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet.
- Extracción de características visuales (representaciones internas del backbone LeViT).
- Ejecución en el acelerador ARIES-RB de Mobilint en cuatro modos (`single`, `multi`, `global4`, `global8`).
- Inferencia cuantizada con retención del 99,43 % de la precisión top-1 del modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni de entrada de audio o texto.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el artefacto de 16 MB y la cuantización MXQv7 permiten desplegar el modelo en hardware ARIES-RB con latencia baja y consumo reducido, adecuado para cámaras inteligentes o sistemas embebidos.
- Filtrado y moderación de contenido visual: el modelo puede etiquetar imágenes en 1000 categorías para prefiltrar contenido antes de un análisis más profundo.
- Organización automática de bibliotecas de imágenes: clasificación de fotos por categoría para indexación y búsqueda en aplicaciones de gestión de medios.
- Control de calidad industrial: detección de categorías de producto o defectos visuales en líneas de producción, aprovechando el bajo coste de inferencia del modelo cuantizado.
- Preetiquetado en pipelines de anotación: generación de etiquetas iniciales a gran escala para acelerar el etiquetado humano en proyectos de visión por computador.
- Clasificación en tiempo real en sistemas de videovigilancia: el modelo puede procesar fotogramas individuales a alta frecuencia en el acelerador ARIES-RB para detectar categorías de interés.
- Componente de un sistema mayor: uso del backbone LeViT como extractor de características en pipelines de detección o segmentación que requieran un encoder visual ligero.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet (50 000 muestras, val) | Top-1 accuracy | 0,78026 |
| ImageNet (retention vs. modelo base) | Retención top-1 | 99,4291 % |

La evaluación se realizó con la release check 1.5.1 (run `20261205T091500Z-377a756e`, toolchain `2ce0bc8a4676`) sobre el conjunto de validación completo de ImageNet (50 000 muestras, protocolo `imagenet/imagenet-top1@1`). No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el artefacto MXQv7 ocupa 16 077 082 bytes (aproximadamente 15,3 MiB), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: el modelo está orientado al acelerador ARIES-RB de Mobilint; no se especifican GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 es propietario y no se indica soporte para CUDA o ROCm.
- Opciones de despliegue: runtime de Mobilint (librería `mobilint`), con modos `single`, `multi`, `global4` y `global8`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/LeViT_Conv_128 | no disponible | no aplica | Top-1 0,78026 en ImageNet | Apache 2.0 | Hugging Face (formato MXQv7) |
| timm/levit_conv_128.fb_dist_in1k | no disponible | no aplica | Modelo base de referencia | Apache 2.0 | Hugging Face / timm |
| Otras variantes LeViT (p. ej. levit_128s, levit_256) | no disponible | no aplica | no disponible | Apache 2.0 | timm |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas numéricas con alternativas de la misma categoría más allá del modelo base.

## Limitaciones y advertencias

- El modelo está restringido a clasificación de imágenes en las 1000 clases de ImageNet; no generaliza a categorías fuera de ese conjunto sin reentrenamiento.
- El formato MXQv7 es propietario de Mobilint y requiere el runtime `mobilint` y el acelerador ARIES-RB; no es directamente utilizable en GPU convencionales ni en frameworks estándar como PyTorch o ONNX Runtime.
- No se han publicado detalles sobre sesgos del modelo base ni sobre el impacto de la cuantización en clases minoritarias o difíciles.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificaciones erróneas en imágenes fuera de distribución o con condiciones de iluminación y oclusión adversas.
- La licencia Apache 2.0 permite uso comercial, pero el uso del formato MXQv7 puede estar sujeto a los términos del runtime de Mobilint.
- No se dispone de información sobre el número de parámetros, el dataset de entrenamiento ni el proceso de cuantización, lo que limita la reproducibilidad.
- El modelo tiene 9 descargas y 0 likes en Hugging Face, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/LeViT_Conv_128
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/LeViT_Conv_128
