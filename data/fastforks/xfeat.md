# fastforks/xfeat

## Resumen

XFeat es un extractor y emparejador de características locales dispersas (sparse feature matching) presentado en CVPR 2024 por Potje et al. Se trata de una red neuronal convolucional ligera que detecta hasta 4096 puntos clave por imagen y genera descriptores de 64 dimensiones, pensada para tareas de correspondencia entre imágenes (image matching) con requisitos computacionales bajos. El repositorio `fastforks/xfeat` es una model card de integración: no aloja pesos propios, sino que documenta cómo la librería fastforks descarga los pesos originales de los autores y los verifica mediante SHA-256.

El modelo resuelve el problema de encontrar correspondencias densas o dispersas entre dos imágenes de una misma escena, devolviendo conjuntos de puntos clave, pares de índices emparejados y puntuaciones de confianza. Es relevante para pipelines de reconstrucción 3D (structure from motion), SLAM visual, emparejamiento de imágenes y registro geométrico, donde la eficiencia en GPU consumer es crítica. La variante `xfeat-lighterglue@1` añade LighterGlue, una versión reducida de LightGlue entrenada específicamente para XFeat, que refina el emparejamiento.

La integración fastforks ofrece dos backends (`portable` y `kernels`) y está marcada como "experimental" en la propia model card. El modelo acepta entradas de cualquier resolución H x W mayor o igual a 32, con padding a múltiplo de 32, y ha sido probado hasta 3000x4000 píxeles con un pico de memoria de aproximadamente 1,0 GiB en una RTX 5060 Ti de 16 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN ligera para detección de puntos clave y descriptores (XFeat); LighterGlue para emparejamiento |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | fp16, fp32 (según benchmarks); no se documentan otras |
| Idiomas soportados | no disponible (modelo de visión, independiente de idioma) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `.pt` (PyTorch); verificación SHA-256 documentada |
| Resolución de entrada | cualquier H x W >= 32, padding a múltiplo de 32 |
| Puntos clave por imagen | hasta 4096 |
| Dimensión del descriptor | 64 |
| Backends | `portable`, `kernels` |
| Salidas | `keypoints1`, `keypoints2`, `pairs`, `scores` |

## Arquitectura y entrenamiento

XFeat emplea una CNN pequeña que actúa como extractor de características: detecta hasta 4096 puntos clave por imagen y produce descriptores de 64 dimensiones por punto. El emparejamiento se realiza como vecinos más cercanos mutuos (mutual nearest neighbours) o mediante LighterGlue, una variante reducida de LightGlue entrenada específicamente para operar sobre los descriptores de XFeat. La variante `xfeat-lighterglue@1` combina ambos componentes: el extractor XFeat y el módulo de emparejamiento LighterGlue.

En cuanto a los datos de entrenamiento, la model card indica que XFeat se entrenó con MegaDepth (colecciones de fotos de Internet con profundidad SfM/MVS) y con deformaciones sintéticas (synthetic warps) de un subconjunto de 20.000 imágenes de COCO 2017. LighterGlue se entrenó con GlueFactory, usando MegaDepth como dataset principal (sin más detalles especificados). No se documenta el número total de tokens ni si hubo RLHF/DPO, ya que no es un modelo de lenguaje. La innovación técnica destacable es la ligereza del extractor y la existencia de un emparejador dedicado (LighterGlue) que reduce el coste frente a LightGlue completo.

## Capacidades

