# cellmap/mito-aff-resunet-setup-54

## Resumen

mito_aff_resunet_setup_54 es un modelo de segmentación 3D de mitocondrias en imágenes de microscopía electrónica de barrido por haz de iones focalizado (FIB-SEM) con resolución de vóxel de 16 nm. Lo desarrolla el proyecto CellMap del Janelia Research Campus (autor: Marwan Zouinkhi) y se distribuye bajo licencia BSD-3-Clause. El modelo no genera texto ni realiza tareas de lenguaje: es un segmentador denso que produce tres canales de afinidad (mito_aff_z, mito_aff_y, mito_aff_x) que posteriormente se utilizan para separar instancias mitocondriales mediante algoritmos de watershed o agrupamiento.

La arquitectura es una ResUNet3DValid (U-Net residual 3D con convoluciones válidas y normalización InstanceNorm), entrenada durante 260 000 iteraciones sobre el setup experimental `exp_mito` / `setup_54`. La entrada es un volumen de un solo canal y la salida son tres volúmenes de logits crudos a los que debe aplicarse una sigmoide. Las convoluciones válidas implican un contexto de 88 vóxeles por eje: una entrada de 300×300×300 produce una salida de 212×212×212, lo que condiciona el diseño de los pipelines de inferencia por teselas.

El modelo es relevante para la comunidad de biología celular y connectómica porque automatiza la anotación de mitocondrias en volúmenes de EM, una tarea que de otro modo requiere horas de trabajo manual. Se distribuye en múltiples formatos (PyTorch exportado, TorchScript, ONNX y state_dict) y está integrado en la librería `cellmap-models`, lo que facilita su uso tanto en investigación como en despliegues web de visualización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResUNet3DValid (U-Net residual 3D, convoluciones válidas, InstanceNorm) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D; contexto espacial de 88 vóxeles por eje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de imagen, no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | torch.export (`model.pt2`), TorchScript (`model.ts`), ONNX (`model.onnx` + `model.onnx.data`), state_dict PyTorch (`model_state_dict.pt` + `model_def.py`) |

## Arquitectura y entrenamiento

El modelo es una U-Net residual 3D con convoluciones válidas (sin padding), lo que significa que cada capa reduce las dimensiones espaciales y acumula contexto: 88 vóxeles de contexto por eje en total. La entrada tiene un canal (intensidad de FIB-SEM normalizada por min-max al rango [-1, 1]) y la salida tiene tres canales correspondientes a las afinidades en los ejes z, y y x. La normalización interna es InstanceNorm, adecuada para volúmenes con estadísticas de intensidad variables entre muestras. La activación final no está incluida en el grafo: el modelo devuelve logits crudos y el consumidor debe aplicar una sigmoide tras la inferencia.

El entrenamiento se realizó sobre el setup `exp_mito` / `setup_54` durante 260 000 iteraciones, con vóxeles isotrópicos de 16 nm. No se especifican en la información disponible el número de volúmenes de entrenamiento, la composición del dataset ni si hubo aumento de datos o estrategias de regularización adicionales. Tampoco se documentan técnicas como decodificación especulativa o atención lineal, que no aplican a este tipo de arquitectura convolucional. La forma de inferencia recomendada es 300×300×300 de entrada, que produce 212×212×212 de salida, lo que obliga a solapar teselas para cubrir volúmenes completos.

## Capacidades

- Segmentación densa 3D de mitocondrias en imágenes de microscopía electrónica FIB-SEM a 16 nm.
- Predicción de afinidades multi-eje (z, y, x) para separación de instancias mediante watershed o agrupamiento.
- Procesamiento de volúmenes de un solo canal con normalización min-max en el rango [-1, 1].
- Exportación a múltiples formatos: torch.export, TorchScript, ONNX y state_dict para reentrenamiento.
- Fine-tuning posible a partir del state_dict y del código del módulo (`model_def.py` + `torch_source.json`).
- Integración con la librería `cellmap-models` para carga, inferencia y entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y 3D.

