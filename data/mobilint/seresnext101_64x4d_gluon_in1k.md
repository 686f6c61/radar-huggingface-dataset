# mobilint/seresnext101_64x4d_gluon_in1k

## Resumen

`seresnext101_64x4d_gluon_in1k` es una conversión a formato MXQ del modelo de clasificación de imágenes SE-ResNeXt-101 64x4d entrenado con Gluon en ImageNet-1k, publicado por mobilint dentro de su catálogo de modelos empaquetados para su toolchain de compilación e inferencia (release check 1.5.1). El modelo original procede del repositorio `timm` (PyTorch Image Models) de Hugging Face, y esta variante redistribuye los pesos en un formato propietario MXQv7 junto con artefactos de verificación de precisión.

Se trata de una red convolucional con bloques de atención de canal (Squeeze-and-Excitation) y convoluciones agrupadas, pensada exclusivamente para clasificación de imágenes en 1.000 clases de ImageNet. No es un modelo generativo ni multimodal: no procesa texto, no tiene ventana de contexto y no soporta tool calling.

Su relevancia es de infraestructura más que algorítmica: permite desplegar un backbone convolucional clásico con precisión verificada (top-1 de 0,80776 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,87 % respecto al modelo de referencia) en el runtime de mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SE-ResNeXt-101 64x4d (CNN con Squeeze-and-Excitation y convoluciones agrupadas) |
| Parámetros totales | no disponible en la información proporcionada (la arquitectura ResNeXt-101 64x4d ronda los 83 M, dato no confirmado en la ficha) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (código de timm y model card del checkpoint original) |
| Formato de pesos | MXQv7 (429.165.993 bytes, SHA-256 `74272ed5a3767d6e0ac87531005f5214696d65bd97cee202c1c75d4a2cf00f30`); el repositorio ocupa 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es SE-ResNeXt-101 64x4d, una red residual profunda de 101 capas con cardinalidad 64 y ancho de grupo 4d, a la que se añaden módulos Squeeze-and-Excitation que recalibran los canales mediante un mecanismo de atención global. El entrenamiento original se realizó sobre ImageNet-1k con la receta Gluon (`gluon_in1k`), tal como indica el sufijo del identificador.

La contribución de mobilint no es el entrenamiento sino el empaquetado: el checkpoint se compila a MXQv7 mediante su toolchain (hash `2ce0bc8a4676`) y se valida con un *release check* (versión 1.5.1, ejecución `20261205T111608Z-88622c43`) sobre el conjunto de validación completo de ImageNet. El modo de compilación declarado es `inference_scheme: all` y se soportan cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), que en la práctica corresponden a distintas configuraciones de paralelismo o agregación de cómputo en el runtime de aceleración de mobilint. No se documentan detalles de aumentación de datos, optimizador ni número de épocas en la información disponible.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (predicción top-1 y top-k).
- Extracción de características visuales mediante el backbone convolucional, reutilizable para tareas de visión por computador aguas abajo.
- Inferencia en cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`.
- Verificación de integridad y reproducibilidad mediante SHA-256 y artefactos de evaluación con hashes de anotaciones y de lista de muestras.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües, visión generativa, audio ni modo de razonamiento explícito.

## Casos de uso

- Moderación de contenido visual en plataformas: clasificar imágenes subidas por usuarios en categorías de ImageNet como filtro previo a revisión humana, aprovechando la baja latencia de una CNN frente a modelos generativos.
- Etiquetado automático de catálogos de e-commerce: asignar categorías gruesas a fotografías de producto antes de un clasificador específico de dominio, usando el modelo como extractor de características congelado.
- Indexación y búsqueda visual: generar embeddings del backbone SE-ResNeXt para construir un índice vectorial de imágenes y recuperar elementos similares por distancia coseno.
- Control de calidad en líneas de producción: clasificación de piezas o defectos en imágenes industriales tras un ajuste fino de la cabeza de clasificación sobre datos propios.
- Filtrado previo en pipelines de visión: descartar imágenes irrelevantes o corruptas antes de alimentar modelos más costosos (detección, segmentación o modelos multimodales), reduciendo el coste computacional total.
- Benchmarking de hardware de inferencia: emplear el modelo como carga de trabajo de referencia con precisión conocida (top-1 0,80776) para medir throughput y latencia de aceleradores compatibles con el runtime de mobilint.
- Investigación en visión por computador: servir como baseline reproducible con licencia permisiva para comparar arquitecturas convolucionales frente a Vision Transformers en ImageNet-1k.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Conjunto de evaluación |
|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,80776 | `imagenet/val/all-50000` (50.000 muestras) |
| ImageNet-1k | Retención de top-1 respecto a la referencia | 99,87388412176365 % | Mismo conjunto |

Protocolo declarado: `imagenet/imagenet-top1@1`. No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto MXQv7 ocupa 429.165.993 bytes (aproximadamente 409 MiB), por lo que el peso en memoria es inferior a 0,5 GB y el consumo total dependera del runtime y del tamaño de lote.
- GPU recomendadas: no disponible. El modelo está empaquetado para el runtime de mobilint (etiqueta `aries-rb`), por lo que las plataformas compatibles son las soportadas por dicho toolchain; no se documentan GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no hay confirmación en la información proporcionada sobre compatibilidad con GPUs de consumo estándar.
- Opciones de despliegue: runtime de mobilint con soporte MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje y no aplicables a este caso).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/seresnext101_64x4d_gluon_in1k` | no disponible (ResNeXt-101 64x4d) | no aplica | 0,80776 (verificado en MXQv7) | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/seresnext101_64x4d.gluon_in1k` | no disponible en la ficha | no aplica | no disponible en la ficha | Apache-2.0 | Hugging Face, pesos PyTorch/timm |
| Otras variantes SE-ResNeXt de timm (p. ej. 50 32x4d) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face, timm |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único dato numérico verificable es el top-1 de 0,80776 de esta variante.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en 1.000 clases de ImageNet; no generaliza a texto, audio ni a categorías fuera de ese vocabulario sin reentrenamiento.
- Riesgo de sesgo heredado del dataset ImageNet-1k: desequilibrios de representación por clase, cultura y contexto fotográfico.
- Riesgo de error en imágenes fuera de distribución (iluminación extrema, dominios médicos o industriales, estilos no naturales); la precisión de 0,80776 corresponde a la distribución de validación de ImageNet.
- El formato MXQv7 es específico del toolchain de mobilint: no es directamente cargable en PyTorch, ONNX Runtime o TensorFlow sin conversión, lo que limita la portabilidad.
- La licencia Apache-2.0 del código de timm y de la model card del checkpoint es permisiva para uso comercial, pero la model card advierte de que no se registraron términos específicos del dataset de entrenamiento en el proceso de incorporación; conviene revisar las condiciones de uso de ImageNet-1k para despliegues comerciales.
- No se documentan métricas de calibración, robustez ante corrupción ni comportamiento en cuantizaciones distintas de las declaradas (`single`, `multi`, `global4`, `global8`).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/seresnext101_64x4d_gluon_in1k
- Checkpoint original en timm: https://huggingface.co/timm/seresnext101_64x4d.gluon_in1k/tree/d5c03bddf85df71edbb36eb5888cf05a09b30918
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Model card original: https://huggingface.co/timm/seresnext101_64x4d.gluon_in1k/blob/d5c03bddf85df71edbb36eb5888cf05a09b30918/README.md
- Carpeta del modelo en el archivo de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/seresnext101_64x4d_gluon_in1k
