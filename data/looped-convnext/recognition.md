# Looped-ConvNeXt/Recognition

## Resumen

Looped-ConvNeXt/Recognition es un repositorio de pesos publicado por el usuario Looped-ConvNeXt que agrupa 29 checkpoints de clasificación de imágenes en ImageNet-1K, asociados al trabajo titulado *ConvNets Beat Transformers in Parameter-Matched Looped Vision Models*. El repositorio no contiene definiciones de modelo ejecutables: solo incluye tensores en FP32 dentro de ficheros `model.safetensors` y configuraciones de inferencia en `config.json`, mientras que las implementaciones personalizadas de PyTorch se distribuyen por separado.

Los checkpoints se dividen en dos familias: clasificadores supervisados "raw" y clasificadores EMA afinados con FCMAE (Fully Convolutional Masked Autoencoder). Algunas entradas están marcadas como `recovery_run`, es decir, ejecuciones de recuperación independientes. El propósito declarado del proyecto es comparar redes convolucionales con transformers en modelos de visión "looped" (con iteración recurrente de bloques) bajo igualdad de parámetros.

El repositorio ocupa 1,3 GB, no tiene descargas ni "likes" registrados, y no declara licencia ni idiomas. Está etiquetado como `image-classification` y `computer-vision` dentro del ecosistema PyTorch y Safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt con bucle iterativo (looped), variantes supervisada y FCMAE; implementación personalizada en PyTorch no incluida en el repo |
| Parametros totales | No disponible (el repo agrupa 29 checkpoints; los nombres incluyen escalas como "Atto" y "r2222", pero no se publican recuentos de parámetros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | No disponible (pesos en FP32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors (FP32) + config.json por checkpoint |

## Arquitectura y entrenamiento

Los checkpoints se basan en ConvNeXt, una red neuronal convolucional pura de inspiración transformer, adaptada aquí a un esquema "looped": bloques que se aplican repetidamente de forma iterativa. El repositorio incluye dos tipos de entrenamiento: clasificadores supervisados directos ("raw") y clasificadores con pesos EMA afinados mediante FCMAE, un método de preentrenamiento auto-supervisado con enmascaramiento convolucional. Los nombres de carpeta incluyen la escala (por ejemplo, "Atto") y un identificador de iteraciones o configuración ("r2222").

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset (más allá de ImageNet-1K como tarea de evaluación), ni sobre el uso de técnicas como RLHF o DPO (no aplicables a clasificación de imágenes). El repositorio incluye un `inventory.csv` con rutas de modelos, longitudes de entrenamiento, selección de pesos y puntuaciones de validación disponibles, y un fichero `SHA256SUMS` para verificar la integridad tras la descarga completa.

## Capacidades

- Clasificación de imágenes en ImageNet-1K (1.000 clases) mediante las 29 variantes incluidas.
- Dos regímenes de entrenamiento: supervisado directo y FCMAE con EMA.
- Ejecuciones de recuperación (`recovery_run`) para reproducir configuraciones alternativas.
- Requiere imágenes RGB y los ajustes de preprocesamiento definidos en cada `config.json`.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de "thinking" (no es un modelo de lenguaje).
- No se declaran capacidades de detección, segmentación ni visión generativa.

## Casos de uso

- Clasificación de imágenes en pipelines de visión por computador: cargar un checkpoint concreto (`model.safetensors` + `config.json`) y ejecutar inferencia sobre imágenes RGB con el preprocesamiento indicado, usando la implementación PyTorch externa del proyecto.
- Investigación en arquitecturas eficientes: comparar variantes supervisadas frente a FCMAE-EMA sobre ImageNet-1K para evaluar el efecto del bucle iterativo y del preentrenamiento auto-supervisado en igualdad de parámetros.
- Estudio de modelos "looped" frente a transformers: el repositorio está diseñado explícitamente para reproducir la comparativa del paper *ConvNets Beat Transformers in Parameter-Matched Looped Vision Models*, por lo que sirve como material de referencia para experimentos de replicación.
- Selección de checkpoint por presupuesto de cómputo: los nombres indican escalas (por ejemplo, "Atto") y longitudes de entrenamiento ("r2222"), lo que permite elegir variantes según el coste de inferencia disponible.
- Verificación de integridad en entornos de producción: el fichero `SHA256SUMS` permite validar los pesos tras la descarga completa antes de desplegarlos.
- Base para fine-tuning en tareas de clasificación específicas: al proporcionar pesos FP32 en safetensors, los checkpoints pueden reutilizarse como inicialización en dominios propios, siempre que se disponga de la implementación PyTorch correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona un `inventory.csv` con "available validation scores", pero los valores concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio completo ocupa 1,3 GB en FP32, por lo que un único checkpoint debería ocupar una fracción de ese tamaño y caber en GPUs de consumo.
- GPU recomendadas: no disponible; al ser un modelo de clasificación de imágenes de escala moderada (variantes tipo "Atto"), es previsible que funcione en GPUs de consumo como RTX 3060 o superiores, aunque no se confirma en la documentación.
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño del repositorio, pero sin datos oficiales de VRAM por checkpoint.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y la implementación PyTorch externa del proyecto; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a clasificación de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-ConvNeXt/Recognition | No disponible | No aplica | No disponible | No disponible | Hugging Face (29 checkpoints) |
| ConvNeXt estándar (Liu et al.) | 28M–350M según variante | No aplica | ImageNet-1K top-1 ~82–87 % | CC BY-NC 4.0 en pesos oficiales | Amplia |
| ViT (Vision Transformer) | 86M–632M | No aplica | ImageNet-1K top-1 ~77–88 % | Apache 2.0 / varias | Amplia |

No se dispone de datos de rendimiento del modelo evaluado, por lo que la comparativa se limita a características estructurales. El proyecto se posiciona explícitamente frente a transformers en modelos de visión con parámetros igualados y bucle iterativo, pero los números concretos no están en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- El repositorio contiene solo pesos y configuraciones; sin la implementación PyTorch externa del proyecto no es posible ejecutar inferencia.
- No se publican recuentos de parámetros, resultados de validación ni detalles de entrenamiento en la información disponible.
- Los checkpoints están en FP32, lo que implica mayor uso de memoria y ancho de banda que versiones cuantizadas; no se ofrecen variantes en FP16, BF16 ni enteros.
- Algunas entradas son `recovery_run`, lo que puede introducir diferencias no documentadas respecto a las ejecuciones principales.
- Riesgo de sobreajuste a ImageNet-1K: al ser clasificadores entrenados específicamente en esa tarea, su generalización a dominios fuera de distribución no está garantizada.
- No se declaran sesgos conocidos ni evaluaciones de robustez; al ser un modelo de visión, puede heredar sesgos de las clases de ImageNet.
- El repositorio no tiene descargas ni "likes" registrados, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Looped-ConvNeXt/Recognition
- Inventario de checkpoints (referenciado en la model card): `inventory.csv` dentro del repositorio
- Verificación de integridad: `SHA256SUMS` dentro del repositorio
- Paper de referencia (mencionado en la model card, sin URL proporcionada): *ConvNets Beat Transformers in Parameter-Matched Looped Vision Models*
