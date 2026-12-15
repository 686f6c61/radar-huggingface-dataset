# mobilint/eca_resnext26ts_ch_in1k

## Resumen

`eca_resnext26ts_ch_in1k` es un modelo de clasificacion de imagenes publicado por Mobilint en formato ONNX/MXQ, derivado del checkpoint `eca_resnext26ts.ch_in1k` de la libreria `timm` (PyTorch Image Models). Se trata de una red convolucional de la familia ResNeXt con atencion de canales eficiente (ECA, Efficient Channel Attention) y entrenada sobre ImageNet-1k. El modelo no es un LLM: es un clasificador de imagenes de proposito general, orientado a despliegue en el runtime propietario de Mobilint (`mobilint`, familia `aries-rb`).

La relevancia de esta publicacion radica en que Mobilint redistribuye el checkpoint original de `timm` empaquetado en su formato MXQv7, con modos de ejecucion `single`, `multi`, `global4` y `global8`, y con una verificacion de release documentada (release 1.5.1, run `20261205T111608Z-a3267bd9`, toolchain `2ce0bc8a4676`). El modelo reporta una top-1 accuracy de 0,7746 sobre las 50.000 imagenes de validacion de ImageNet, con una retencion del 99,30 % respecto al modelo de referencia.

El repositorio tiene un tamano de 0,0 GB (el artefacto MXQ ocupa 17.552.103 bytes) y no registra descargas ni likes en el momento de la consulta. La licencia declarada es Apache-2.0, heredada del codigo de `timm` y de la model card del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNeXt con Efficient Channel Attention (ECA), familia `eca_resnet` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no secuencial) |
| Tipos de cuantizacion | no disponible (artefacto en formato MXQv7; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); origen en `timm`/PyTorch |
| Entrada | Imagen (clasificacion ImageNet-1k, 1.000 clases) |
| Tamano del artefacto | 17.552.103 bytes (SHA-256 `685ed7d4835078024557be367a10ec0bebda9e747eac852bd4dcbb10173c0793`) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Variante | `eca-mul-a16-setcal` |
| Esquema de inferencia | `all` |

## Arquitectura y entrenamiento

El modelo es una red convolucional de la familia ResNeXt con bloques de atencion de canales ECA (Efficient Channel Attention). La variante `eca_resnext26ts.ch_in1k` de `timm` corresponde a un ResNeXt-26 con "deep stem" y atencion ECA, disenada para clasificacion de imagenes a resolucion ImageNet. La atencion ECA aplica una convolucion 1D ligera sobre las estadisticas globales de cada canal para recalibrar las caracteristicas sin introducir las capas fully-connected del modulo SE clasico, lo que reduce parametros y coste computacional.

