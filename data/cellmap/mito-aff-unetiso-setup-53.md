# cellmap/mito-aff-unetiso-setup-53

## Resumen

mito_aff_unetiso_setup_53 es un modelo de segmentacion 3D de mitocondrias en imagenes de microscopia electronica de barrido de doble haz (FIB-SEM) con resolucion isotropica de 16 nm. Lo desarrolla el proyecto CellMap del Janelia Research Campus (HHMI) y se distribuye bajo licencia BSD-3-Clause. El modelo no produce una mascara de segmentacion directa, sino tres mapas de afinidad (mito_aff_z, mito_aff_y, mito_aff_x) que codifican la probabilidad de que un vóxel pertenezca a la misma mitocondria que su vecino en cada uno de los tres ejes; estos mapas se posprocesan posteriormente con watershed o algoritmos similares para obtener instancias.

La arquitectura es una U-Net 3D isotropica (Unet3dIso) con convoluciones validas, BatchNorm, MaxPool y ConvTranspose, entrenada durante 340.000 iteraciones dentro del setup experimental exp_mito setup_53. La entrada es un unico canal de intensidad y la salida son tres canales de logits crudos; la activacion sigmoide se aplica fuera del modelo. El contexto de entrada es de 300x300x300 vóxeles, que tras las convoluciones validas produce una salida de 212x212x212 vóxeles, es decir, 88 vóxeles de contexto perdidos por eje.

