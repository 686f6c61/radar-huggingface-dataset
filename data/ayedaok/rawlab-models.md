# AyedaOk/rawlab-models

## Resumen

RawLab Models es una coleccion de modelos ONNX empaquetados para su uso dentro de RawLab, un flujo de procesado de imagen RAW. El repositorio, publicado por AyedaOk, agrupa adaptadores especializados en tareas de restauracion y procesado de imagen: segmentacion de mascaras, eliminacion de ruido en RAW Bayer y RGB, y enfoque. No es un modelo unico, sino un catalogo de artefactos con manifiestos versionados (`catalog.json` y `model.json`) que RawLab descarga y ejecuta mediante la libreria ONNX.

La coleccion es relevante porque combina modelos de terceros consolidados (SAM 2.1 Large de Meta, RawForge y RawRefinery de rymuelle, RawNIND de Benoit Brummer y Christophe De Vleeschouwer) con un ajuste fino propio (Okeinla) bajo una infraestructura comun de despliegue en ONNX. El repositorio ocupa 1,4 GB e incluye modelos con adaptadores diferenciados segun el tipo de entrada: `sam21-split-v1` para segmentacion, `rawnind-bayer-v1` para ruido en datos Bayer y `rawforge-rgb-v1` para ruido y enfoque en RGB. No se dispone de informacion sobre arquitecturas internas, numero de parametros ni longitud de contexto, ya que se trata de modelos de vision y no de modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos ONNX de vision; incluye SAM 2.1 Large para segmentacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se detallan precisiones) |
| Idiomas soportados | no disponible |
| Licencia | multiple-model-licenses (Apache-2.0, GPL-3.0 y MIT segun el modelo) |
| Formato de pesos | ONNX |

Modelos incluidos en el catalogo:

| Modelo | Tarea | Adaptador | Disponible | Licencia |
|---|---|---|---|---|
| SAM 2.1 Large | Segmentacion de mascaras | `sam21-split-v1` | Si | Apache-2.0 |
| RawNIND Bayer | Eliminacion de ruido RAW | `rawnind-bayer-v1` | Si | GPL-3.0 |
| Okeinla | Eliminacion de ruido RAW | `rawnind-bayer-v1` | Si | GPL-3.0 |
| TreeNet Denoise | Eliminacion de ruido | `rawforge-rgb-v1` | Si | MIT |
| TreeNet Denoise Light | Eliminacion de ruido | `rawforge-rgb-v1` | Si | MIT |
| TreeNet Denoise Super Light | Eliminacion de ruido | `rawforge-rgb-v1` | Si | MIT |
| TreeNet Denoise Heavy | Eliminacion de ruido | `rawforge-rgb-v1` | Si | MIT |
| DeepSharpen | Enfoque | `rawforge-rgb-v1` | Si | MIT |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna de la mayoria de los modelos del catalogo. El unico modelo con arquitectura identificable es SAM 2.1 Large, desarrollado por Meta y disponible en el repositorio oficial de SAM 2, que corresponde a un modelo de segmentacion de imagenes y video con mecanismo de atencion sobre la imagen y la mascara. El resto de artefactos son modelos de restauracion de imagen exportados a ONNX, sin detalle publico de capas, parametros ni datos de entrenamiento en la informacion disponible.

En cuanto al entrenamiento, la model card indica que Okeinla es un ajuste fino realizado por Ayeda Okambawa sobre el conjunto de datos RawNIND y un conjunto de datos personal. RawNIND Bayer y los modelos RawForge (TreeNet Denoise en sus cuatro variantes y DeepSharpen) son desarrollos de terceros; no se documentan en esta ficha el numero de tokens, la composicion del dataset ni el uso de tecnicas como RLHF o DPO, que no aplican a este tipo de modelos. La innovacion practica del repositorio es la estandarizacion del despliegue: RawLab lee `catalog.json`, descarga los archivos declarados en cada `model.json` versionado y selecciona el adaptador adecuado al tipo de entrada.

## Capacidades

- Segmentacion de mascaras mediante SAM 2.1 Large, con adaptador `sam21-split-v1`.
- Eliminacion de ruido sobre datos RAW en formato Bayer con RawNIND Bayer y Okeinla, mediante el adaptador `rawnind-bayer-v1`.
- Eliminacion de ruido en espacio RGB con cuatro variantes de TreeNet Denoise (estandar, Light, Super Light y Heavy), mediante el adaptador `rawforge-rgb-v1`.
- Enfoque (sharpen) de imagenes con DeepSharpen, mediante el adaptador `rawforge-rgb-v1`.
- Ejecucion en runtime ONNX, lo que permite integracion con `onnxruntime` y exportacion a distintos backends.
- Gestion de versiones por manifiestos (`catalog.json` y `model.json`) para seleccionar y descargar artefactos.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de lenguaje natural.

