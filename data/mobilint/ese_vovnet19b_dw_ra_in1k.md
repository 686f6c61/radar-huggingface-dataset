# mobilint/ese_vovnet19b_dw_ra_in1k

## Resumen

`ese_vovnet19b_dw_ra_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura VoVNet (Variety of Vision, version ESE con depthwise separable convolutions), originalmente entrenado en ImageNet-1k por el equipo de `timm` (Hugging Face pytorch-image-models) y republicado por Mobilint en formato ONNX/MXQ para su toolchain de compilacion y despliegue en hardware propio (`aries-rb`).

El modelo resuelve la tarea de clasificacion de imagenes en 1.000 clases (ImageNet-1k) con un coste computacional muy reducido: el artefacto publicado ocupa aproximadamente 7,5 MB (7.495.848 bytes), lo que lo hace adecuado para inferencia en el borde y en dispositivos con recursos limitados. No es un modelo generativo ni de lenguaje, sino un clasificador convolucional puro.

Su relevancia radica en que Mobilint publica el artefacto ya compilado y validado (release check 1.5.1, run `20261205T111608Z-a56a6d02`, toolchain `2ce0bc8a4676`) con metricas reproducibles sobre las 50.000 imagenes de validacion de ImageNet: top-1 accuracy de 0,77222, con una retencion del 99,30 % respecto al modelo de referencia. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoVNet (ESE-VoVNet-19B-DW, CNN con depthwise separable convolutions) |
| Parametros totales | no disponible (el artefacto MXQ publicado ocupa 7.495.848 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / MXQv7 (artefacto compilado para `aries-rb`) |

## Arquitectura y entrenamiento

VoVNet es una familia de redes convolucionales disenada para maximizar la reutilizacion de caracteristicas mediante el modulo OSA (One-Shot Aggregation), en el que las capas convolucionales se agregan una sola vez al final del bloque en lugar de concatenarse progresivamente como en DenseNet. La variante `ese_vovnet19b_dw` incorpora convoluciones depthwise separables (sufijo `dw`) y el bloque ESE (Effective Squeeze-and-Excitation), lo que reduce drasticamente el numero de parametros y operaciones manteniendo una precision competitiva. El sufijo `ra_in1k` indica que el checkpoint fue entrenado con el recetario de aumento de datos RandAugment sobre ImageNet-1k.

El entrenamiento se realizo sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imagenes de entrenamiento y 50.000 de validacion), segun declara la model card. No se documenta en la informacion disponible el numero exacto de epocas, el optimizador, la resolucion de entrada ni si hubo fases adicionales de destilacion o fine-tuning. La model card no menciona RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador supervisado. La innovacion tecnica destacable en esta publicacion es el pipeline de compilacion de Mobilint: el checkpoint original de `timm` se convierte a MXQv7 y se valida con un protocolo reproducible (`imagenet/imagenet-top1@1` sobre `imagenet/val/all-50000`), con hashes SHA-256 del artefacto y de las anotaciones de evaluacion.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (top-1 accuracy de 0,77222 sobre las 50.000 muestras de validacion).
- Extraccion de caracteristicas visuales intermedias (el backbone VoVNet es reutilizable como extractor para tareas downstream, aunque la model card no documenta cabeceras alternativas).
- Inferencia en dispositivos de borde mediante el runtime `aries-rb` de Mobilint, con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision-lenguaje: es un clasificador puro de imagenes.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en el borde: el modelo cabe en 7,5 MB en formato MXQv7, por lo que puede desplegarse en camaras IP, drones o dispositivos IoT con NPU `aries-rb` para etiquetar escenas en tiempo real sin depender de la nube.
- Filtrado y moderacion de contenido visual: con un top-1 de 0,77222 en ImageNet, puede usarse como primera etapa de cribado para detectar categorias sensibles (armas, animales peligrosos, contenido no apto) antes de pasar a un modelo mas grande.
- Indexacion y busqueda de imagenes: el backbone VoVNet puede generar embeddings visuales para motores de busqueda por similitud o para organizar bibliotecas fotograficas por categoria.
- Automatizacion de inventario y logistica: clasificacion de productos o paquetes en cintas transportadoras, donde la baja latencia y el reducido consumo de memoria son criticos.
- Preetiquetado en pipelines de anotacion: el modelo actua como etiquetador automatico inicial que un humano revisa despues, acelerando la creacion de datasets propios.
- Prototipado rapido de aplicaciones de vision: al estar disponible en ONNX y con licencia Apache-2.0, un desarrollador puede integrarlo en un pipeline de PyTorch, ONNX Runtime o TensorRT en minutos para validar una idea antes de invertir en un modelo mayor.
- Clasificacion de cultivos o fauna en agricultura de precision: el bajo coste computacional permite ejecutarlo en estaciones de campo alimentadas por bateria o paneles solares.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto de evaluacion |
|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,77222 | `imagenet/val/all-50000` (50.000 muestras) |
| ImageNet-1k | Retencion top-1 | 99,2979 % | respecto al modelo de referencia |

Los datos provienen del release check 1.5.1 de Mobilint (run `20261205T111608Z-a56a6d02`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de top-5 accuracy, latencia, throughput ni comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en el artefacto MXQv7 de 7,5 MB, mas el coste de las activaciones intermedias (dependiente de la resolucion de entrada, no documentada).
- GPU recomendadas: no disponibles en la informacion proporcionada; el artefacto esta compilado para el runtime `aries-rb` de Mobilint, orientado a NPU/aceleradores de borde.
- Cabe en GPU de consumo: si, con margen amplio, dado el reducido tamano del modelo; cualquier GPU con mas de 1 GB de VRAM puede ejecutar el checkpoint original de `timm` en PyTorch.
- Opciones de despliegue: runtime `aries-rb` de Mobilint (modos `single`, `multi`, `global4`, `global8`), ONNX Runtime para el artefacto ONNX, y PyTorch/timm para el checkpoint original `timm/ese_vovnet19b_dw.ra_in1k`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ese_vovnet19b_dw_ra_in1k` (este) | no disponible (artefacto 7,5 MB) | imagen (resolucion no documentada) | 0,77222 | Apache-2.0 | Hugging Face (Mobilint) + timm |
| `timm/ese_vovnet19b_dw.ra_in1k` | no disponible | imagen | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| MobileNetV3-Small | aproximadamente 2,5 M | imagen 224x224 | aproximadamente 0,674 | Apache-2.0 | timm, torchvision |
| ResNet-18 | aproximadamente 11,7 M | imagen 224x224 | aproximadamente 0,697 | BSD-3-Clause | torchvision, timm |
| EfficientNet-B0 | aproximadamente 5,3 M | imagen 224x224 | aproximadamente 0,771 | Apache-2.0 | timm, torchvision |