Su relevancia es practica para el campo de la biologa celular computacional: la segmentacion de mitocondrias a escala de volumen completo en datos FIB-SEM es un cuello de botella habitual, y este modelo ofrece una pieza reutilizable y exportable a ONNX/TorchScript dentro del ecosistema cellmap-models. Es un modelo muy especializado, de un unico dominio y sin capacidades de lenguaje, por lo que debe evaluarse como componente de un pipeline de imagen, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Unet3dIso (U-Net 3D isotropica, BatchNorm, MaxPool, ConvTranspose, convoluciones validas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de inferencia 300x300x300 vóxeles (salida 212x212x212) |
| Tipos de cuantizacion | no disponible (solo pesos en punto flotante; formatos ONNX, TorchScript y torch.export) |
| Idiomas soportados | no aplica (modelo de vision 3D, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | model.pt2 (torch.export), model_state_dict.pt + model_def.py, model.ts (TorchScript), model.onnx (+ model.onnx.data) |
| Canales de entrada | 1 |
| Canales de salida | 3 (mito_aff_z, mito_aff_y, mito_aff_x) |
| Tamano de vóxel de entrada | 16 x 16 x 16 nm |
| Tamano de vóxel de salida | 16 x 16 x 16 nm |
| Normalizacion de entrada | min_max con min=-1.0, max=1.0 |
| Activacion de salida | sigmoide aplicada despues del modelo |
| Iteraciones de entrenamiento | 340.000 |
| Tamano del repositorio | 0.1 GB |

## Arquitectura y entrenamiento

El modelo es una U-Net 3D isotropica con bloques de BatchNorm, operaciones de MaxPool para el camino descendente y ConvTranspose para el ascendente. Emplea convoluciones validas (sin padding), de ahi que la salida sea 88 vóxeles menor por eje que la entrada: 300 - 212 = 88. Esta decision implica que cada prediccion de borde descarta contexto no disponible y que, para cubrir un volumen grande, es necesario inferir por teselas con solapamiento o con padding externo. La salida son logits crudos de tres canales que representan afinidades a lo largo de z, y y x; la sigmoide se aplica fuera del grafo, lo que facilita el posprocesado.

El entrenamiento se realizo sobre datos FIB-SEM con vóxeles de 16 nm isotropicos, dentro del setup experimental exp_mito setup_53, hasta 340.000 iteraciones. La model card no especifica el numero de tokens ni el volumen del dataset, la composicion exacta del conjunto de entrenamiento, ni si se emplearon tecnicas de aumento de datos, funciones de perdida concretas (por ejemplo, perdida de afinidad con balanceo) o esquemas de validacion. Tampoco se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de segmentacion de imagenes. La innovacion tecnica principal es la formulacion como prediccion de afinidades multi-eje, un enfoque estandar en segmentacion de instancias de microscopia electronica que separa la deteccion de bordes de la asignacion de instancias.

## Capacidades

- Segmentacion de instancias de mitocondrias en volumenes FIB-SEM mediante prediccion de mapas de afinidad en tres ejes.
- Generacion de tres canales de afinidad (z, y, x) a partir de un unico canal de intensidad normalizado.
- Inferencia sobre teselas de 300x300x300 vóxeles con resolucion isotropica de 16 nm.
- Exportacion a multiples formatos: torch.export (model.pt2), TorchScript, ONNX y state_dict de PyTorch para reentrenamiento.
- Reentrenamiento y ajuste fino mediante la API de cellmap-models (model.train()).
- Integracion en pipelines de microscopia electronica para segmentacion a gran escala.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo puramente visual y 3D.
- No dispone de modo de razonamiento (thinking mode), vision 2D general, audio ni generacion de texto.

## Casos de uso

- Segmentacion de mitocondrias en volumenes FIB-SEM de tejido cerebral: el modelo predice afinidades por teselas de 300x300x300, que se ensamblan y se procesan con watershed para obtener instancias; es adecuado porque esta entrenado especificamente en ese dominio y resolucion.
- Analisis morfometrico mitocondrial a gran escala: tras la segmentacion, se pueden calcular volumenes, superficies y relaciones de aspecto por mitocondria para estudios de biologia celular; el modelo aporta la capa de instancias necesaria.
- Construccion de pipelines de conectomica: las mitocondrias segmentadas se asocian a neuritas y sinapsis en reconstrucciones de circuitos, donde el modelo actua como modulo especializado dentro de un flujo mayor.
- Control de calidad y curacion de datasets: comparar las afinidades predichas con anotaciones manuales para detectar regiones mal anotadas o artefactos de imagen en conjuntos de entrenamiento.
- Ajuste fino sobre nuevos lotes de microscopia: dado que se distribuye el state_dict y el codigo del modulo, se puede reentrenar con datos de otro microscopio o protocolo de tincion para adaptar el modelo al dominio local.
- Despliegue en servidores de inferencia ONNX: el archivo model.onnx permite ejecutar el modelo con onnxruntime en entornos sin PyTorch, lo que simplifica su integracion en servicios de procesamiento de imagenes.
- Investigacion sobre segmentacion de instancias 3D: sirve como linea base reproducible (setup y numero de iteraciones documentados) para comparar nuevas arquitecturas o funciones de perdida en el mismo dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, una U-Net 3D con entrada de 300x300x300 vóxeles y caracteristicas intermedias 3D requiere varios GB de memoria; conviene reservar al menos 8-16 GB de VRAM para teselas de ese tamano, aunque la cifra exacta depende del numero de canales por capa, que no se documenta.
- GPU recomendadas: no especificadas por el autor. Por el tamano del repositorio (0.1 GB) y la naturaleza del modelo, es probable que quepa en GPUs de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no confirmado; el modelo es pequeno en disco, pero el coste de memoria lo determina el volumen de entrada, no el numero de parametros.
- Opciones de despliegue: onnxruntime (model.onnx), TorchScript (torch.jit.load), torch.export (model.pt2), PyTorch nativo con cellmap-models, y reentrenamiento con model_state_dict.pt + model_def.py.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mito_aff_unetiso_setup_53 | no disponible | 300x300x300 vóxeles | Mitocondrias FIB-SEM 16 nm | BSD-3-Clause | Hugging Face (cellmap) |
| Otros modelos cellmap-models (p. ej. segmentacion de neuritas o sinapsis) | no disponible | variable segun setup | Microscopia electronica | BSD-3-Clause (habital) | Hugging Face (cellmap) |
| U-Net 3D generica (implementaciones de referencia) | variable | configurable | Segmentacion medica/general | variable | Multiple |

No se dispone de datos publicados de rendimiento que permitan una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo predice afinidades de mitocondrias en FIB-SEM a 16 nm; no es transferible sin reentrenamiento a otras modalidades (TEM, SEM de superficie, fluorescencia) ni a otras resoluciones.
- Las convoluciones validas reducen la salida a 212x212x212 desde una entrada de 300x300x300; es necesario gestionar el solapamiento y los bordes al teselar volumenes grandes para evitar costuras.
- La salida son logits crudos; hay que aplicar sigmoide y un posprocesado de instancias (watershed u otro) para obtener segmentaciones utilizables.
- No se documentan sesgos, tasas de error, validacion externa ni robustez frente a variaciones de tincion, ruido o artefactos de adquisicion.
- Riesgo de sobreajuste al setup experimental concreto (exp_mito setup_53) y a los datos de un unico laboratorio; no hay evidencia publicada de generalizacion.
- Licencia BSD-3-Clause: permite uso comercial y modificacion con atribucion y manteniendo el aviso de copyright; no impone restricciones copyleft, pero conviene revisar los terminos exactos del repositorio.
- No apto para tareas de lenguaje, razonamiento, codigo ni agentes; cualquier uso fuera de segmentacion de imagen 3D carece de sentido.
- No hay informacion sobre el coste computacional de inferencia ni sobre latencias en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cellmap/mito-aff-unetiso-setup-53
- Repositorio cellmap-models: https://github.com/janelia-cellmap/cellmap-models
- Proyecto CellMap (Janelia): https://www.janelia.org/project-team/cellmap
- Version ONNX web: cellmap/onnx-web-models/setup_53 (referenciada en la model card)
