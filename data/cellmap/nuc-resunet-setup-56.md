# cellmap/nuc-resunet-setup-56

## Resumen
`nuc-resunet-setup-56` es un modelo de segmentación 3D de núcleos celulares desarrollado por el proyecto CellMap (Janelia Research Campus) y publicado bajo el identificador `cellmap/nuc-resunet-setup-56`. Se trata de una red ResUNet3D con convoluciones válidas y normalización InstanceNorm, entrenada durante 350 000 iteraciones sobre datos de microscopía electrónica FIB-SEM con un tamaño de vóxel de 128 nm. El modelo recibe un único canal de entrada y produce un único canal de salida con logits crudos que deben transformarse mediante una activación sigmoide.

A diferencia de los modelos de lenguaje, esta ficha describe un modelo de visión por computador especializado en bioimagen. Su relevancia radica en que forma parte de la infraestructura de segmentación de CellMap, un proyecto abierto orientado a reconstruir volumétricamente orgánulos y estructuras celulares a partir de tomografías FIB-SEM. El repositorio ocupa 0,2 GB e incluye pesos en múltiples formatos (torch.export, TorchScript, ONNX y state_dict de PyTorch), lo que facilita su despliegue tanto en entornos de investigación como en pipelines de producción.

No se dispone de información sobre idiomas, pipeline de Hugging Face ni métricas de rendimiento publicadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResUNet3DValid (U-Net residual 3D con convoluciones válidas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D; contexto espacial de 88 vóxeles por eje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | torch.export (`model.pt2`), TorchScript (`model.ts`), ONNX (`model.onnx` + `model.onnx.data`), PyTorch state_dict (`model_state_dict.pt` + `model_def.py`) |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Dimensiones espaciales | 3 |
| Canales de entrada | 1 |
| Canales de salida | 1 |
| Nombre del canal | nuc |
| Iteraciones de entrenamiento | 350 000 |
| Tamano de voxel de entrada | 128, 128, 128 nm |
| Tamano de voxel de salida | 128, 128, 128 nm |
| Forma de entrada de inferencia | 300, 300, 300 |
| Forma de salida de inferencia | 212, 212, 212 |
| Normalizacion de entrada | min_max con min = -1,0 y max = 1,0 |
| Activacion de salida | sigmoid aplicada despues del modelo |
| Framework | PyTorch (torch) |
| Libreria | cellmap-models |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura ResUNet3DValid, es decir, una U-Net tridimensional con bloques residuales y convoluciones válidas (sin padding). Las convoluciones válidas implican que cada capa reduce la resolución espacial en los bordes, de modo que la salida tiene un tamaño menor que la entrada: para una entrada de 300×300×300 vóxeles, la salida es de 212×212×212. La model card indica que el modelo requiere 88 vóxeles de contexto por eje, lo que se corresponde con la diferencia entre entrada y salida (300 − 212 = 88). La normalización utilizada es InstanceNorm, adecuada para volúmenes de microscopía con intensidades variables entre muestras.

El entrenamiento se realizó durante 350 000 iteraciones dentro del setup experimental `exp_mito` (setup_56), sobre datos de FIB-SEM con resolución de 128 nm por vóxel. El modelo produce logits crudos y la model card especifica que la activación sigmoide debe aplicarse después de la inferencia. La normalización de entrada esperada es min-max en el rango [−1,0, 1,0]. No se dispone de información sobre el número total de tokens, la composición exacta del dataset, ni sobre si se emplearon técnicas de refinamiento como RLHF o DPO (no aplicables habitualmente a segmentación).

## Capacidades
- Segmentación semántica 3D de núcleos celulares (`nuc`) en volúmenes de microscopía electrónica FIB-SEM.
- Procesamiento de volúmenes tridimensionales con un único canal de entrada y un único canal de salida.
- Inferencia con ventana espacial definida: entrada de 300×300×300 vóxeles y salida de 212×212×212 vóxeles.
- Soporte de múltiples formatos de exportación: torch.export, TorchScript y ONNX, lo que permite ejecución en PyTorch, ONNX Runtime y otros entornos compatibles.
- Posibilidad de reentrenamiento o ajuste fino (finetuning) a partir del state_dict original y del código del módulo (`model_def.py`).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión 2D general, audio ni otras capacidades fuera de la segmentación 3D.

## Casos de uso
- Segmentación de núcleos en tomografías FIB-SEM: el modelo se aplica directamente sobre volúmenes de 300×300×300 vóxeles a 128 nm para obtener máscaras de núcleos de 212×212×212, integrable en pipelines de análisis morfológico de células.
- Reconstrucción volumétrica de tejidos: al procesar volúmenes completos por teselas con el contexto de 88 vóxeles por eje, permite reconstruir la distribución espacial de núcleos en muestras de tejido a escala de microscopía electrónica.
- Análisis cuantitativo de densidad nuclear: la salida sigmoide binaria o probabilística permite contar y medir núcleos por volumen, útil en estudios de proliferación o caracterización tisular.
- Integración en pipelines de entrenamiento activo: el state_dict y el código del módulo permiten ajustar el modelo con datos propios de un laboratorio para adaptarlo a nuevas preparaciones o resoluciones.
- Despliegue en producción con ONNX Runtime: la exportación ONNX (`model.onnx` + `model.onnx.data`) facilita la inferencia en servidores sin dependencia de PyTorch, reduciendo el coste de despliegue.
- Uso como componente en flujos de segmentación multi-orgánulo: al estar integrado en `cellmap-models` junto con otros modelos del proyecto, puede combinarse con segmentadores de mitocondrias u otras estructuras para anotaciones celulares completas.
- Validación y control de calidad en anotación científica: el modelo puede generar máscaras preliminares que los investigadores revisan y corrigen, acelerando la anotación manual de volúmenes FIB-SEM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 0,2 GB, lo que sugiere un modelo compacto, pero no se especifica el consumo de memoria durante la inferencia sobre volúmenes de 300×300×300.
- GPU recomendadas: no disponible. Al tratarse de un modelo 3D con convoluciones sobre volúmenes de 300³ vóxeles, se recomienda una GPU con memoria suficiente para tensores 3D; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible. No se indica si cabe en GPU consumer como RTX 4090; el tamaño del repositorio (0,2 GB) sugiere que los pesos caben, pero la activación intermedia de un volumen 300³ puede requerir memoria adicional.
- Opciones de despliegue: PyTorch (`torch.export`, TorchScript), ONNX Runtime (`onnxruntime.InferenceSession`), y la librería `cellmap-models` mediante `CellmapModel`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la familia `cellmap-models` del proyecto CellMap; no se han encontrado en la información disponible otros modelos de segmentación 3D de núcleos con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible. Al entrenarse sobre datos de FIB-SEM a 128 nm del setup `exp_mito`, el modelo puede degradarse en muestras con resoluciones, modalidades o preparaciones distintas.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de falsos positivos o negativos en la segmentación, especialmente en regiones de bajo contraste o con artefactos de microscopía.
- Limitaciones de contexto o idioma: el modelo requiere exactamente la forma de entrada esperada (300×300×300 vóxeles) y aplica convoluciones válidas que reducen la salida a 212×212×212; no admite entradas de tamaño arbitrario sin adaptación. No tiene capacidades de idioma.
- Restricciones de licencia: BSD-3-Clause permite uso comercial, modificación y redistribución siempre que se conserve el aviso de copyright y la cláusula de exención de responsabilidad; no se permite el uso del nombre de los autores para promocionar productos derivados sin permiso.
- Caveats para producción: la activación sigmoide debe aplicarse después de la inferencia (la salida son logits crudos); la normalización de entrada debe ser min-max en [−1,0, 1,0]; el modelo está entrenado para un único canal (`nuc`) y no debe esperarse generalización a otras estructuras sin reentrenamiento. La fecha de creación indicada (2026-10-15) y la ausencia de descargas o likes sugieren un modelo reciente o poco validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/cellmap/nuc-resunet-setup-56
- Repositorio cellmap-models: https://github.com/janelia-cellmap/cellmap-models
- Proyecto CellMap (Janelia): https://www.janelia.org/project-team/cellmap
- Modelo ONNX web relacionado: cellmap/onnx-web-models/setup_56 (referenciado en la model card, sin URL directa disponible)
