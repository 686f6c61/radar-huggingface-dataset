# keystats/hotosm-african-highway-upernet-convnext-l-v5

## Resumen

El modelo `keystats/hotosm-african-highway-upernet-convnext-l-v5` es un modelo de segmentación semántica de imágenes construido con la librería `segmentation-models-pytorch` (SMP). Combina un codificador ConvNeXt-Large (preentrenado en ImageNet-1K, aunque en este checkpoint los pesos del encoder se inicializan con `encoder_weights: None`) y un decodificador UPerNet con 256 canales, pensado para segmentación binaria (`classes: 1`) de carreteras a partir de imágenes RGB de tres canales.

El nombre del repositorio sugiere que el modelo se ha entrenado con datos del proyecto Humanitarian OpenStreetMap Team (HOTOSM) para la detección de carreteras en África, probablemente orientado a mapeo asistido por satélite. Es relevante porque los modelos de segmentación de vías en zonas con baja cobertura cartográfica son un cuello de botella habitual en tareas humanitarias y de infraestructura, y un checkpoint abierto con licencia MIT facilita su reutilización.

El repositorio tiene un tamaño de 0,8 GB y 208.189.505 parámetros en los pesos, con muy poca tracción en el Hub (2 descargas, 0 likes) y una model card mínima que no documenta métricas ni el dataset exacto empleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UPerNet con encoder ConvNeXt-Large (5 etapas, `encoder_depth: 5`) |
| Parametros totales | 208.189.505 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision; la model card lista `python` como lenguaje de la libreria) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con `segmentation_models_pytorch` y `PyTorchModelHubMixin`) |

## Arquitectura y entrenamiento

La arquitectura es un UPerNet (decodificador de segmentacion semantica con Pyramid Pooling Module y Fusion Module) sobre un backbone ConvNeXt-Large. Los parametros de inicializacion documentados son: `encoder_name: "tu-convnext_large"`, `encoder_depth: 5`, `encoder_weights: None`, `decoder_channels: 256`, `decoder_use_norm: "batchnorm"`, `in_channels: 3`, `classes: 1`, `activation: None`, `upsampling: 4`, `aux_params: None` y `drop_path_rate: 0.2`. La salida es un unico canal logit (segmentacion binaria carretera/no carretera), sin funcion de activacion aplicada en la cabeza.

No se documenta en la model card el numero de tokens ni de imagenes de entrenamiento, la composicion del dataset, la resolucion de las teselas, las funciones de perdida empleadas (habitualmente combinaciones de BCE y Dice en este tipo de tareas) ni si hubo aumento de datos o tecnicas de regularizacion adicionales. Tampoco se indica si el encoder se inicializo desde pesos de ImageNet o desde cero, aunque el campo `encoder_weights: None` sugiere que el checkpoint guardado no arrastra los pesos de ImageNet y que el entrenamiento partio de una inicializacion distinta o que se sobreescribieron.

## Capacidades

- Segmentacion semantica binaria de imagenes RGB de tres canales (`in_channels: 3`, `classes: 1`).
- Deteccion de carreteras y vias a partir de imagenes aereas o de satelite, segun sugiere el nombre del repositorio (HOTOSM, African Highway).
- Inferencia directa con `segmentation_models_pytorch` mediante `smp.from_pretrained(...)`.
- Integracion con el ecosistema `PyTorchModelHubMixin` de Hugging Face Hub.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- No dispone de modo de vision multimodal ni de salida de cajas o instancias; solo mapas de segmentacion densos.

## Casos de uso

