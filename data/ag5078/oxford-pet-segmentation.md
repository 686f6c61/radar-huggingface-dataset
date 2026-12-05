# ag5078/oxford-pet-segmentation

## Resumen

El modelo `ag5078/oxford-pet-segmentation` es un modelo de segmentación semántica de imágenes entrenado para delimitar la silueta de mascotas (perros y gatos) sobre el dataset Oxford Pet. Lo desarrolla el usuario ag5078 y se publica en Hugging Face bajo licencia MIT. No es un modelo de lenguaje ni un transformer generativo: es una red convolucional de segmentación construida con la librería `segmentation-models-pytorch`, con encoder ResNet-34 preentrenado en ImageNet y un decodificador FPN (Feature Pyramid Network).

El modelo resuelve una tarea concreta de visión por computador: dada una imagen RGB de 3 canales, produce una máscara binaria de un solo canal (clase "mascota" frente a fondo). Con 23.172.417 parámetros y un tamaño de repositorio de 0,1 GB, es un modelo ligero, pensado para inferencia rápida y despliegue en hardware modesto.

Su relevancia es práctica: sirve como referencia reproducible de segmentación binaria con métricas publicadas (IoU de test por imagen de 0,9080 e IoU de dataset de 0,9150) y como punto de partida para tareas de recorte automático, edición fotográfica o preprocesado en pipelines de visión. No dispone de datos de idiomas porque no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FPN (Feature Pyramid Network) con encoder ResNet-34 y decoder piramidal |
| Parametros totales | 23.172.417 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen RGB de 3 canales) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, INT8 ni FP16) |
| Idiomas soportados | no disponible (no procesa texto; la model card lista "python" como lenguaje de implementación) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con `smp.from_pretrained`) |

## Arquitectura y entrenamiento

La arquitectura es un FPN sobre un encoder ResNet-34 con profundidad 5 y pesos inicializados en ImageNet. El decoder usa `decoder_pyramid_channels=256`, `decoder_segmentation_channels=128`, política de fusión `add`, dropout de 0,2, interpolación `nearest` y un factor de upsampling de 4. La entrada es de 3 canales (RGB) y la salida de 1 clase con activación nula, es decir, se emiten logits que requieren aplicar sigmoide para obtener probabilidades. No hay `aux_params`, por lo que el modelo no incluye cabecera auxiliar de clasificación.

El entrenamiento se realizó sobre el dataset Oxford Pet (Oxford-IIIT Pet), orientado a segmentación de mascotas. La model card no detalla el número de tokens ni de épocas, la composición exacta del split, la resolución de entrenamiento, la función de pérdida ni si hubo aumentación de datos o ajuste fino posterior. Tampoco se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, que no aplican a este tipo de modelo. La única innovación destacable es el uso del ecosistema `segmentation-models-pytorch` con `PyTorchModelHubMixin`, que permite cargar el modelo directamente desde el repositorio con una sola llamada.

## Capacidades

- Segmentación semántica binaria de imágenes RGB: genera una máscara de un canal que separa la mascota del fondo.
- Recorte y aislamiento de sujetos: útil para fondos transparentes, máscaras de edición o composición.
- Integración nativa con `segmentation-models-pytorch` mediante `smp.from_pretrained`.
- Exportación a otros formatos a través de PyTorch (por ejemplo, TorchScript u ONNX), aunque no se documenta oficialmente.
- Procesamiento por lotes de imágenes, siempre que se respete la normalización esperada por el encoder ImageNet.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades multimodales más allá de la entrada de imagen.

## Casos de uso

- Recorte automático de mascotas en aplicaciones de edición fotográfica: el modelo devuelve una máscara binaria con IoU de test de 0,9150, suficiente para generar recortes con bordes razonables y sustituir el fondo.
- Preprocesado en pipelines de visión: usar la máscara como entrada para modelos posteriores de clasificación de raza, estimación de pose o análisis de condición corporal, reduciendo el ruido del fondo.
- Moderación y filtrado de contenido en plataformas de imágenes: detectar de forma barata si una imagen contiene una mascota y aislarla para revisión o etiquetado automático.
- Anotación asistida en investigación veterinaria: generar máscaras preliminares que un humano revisa, acelerando el etiquetado de datasets de animales.
- Aplicaciones móviles o de borde: con 23,17 millones de parámetros y un repositorio de 0,1 GB, el modelo cabe en dispositivos con recursos limitados y permite inferencia local sin conexión.
- Generación de datasets sintéticos y aumentación: componer mascotas recortadas sobre nuevos fondos para entrenar otros modelos, usando la máscara como canal alfa.
- Demostraciones educativas de segmentación: ejemplo mínimo y reproducible para enseñar FPN, encoders preentrenados y métricas IoU en cursos de visión por computador.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas de test sobre Oxford Pet:

| Metrica | Valor |
|---|---|
| IoU por imagen (test_per_image_iou) | 0,9079878926277161 |
| IoU de dataset (test_dataset_iou) | 0,9150082468986511 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequeños; el modelo ocupa unos 0,1 GB en disco y los pesos en FP32 rondan los 90 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA RTX 4090, A100 o H100 es sobredimensionada para este modelo, que funciona bien en GPUs de gama media y baja.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, e incluso en CPU para inferencia por imágenes individuales.
- Opciones de despliegue: PyTorch nativo con `segmentation-models-pytorch`, exportación a ONNX Runtime, TorchScript o TensorRT para producción. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la resolución de entrada, el lote y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ag5078/oxford-pet-segmentation | 23,17 M | Imagen RGB, 3 canales | IoU test 0,9150 | MIT | Hugging Face |
| U-Net con encoder ResNet-34 (smp) | ~24 M (aprox.) | Imagen RGB, 3 canales | no disponible | MIT (librería) | Configurable en smp |
| DeepLabV3+ con encoder ResNet-34 (smp) | ~26 M (aprox.) | Imagen RGB, 3 canales | no disponible | MIT (librería) | Configurable en smp |

La comparativa se limita a alternativas de la misma familia y tamaño, ya que no se han publicado métricas de otros modelos concretos en la información disponible. No se dispone de datos verificados de rendimiento para las alternativas, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a Oxford Pet, por lo que el modelo puede fallar con razas, especies, iluminaciones o encuadres poco representados en ese dataset.
- Riesgo de alucinación: en segmentación, el equivalente es generar máscaras espurias o incompletas en imágenes sin mascota o con oclusiones; no hay calibración de confianza documentada.
- Limitaciones de contexto o idioma: no aplica el concepto de contexto textual; el modelo no procesa texto ni responde a instrucciones.
- Restricciones de licencia: la licencia MIT permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de copyright y la licencia. No se documentan restricciones adicionales del dataset Oxford Pet que puedan afectar a la redistribución del modelo entrenado.
- Caveats para producción: la activación es nula, por lo que hay que aplicar sigmoide y un umbral (no documentado) para obtener la máscara binaria; no se especifican la resolución de entrada ni la normalización exacta, que deben inferirse del encoder ImageNet.
- El repositorio tiene 0 descargas y 0 likes, y no hay validación externa de las métricas publicadas.
- No se documentan versiones cuantizadas ni soporte oficial para ONNX, TensorRT u otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ag5078/oxford-pet-segmentation
- Librería segmentation-models-pytorch: https://github.com/qubvel/segmentation_models.pytorch
- Documentación de smp: https://smp.readthedocs.io/en/latest/
- PyTorchModelHubMixin: https://huggingface.co/docs/huggingface_hub/package_reference/mixins#huggingface_hub.PyTorchModelHubMixin
