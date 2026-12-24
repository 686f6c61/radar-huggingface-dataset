# epfl-neuroai/encoder-tvsd

## Resumen

`encoder-tvsd` es una familia de cuatro codificadores visuales desarrollada por EPFL NeuroAI que predicen la actividad neuronal del flujo visual ventral del macaco ante una imagen. Concretamente, estiman la multi-unit activity registrada en V1, V4 e IT de dos monos en el THINGS Ventral Stream Spiking Dataset (TVSD), devolviendo un valor por imagen para cada uno de los 1.704 electrodos fiables del dataset.

El modelo no es un LLM ni un generador: es un pipeline de extracción de características y readouts lineales sobre redes visuales preentrenadas de timm (ResNet-18, ResNet-50, ResNet-152, ViT-S, DINOv2-B) y, en la variante más precisa, sobre el módulo de visión de Qwen3-VL-2B-Instruct. Cada variante intercambia precisión por velocidad, desde `tiny` (63 imágenes/s y 6,7 GiB de VRAM en una A100) hasta `accurate` (6,3 imágenes/s y 16,5 GiB), con correlaciones normalizadas por el techo de ruido entre 0,844 y 0,935 según área.

Es relevante ahora porque supera claramente al mejor modelo publicado en el benchmark TVSD (una ResNet-152 entrenada adversariamente sin fine-tuning, con 0,842 / 0,781 / 0,789 en V1 / V4 / IT) y porque separa explícitamente las características reutilizables (`model.features`) de los readouts específicos de estos dos monos, permitiendo reajustar readouts propios para otros registros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder visual con backbone de timm (ResNet-18/50/152, ViT-S, DINOv2-B) y, en la variante `accurate`, el modulo de vision de Qwen3-VL-2B-Instruct; readouts lineales por electrodo |
| Parametros totales | No disponible (el autor indica que el recuento no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a vector; entrada de una imagen por inferencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision, sin salida de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 33,7 GB con todas las variantes; descarga selectiva por `variant`) |

## Arquitectura y entrenamiento

El modelo se compone de dos etapas. Primero, uno o varios backbones visuales congelados extraen características de la imagen: ResNet-18 o ResNet-50 combinadas con ViT-S en `tiny` y `efficient`, ResNet-152 sola en `cnn`, y ResNet-152 + DINOv2-B + la torre de visión de Qwen3-VL-2B en `accurate`. Segundo, unos readouts lineales específicos por electrodo proyectan esas características a la respuesta predicha. La mayor parte del peso de descarga corresponde a los readouts de V1 y V4, cuyas características de entrada tienen una dimensionalidad alta.

Todos los readouts se ajustaron sobre las 22.248 imágenes de entrenamiento de TVSD y se evaluaron sobre sus 100 imágenes de test. La entrada son imágenes PIL (o listas de ellas) procesadas en lotes de 32 por defecto; la salida son tensores float32 con forma `(n_imagenes, n_electrodos)` por mono y área: 437, 247 y 178 electrodos en V1, V4 e IT del monkey N, y 462, 139 y 241 en el monkey F. Se predicen únicamente los electrodos con fiabilidad publicada igual o superior a 0,1, y `model.config.electrode_index` mapea cada salida a su canal 0-based en `THINGS_normMUA.mat`.

La innovación técnica principal es la doble interfaz: los readouts ajustados sirven para los electrodos de estos dos monos, mientras que `model.features(images, "IT")` devuelve las características de entrada del readout para entrenar regresiones propias (ridge recomendada en V1 y V4) sobre otros animales o conjuntos de datos. Como referencia de rendimiento en conjuntos externos, la variante `accurate` alcanza 0,794 en Majaj-Hong V4 (frente a 0,733 de la mejor capa sin fine-tuning), 0,757 en Majaj-Hong IT (frente a 0,731) y 0,479 en MacaqueITBench IT (frente a 0,4).

## Capacidades

- Predicción de multi-unit activity en V1, V4 e IT del flujo visual ventral del macaco, un valor por imagen para cada electrodo fiable.
- Extracción de características intermedias mediante `model.features(images, area)` para reajustar readouts propios.
- Selección de variante en tiempo de carga (`efficient`, `tiny`, `cnn`, `accurate`) sin descargar los pesos de las demás.
- Filtrado por área en la llamada (`areas="IT"`) para devolver solo las predicciones de una región.
- Salida por mono (`monkeyN`, `monkeyF`) y control del tamaño de lote en GPU.
- Soporte de inferencia sin la librería `transformers`, cargando `modeling.py` directamente con `huggingface_hub` y PyTorch.
- No soporta generación de texto, razonamiento, código, tool calling ni agentes: su única función es la extracción de características y la predicción de respuestas neuronales.

