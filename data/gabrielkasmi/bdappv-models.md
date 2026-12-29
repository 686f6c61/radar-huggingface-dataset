# gabrielkasmi/bdappv-models

## Resumen

BDAPPV Models es una colección de modelos de visión por computador para la detección y segmentación de instalaciones fotovoltaicas en cubiertas (rooftop PV) sobre imágenes aéreas. La mantiene Gabriel Kasmi y deriva del conjunto de datos BDAPPV (Kasmi et al., 2023), un recurso abierto con imágenes de dos proveedores: Google y el Institut National de l'Information Géographique et Forestière (IGN) francés.

El repositorio no contiene un único modelo, sino un paquete de artefactos: líneas base de segmentación (DeepLabV3-ResNet101) y clasificación (InceptionV3) por proveedor de imagen, dos modelos de producción integrados en la herramienta DeepPVMapper sobre ortofotos IGN a 20 cm/px, ocho clasificadores ResNet-50 robustificados (Kasmi et al., 2025) y cabezas lineales sobre backbones DINOv3 y ViT-L. El objetivo es mapear energía solar distribuida a escala territorial a partir de fuentes abiertas, algo relevante para planificación energética, estudios de adopción y monitorización de la transición fotovoltaica.

Su interés técnico reside menos en la arquitectura —redes convolucionales clásicas y cabezas lineales— que en la trazabilidad del benchmark: incluye evaluaciones cruzadas entre dominios (entrenar en Google y evaluar en IGN y viceversa), lo que documenta cuantitativamente el problema de cambio de dominio en teledetección. El tamaño del repositorio es de 2,7 GB y la licencia declarada es CC-BY-4.0, con matices importantes sobre los datos de entrenamiento que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3-ResNet101 (segmentación), InceptionV3 (clasificación), ResNet-50 (robustez), SegFormer-B0 (comunidad), cabezas lineales sobre DINOv3 y ViT-L |
| Parametros totales | No disponible de forma agregada; SegFormer-B0 disponible con 3,7 M de parámetros; el resto no se especifica en la información proporcionada |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión; no hay idiomas naturales asociados) |
| Licencia | CC-BY-4.0 para el repositorio; restricciones adicionales por datos de entrenamiento y por el backbone DINOv3 (ver más abajo) |
| Formato de pesos | Checkpoints PyTorch (`.pth`) y `model.py` con utilidades de carga; no se indican pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

La colección se organiza en cuatro bloques. Las líneas base son DeepLabV3-ResNet101 para segmentación e InceptionV3 para clasificación, entrenadas inicialmente desde los checkpoints de Mayer et al. (2022), una versión por proveedor de imagen (Google e IGN). Los modelos de producción son también InceptionV3 + DeepLabV3-ResNet101, aplicados en DeepPVMapper sobre ortofotos IGN a 20 cm/px. Los modelos de investigación son ocho clasificadores ResNet-50 entrenados con distintos métodos de robustificación (Kasmi et al., 2025). Por último, se incluyen modelos de comunidad: un SegFormer-B0 de 3,7 M de parámetros para segmentación sobre IGN y un DeepLabV3 entrenado con ortofotos históricas IGN de GSD variable.

El entrenamiento se realiza sobre el conjunto BDAPPV, con particiones oficiales de entrenamiento y test. La evaluación de las líneas base es cruzada entre proveedores, lo que cuantifica la degradación por cambio de dominio: el segmentador entrenado en Google obtiene IoU 0,884 en el test de Google pero cae a 0,561 en el de IGN; el entrenado en IGN obtiene 0,735 en IGN y 0,657 en Google. En clasificación, el modelo entrenado en Google alcanza exactitud 0,952 en Google y 0,592 en IGN, con una caída particularmente severa de F1 (de 0,949 a 0,306). No se detallan en la información disponible hiperparámetros, aumentación de datos, número de iteraciones ni funciones de pérdida más allá de la referencia al protocolo en `train/README.md`.

## Capacidades

- Segmentación de píxel a píxel de paneles fotovoltaicos en cubiertas sobre imágenes aéreas (DeepLabV3-ResNet101, SegFormer-B0).
- Clasificación binaria de parche o imagen con presencia o ausencia de instalación fotovoltaica (InceptionV3, ResNet-50).
- Evaluación cruzada entre dominios (Google frente a IGN) y, en modelos de comunidad, con ortofotos históricas de resolución variable.
- Robustez frente a cambios de distribución, cubierta mediante los ocho modelos ResNet-50 de Kasmi et al. (2025).
- Integración con la herramienta DeepPVMapper para el mapeo de PV sobre ortofotos IGN a 20 cm/px.
- Adaptación opcional a backbones de gran escala mediante cabezas lineales sobre DINOv3 (7B) y ViT-L.
- No ofrece capacidades de generación de texto, razonamiento lingüístico, código, tool calling, agentes ni visión multimodal más allá de la clasificación y segmentación descritas.

