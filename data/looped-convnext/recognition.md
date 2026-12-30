# Looped-ConvNeXt/Recognition

## Resumen

Looped-ConvNeXt/Recognition es un repositorio de pesos publicado por el usuario Looped-ConvNeXt que agrupa 30 checkpoints de clasificacion de imagenes sobre ImageNet-1K, asociados al trabajo titulado *ConvNets Beat Transformers in Parameter-Matched Looped Vision Models*. Incluye clasificadores supervisados en crudo ("supervised raw classifiers") y clasificadores EMA ajustados con FCMAE ("FCMAE fine-tuned EMA classifiers"), ademas de algunas ejecuciones independientes marcadas como "recovery_run".

El modelo se apoya en una familia de ConvNeXt con conexiones recurrentes por bloques ("looped"), una variante de red convolucional que reaplica una misma pila de bloques varias veces para aumentar la profundidad efectiva sin incrementar el numero de parametros. El repositorio distribuye exclusivamente los tensores en FP32 en formato safetensors junto con un `config.json` por carpeta; las implementaciones PyTorch personalizadas no van incluidas y deben obtenerse por otra via.

Su relevancia es acotada pero concreta: permite reproducir y comparar checkpoints con emparejamiento de parametros frente a transformers de vision, algo util para investigacion sobre arquitecturas eficientes en clasificacion de imagenes. El repositorio ocupa 1,4 GB, tiene 0 descargas y 0 "likes" en Hugging Face, y no declara licencia ni idiomas, por lo que cualquier uso en produccion exige contacto previo con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt con bucles de bloques repetidos ("Looped ConvNeXt") |
| Parametros totales | no disponible (30 checkpoints con configuraciones distintas; tamano de repo 1,4 GB en FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; se pueden cuantizar externamente, pero no hay versiones GGUF ni int8 proporcionadas) |
| Idiomas soportados | no disponible (no aplica; la salida son clases de ImageNet-1K) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, FP32) + `config.json` por carpeta |

## Arquitectura y entrenamiento

La arquitectura declarada es una ConvNeXt en la que una misma pila de bloques se aplica repetidamente, lo que se conoce como modelo recurrente o "looped". El objetivo declarado del trabajo es comparar convoluciones y transformers con el mismo presupuesto de parametros, de modo que las ganancias atribuidas a la atencion se puedan aislar de las diferencias de capacidad. Los checkpoints se nombran con variantes como `Atto` y prefijos como `Recog-FCMAE-...-ema`, lo que indica distintos tamanos y distintas recetas de entrenamiento.

Hay dos regimenes de entrenamiento diferenciados: clasificadores supervisados directos sobre ImageNet-1K, y clasificadores obtenidos mediante ajuste fino con FCMAE (Fully Convolutional Masked Autoencoder, un preentrenamiento auto-supervisado de reconstruccion enmascarada) con pesos EMA (media movil exponencial). Algunas entradas figuran como "recovery_run", es decir, ejecuciones separadas de recuperacion. El numero de tokens, la composicion exacta del dataset y si hubo RLHF o DPO no estan documentados en la informacion disponible, y en un modelo de vision tampoco serian aplicables las tecnicas de alineacion de lenguaje.

## Capacidades

- Clasificacion de imagenes sobre las 1.000 clases de ImageNet-1K.
- Clasificacion directa con clasificadores supervisados (FP32).
- Clasificacion con clase de reserva para retencion de rendimiento estable usando checkpoints EMA ajustados con FCMAE.
- Inferencia en PyTorch como `pipeline_tag: image-classification` con entrada de imagen RGB.
- Requiere aplicar la configuracion de preprocesado (resolucion, normalizacion) indicada en cada `config.json`.
- Verificacion de integridad de pesos mediante `SHA256SUMS`.
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, modo de razonamiento, vision generativa, audio o generacion de texto: no disponibles, no aplica.

## Casos de uso