## Casos de uso

- Evaluación de candidatos como modelos de la corteza visual: la métrica r / techo de ruido permite comparar backbones (ResNet, ViT, DINOv2, Qwen3-VL) contra la respuesta neuronal real en V1, V4 e IT, y el benchmark TVSD publica la referencia de 0,842 / 0,781 / 0,789 para el mejor modelo previo.
- Banco de pruebas para neurociencia computacional: predicción de respuestas a conjuntos de estímulos nuevos sin necesidad de experimentación animal, usando la variante `efficient` a 53 imágenes/s para cribar miles de imágenes.
- Ajuste de readouts sobre nuevos registros: con `model.features` se pueden entrenar regresiones ridge para V4 e IT de otros monos o electrodos, usando el conjunto de Majaj-Hong o MacaqueITBench como validación, con la variante `accurate` como techo de referencia.
- Integración en pipelines de análisis de datos electrofisiológicos: al alinear las salidas 0-based con los canales de `THINGS_normMUA.mat`, las predicciones se pueden concatenar con las respuestas grabadas para análisis de codificación poblacional.
- Comparativa de representaciones entre encoders visuales: ejecutando el mismo conjunto de imágenes con `cnn` (ResNet-152), `efficient` (ResNet-50 + ViT-S) y `accurate` se traslada la brecha entre backbones a una escala comparable a la biología, útil para decidir qué backbone usar en otros proyectos.
- Selección de estímulos para experimentos: con la variante `tiny` (63 imágenes/s, 6,7 GiB) se pueden filtrar imágenes con gran diferencia de respuesta predicha entre áreas antes de diseñar un experimento, reduciendo el número de sesiones necesarias.
- Docencia y demostraciones: la variante `cnn` (9,3 GiB, 45 imágenes/s) permite enseñar codificación neuronal con un único backbone y un razonamiento más transparente sobre de dónde sale cada predicción.

## Benchmarks y rendimiento

Rendimiento en TVSD (100 imágenes de test): correlación de Pearson por electrodo dividida por el techo de ruido del electrodo, promediada sobre los electrodos del área y sobre los dos monos.

| Variante | Redes de imagen | V1 | V4 | IT | Descarga | Imágenes/s (A100, lote 32) | VRAM |
|---|---|---|---|---|---|---|---|
| `efficient` (por defecto) | ResNet-50 + ViT-S | 0,923 | 0,877 | 0,868 | 6,7 GB | 53 | 8,4 GiB |
| `tiny` | ResNet-18 + ViT-S | 0,924 | 0,876 | 0,865 | 5,1 GB | 63 | 6,7 GiB |
| `cnn` | ResNet-152 | 0,913 | 0,844 | 0,862 | 9,3 GB | 45 | 10,8 GiB |
| `accurate` | ResNet-152 + DINOv2-B + visión de Qwen3-VL-2B | 0,935 | 0,898 | 0,888 | 12,6 GB + 4,3 GB de Qwen | 6,3 | 16,5 GiB |
| Referencia: mejor modelo previo del benchmark TVSD | ResNet-152 adversaria sin fine-tuning | 0,842 | 0,781 | 0,789 | no disponible | no disponible | no disponible |

Generalización a conjuntos externos (r / techo; en MacaqueITBench, r / √reliability):

| Conjunto | `accurate` | `cnn` | `efficient` | `tiny` | Mejor capa sin fine-tuning |
|---|---|---|---|---|---|
| Majaj-Hong V4 | 0,794 | 0,788 | 0,777 | 0,779 | 0,733 |
| Majaj-Hong IT | 0,757 | 0,751 | 0,753 | 0,743 | 0,731 |
| MacaqueITBench IT | 0,479 | 0,474 | 0,474 | 0,474 | 0,4 |

(Los benchmarks habituales de LLM —MMLU, HumanEval, GSM8K— no aplican a este modelo.)

## Requisitos de hardware