## Casos de uso

- Inventario de fotovoltaica residencial a escala municipal o regional: usar los modelos de producción de DeepPVMapper sobre ortofotos IGN a 20 cm/px para obtener polígonos de paneles por edificio y agregarlos por área censal, con coste de cómputo de inferencia convolutional.
- Planificación eléctrica y estudios de penetración: combinar la segmentación con datos de edificio para estimar superficie instalada y, con factores de conversión de potencia por metro cuadrado, capacidad aproximada por zona.
- Auditoría de registros administrativos: clasificar parches de imagen con el modelo InceptionV3 de IGN para contrastar un censo de instalaciones autodeclaradas, priorizando inspecciones donde la discrepancia sea mayor.
- Investigación sobre cambio de dominio en teledetección: reproducir el protocolo de evaluación cruzada (Google frente a IGN) con los checkpoints de línea base para cuantificar la degradación de rendimiento al transferir modelos entre proveedores de imagen.
- Estudio de robustez a variaciones de imagen: emplear los ocho clasificadores ResNet-50 robustificados para comparar métodos de robustificación bajo perturbaciones de distribución, con resultados publicados en Kasmi et al. (2025).
- Seguimiento histórico de adopción solar: aplicar el DeepLabV3 de comunidad entrenado con ortofotos históricas IGN para estimar la evolución temporal de instalaciones sobre un mismo territorio.
- Experimentos de adaptación con backbone de gran escala: entrenar o ajustar cabezas lineales sobre DINOv3 o ViT-L para evaluar si los backbones auto-supervisados mejoran la segmentación frente a las CNN clásicas.
- Extracción de características para modelos aguas abajo: usar las representaciones de las CNN o de los backbones con cabeza lineal como entrada para estimadores de superficie o de capacidad instalada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la partición de test oficial de BDAPPV:

| Modelo | Tarea | Métrica | Test Google | Test IGN |
|---|---|---|---|---|
| `deeplab_google_best.pth` (DeepLabV3-ResNet101, entrenado en Google) | Segmentación | IoU / F1 | 0,884 / 0,937 | 0,561 / 0,709 |
| `deeplab_ign_best.pth` (DeepLabV3-ResNet101, entrenado en IGN) | Segmentación | IoU / F1 | 0,657 / 0,786 | 0,735 / 0,844 |
| `inception_google_best.pth` (InceptionV3, entrenado en Google) | Clasificación | Exactitud / F1 | 0,952 / 0,949 | 0,592 / 0,306 |
| `inception_ign_best.pth` (InceptionV3, entrenado en IGN) | Clasificación | Exactitud / F1 | 0,543 / 0,153 | 0,640 / 0,451 |

No se han publicado en la información disponible resultados de benchmark para los modelos de producción de DeepPVMapper, los ocho ResNet-50 de robustez, el SegFormer-B0 de comunidad, el DeepLabV3 histórico ni las cabezas lineales sobre DINOv3 y ViT-L.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de orden de magnitud, los checkpoints son los archivos listados en el repositorio de 2,7 GB, que incluye todos los modelos; los ficheros individuales de DeepLabV3-ResNet101 o InceptionV3 son del orden de decenas de megabytes a unos cientos, por lo que la inferencia cabe con holgura en GPU de consumo.
- GPU recomendadas: no disponible en la información proporcionada. Dada la naturaleza convolucional y el tamaño de los modelos, cualquier GPU con al menos 4-8 GB de VRAM sería suficiente para inferencia por lotes; para el backbone DINOv3 7B usado con cabezas lineales se requiere una GPU de gama alta tipo A100/H100 o equivalente, aunque no se documenta en la información disponible.
- Cabe en GPU de consumo: sí para los modelos convolucionales (DeepLabV3, InceptionV3, ResNet-50, SegFormer-B0), con CPU como alternativa viable en lotes pequeños; el backbone DINOv3 de 7B no cabe en GPU de consumo con precisión completa.
- Opciones de despliegue: los pesos están en formato PyTorch (`.pth`) y la carga se realiza mediante `model.py` descargado con `huggingface_hub`. No se documentan exportaciones a TensorRT, ONNX, llama.cpp, vLLM, TGI, Ollama ni otras.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BDAPPV Baselines (`deeplab_google_best.pth` / `deeplab_ign_best.pth`) | Segmentación de PV en cubiertas | DeepLabV3-ResNet101 | No disponible | No aplica | CC-BY-4.0 (con caveat de datos Google CC-BY-NC 4.0) | Hugging Face, repo 2,7 GB |
| BDAPPV Baselines de clasificación (`inception_*_best.pth`) | Clasificación de PV | InceptionV3 | No disponible | No aplica | CC-BY-4.0 (con caveat de datos Google CC-BY-NC 4.0) | Hugging Face |
| BDAPPV SegFormer-B0 (comunidad) | Segmentación de PV en IGN | SegFormer-B0 | 3,7 M | No aplica | CC-BY-4.0 (código MIT) | Hugging Face, subcarpeta `segformer-b0/` |
| BDAPPV DeepLabV3 histórico (comunidad) | Segmentación en ortofotos históricas | DeepLabV3 | No disponible | No aplica | CC-BY-4.0 | Hugging Face, subcarpeta `deeplab-ign-historical/` |

