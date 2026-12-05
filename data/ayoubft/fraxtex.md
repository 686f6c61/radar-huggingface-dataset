# ayoubft/fraXteX

## Resumen

fraXteX es una colección de cuatro modelos de segmentación de imágenes para la detección automatizada de fracturas en imágenes de afloramientos geológicos, desarrollada por ayoubft y entrenada sobre el conjunto de datos FraXet. No se trata de un modelo de lenguaje, sino de un marco de benchmarking de visión por computador que compara arquitecturas clásicas (U-Net), híbridas (SegFormer con decodificador sobre ResNet-34) y basadas en transformers (SAM 2) para el mapeo de fracturas geológicas en imágenes de campo o de drones (UAV).

El problema que resuelve es la digitalización del levantamiento de datos estructurales en geología: mapear fracturas píxel a píxel es una tarea lenta y subjetiva cuando se hace manualmente. Los modelos de fraXteX generan mapas de probabilidad de fractura por píxel, sirviendo tanto como líneas base reproducibles para investigación como herramientas de preanotación asistida para conjuntos de datos geocientíficos.

Todos los pesos se publican en formato ONNX (el repositorio es exclusivamente ONNX desde su versión actual, con los checkpoints de PyTorch disponibles bajo la etiqueta `v1-pytorch`), con los contratos de entrada incrustados como metadatos dentro de cada archivo. Una característica destacable es que cada modelo publica dos modalidades de entrada: RGB + DEM (modelo digital de elevación, 4 canales) y RGB solo (3 canales), lo que permite usarlos en escenarios sin datos de elevación. El trabajo asociado se ha publicado en la revista *Solid Earth* (2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net, SegFormer (decodificador smp sobre ResNet-34) y SAM 2 (encoder hiera-tiny congelado + mask decoder afinado) |
| Parametros totales | U-Net RGB+DEM: 31,03 M; SegFormer RGB+DEM: 21,87 M; U-Net RGB: 31,03 M; SAM 2 RGB: 33,12 M |
| Parametros activos | no disponible (todos los modelos son densos; en SAM 2 la mayor parte del total corresponde al encoder congelado) |
| Longitud de contexto | no aplicable (modelos de visión; teselas de 256×256 o 512×512 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en FP32/ONNX estándar, sin cuantización publicada) |
| Idiomas soportados | no aplicable |
| Licencia | MIT (modelos U-Net y SegFormer) y Apache-2.0 (sam2-rgb.onnx, por contener el encoder de SAM 2 de Meta); licencia por archivo, ver LICENSE.md |
| Formato de pesos | ONNX (opset 14–15 para rgbdem/, opset 17–18 para rgb/); checkpoints PyTorch en el tag `v1-pytorch` |

## Arquitectura y entrenamiento

Los cuatro modelos comparten tarea y formato de salida (un mapa sigmoid de un canal con la probabilidad de fractura por píxel en [0, 1]), pero representan tres familias arquitectónicas distintas, ya que el objetivo del marco FraXet es comparar filtros clásicos, CNNs y transformers para mapeo geológico:

- **U-Net** (31,03 M parámetros): entrenada desde cero con `init_features=64`, tanto en modalidad RGB+DEM (4 canales) como RGB (3 canales).
- **SegFormer** (21,87 M parámetros): decodificador de la librería `smp` sobre un backbone ResNet-34 preentrenado en ImageNet, en modalidad RGB+DEM.
- **SAM 2** (33,12 M parámetros totales): variante prompt-free del Segment Anything Model 2. El encoder de imagen hiera-tiny está congelado y solo se ha afinado el mask decoder sobre FraXet; el encoder de prompts no se incluye en la exportación, por lo que el grafo toma una imagen y devuelve una máscara directamente.

El entrenamiento se realizó sobre el conjunto de datos FraXet (publicado en Zenodo, DOI 10.5281/zenodo.17866853), un benchmark de detección de fracturas. No se han detallado en la model card el número de tokens o imágenes, la composición exacta del dataset ni el uso de técnicas de alineación tipo RLHF/DPO (no aplicables a este dominio). Como innovación de ingeniería destacable, cada archivo ONNX incrusta 15 claves de metadatos (nombre del modelo, canales de entrada, rango, preprocesamiento, DOI de citación, etc.), de modo que el contrato de uso viaja con el archivo aunque se separe de la model card.

Un detalle técnico relevante: los modelos `rgb/` llevan la normalización (media y desviación típica) horneada dentro del grafo, mientras que los modelos `rgbdem/` requieren preprocesamiento externo (escalado a [0, 1] y normalización separada de la banda DEM). Además, las dos ramas se exportaron con toolchains distintas (torch 2.7.1/TorchScript exporter frente a torch 2.13/dynamo exporter), por lo que diferencias en sus salidas no son puramente arquitectónicas.

## Capacidades

- Segmentación semántica píxel a píxel de fracturas en imágenes de afloramientos, generando mapas de probabilidad en [0, 1] o máscaras binarias tras umbralizar.
- Procesamiento de imágenes de campo o de drones (UAV) para levantamiento estructural geológico.
- Modalidad RGB+DEM: los modelos de 4 canales aprovechan información de elevación (modelo digital de elevación) junto al color, útil cuando la geometría del terreno aporta señal.
- Modalidad RGB pura: los modelos de 3 canales funcionan sin DEM, con tamaños de tesela flexibles (múltiplos de 16) en el caso del U-Net RGB.
- Contratos de entrada autocontenidos: los metadatos incrustados en cada ONNX (rango de entrada, normalización, DOI) reducen errores de integración.
- Uso como línea base reproducible en el marco de benchmarking FraXet, que compara filtros clásicos, CNNs y transformers.
- Uso como herramienta de preanotación asistida para crear datasets geocientíficos etiquetados.

No procede hablar de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: son modelos de visión discriminativos sin capacidades generativas.

## Casos de uso

- **Mapeo de fracturas en campañas de campo con UAV:** procesar ortomosaicos de afloramientos teselados en parches de 256×256 (modalidad RGB+DEM) para generar mapas de densidad de fractura que luego interpretan los geólogos, acelerando el levantamiento estructural frente al trazado manual.
- **Preanotación de datasets geocientíficos:** usar las máscaras de probabilidad como anotaciones iniciales que un experto corrige, reduciendo el coste de etiquetado en proyectos de fotogrametría geológica.
- **Estudios en zonas sin datos de elevación:** emplear los modelos `rgb/` cuando solo se dispone de fotografías (por ejemplo, imágenes históricas de campo o mosaicos sin LiDAR), manteniendo calidad razonable sin DEM.
- **Benchmarking de arquitecturas de segmentación geológica:** utilizar los cuatro modelos como líneas base estandarizadas para comparar nuevos métodos (filtros clásicos, CNNs, transformers) sobre FraXet, con contratos de entrada reproducibles.
- **Análisis de conectividad de fracturas para hidrogeología o almacenamiento geológico:** derivar de los mapas de probabilidad métricas de orientación, densidad y conectividad de fracturas relevantes para modelado de flujo o almacenamiento de CO2.
- **Integración en pipelines ONNX de producción:** desplegar los modelos con onnxruntime en servicios de inferencia por lotes sobre grandes volúmenes de imagery aérea, aprovechando que los metadatos de preprocesamiento viajan con el archivo.
- **Docencia y demostración:** usar la demo pública en Hugging Face Spaces para ilustrar el flujo completo de segmentación geológica sin instalar nada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en la model card (métricas tipo IoU, F1 o precisión por modelo). El paper asociado en *Solid Earth* (DOI 10.5194/se-17-1087-2026) es la referencia para los resultados comparativos del marco FraXet, pero sus cifras no constan en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible explícitamente; dada la escala de los modelos (21–33 M parámetros en ONNX FP32, repositorio de 1,6 GB en total), la inferencia de teselas individuales es ligera y debería funcionar en GPUs de gama media o incluso CPU, sin cifras publicadas.
- **GPU recomendadas:** no disponible; cualquier GPU compatible con onnxruntime (por ejemplo, NVIDIA con CUDA EP) es suficiente para las teselas de 256×256 o 512×512.
- **Consumer GPU:** sí, cabe con holgura; modelos de este tamaño no requieren A100 ni H100 para inferencia.
- **Opciones de despliegue:** onnxruntime (Python) como vía principal, con `hf_hub_download` para obtener los pesos; la demo oficial corre en Hugging Face Spaces. No se menciona vLLM, TGI ni Ollama (no aplicables a modelos de segmentación ONNX).
- **Latencia y throughput:** no disponibles; dependerán del número de teselas, que para el U-Net RGB puede ser cualquier múltiplo de 16, mientras que los demás exigen teselas fijas de 256×256 o 512×512.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Parametros | Modalidad | Licencia |
|---|---|---|---|---|---|
| fraXteX (U-Net/SegFormer/SAM 2) | Segmentación de fracturas geológicas | U-Net, SegFormer, SAM 2 prompt-free | 21,87–33,12 M | RGB o RGB+DEM | MIT / Apache-2.0 |
| SAM 2 (Meta, oficial) | Segmentación general promptable | Hiera + mask decoder | ~38,9 M (tiny) | RGB | Apache-2.0 |
| SegFormer (NVIDIA, oficial) | Segmentación semántica general | Transformer jerárquico MiT | 3,7–84 M según variante | RGB | BSD-3 / NVIDIA |

Diferencias clave: fraXteX no es un modelo de propósito general sino una familia afinada y evaluada específicamente en fracturas geológicas sobre el dataset FraXet; su variante SAM 2 es prompt-free (sin encoder de prompts) frente al SAM 2 oficial, que es promptable. No se dispone de métricas comparativas de rendimiento publicadas en la información proporcionada.

## Limitaciones y advertencias

- **Dependencia de la calidad de anotación:** las predicciones heredan los errores del dataset FraXet; la calidad varía con la iluminación y la litología.
- **Falsos negativos y positivos:** las fracturas finas o mal iluminadas pueden omitirse; sombras y texturas pueden generar falsos positivos. Los mapas deben tratarse como asistivos y validarse con interpretación experta.
- **Contratos de entrada asimétricos:** confundir el preprocesamiento entre ramas produce máscaras aparentemente plausibles pero incorrectas, sin error explícito: los modelos `rgb/` exigen píxeles crudos 0–255 en float32 (normalización en el grafo), mientras que `rgbdem/` exige float32 en [0, 1] con DEM normalizado aparte.
- **Diferencias de toolchain entre ramas:** `rgbdem/` y `rgb/` se exportaron con versiones de PyTorch y opsets distintas, por lo que las diferencias de salida no son puramente arquitectónicas.
- **Teselas fijas:** salvo el U-Net RGB, los modelos exigen tamaños de entrada fijos (256×256 o 512×512), lo que obliga a teselar imágenes grandes.
- **Licencia por archivo:** la mayoría de pesos son MIT, pero `rgb/sam2-rgb.onnx` es Apache-2.0 por contener el encoder de Meta; conviene revisar LICENSE.md antes de uso comercial.
- **Repositorio ONNX-only:** los checkpoints de PyTorch ya no están en la rama principal (solo bajo el tag `v1-pytorch`), lo que puede complicar la reentrenamiento o fine-tuning directo.
- **Sin métricas publicadas en la model card:** hay que acudir al paper de *Solid Earth* para evaluar el rendimiento cuantitativo antes de producción.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/ayoubft/fraXteX
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ayoubft/fractex2D_tuto
- Dataset FraXet (Zenodo): https://doi.org/10.5281/zenodo.17866853
- Paper (Solid Earth, 2026): https://doi.org/10.5194/se-17-1087-2026
- Repositorio GitLab: https://gitlab.com/fraxtex/fractex2D.pt
- Proyecto fraXteX en GitLab: https://gitlab.com/fraxtex