- Prototipado de clasificadores de imagen con PyTorch: cargar `model.safetensors` y `config.json` de una carpeta concreta permite obtener un clasificador ImageNet-1K listo para evaluar sobre un conjunto propio, sin necesidad de reentrenar.
- Investigacion en arquitecturas eficientes: los 30 checkpoints, con emparejamiento de parametros entre variantes, permiten reproducir las comparaciones del articulo frente a vision transformers en el mismo presupuesto de capacidad.
- Ablacion de recetas de preentrenamiento: comparar los clasificadores supervisados crudos frente a los ajustados con FCMAE y EMA cuantifica la contribucion del preentrenamiento auto-supervisado en dominios de imagen.
- Seleccion de modelos para hardware restringido: las variantes tipo `Atto` reducen el coste de inferencia, utiles como clasificador de etapas previas en un pipeline (por ejemplo, filtrar imagenes antes de un modelo mayor).
- Aprendizaje de representaciones: los pesos FCMAE pueden actuar como punto de partida para ajuste fino en clasificacion de imagenes medicas, industriales o agricolas, donde el coste de etiquetado es alto.
- Evaluacion reproducible: los `SHA256SUMS` permiten montar entornos de evaluacion comparativa con integridad verificada de pesos, util en revisiones por pares y replicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona que las puntuaciones de validacion estan disponibles en `inventory.csv`, pero no se ha incluido su contenido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud; con el repo completo de 1,4 GB en FP32 repartido entre 30 checkpoints, el checkpoint individual mas grande es del orden de decenas de millones de parametros, por lo que la inferencia cabe holgadamente en memoria de GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte PyTorch y al menos 8 GB de VRAM es suficiente para inferencia por lotes; RTX 3060, RTX 4090, A100 y H100 son validas. El entrenamiento o ajuste fino completo si requeriria GPU de datacenter.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU de 8 GB o mas; no hay cifras oficiales de memoria maxima.
- Opciones de despliegue: PyTorch con `safetensors`; no se distribuyen pesos GGUF, por lo que llama.cpp, Ollama o LM Studio no son aplicables sin conversion. vLLM y TGI no estan orientados a modelos de vision de clasificacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-ConvNeXt/Recognition | no disponible (30 checkpoints) | no aplica | Clasificacion de imagenes (ImageNet-1K) | no disponible | Hugging Face, pesos safetensors FP32 |
| ConvNeXt (referencia del que deriva) | variantes de 28M a 350M | no aplica | Clasificacion de imagenes | MIT (version oficial) | Hugging Face / timm |
| DeiT / ViT | variantes de 5M a 300M | no aplica | Clasificacion de imagenes | MIT/Apache en las versiones oficiales | Hugging Face / timm |

La comparativa detallada de rendimiento con ConvNeXt original y con vision transformers no disponible, ya que el repositorio no publica tablas de resultados.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorizacion explicita de uso comercial; en ausencia de licencia, todos los derechos quedan reservados por defecto.
- Las implementaciones PyTorch personalizadas no estan incluidas en el repositorio: sin el codigo del autor, los pesos no son directamente cargables con las clases estandar de timm o transformers.
- Se requiere reproducir el preprocesado exacto de cada `config.json`; una resolucion o normalizacion distinta degrada las predicciones.
- Modelo estrictamente de clasificacion: no genera texto, no admite prompts en lenguaje natural y no soporta tool calling.
- Riesgo de alucinacion en el sentido de sesgo de clasificacion: los modelos ImageNet-1K pueden asignar etiquetas con confianza cuando la imagen no pertenece a ninguna de las 1.000 clases, especialmente si no se aplica umbral de confianza.
- Sesgos conocidos de ImageNet-1K heredados de los datos de entrenamiento; no consta ningun analisis de sesgo en la documentacion.
- Cero descargas y cero "likes" en Hugging Face, repositorio creado en diciembre de 2026: escaso escrutinio externo y sin validacion independiente publicada.
- Los resultados de validacion no estan visibles en la ficha; sin `inventory.csv` no se puede saber que checkpoint es el mejor para una tarea dada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Looped-ConvNeXt/Recognition
- Trabajo asociado citado en la model card: *ConvNets Beat Transformers in Parameter-Matched Looped Vision Models* (no se proporciona URL en la informacion disponible)
- Inventario de checkpoints: `inventory.csv` en la raiz del repositorio
- Sumas de verificacion: `SHA256SUMS` en la raiz del repositorio
