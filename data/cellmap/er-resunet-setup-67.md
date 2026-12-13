# cellmap/er-resunet-setup-67

## Resumen

`cellmap/er-resunet-setup-67` es un modelo de segmentación semántica 3D especializado en la detección del retículo endoplasmático (ER) en imágenes de microscopía electrónica de barrido con haz de iones focalizado (FIB-SEM). Lo desarrolla el proyecto CellMap del Janelia Research Campus (HHMI), un consorcio dedicado a la reconstrucción automatizada de circuitos neuronales y orgánulos celulares a escala nanométrica. El modelo resuelve un problema muy concreto: separar la membrana del retículo endoplasmático del resto de estructuras celulares en volúmenes de tejido, una tarea que manualmente resulta inviable por el volumen de datos.

Arquitectónicamente es un ResUNet3D con convoluciones válidas e InstanceNorm, entrenado sobre el setup `exp_mito setup_67` durante 20.000 iteraciones. Trabaja con vóxeles isótropos de 8 nm y un único canal de entrada (intensidad de electrones) y un único canal de salida (logits de ER). La entrada de inferencia es de 300×300×300 vóxeles y la salida válida de 212×212×212, lo que refleja el contexto de 88 vóxeles por eje que introduce el uso de convoluciones válidas.

Su relevancia actual radica en que se distribuye en múltiples formatos listos para producción (torch.export, TorchScript, ONNX y state_dict de PyTorch), con normalización y activación documentadas en los metadatos. Esto facilita integrarlo tanto en pipelines de análisis científico en Python como en visores web basados en ONNX, algo poco habitual en modelos de segmentación científica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResUNet3DValid (3D residual U-Net con convoluciones válidas e InstanceNorm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de inferencia 300×300×300 vóxeles |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en FP32 para PyTorch/ONNX/TorchScript) |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | `model.pt2` (torch.export), `model.ts` (TorchScript), `model.onnx` + `model.onnx.data` (ONNX), `model_state_dict.pt` + `model_def.py` (PyTorch) |

Otros datos técnicos relevantes: canal de entrada 1, canal de salida 1 (nombre `er`), tamaño de vóxel de entrada y salida de 8×8×8 nm, normalización de entrada min-max a [-1,1], activación de salida sigmoide aplicada tras el modelo, 20.000 iteraciones de entrenamiento y tamaño del repositorio de 0,2 GB.

## Arquitectura y entrenamiento

El modelo es un ResUNet3D con bloques residuales, normalización InstanceNorm y convoluciones válidas (sin padding). Esta elección implica que la red pierde 88 vóxeles de contexto por cada eje entre la entrada y la salida, de ahí que la entrada de 300³ produzca una salida de 212³. La salida son logits en bruto; la sigmoide se aplica explícitamente después del modelo según los metadatos (`apply_after_model: true`).

Los detalles de entrenamiento disponibles son escasos: se sabe que se usó el setup `exp_mito setup_67` durante 20.000 iteraciones y que los datos provienen de FIB-SEM con resolución de 8 nm. No se especifican en la información proporcionada el número de volúmenes de entrenamiento, la composición del dataset, ni si hubo aumentación de datos, ajuste fino con RLHF/DPO (no aplicable en este dominio) u otras técnicas. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal, que no tienen sentido en un modelo de segmentación convolucional.

## Capacidades

- Segmentación semántica 3D de retículo endoplasmático en volúmenes de microscopía electrónica FIB-SEM.
- Procesamiento de volúmenes de 300×300×300 vóxeles con salida válida de 212×212×212 vóxeles.
- Funcionamiento con imágenes de un único canal (intensidad de electrones) y salida de un único canal.
- Inferencia en PyTorch nativo, TorchScript, torch.export y ONNX Runtime.
- Reentrenamiento y ajuste fino a partir del state_dict y del código del módulo (`model_def.py`).
- Integración con la librería `cellmap-models` para carga unificada y exportación.
- No soporta tool calling, agentes, razonamiento multi-paso, ni capacidades multilingües o multimodales más allá de la imagen 3D.

## Casos de uso