Los valores de MobileNetV3-Small, ResNet-18 y EfficientNet-B0 son referencias aproximadas de la literatura publica y no provienen de la model card; se incluyen solo como orientacion. El modelo de este ficha se situa en precision cercana a EfficientNet-B0 con un artefacto compilado de menor tamano en disco.

## Limitaciones y advertencias

- Es un clasificador de 1.000 clases de ImageNet: no genera texto, no responde preguntas y no puede usarse como modelo de lenguaje.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea (tasa de error top-1 de aproximadamente 22,8 %) y de sesgo hacia las clases mejor representadas en ImageNet-1k.
- Sesgos conocidos: ImageNet-1k presenta desequilibrios de representacion por clase, geografia y contexto; el modelo hereda esos sesgos y puede degradarse en dominios alejados de las fotos de ImageNet (imagenes medicas, satelitales, industriales).
- Limitaciones de idioma: no aplica; no procesa texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias. La model card advierte de que la publicacion en el repositorio de Mobilint no concede derechos adicionales sobre el checkpoint original de `timm`.
- Caveat para produccion: el artefacto MXQv7 solo es ejecutable con el runtime `aries-rb` de Mobilint; para otros entornos debe usarse el checkpoint ONNX o el original de `timm`. La resolucion de entrada, el preprocesado exacto y los terminos del dataset de entrenamiento (ImageNet-1k) no estan documentados en la informacion disponible, lo que obliga a verificar el preprocesado antes de desplegar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ese_vovnet19b_dw_ra_in1k
- Checkpoint original en timm: https://huggingface.co/timm/ese_vovnet19b_dw.ra_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ese_vovnet19b_dw_ra_in1k