No se dispone de datos en la información proporcionada para comparar contra otros modelos de segmentación de PV publicados fuera de este repositorio.

## Limitaciones y advertencias

- Sesgo de dominio: el rendimiento cae de forma sustancial al cambiar de proveedor de imagen (por ejemplo, F1 de 0,949 a 0,306 en clasificación al transferir de Google a IGN). Los modelos entrenados en IGN también muestran una caída notable en Google (F1 0,153 en clasificación).
- Datos de entrenamiento con licencia no comercial en el caso de Google: los checkpoints entrenados sobre el subconjunto Google derivan de imágenes bajo CC-BY-NC 4.0. Para uso comercial se recomienda preferir los checkpoints entrenados en IGN (imágenes CC-BY 4.0) o evaluar el riesgo legal.
- Licencias de modelos base: las líneas base se inicializan desde checkpoints de Mayer et al. (2022), cuyo repositorio debe consultarse para la licencia de los modelos de partida. Los modelos de comunidad tienen sus propias licencias.
- Backbone DINOv3: las cabezas lineales son CC-BY-4.0, pero el backbone DINOv3 que requieren está sujeto a la DINOv3 License de Meta, no a CC-BY-4.0.
- Ausencia de cuantización documentada: no se publican pesos cuantizados (int8, GGUF, etc.), lo que limita el despliegue en entornos sin PyTorch.
- Riesgo de error en escenas heterogéneas: aunque la model card no lo enumera de forma explícita, las métricas de evaluación cruzada bajas indican que la segmentación y clasificación son sensibles a cambios de sensores, resoluciones y condiciones de imagen; se recomienda validar sobre datos propios antes de usar en producción.
- Cobertura geográfica: los modelos están entrenados sobre BDAPPV, con imágenes de los proveedores Google e IGN, predominantemente de Francia; no se documenta su comportamiento fuera de esa área.
- No hay idiomas naturales asociados hacia los que el modelo pueda mostrar sesgo lingüístico, pero tampoco soporta texto.
- Modelo con muy poca tracción comunitaria (0 descargas, 3 likes en el momento de la consulta); conviene auditar el código de `model.py` antes de ejecutarlo en un entorno propio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gabrielkasmi/bdappv-models
- Conjunto de datos BDAPPV: https://huggingface.co/datasets/gabrielkasmi/bdappv
- Herramienta DeepPVMapper: https://github.com/gabrielkasmi/deeppvmapper
- Artículo de datos BDAPPV (Kasmi et al., 2023): https://doi.org/10.1038/s41597-023-01951-4
- Preprint de 2022 (arXiv:2207.07466): https://arxiv.org/abs/2207.07466
- Artículo de robustez (Kasmi et al., 2025): https://doi.org/10.1017/eds.2025.13
- Artículo de Mayer et al. (2022), modelos base: https://doi.org/10.1016/j.apenergy.2021.118469
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Documentación de las líneas base y protocolo de entrenamiento: `train/README.md` (dentro del repositorio)
- Modelo de comunidad SegFormer-B0: `segformer-b0/README.md` (autor: Ojas Kasana, https://github.com/ojask3150)
- Modelo de comunidad DeepLabV3 histórico: `deeplab-ign-historical/README.md` (Bertrand Grivelet, Pebble Square / Sunsize: https://sunsize.fr)
- Modelos de producción: `deeppvmapper/README.md`
- Modelos de robustez: `robust-pv-mapping/README.md`
- Cabezas lineales sobre DINOv3 y ViT-L: `linear-heads/Dino-7B/README.md` y `linear-heads/ViT-L/README.md`