- Extracción de hasta 4096 puntos clave por imagen con descriptores de 64 dimensiones.
- Emparejamiento disperso (sparse matching) mediante vecinos más cercanos mutuos o LighterGlue.
- Emparejamiento denso (dense matching) según la documentación de la tarea "matching".
- Salida de conjuntos de puntos clave de ambas imágenes, pares de índices emparejados y puntuaciones de confianza.
- Procesamiento de imágenes RGB de cualquier resolución H x W >= 32 (con padding a múltiplo de 32).
- Soporte de dos backends: `portable` y `kernels` (kernels CUDA específicos).
- Compatibilidad con `torch.compile` y TensorRT (con matices: TensorRT disponible para `xfeat` con engine fp32; para `xfeat-lighterglue` la API pública no está disponible).
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Reconstrucción 3D y structure from motion: XFeat proporciona correspondencias dispersas entre pares de imágenes que alimentan pipelines de estimación de pose y triangulación; la model card enlaza explícitamente a la sección de structure from motion de fastforks para reconstruir poses de cámara desde una carpeta de imágenes.
- SLAM visual y odometría visual: la baja latencia (8,89 ms en fp16 para 768x1024 con el backend original) y el bajo consumo de memoria (128 MiB asignados) permiten ejecutar el emparejamiento en tiempo real en GPUs consumer.
- Registro de imágenes médicas o satelitales: el emparejamiento denso con puntuaciones de certeza permite alinear pares de imágenes de la misma escena y filtrar correspondencias poco fiables.
- Aumento de realidad y stitching de panorámicas: la detección de hasta 4096 puntos clave por imagen facilita la estimación de homografías y la fusión de imágenes solapadas.
- Indexación y búsqueda visual: los descriptores de 64 dimensiones y los puntos clave pueden usarse para recuperación de imágenes por similitud geométrica en bases de datos de imágenes.
- Preprocesado para fotogrametría y drones: el modelo acepta resoluciones altas (probado hasta 3000x4000 con ~1 GiB de pico), adecuado para imágenes aéreas de alta resolución.
- Prototipado en investigación con `torch.compile`: la compilación reduce el tiempo de 10,6 ms a 5,65 ms en el caso `xfeat` a 768x1024, útil en experimentos que requieren muchas inferencias.

## Benchmarks y rendimiento

La model card proporciona datos de velocidad y memoria, pero no de precisión numérica completa (la tabla de accuracy está truncada en la información disponible). Se presentan los datos de latencia y memoria:

| Modelo | Entrada | Tiempo original fp16 (ms) | Portable (ms) | Kernels (ms) | Memoria pico original (MiB) | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| `xfeat` | 768x1024 | 8,89 | 10,6 | 17,1 | 128 / 174 | 122 / 154 |
| `xfeat-lighterglue` | 768x1024 | 23,6 | 31,8 | 32,8 | 448 / 478 | 444 / 476 |

| Modelo | Carga original (s) | Carga portable (s) | Primera llamada original (s) | Primera llamada portable (s) |
|---|---|---|---|---|
| `xfeat` | 1,51 | 0,16 | 0,63 | 0,74 |
| `xfeat-lighterglue` | 1,46 | 0,25 | 0,69 | 0,68 |

| Modelo | Entrada | Portable (ms) | torch.compile (ms) | TensorRT (ms) | Compilación en frío (s) |
|---|---|---|---|---|---|
| `xfeat` | 768x1024 | 10,6 | 5,65 | 5,50 (fp32) | 30,8 |
| `xfeat-lighterglue` | 768x1024 | 31,8 | 16,2 | no disponible | 39,7 |

Datos medidos en una RTX 5060 Ti de 16 GB (sm_120). La memoria se expresa como asignada / reservada por el allocator de PyTorch. No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K no aplican; métricas de matching como AUC de error de pose están referenciadas pero truncadas en la información disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 122-128 MiB asignados para `xfeat` a 768x1024 en fp16; aproximadamente 444-448 MiB para `xfeat-lighterglue` en la misma resolución. A 3000x4000, pico de ~1,0 GiB asignado y ~1,2 GiB reservado (probado en RTX 5060 Ti 16 GB).
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM para resoluciones moderadas; RTX 5060 Ti 16 GB es el hardware de referencia de los benchmarks. Para resoluciones altas (3000x4000) se recomienda al menos 2 GB libres.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con soporte CUDA (por ejemplo, RTX 3060, RTX 4060, RTX 5060 Ti) para resoluciones típicas.
- Opciones de despliegue: librería fastforks con backends `portable` y `kernels`; soporte de `torch.compile`; TensorRT disponible para `xfeat` (engine fp32) pero no para `xfeat-lighterglue` vía API pública. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia: 8,89 ms (original fp16), 10,6 ms (portable), 17,1 ms (kernels) para `xfeat` a 768x1024; 23,6 ms (original fp16), 31,8 ms (portable), 32,8 ms (kernels) para `xfeat-lighterglue`. Con `torch.compile`: 5,65 ms y 16,2 ms respectivamente. Throughput no documentado explícitamente.

