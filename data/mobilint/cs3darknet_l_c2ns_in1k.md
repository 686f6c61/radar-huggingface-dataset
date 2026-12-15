# mobilint/cs3darknet_l_c2ns_in1k

## Resumen

`cs3darknet_l_c2ns_in1k` es un modelo de clasificacion de imagenes de tipo CSPNet (variante CS3Darknet-L) desarrollado originalmente en la libreria `timm` (PyTorch Image Models) de Hugging Face y redistribuido por Mobilint como un paquete MXQv7 (`aries-rb`) para su despliegue en hardware de aceleracion propio. El checkpoint deriva de un modelo entrenado sobre ImageNet-1k y conserva la licencia Apache-2.0 del proyecto `timm`.

La publicacion de Mobilint no es un modelo nuevo, sino una conversion del checkpoint `timm/cs3darknet_l.c2ns_in1k` a su formato propietario MXQv7 (22 176 230 bytes), acompanada de una verificacion de release (version 1.5.1) que reporta una precision top-1 de 0,80626 sobre las 50 000 imagenes de validacion de ImageNet, con una retencion del 99,68 % respecto al modelo original. Es relevante para desarrolladores que integran clasificadores de imagen de bajo coste computacional en pipelines de inferencia sobre hardware Mobilint, o que necesitan un backbone CS3Darknet-L preentrenado en ImageNet-1k con pesos verificados y trazabilidad de compilacion.