El entrenamiento se realizo sobre ImageNet-1k, segun la model card del checkpoint original. No se dispone de informacion sobre el numero exacto de tokens (no aplica), composicion del dataset mas alla de ImageNet-1k, ni sobre tecnicas de ajuste fino adicionales (RLHF/DPO no aplican a un clasificador). La publicacion de Mobilint no anade entrenamiento propio: es un reempaquetado y verificacion del checkpoint de `timm` en su formato MXQv7 para el runtime `aries-rb`. La innovacion tecnica destacable es la propia cadena de compilacion y verificacion de Mobilint, que documenta la retencion de accuracy tras la conversion (99,30 % de la top-1 original).

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales intermedias (representaciones de capas convolucionales), util para transfer learning.
- Inferencia en modo `single`, `multi`, `global4` y `global8` dentro del runtime de Mobilint.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo "thinking", audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en produccion embebida: el modelo se despliega en el runtime `aries-rb` de Mobilint con modos `single`/`multi`/`global4`/`global8`, adecuado para dispositivos con acelerador hardware de Mobilint donde se requiere un clasificador ImageNet compacto (17,5 MB en MXQv7).
- Filtrado y moderacion de contenido visual: como primera etapa de un pipeline que descarta o etiqueta imagenes por categoria ImageNet antes de un modelo mayor, aprovechando su bajo coste y su top-1 de 0,7746.
- Etiquetado automatico de datasets: pre-anotar imagenes con clases ImageNet para acelerar la curacion de conjuntos de datos, revisando manualmente solo las predicciones de baja confianza.
- Extraccion de features para busqueda visual: usar las representaciones intermedias como embedding para indexar y recuperar imagenes por similitud en un motor vectorial.
- Transfer learning en dominios especificos: partir del checkpoint como backbone congelado o ajustado finamente para tareas de clasificacion con menos clases (defectos industriales, especies, productos), aprovechando que la licencia Apache-2.0 permite uso comercial.
- Clasificacion en el borde (edge) para control de calidad: inspeccion visual en linea de produccion con latencia baja, ejecutando el modelo en el acelerador de Mobilint sin depender de la nube.
- Benchmarking de toolchains de compilacion: usar el modelo como referencia reproducible (SHA-256 y run de release documentados) para validar conversiones y comparar precision tras cuantizacion en el runtime `aries-rb`.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Protocolo |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | top-1 accuracy | 0,7746 | `imagenet/imagenet-top1@1` |
| Retencion respecto al original | top-1 accuracy | 99,3026 % | release check 1.5.1 |

Datos de la verificacion de release: release 1.5.1, run `20261205T111608Z-a3267bd9`, toolchain `2ce0bc8a4676`. No se han publicado resultados adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 17,5 MB, por lo que el modelo es muy ligero y cabe holgadamente en cualquier acelerador o GPU consumer.
- GPU recomendadas: no se especifican; el destino principal es el runtime `aries-rb` de Mobilint. En GPU generica, cualquier tarjeta con unos pocos cientos de MB de VRAM es suficiente (RTX 4090, A100, H100 no son necesarias).
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: runtime `mobilint` (`aries-rb`) con formatos MXQv7; el checkpoint original de `timm` puede ejecutarse con PyTorch o exportarse a ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador CNN).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Familia | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `eca_resnext26ts_ch_in1k` (este) | ResNeXt + ECA | no disponible | no aplica | 0,7746 (verificado en MXQv7) | Apache-2.0 | Hugging Face (mobilint) |
| `timm/eca_resnext26ts.ch_in1k` | ResNeXt + ECA | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |
| Otras CNN de `timm` (p. ej. ResNet, EfficientNet) | CNN | no disponible | no aplica | no disponible en la informacion | Apache-2.0 (mayoria) | Hugging Face (timm) |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico dato verificable es que este modelo es un reempaquetado del checkpoint `timm/eca_resnext26ts.ch_in1k` con una precision reportada de 0,7746 top-1 tras la conversion a MXQv7.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado solo con ImageNet-1k hereda los sesgos de ese dataset (clases desbalanceadas, sesgos geograficos y culturales en las anotaciones).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo siempre asigna una de las 1.000 clases con una probabilidad, por lo que puede clasificar con alta confianza imagenes fuera de dominio.
- Limitaciones de contexto o idioma: no procesa texto; su dominio es exclusivamente clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; la model card advierte de que la publicacion no concede derechos adicionales sobre la licencia upstream de `timm`.
- Caveats para produccion: el artefacto esta empaquetado en el formato propietario MXQv7 y depende del runtime `mobilint`/`aries-rb`; fuera de ese runtime habria que usar el checkpoint original de `timm`. No se documentan esquemas de cuantizacion ni metricas de latencia, y el repositorio no registra descargas ni likes, lo que reduce la evidencia de uso en produccion.
- La evaluacion se limita a ImageNet val (50.000 muestras); no hay datos de robustez ante corrupciones, dominios desplazados ni clases fuera de ImageNet.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/eca_resnext26ts_ch_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/eca_resnext26ts.ch_in1k/blob/e5a180e18229ae517cf7ef6e6ed48be847634dfd/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/eca_resnext26ts_ch_in1k