- VRAM de inferencia en float32 según la medición del autor en una A100 con lote 32: 6,7 GiB (`tiny`), 8,4 GiB (`efficient`), 10,8 GiB (`cnn`) y 16,5 GiB (`accurate`). No se publican cifras para otras cuantizaciones.
- `tiny` y `efficient` caben en GPU de consumo con 8-12 GB (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti). `cnn` requiere unos 11 GiB. `accurate` necesita más de 16 GiB, por lo que queda fuera de las RTX 4090 solo si se redujera el lote; con lote 32 no está documentado.
- Throughput medido por el autor: 63 imágenes/s (`tiny`), 53 (`efficient`), 45 (`cnn`) y 6,3 (`accurate`) en una NVIDIA A100 con lote 32, extremo a extremo desde imágenes PIL.
- El tamaño de lote es configurable mediante `batch_size` (32 por defecto), lo que permite ajustar el consumo de memoria a GPUs más pequeñas; no se publican cifras de latencia ni throughput para otros lotes.
- Opciones de despliegue: PyTorch con `transformers` y `trust_remote_code=True`, o PyTorch puro cargando `modeling.py` con `huggingface_hub` (sin `transformers`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no tendrían sentido al no ser un modelo de generación de texto.
- La variante `accurate` descarga los pesos de Qwen3-VL-2B (4,3 GB) desde el repositorio de Qwen en una revisión fijada la primera vez que se invoca.

## Comparativa con modelos similares

| Modelo | Tipo | V1 / V4 / IT (TVSD, r / techo) | Ventana de contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `encoder-tvsd` `accurate` | Encoder visual + readouts lineales | 0,935 / 0,898 / 0,888 | No aplica | apache-2.0 | Hugging Face, pesos safetensors |
| `encoder-tvsd` `efficient` | Encoder visual + readouts lineales | 0,923 / 0,877 / 0,868 | No aplica | apache-2.0 | Hugging Face, pesos safetensors |
| `encoder-tvsd` `tiny` | Encoder visual + readouts lineales | 0,924 / 0,876 / 0,865 | No aplica | apache-2.0 | Hugging Face, pesos safetensors |
| Mejor modelo previo del benchmark TVSD (ResNet-152 adversaria) | Red neuronal profunda sin fine-tuning | 0,842 / 0,781 / 0,789 | No aplica | no disponible | Referencia del benchmark, no disponible como pesos en el repositorio |
| Mejor capa de las redes base sin fine-tuning (ResNet/ViT/DINOv2 de timm) | Backbone preentrenado sin readout | 0,733 (Majaj-Hong V4) / 0,731 (Majaj-Hong IT) | No aplica | Licencias de timm, no detalladas aquí | Pesos públicos de timm |

No se dispone de comparación con otros modelos de codificación cerebral fuera de los datos publicados en la model card.

## Limitaciones y advertencias

- Los readouts lineales están ajustados específicamente a los electrodos de dos monos concretos (monkeyN y monkeyF) y a las condiciones de registro de TVSD. Para otros animales, zonas o datasets hay que reajustar un readout propio sobre `model.features`, y las cifras obtenidas en Majaj-Hong y MacaqueITBench son inferiores a las de TVSD.
- Solo se predicen los electrodos con fiabilidad publicada igual o superior a 0,1 (1.704 en total). Los electrodos descartados no tienen predicción asociada.
- El mapeo de salidas a canales depende de `model.config.electrode_index` y de la revisión concreta del repositorio. El autor recomienda revisar el código y fijar `revision` al usar `trust_remote_code=True`, que ejecuta `modeling.py` y los wrappers de `transformers` en la máquina del usuario.
- La variante `accurate` descarga pesos adicionales de Qwen3-VL-2B desde el repositorio de Qwen en una revisión fijada; conviene verificar la licencia de esos pesos por separado antes de uso comercial, aunque la licencia del repositorio es apache-2.0.
- La variante `accurate` es unas diez veces más lenta que `efficient` (6,3 frente a 53 imágenes/s en A100) y requiere 16,5 GiB de VRAM, lo que limita su uso en infraestructura de consumo.
- La variante `cnn` es la más débil en V4 (0,844 frente a 0,877 de `efficient`), por lo que no es recomendable si el foco es esa área.
- No hay información sobre sesgos, idiomas ni comportamiento fuera del dominio de imágenes naturales similar al de THINGS; la generalización a dominios visuales muy distintos no está documentada.
- El repositorio ocupa 33,7 GB en total; las descargas parciales por `variant` son necesarias para no bajarlo completo.
- El recuento de parámetros no está verificado por el autor, por lo que no debe inferirse el tamaño en VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/epfl-neuroai/encoder-tvsd
- Benchmark TVSD: https://multimodal-brain-scaling.epfl.ch
- Artículo del benchmark TVSD: https://arxiv.org/abs/2611.36740
- Artículos citados en el modelo: https://arxiv.org/abs/2411.05712 , https://arxiv.org/abs/2511.21631 , https://arxiv.org/abs/2406.16935
- Modelo base Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Backbones de timm: https://huggingface.co/timm/vit_small_patch16_224.augreg_in21k_ft_in1k , https://huggingface.co/timm/vit_base_patch14_dinov2.lvd142m