## Casos de uso

- Segmentación automatizada de mitocondrias en datasets de FIB-SEM: el modelo procesa teselas de 300³ vóxeles y genera afinidades que, tras aplicar sigmoide y un algoritmo de watershed, producen máscaras de instancia listas para análisis morfométrico.
- Análisis morfológico a gran escala: conteo, volumen y distribución espacial de mitocondrias en volúmenes de tejido, útil en estudios de biología celular y metabolismo.
- Generación de anotaciones preliminares para revisión humana: las predicciones sirven como punto de partida para que anotadores corrijan en herramientas como Neuroglancer, reduciendo el coste de etiquetado manual.
- Control de calidad en pipelines de adquisición de EM: detectar regiones con mitocondrias mal segmentadas puede señalar problemas de alineación o de intensidad en el volumen adquirido.
- Integración en flujos de connectómica: las máscaras mitocondriales se combinan con segmentaciones de membranas y sinapsis para caracterizar el contenido metabólico de circuitos neuronales.
- Despliegue web interactivo: la versión ONNX (`cellmap/onnx-web-models/setup_54`) permite inferencia en navegador o en servidores ligeros para visualización y exploración de volúmenes sin infraestructura GPU pesada.
- Fine-tuning sobre nuevos preparados: el state_dict y el código del módulo permiten adaptar el modelo a muestras con distinta tinción o resolución, reutilizando el entrenamiento previo como inicialización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño de tesela. Con entradas de 300³ vóxeles y una ResUNet3D, se espera un consumo moderado, pero no se aportan cifras.
- GPU recomendadas: no especificadas. Por el tamaño del repositorio (0,2 GB) y la naturaleza convolucional 3D, una GPU consumer con suficiente memoria para el volumen de activaciones debería ser viable; no se confirma en la documentación.
- ¿Cabe en GPU consumer? No confirmado; el repositorio es pequeño, pero el requisito real depende de la tesela y del framework de ejecución.
- Opciones de despliegue: `cellmap-models` (carga nativa), TorchScript (`torch.jit.load`), ONNX Runtime (`onnxruntime.InferenceSession`), torch.export (`torch.export.load`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de segmentación mitocondrial ni con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo especializado: no realiza ninguna tarea de lenguaje, razonamiento ni generación de texto; cualquier uso fuera de segmentación 3D de EM no es aplicable.
- Resolución fija de 16 nm: el rendimiento puede degradarse en volúmenes con vóxeles de distinta resolución o con protocolos de adquisición diferentes al setup de entrenamiento.
- Convoluciones válidas: la salida es menor que la entrada (212³ desde 300³), lo que exige solapamiento de teselas y un pipeline de reconstrucción cuidadoso para evitar artefactos en los bordes.
- Logits crudos: es imprescindible aplicar la sigmoide después del modelo; omitirla invalida las afinidades y, por tanto, la separación de instancias.
- Sin datos de sesgo ni de robustez: no se documentan evaluaciones de generalización entre laboratorios, tipos de tejido o condiciones de imagen.
- Riesgo de falsos positivos y negativos en regiones con mitocondrias pequeñas, degeneradas o parcialmente cortadas por el borde del volumen; no se cuantifica en la información disponible.
- Licencia BSD-3-Clause: permite uso comercial y modificación con atribución y sin endorsement; conviene revisar los términos exactos antes de redistribuir.
- Sin métricas publicadas: no hay benchmarks ni validación cuantitativa en la información proporcionada, por lo que la calidad debe evaluarse empíricamente en el dominio de aplicación.

## Enlaces

- [Hugging Face: cellmap/mito-aff-resunet-setup-54](https://huggingface.co/cellmap/mito-aff-resunet-setup-54)
- [Repositorio cellmap-models (GitHub)](https://github.com/janelia-cellmap/cellmap-models)
- [Proyecto CellMap (Janelia)](https://www.janelia.org/project-team/cellmap)