El modelo es puramente de vision por computador (clasificacion de imagen), sin capacidades de generacion de texto, razonamiento, codigo ni multilingues. Su interes practico reside en su tamano reducido y en la disponibilidad de un artefacto compilado para modos de inferencia `single`, `multi`, `global4` y `global8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CSPNet (CS3Darknet-L, familia Darknet con Cross Stage Partial connections) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 precompilado; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (modelo de imagen; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint, directorio `aries-rb/`); checkpoint original en timm en formato PyTorch/safetensors no confirmado en la informacion disponible |
| Tamano del artefacto | 22 176 230 bytes (MXQv7) |
| SHA-256 | `45af251669b279896483ed90879326bc55652508d16eae7334073636eae4778e` |
| Modos de inferencia soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de entrenamiento | ImageNet-1k |
| Libreria / runtime | `mobilint` |
| Pipeline | `image-classification` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia CS3Darknet, una variante de CSPNet (Cross Stage Partial Network) que introduce conexiones parciales entre etapas del backbone Darknet para reducir el coste computacional y mejorar el flujo de gradientes sin perder capacidad de representacion. La variante `l` corresponde a la configuracion "large" de la familia CS3Darknet. El sufijo `c2ns_in1k` indica la configuracion de canales/etapas empleada en `timm` y que el entrenamiento se realizo sobre ImageNet-1k.

Los datos de entrenamiento disponibles se limitan a la indicacion de que el dataset es ImageNet-1k; no se especifica el numero de tokens (no aplica), el numero de epocas, el regimen de aumento de datos, ni si hubo tecnicas de regularizacion como mixup, cutmix o label smoothing. Tampoco se documenta en la informacion proporcionada si el entrenamiento incluyo destilacion, RLHF/DPO (no aplica a vision) u otras innovaciones. La innovacion destacable en esta publicacion es la conversion a MXQv7 con verificacion de release y la preservacion del rendimiento (retencion del 99,68 % en top-1) tras la compilacion para los modos de inferencia de Mobilint.

## Capacidades

- Clasificacion de imagenes en 1 000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales como backbone convolucional (utilizable en tareas downstream de deteccion, segmentacion o retrieval, aunque no se documenta explicitamente en la ficha).
- Inferencia en cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) orientados a distintos niveles de paralelismo o agregacion en hardware Mobilint.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes, modo thinking ni capacidades multilingues.
- No procesa audio ni video de forma nativa.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Mobilint: el artefacto MXQv7 esta compilado para los modos `single`, `multi`, `global4` y `global8`, lo que permite desplegar el modelo directamente en el runtime `mobilint` sin reconversion y con una precision top-1 verificada de 0,80626 sobre ImageNet.
- Filtrado y moderacion de contenido visual: como clasificador de 1 000 categorias con 22 MB de peso, puede integrarse en un pipeline de ingesta para etiquetar o descartar imagenes antes de etapas mas costosas.
- Backbone preentrenado para fine-tuning: al estar entrenado en ImageNet-1k y mantener la licencia Apache-2.0, sirve como punto de partida para tareas de clasificacion especificas con conjuntos de datos propios.
- Clasificacion en el borde (edge) con recursos limitados: el tamano reducido del artefacto (aproximadamente 22 MB) y la arquitectura CSPNet lo hacen adecuado para dispositivos con memoria y computo restringidos.
- Organizacion automatica de bibliotecas de imagenes: etiquetado masivo de fotografias en 1 000 clases para indexacion y busqueda.
- Verificacion de calidad en lineas de produccion industrial: clasificacion de imagenes de inspeccion en categorias predefinidas, siempre que se realice fine-tuning sobre el dominio concreto.
- Componente de un sistema de vision mas amplio: uso como extractor de caracteristicas en cascadas donde una segunda etapa (deteccion, segmentacion o un modelo de lenguaje visual) consume las representaciones o etiquetas producidas.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles provienen del release check 1.5.1 de Mobilint (run `20261205T111608Z-fb368ee2`, toolchain `2ce0bc8a4676`) sobre las 50 000 muestras de validacion de ImageNet:

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet, 50 000 muestras) | 0,80626 |
| Retencion top-1 respecto al modelo original | 99,6835 % |
| Protocolo | `imagenet/imagenet-top1@1` |
| Conjunto de evaluacion | `imagenet/val/all-50000` |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 22 176 230 bytes (aproximadamente 21,1 MiB), pero no se especifica el consumo de memoria en ejecucion ni el esquema de cuantizacion.
- GPU recomendadas: no disponible. El modelo esta empaquetado para el runtime `mobilint` y los modos `aries-rb`, orientados a hardware de aceleracion de Mobilint; no se documenta compatibilidad con GPU comerciales (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime `mobilint` (libreria declarada en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un clasificador de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada para otros backbones CS3Darknet o clasificadores de imagen de tamano similar (por ejemplo, variantes de ResNet, EfficientNet o MobileNet). La unica referencia cuantitativa es la precision top-1 de 0,80626 sobre ImageNet-1k frente al checkpoint original de `timm`, con una retencion del 99,68 %.

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/cs3darknet_l_c2ns_in1k` | no disponible | no aplica | 0,80626 | Apache-2.0 | MXQv7 en Hugging Face (runtime `mobilint`) |
| `timm/cs3darknet_l.c2ns_in1k` (origen) | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | PyTorch/timm |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto, audio ni video, y no ofrece generacion, razonamiento ni tool calling.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas: como cualquier clasificador de ImageNet-1k, puede asignar una de las 1 000 clases con alta confianza a imagenes fuera de distribucion; no se documenta calibracion ni umbral de rechazo.
- Sesgos conocidos: no se documenta analisis de sesgos; el entrenamiento sobre ImageNet-1k hereda los sesgos de ese dataset (representacion desigual de clases y contextos culturales).
- Limitaciones de idioma: no aplica, pero tampoco hay soporte multilingue porque el modelo no maneja texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; la publicacion de Mobilint no concede derechos adicionales sobre el modelo original de `timm`. No se registraron terminos especificos del dataset ImageNet-1k en el onboarding, lo que conviene verificar antes de un uso comercial a gran escala.
- Dependencia de hardware: el artefacto MXQv7 esta compilado para el runtime `mobilint` y los modos `aries-rb`; no se garantiza su ejecucion en otras plataformas sin reconversion.
- Trazabilidad: el modelo fue creado y actualizado el 2026-12-15, con 0 descargas y 0 likes en el momento de la consulta; la validacion externa es limitada.
- No se documentan requisitos de memoria, latencia ni throughput, por lo que las estimaciones de despliegue en produccion deben medirse en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/cs3darknet_l_c2ns_in1k
- Checkpoint original en timm: https://huggingface.co/timm/cs3darknet_l.c2ns_in1k/blob/24c5d1376a5ee438356a09f686b2800ff94e62cf/README.md
- Repositorio PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/cs3darknet_l_c2ns_in1k
