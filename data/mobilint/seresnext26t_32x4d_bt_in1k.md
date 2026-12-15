# mobilint/seresnext26t_32x4d_bt_in1k

## Resumen

`seresnext26t_32x4d_bt_in1k` es una conversión a formato MXQ (ONNX empaquetado para el runtime `mobilint`) del conocido clasificador de imágenes SE-ResNeXt-26-T 32x4d, originalmente entrenado en ImageNet-1k y publicado en la librería `timm` de Hugging Face. El modelo lo redistribuye la empresa Mobilint dentro de su catálogo de modelos verificados para sus aceleradores NPU (plataforma Aries-RB), con el objetivo de ofrecer una versión lista para desplegar en hardware de inferencia propio sin necesidad de recompilar desde PyTorch.

Se trata de una red convolucional de tipo ResNeXt con bloques de atención de canal Squeeze-and-Excitation (SE), una arquitectura clásica de visión por computador diseñada para clasificación de imágenes en 1.000 clases. El checkpoint ocupa unos 42,5 MB (pesos cuantizados) y mantiene una precisión top-1 de 78,576 % sobre las 50.000 imágenes de validación de ImageNet, lo que supone una retención del 99,79 % respecto al modelo original en precisión.

Su relevancia actual es limitada fuera del ecosistema Mobilint: no es un modelo de lenguaje ni un modelo fundacional, sino un clasificador de imagen de tamaño medio pensado para integración en pipelines de visión embebida o en servidores con aceleradores Aries-RB. Para desarrolladores que ya trabajan con el toolchain de Mobilint, ofrece un artefacto reproducible con hash y métricas de release verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNeXt (ResNeXt con bloques Squeeze-and-Excitation), 26 capas, ancho 32x4d |
| Parametros totales | no disponible (el checkpoint MXQ ocupa 42.514.530 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos soportados: single, multi, global4, global8 |
| Idiomas soportados | no disponible (clasificación de imágenes, sin etiquetas de idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (empaquetado sobre ONNX); origen PyTorch/timm |

## Arquitectura y entrenamiento

La arquitectura subyacente es SE-ResNeXt-26-T con cardinalidad 32 y ancho 4d, un diseño de red convolucional con conexiones residuales agrupadas y módulos de Squeeze-and-Excitation que recalibran los canales de forma adaptativa. El entrenamiento original procede de `timm` sobre ImageNet-1k, con el pipeline estándar de aumentos de datos y optimización de la librería; la model card no detalla hiperparámetros, número de épocas ni composición exacta del dataset más allá de indicar "imagenet-1k".

La contribución de Mobilint no es el entrenamiento sino la conversión y validación: el checkpoint se ha compilado con su toolchain (hash `2ce0bc8a4676`, release 1.5.1) al formato MXQv7, con esquema de inferencia `all` y cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) que permiten distintos grados de paralelismo o agrupación en el acelerador. La evaluación de release se ejecutó sobre las 50.000 muestras de validación de ImageNet con hashes de anotaciones y listas de muestras registrados, lo que aporta trazabilidad reproducible.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el runtime `mobilint` sobre aceleradores Aries-RB.
- Cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) para ajustar el despliegue al hardware disponible.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingües ni modo de razonamiento (thinking).
- No incluye detección de objetos, segmentación ni captioning: únicamente etiquetado de imagen completa.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores Aries-RB: el modelo se carga directamente en formato MXQv7 y se ejecuta con el runtime `mobilint` sin conversión adicional, lo que simplifica el despliegue en entornos donde ya existe hardware Mobilint.
- Filtrado previo en pipelines de visión: usar el clasificador como etapa de triaje para descartar o etiquetar imágenes antes de pasarlas a modelos más costosos (detección, OCR, segmentación), aprovechando su bajo coste computacional (42,5 MB de pesos).
- Moderación de contenido por categorías ImageNet: clasificar imágenes subidas por usuarios en categorías amplias (animales, objetos, escenas) para aplicar reglas de negocio o enrutar a revisión humana.
- Indexación y búsqueda visual: generar etiquetas de clase para organizar grandes colecciones de imágenes en un catálogo o motor de búsqueda basado en metadatos.
- Validación de calidad en cámaras industriales: comprobar que el objeto capturado pertenece a la clase esperada en una línea de producción, usando el modelo como comprobación rápida de presencia y tipo.
- Benchmarking de hardware: emplear el modelo como carga de referencia reproducible (con hash y métricas de release conocidas) para medir latencia y throughput de aceleradores Aries-RB en los distintos modos (`single`, `multi`, `global4`, `global8`).
- Prototipado de clasificadores personalizados: partir de este checkpoint como base congelada o para fine-tuning en dominios específicos antes de recompilar al formato MXQ.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,78576 (78,576 %) | ImageNet val | 50.000 |
| Retencion top-1 vs. original | 99,789 % | ImageNet val | 50.000 |

Datos procedentes del release check 1.5.1 (run `20261205T111608Z-b98448df`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint MXQv7 ocupa 42.514.530 bytes (~40,5 MiB), por lo que el espacio de pesos es reducido y el consumo dominante será el de activaciones y buffers del runtime.
- GPU recomendadas: el modelo está orientado a aceleradores Aries-RB de Mobilint; no se especifican GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Compatibilidad con GPU de consumo: no confirmada; al ser un formato MXQv7 propietario, no es directamente ejecutable en CUDA sin el runtime `mobilint`.
- Opciones de despliegue: runtime `mobilint` (librería `mobilint`, modos `single`, `multi`, `global4`, `global8`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seresnext26t_32x4d_bt_in1k (este) | no disponible (42,5 MB en MXQ) | imagen (clasificacion) | 78,576 % (release check Mobilint) | Apache-2.0 | Hugging Face (mobilint) |
| timm/seresnext26t_32x4d.bt_in1k | no disponible en la informacion | imagen (clasificacion) | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |
| Otras variantes SE-ResNeXt de timm | no disponible | imagen (clasificacion) | no disponible | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita al modelo upstream de `timm` del que deriva; no se dispone de cifras de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador cerrado a las 1.000 clases de ImageNet-1k; no reconoce categorías fuera de ese vocabulario.
- Riesgo de alucinación en el sentido de falsos positivos: puede asignar una clase ImageNet con alta confianza a imágenes fuera de distribución; se recomienda umbral de confianza y validación en el dominio objetivo.
- Sesgos heredados del dataset ImageNet-1k (sesgos de representación de clases, geográficos y culturales); no se documentan análisis de sesgo en la model card.
- El formato MXQv7 es propietario de Mobilint: la portabilidad a otros runtimes (PyTorch, ONNX Runtime estándar, TensorRT) no está garantizada por este artefacto.
- La licencia Apache-2.0 se declara en la model card del checkpoint y en el código de timm; no se registró una finding sobre los términos del dataset de entrenamiento (ImageNet-1k), por lo que el uso comercial debe revisarse contra los términos de ImageNet.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- No se proporcionan métricas de robustez (corrupción, adversariales), calibración ni rendimiento fuera de ImageNet.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/seresnext26t_32x4d_bt_in1k
- Modelo upstream en timm: https://huggingface.co/timm/seresnext26t_32x4d.bt_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/seresnext26t_32x4d_bt_in1k
