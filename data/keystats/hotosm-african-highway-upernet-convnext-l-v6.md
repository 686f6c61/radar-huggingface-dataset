# keystats/hotosm-african-highway-upernet-convnext-l-v6

## Resumen

El modelo `keystats/hotosm-african-highway-upernet-convnext-l-v6` es un modelo de segmentación semántica de imágenes construido con la librería `segmentation-models-pytorch` (SMP). Combina un codificador ConvNeXt-Large con un decodificador UPerNet y está configurado para una única clase de salida (`classes: 1`), lo que sugiere una tarea binaria de segmentación. Por el nombre del repositorio, parece orientado a la detección de carreteras en el ámbito del proyecto Humanitarian OpenStreetMap Team (HOT) en África, aunque la model card no confirma explícitamente el dataset ni el objetivo.

El modelo tiene 208.189.505 parámetros y un tamaño de repositorio de aproximadamente 0,8 GB, con pesos en formato `safetensors` y licencia MIT. Se publicó el 13 de diciembre de 2026 y no cuenta con descargas ni likes en el momento de la consulta. Es relevante como ejemplo de modelo de segmentación listo para usar con la API de SMP (`smp.from_pretrained`), aunque la documentación disponible es mínima y faltan métricas y detalles del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UPerNet con codificador ConvNeXt-Large (segmentation-models-pytorch) |
| Parametros totales | 208.189.505 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiqueta `languages: python` se refiere al lenguaje de implementación) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es UPerNet, un decodificador de segmentación semántica que combina características multi-escala mediante Pyramid Pooling Module y fusión de features del codificador. El codificador es ConvNeXt-Large con profundidad 5 (`encoder_depth: 5`), sin pesos preentrenados iniciales (`encoder_weights: None`), lo que indica que el entrenamiento partió de una inicialización aleatoria o de pesos cargados externamente no reflejados en la configuración. El decodificador usa 256 canales (`decoder_channels: 256`), normalización BatchNorm, `in_channels: 3` (RGB), `classes: 1` (segmentación binaria), `upsampling: 4`, sin `aux_params` y con `drop_path_rate: 0.2` para regularización.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se aplicaron técnicas como aumento de datos, pérdidas específicas (Dice, Focal, BCE) o ajuste fino en varias fases. La model card indica explícitamente "[More Information Needed]" en las secciones de métricas y dataset, por lo que no se puede confirmar el procedimiento de entrenamiento ni la innovación técnica más allá de la configuración estándar de SMP.

## Capacidades

- Segmentación semántica de imágenes RGB con una única clase de salida (probablemente binaria: carretera vs. no carretera, según el nombre del repositorio).
- Integración directa con `segmentation-models-pytorch` mediante `smp.from_pretrained`.
- Inferencia sobre imágenes de cualquier resolución soportada por el codificador ConvNeXt-Large (típicamente múltiplos de 32).
- No soporta generación de texto, razonamiento, código, matemáticas, visión general (VQA), tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.
- No se documentan capacidades de audio ni vídeo.

## Casos de uso

- Mapeo de carreteras en imágenes satelitales: el modelo puede segmentar carreteras en imágenes aéreas o de satélite, lo que encaja con el nombre del repositorio (HOT African Highway) y permitiría generar capas vectoriales para proyectos de cartografía humanitaria.
- Actualización de mapas OpenStreetMap: a partir de la máscara binaria generada, un pipeline posterior podría vectorizar las carreteras detectadas y compararlas con datos existentes de OSM para identificar vías no mapeadas.
- Análisis de infraestructura vial en zonas rurales: al ser un modelo binario de un solo canal, es adecuado para detectar presencia o ausencia de carretera en regiones con poca cobertura cartográfica.
- Procesamiento por lotes de teselas satelitales: con 208 M de parámetros y pesos en safetensors, se puede desplegar en un servidor con GPU para inferir sobre grandes volúmenes de imágenes de forma offline.
- Investigación en segmentación binaria con ConvNeXt: sirve como punto de partida o baseline para experimentos con UPerNet y ConvNeXt-Large en tareas de segmentación de dos clases.
- Integración en pipelines de teledetección con PyTorch: al cargarse con `smp.from_pretrained`, se puede incorporar en scripts de inferencia existentes basados en SMP sin reentrenamiento.
- Evaluación comparativa de codificadores: útil para comparar el rendimiento de ConvNeXt-Large frente a otros codificadores (ResNet, EfficientNet) en tareas de segmentación binaria, siempre que se disponga de un conjunto de validación propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica "[More Information Needed]" en la sección de métricas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,8 GB de pesos más activaciones; con imágenes de 512x512 se estima un consumo total de entre 2 y 4 GB.
- VRAM estimada en FP16: alrededor de 0,4 GB de pesos, con un total de 1,5 a 3 GB según el tamaño de la imagen.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16 (RTX 3050, RTX 4060, T4). Para entrenamiento o fine-tuning se recomienda A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más para inferencia; para entrenamiento se necesita más memoria (estimación no disponible).
- Opciones de despliegue: PyTorch nativo con `segmentation-models-pytorch`, exportación a ONNX o TorchScript (no documentada en la model card), y despliegue con TorchServe o FastAPI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keystats/hotosm-african-highway-upernet-convnext-l-v6 | 208,2 M | no aplica | Segmentación binaria | MIT | Hugging Face |
| UPerNet + ConvNeXt-Large (SMP, sin fine-tuning) | ~208 M | no aplica | Segmentación semántica | MIT (SMP) | Librería SMP |
| DeepLabV3+ + ResNet-101 (SMP) | ~60 M | no aplica | Segmentación semántica | MIT (SMP) | Librería SMP |
| SegFormer-B5 (Hugging Face) | ~84,7 M | no aplica | Segmentación semántica | NVIDIA Source Code License | Hugging Face |

No se dispone de datos de rendimiento comparativo para este modelo concreto, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni las métricas, por lo que no se puede verificar la calidad ni la generalización del modelo.
- El nombre del repositorio sugiere un dominio muy específico (carreteras en África), lo que puede limitar su rendimiento fuera de ese contexto geográfico y visual.
- Al ser un modelo binario de una sola clase, no distingue tipos de vía ni otras clases de infraestructura.
- Riesgo de alucinación en segmentación: puede producir máscaras falsas positivas en imágenes con texturas similares a carreteras (ríos, líneas de tren, sombras).
- No se han documentado sesgos conocidos, pero la ausencia de información sobre la composición del dataset impide evaluar sesgos geográficos o de iluminación.
- Licencia MIT: permite uso comercial y modificación, pero sin garantía de idoneidad para producción.
- El modelo se publicó con 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No se especifican restricciones de contexto ni de idioma porque no es un modelo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/keystats/hotosm-african-highway-upernet-convnext-l-v6
- Librería segmentation-models-pytorch: https://github.com/qubvel/segmentation_models.pytorch
- Documentación de SMP: https://smp.readthedocs.io/en/latest/
- PytorchModelHubMixin: https://huggingface.co/docs/huggingface_hub/package_reference/mixins#huggingface_hub.PyTorchModelHubMixin