## Casos de uso

- Revelado RAW en aplicaciones de escritorio: RawLab descarga los modelos declarados en `catalog.json` y aplica RawNIND Bayer u Okeinla sobre datos Bayer antes del demosaicado, reduciendo el ruido en la senal original.
- Flujos de reduccion de ruido en RGB para fotografia general: las cuatro variantes de TreeNet Denoise permiten elegir el equilibrio entre calidad y coste de computo segun la imagen (Super Light para previsualizaciones, Heavy para exportacion final).
- Enfoque controlado en postprocesado: DeepSharpen se aplica tras la reduccion de ruido para recuperar detalle sin volver a amplificar el ruido eliminado.
- Segmentacion de sujetos para mascaras y recortes: SAM 2.1 Large proporciona mascaras de alta calidad que pueden usarse como entrada para ajustes locales de exposicion, color o ruido.
- Integracion en pipelines ONNX existentes: al distribuir los pesos en ONNX con manifiestos versionados, un servicio puede cargar cada artefacto con `onnxruntime` y fijar versiones exactas por adaptador.
- Automatizacion de procesado por lotes en servidor: el catalogo permite seleccionar el modelo por tarea (`rawdenoise`, `denoise`, `sharpen`, `segmentation`) y ejecutar lotes sin cambiar el codigo de integracion.
- Evaluacion comparativa de algoritmos de restauracion: al reunir RawNIND, TreeNet Denoise y DeepSharpen bajo una misma interfaz, es posible comparar resultados sobre un mismo conjunto de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 1,4 GB en total, pero no se desglosa el tamano de cada artefacto ni su precision, por lo que no puede estimarse la VRAM de inferencia por modelo.
- GPU recomendadas: no disponible. SAM 2.1 Large es el artefacto con mayor demanda previsible, pero no se documentan requisitos concretos.
- Compatibilidad con GPU de consumo: no disponible. La ejecucion en ONNX es compatible con CPU y con GPU mediante `onnxruntime`, pero no se confirman modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: runtime ONNX (`onnxruntime`) con los manifiestos de RawLab; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RawLab Models (SAM 2.1 Large) | Segmentacion de imagenes | no disponible | no aplica | Apache-2.0 | ONNX en este repo |
| RawLab Models (RawNIND Bayer, Okeinla) | Denoise RAW Bayer | no disponible | no aplica | GPL-3.0 | ONNX en este repo |
| RawLab Models (TreeNet Denoise, DeepSharpen) | Denoise y sharpen RGB | no disponible | no aplica | MIT | ONNX en este repo |
| SAM 2.1 (Meta, repo oficial) | Segmentacion | no disponible en esta ficha | no aplica | Apache-2.0 | Pesos originales en repositorio de Meta |
| RawForge / RawRefinery (rymuelle) | Denoise y sharpen | no disponible | no aplica | MIT | Repositorio de origen |
| RawNIND (trougnouf) | Denoise RAW Bayer | no disponible | no aplica | GPL-3.0 | Repositorio de origen |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La coleccion mezcla licencias: Apache-2.0 para SAM 2.1 Large, GPL-3.0 para RawNIND Bayer y Okeinla, y MIT para los modelos RawForge. La GPL-3.0 impone obligaciones de copyleft que deben revisarse antes de integrar RawNIND Bayer u Okeinla en productos distribuidos.
- Al redistribuir cualquier artefacto hay que conservar la metadata de origen y licencia de cada `model.json`; la model card indica explicitamente que no existe una licencia unica para todo el repositorio.
- La model card declara que no implica el aval de los proyectos de origen (Meta, rymuelle, RawNIND) sobre esta coleccion.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma, ya que son modelos de vision y no modelos de lenguaje; no obstante, no hay informacion sobre sesgos en la segmentacion ni en la restauracion.
- No se detallan limitaciones de resolucion de imagen, dominios de entrenamiento ni condiciones de uso fuera del revelado RAW y la restauracion fotografica.
- La informacion publica de la ficha es escasa en cuanto a parametros, precision y rendimiento; para produccion convendria medir latencia y calidad con imagenes propias antes de fijar un modelo por tarea.
- El repositorio tiene 0 descargas y 17 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AyedaOk/rawlab-models
- Enlace de licencias declarado en la model card: https://huggingface.co/AyedaOk/rawlab-model/blob/main/README.md#licenses
- SAM 2 (Meta): https://github.com/facebookresearch/sam2
- RawForge y RawRefinery (rymuelle): https://github.com/rymuelle/RawForge
- RawNIND (trougnouf): https://github.com/trougnouf/rawnind_jddc
