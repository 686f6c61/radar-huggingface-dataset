# cellmap/nuc-unetiso-setup-55

## Resumen

`nuc-unetiso-setup-55` es un modelo de segmentación 3D de núcleos celulares (clase `nuc`) entrenado sobre volúmenes de microscopía electrónica FIB-SEM con resolución isotrópica de 128 nm. Lo desarrolla el equipo CellMap (Janelia Research Campus) dentro de su familia de modelos `cellmap-models`, y se publica en Hugging Face bajo licencia BSD-3-Clause.

Técnicamente es una U-Net 3D isotrópica (`Unet3dIso`) con BatchNorm, MaxPool y ConvTranspose, de un único canal de entrada y un único canal de salida, entrenada durante 330 000 iteraciones dentro del experimento `exp_mito` (setup_55). Emite logits crudos que deben pasarse por una sigmoide para obtener la probabilidad de núcleo por vóxel.

Su relevancia es de nicho pero alta en bioimagen: ofrece un checkpoint listo para inferencia en ONNX, TorchScript y `torch.export`, con metadatos de normalización y tamaño de vóxel explícitos, lo que facilita integrarlo en pipelines de segmentación de volumen sin reentrenar. El repositorio ocupa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Unet3dIso (U-Net 3D isotrópica, BatchNorm, MaxPool, ConvTranspose) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada 3D de 300×300×300 vóxeles, salida 212×212×212 vóxeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen, no de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch state_dict (`model_state_dict.pt`), TorchScript (`model.ts`), `torch.export` (`model.pt2`), ONNX (`model.onnx` + `model.onnx.data`) |

Datos adicionales de la model card: dimensión espacial 3, 1 canal de entrada, 1 canal de salida, nombre de canal `nuc`, iteración 330 000, tamaño de vóxel de entrada y salida 128×128×128 nm, normalización de entrada min-max con rango [-1,0, 1,0] y activación de salida sigmoide aplicada tras el modelo.

## Arquitectura y entrenamiento

El modelo es una U-Net 3D isotrópica con convoluciones válidas (sin padding), de ahí que una entrada de 300³ vóxeles produzca una salida de 212³: cada eje pierde 88 vóxeles de contexto, 44 por lado. La arquitectura emplea normalización por lotes, capas de MaxPool para el camino descendente y ConvTranspose para el ascendente. La salida son logits crudos, sin activación incorporada, y la model card indica aplicar sigmoide después de la inferencia.

El entrenamiento se realizó durante 330 000 iteraciones en el marco del experimento `exp_mito`, setup_55, sobre datos de microscopía electrónica FIB-SEM a 128 nm isotrópicos. No se detalla en la información disponible el número de tokens (no aplica), el volumen del dataset, la composición de las muestras ni si hubo aumentos de datos, funciones de pérdida concretas o etapas de ajuste fino. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo.

## Capacidades