## Comparativa con modelos similares

| Modelo | Tipo | Puntos clave | Descriptor | Emparejador | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| XFeat (este repo) | CNN dispersa | hasta 4096 | 64 dim | mutual NN / LighterGlue | Apache-2.0 | fastforks, pesos originales |
| LightGlue | Transformer disperso | variable | variable | LightGlue | no disponible en la información | no disponible |
| LoFTR | Denso (Transformer) | denso | denso | LoFTR | no disponible en la información | no disponible |
| DeDoDe | Denso | denso | denso | DeDoDe | no disponible en la información | no disponible |

La model card menciona LightGlue, LoFTR y DeDoDe como comparadores en la sección de accuracy (con configuración MegaDepth-1500 y valores por defecto de sus cards), pero los resultados numéricos están truncados en la información disponible. No se dispone de datos comparativos completos de precisión, contexto ni rendimiento frente a estos modelos.

## Limitaciones y advertencias

- Repositorio experimental: la propia model card marca la integración como "experimental"; no debe asumirse estabilidad de API ni de resultados en producción.
- No aloja pesos: el repositorio es solo una model card; los pesos se descargan de enlaces de los autores y se verifican por SHA-256. Si los enlaces originales cambian o desaparecen, la integración puede fallar.
- Licencia del código original: la model card indica "research-use package; check them before any other use" y que las cadenas de licencia del código original se registran tal cual; aunque el código y los pesos figuran como Apache-2.0, conviene verificar los ficheros de licencia antes de uso comercial.
- Sin datos de sesgo: no se documentan sesgos conocidos, pero al entrenarse con MegaDepth y COCO 2017, puede heredar sesgos de esas colecciones (escenas, iluminación, geografía).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el emparejamiento puede producir correspondencias falsas; las puntuaciones de confianza y el filtrado RANSAC son necesarios.
- Limitaciones de resolución: la entrada debe ser H x W >= 32 y se aplica padding a múltiplo de 32; resoluciones muy altas aumentan la memoria (probado hasta 3000x4000 con ~1 GiB).
- TensorRT no disponible para `xfeat-lighterglue` vía API pública, lo que limita optimizaciones en ese variante.
- Sin soporte de texto, tool calling, agentes ni multilingüismo: no es un modelo de lenguaje y no debe evaluarse con benchmarks de NLP.
- Los benchmarks de precisión están truncados en la información disponible; no se pueden verificar los valores AUC de error de pose frente a los comparadores.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/xfeat
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original (accelerated_features): https://github.com/verlab/accelerated_features (commit `e92685f57f83`)
- Pesos `xfeat.pt`: https://github.com/verlab/accelerated_features/raw/e92685f57f8318b18725c5c8c0bd28c7fe188d9a/weights/xfeat.pt
- Pesos `xfeat-lighterglue.pt`: https://github.com/verlab/accelerated_features/raw/e92685f57f8318b18725c5c8c0bd28c7fe188d9a/weights/xfeat-lighterglue.pt
- Fichero de licencia original: https://github.com/verlab/accelerated_features/blob/e92685f57f8318b18725c5c8c0bd28c7fe188d9a/LICENSE
- README original: https://github.com/verlab/accelerated_features/blob/e92685f57f8318b18725c5c8c0bd28c7fe188d9a/README.md#license
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matching/models/xfeat/card.toml
- Sección structure from motion: ../sfm.md (referencia relativa en la model card)