- **Reconstrucción de orgánulos a gran escala**: el modelo permite segmentar el retículo endoplasmático en volúmenes de tejido de varios micrómetros cúbicos, procesando bloques de 300³ vóxeles y concatenando las salidas válidas de 212³. Es adecuado porque está entrenado específicamente con datos FIB-SEM a 8 nm, la resolución habitual en conectómica.
- **Análisis morfométrico del ER**: una vez segmentadas las membranas, se pueden calcular métricas como densidad de ER por célula, grosor de cisternas o continuidad de la red. El modelo es apropiado porque produce una máscara binaria limpia tras aplicar la sigmoide documentada en los metadatos.
- **Integración en pipelines de conectómica**: se puede incorporar como paso intermedio en flujos de trabajo que ya usan `cellmap-models`, cargando el modelo con `CellmapModel` y encadenándolo con otros segmentadores del mismo proyecto (mitocondrias, membrana plasmática, etc.).
- **Visores web interactivos**: la versión ONNX (`cellmap/onnx-web-models/setup_67`) permite ejecutar la inferencia en el navegador o en servidores ligeros sin PyTorch, algo útil para plataformas de anotación colaborativa o demostraciones.
- **Ajuste fino a nuevos tejidos o protocolos**: al incluir `model_state_dict.pt` y `model_def.py`, el modelo se puede reentrenar con datos propios de otro tipo de muestra o con otra resolución, partiendo de un punto de inicialización ya entrenado en ER.
- **Generación de datos de entrenamiento para modelos más pequeños**: las segmentaciones producidas se pueden usar como pseudo-etiquetas para destilar modelos ligeros que quepan en GPUs de consumo, dado que el modelo original requiere volúmenes grandes.
- **Control de calidad en microscopía**: comparar la segmentación automática con anotaciones manuales en un subconjunto permite detectar desviaciones del protocolo de adquisición o problemas de alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo no publica número de parámetros ni huella de memoria; el repositorio ocupa 0,2 GB, lo que da una cota inferior aproximada para los pesos en FP32, pero no incluye activaciones.
- GPU recomendadas: no disponible. Por el tamaño del volumen de entrada (300³ vóxeles) y la naturaleza 3D de la red, se recomienda una GPU con al menos 16-24 GB de VRAM para procesar un volumen completo en una sola pasada, aunque este dato no está confirmado por el autor.
- ¿Cabe en GPU de consumo? No disponible. Depende del número de parámetros y de si se procesa el volumen completo o por teselas.
- Opciones de despliegue: PyTorch nativo (`CellmapModel` de `cellmap-models`), TorchScript (`torch.jit.load`), torch.export (`torch.export.load`), ONNX Runtime (`onnxruntime.InferenceSession`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Formatos |
|---|---|---|---|---|---|
| cellmap/er-resunet-setup-67 | ResUNet3D válida, ER | 300³ vóxeles, 1 canal | 212³, 1 canal | BSD-3-Clause | PyTorch, TorchScript, ONNX, torch.export |
| Otros modelos CellMap (p. ej. segmentadores de mitocondrias del mismo proyecto) | ResUNet3D, distintas dianas | no disponible | no disponible | BSD-3-Clause (presumible) | no disponible |
| Segmentadores 3D genéricos tipo nnU-Net | U-Net 3D configurable | variable | variable | Apache-2.0 | PyTorch, ONNX |
| Modelos de segmentación EM tipo U-Net 2D/3D de código abierto | U-Net | variable | variable | variable | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- **Sesgos de dominio**: el modelo está entrenado exclusivamente con datos FIB-SEM a 8 nm del setup `exp_mito setup_67`; su rendimiento en otras modalidades (TEM, SEM de superficie, expansion microscopy) o resoluciones distintas no está garantizado.
- **Riesgo de alucinación**: como todo segmentador, puede producir falsos positivos en regiones con textura similar al ER (por ejemplo, membranas mitocondriales o vesículas) y falsos negativos en zonas de baja relación señal-ruido.
- **Pérdida de contexto en bordes**: las convoluciones válidas recortan 88 vóxeles por eje, de modo que la salida es más pequeña que la entrada; al teselar volúmenes grandes hay que solapar bloques para evitar artefactos en las uniones.
- **Normalización obligatoria**: la entrada debe normalizarse con min-max a [-1,1] y la salida requiere aplicar sigmoide; omitir estos pasos invalida los resultados.
- **Idioma**: no aplica, pero conviene señalar que el modelo no procesa texto ni metadatos, solo vóxeles.
- **Licencia**: BSD-3-Clause permite uso comercial y modificación, pero exige conservar el aviso de copyright y la cláusula de no endorsamiento; conviene revisar los términos exactos antes de redistribuir.
- **Producción**: no hay benchmarks publicados ni métricas de latencia; antes de desplegarlo en un pipeline crítico conviene validarlo con anotaciones manuales en el tejido objetivo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/cellmap/er-resunet-setup-67)
- [Repositorio cellmap-models en GitHub](https://github.com/janelia-cellmap/cellmap-models)
- [Proyecto CellMap (Janelia)](https://www.janelia.org/project-team/cellmap)
- [Versión ONNX web: cellmap/onnx-web-models/setup_67](https://huggingface.co/cellmap/onnx-web-models)