- Segmentación semántica 3D de núcleos celulares en volúmenes de microscopía electrónica FIB-SEM.
- Procesamiento de volúmenes isotrópicos a 128 nm con entradas de 300×300×300 vóxeles.
- Salida de logits por vóxel, convertibles a probabilidad mediante sigmoide.
- Exportación a múltiples formatos de inferencia: ONNX, TorchScript y `torch.export`.
- Reentrenamiento y ajuste fino a partir del state_dict original y el código del módulo (`model_def.py`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión 3D.
- No dispone de modo de razonamiento ni de procesamiento de audio o texto.

## Casos de uso

- Segmentación de núcleos en volúmenes FIB-SEM de conectómica: el modelo se aplica directamente sobre bloques de 300³ vóxeles a 128 nm para obtener máscaras de núcleo, aprovechando que la resolución isotrópica evita remuestreos y que la salida de 212³ encaja en el volumen de entrada.
- Reconstrucción de tejido a gran escala: al ser una U-Net 3D con convoluciones válidas, se puede ejecutar por teselas solapadas de 300³ y coser las salidas de 212³, gestionando el margen de 88 vóxeles por eje para evitar artefactos en los bordes.
- Integración en pipelines de análisis celular: la exportación a ONNX permite ejecutar la inferencia con `onnxruntime` en servidores sin dependencia de PyTorch, facilitando el despliegue junto a herramientas de segmentación y conteo.
- Ajuste fino para un nuevo tejido o modalidad: el state_dict y `model_def.py` permiten reentrenar el modelo con datos propios manteniendo la arquitectura `Unet3dIso` y la configuración de normalización min-max [-1, 1].
- Control de calidad de adquisiciones FIB-SEM: la máscara de núcleos sirve para verificar la calidad de la tinción y del alineado de secciones en volúmenes recién adquiridos.
- Generación de datos de entrenamiento para modelos mayores: las segmentaciones producidas pueden usarse como pseudoetiquetas para preentrenar o destilar modelos de segmentación 3D más grandes.
- Uso en el visor web de CellMap: existe una versión ONNX publicada en `cellmap/onnx-web-models/setup_55` pensada para inferencia en navegador o en entornos web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio pesa unos 0,1 GB, pero el consumo en inferencia depende del tamaño de la entrada (300³ vóxeles) y de las activaciones intermedias de la U-Net 3D, que pueden ser el factor dominante.
- GPU recomendadas: no disponible. Por el tamaño de entrada 3D y el uso de convoluciones 3D, se recomienda una GPU con memoria suficiente para el volumen de activaciones; no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible. No se confirma ni descarta su ejecución en tarjetas como RTX 4090 o similares.
- Opciones de despliegue: `cellmap-models` (carga de `CellmapModel`), `torch.jit.load` para TorchScript, `torch.export.load` para `model.pt2`, `onnxruntime.InferenceSession` para ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión 3D.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La familia `cellmap-models` incluye otros checkpoints de segmentación 3D (por ejemplo, variantes del mismo experimento `exp_mito` y otros setups), pero no se aportan sus especificaciones ni métricas para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| nuc-unetiso-setup-55 | no disponible | 300×300×300 vóxeles a 128 nm | BSD-3-Clause | Hugging Face (cellmap/nuc-unetiso-setup-55) |
| Alternativas de la familia cellmap-models | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado específicamente para microscopía electrónica FIB-SEM a 128 nm isotrópicos; su uso con otras modalidades (microscopía óptica, tomografía) o resoluciones distintas no está validado.
- Las convoluciones válidas implican una pérdida de 88 vóxeles por eje (44 por lado); cualquier pipeline debe gestionar ese margen al teselar volúmenes grandes.
- La salida son logits crudos: es obligatorio aplicar sigmoide después de la inferencia para obtener probabilidades, tal como indica la model card.
- La normalización de entrada debe ser min-max con rango [-1,0, 1,0]; no aplicarla correctamente degrada la segmentación.
- No se documentan métricas de rendimiento (Dice, IoU, precisión) ni validación en conjuntos externos, por lo que no se puede evaluar su calidad objetiva a partir de la información disponible.
- Riesgo de sesgo hacia la distribución de tejidos y condiciones de adquisición del conjunto de entrenamiento `exp_mito`; no se detalla la composición del dataset.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso, pero conviene revisar los términos completos antes de integrarlo en productos.
- No es un modelo de lenguaje: no admite prompts en texto ni razonamiento; cualquier descripción de su uso debe limitarse a segmentación de imagen 3D.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/cellmap/nuc-unetiso-setup-55
- Repositorio cellmap-models: https://github.com/janelia-cellmap/cellmap-models
- Proyecto CellMap (Janelia): https://www.janelia.org/project-team/cellmap
- Versión ONNX web mencionada en la model card: `cellmap/onnx-web-models/setup_55` (no se proporciona URL directa en la información disponible)