- Mapeo humanitario de carreteras: procesar teselas de imagen satelital de zonas de Africa con baja cobertura en OpenStreetMap y generar mascaras binarias de vias que luego se revisan manualmente antes de subirlas a OSM. El modelo es adecuado porque su salida de un canal encaja directamente con el flujo de trabajo de HOTOSM.
- Actualizacion de cartografia vial tras eventos: comparar segmentaciones de imagenes antes y despues de una inundacion o un conflicto para identificar vias cortadas o nuevas, aprovechando la salida binaria y el bajo coste de inferencia del checkpoint (0,8 GB).
- Analisis de accesibilidad en zonas rurales: generar mapas de red viaria a partir de ortofotos para calcular rutas de evacuacion o cobertura de servicios, tarea en la que un segmentador binario de carreteras es el primer paso del pipeline.
- Control de calidad de datasets existentes: usar el modelo como detector de discrepancias entre las vias etiquetadas en OSM y las visibles en imagen, priorizando las teselas con mayor desacuerdo para revision humana.
- Estimacion de superficie pavimentada: agregar la mascara binaria por region para estimar kilometros de carretera y superficie total, util en estudios de infraestructura y planificacion de mantenimiento.
- Preprocesado para modelos de routing o de vision superior: usar la mascara de vias como capa auxiliar en pipelines de conduccion autonoma o de analisis de imagen aerea, donde se necesita una segmentacion densa y ligera antes de etapas mas costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la seccion "Model metrics" marcada como `[More Information Needed]`, y no se aportan valores de IoU, Dice, F1 ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en FP32 para el modelo completo (208 M de parametros, ~0,83 GB de pesos) mas el coste de las activaciones, que depende de la resolucion de entrada; en FP16/BF16 el peso baja a ~0,42 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para teselas de 512x512; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son adecuadas. En CPU es viable para inferencia por lotes pequenos, aunque mas lenta.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: `segmentation_models_pytorch` en Python, exportacion a TorchScript u ONNX, y servidores de inferencia genericos basados en PyTorch (TorchServe, Triton). No hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keystats/hotosm-african-highway-upernet-convnext-l-v5 | 208 M | Imagen RGB, resolucion no especificada | Segmentacion binaria de carreteras | MIT | Hugging Face Hub |
| UPerNet + ConvNeXt-Large (SMP, sin fine-tuning) | ~208 M | Imagen RGB | Segmentacion generica (ImageNet/ADE20K) | MIT (codigo) | `segmentation_models_pytorch` |
| DeepLabV3+ + ResNet-50 (SMP) | ~40 M | Imagen RGB | Segmentacion generica | MIT (codigo) | `segmentation_models_pytorch` |
| Mask2Former (Swin-L) | ~216 M | Imagen RGB | Segmentacion universal (semantica/instancias) | MIT (codigo) | Hugging Face / Detectron2 |

La comparativa se limita a alternativas de la misma familia (segmentadores densos basados en backbones CNN o transformer). No se dispone de benchmarks publicados para este checkpoint concreto, por lo que no es posible comparar su rendimiento numerico frente a estas alternativas.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni las metricas, por lo que no hay evidencia publicada de la calidad del segmentador.
- El campo `encoder_weights: None` indica que el checkpoint no conserva los pesos de ImageNet del encoder; si se reutiliza para fine-tuning, conviene verificar si el autor los sobreescribio o si el modelo partio de una inicializacion distinta.
- La salida es un unico logit sin activacion (`activation: None`); es responsabilidad del usuario aplicar sigmoide y umbralizar, y el umbral optimo no esta documentado.
- El modelo esta orientado, por nombre, a carreteras de Africa; su generalizacion a otras regiones, resoluciones o sensores no esta garantizada.
- Riesgo de alucinacion visual: en zonas con vegetacion densa, sombras o nubes, el segmentador puede producir falsos positivos o negativos; se recomienda revision humana antes de usar las mascaras en cartografia.
- No se documentan sesgos conocidos, pero al entrenarse presumiblemente con datos de una region concreta puede tener sesgo geografico.
- Licencia MIT: permite uso comercial y modificacion, pero no se ofrece garantia ni soporte del autor.
- El repositorio tiene muy poca traccion (2 descargas, 0 likes) y una model card incompleta, lo que aumenta el riesgo de que el checkpoint no haya sido validado de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keystats/hotosm-african-highway-upernet-convnext-l-v5
- Libreria segmentation_models_pytorch: https://github.com/qubvel/segmentation_models.pytorch
- Documentacion de SMP: https://smp.readthedocs.io/en/latest/
- PyTorchModelHubMixin: https://huggingface.co/docs/huggingface_hub/package_reference/mixins#huggingface_hub.PyTorchModelHubMixin
- Proyecto Humanitarian OpenStreetMap Team: https://www.hotosm.org/
