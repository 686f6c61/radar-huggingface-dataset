# leogaudin/real-esrgan-x4plus-coreml

## Resumen

`leogaudin/real-esrgan-x4plus-coreml` es una conversión a formato Core ML del modelo Real-ESRGAN x4plus, una red neuronal de superresolución de imagen que aumenta la resolución de una imagen 4× en una sola pasada. Lo publica el desarrollador leogaudin como artefacto para su aplicación OpenRestore, orientada a macOS, y no como un modelo entrenado desde cero.

El modelo original Real-ESRGAN (x4plus) fue desarrollado por Xintao Wang y colaboradores y está pensado para restaurar imágenes reales degradadas (ruido, compresión JPEG, desenfoque) además de ampliarlas. Esta versión empaqueta los pesos en un paquete Core ML con precisión de 16 bits, con una entrada fija de 256×256 píxeles RGB y una salida de 1024×1024 píxeles RGB, lo que lo hace directamente ejecutable en Apple Silicon mediante Core ML sin necesidad de convertir pesos en tiempo de ejecución.

Su relevancia es acotada pero práctica: permite integrar superresolución 4× en aplicaciones nativas de macOS 15 o superior con aceleración por hardware (Neural Engine o GPU), evitando dependencias de PyTorch en producción. No es un modelo de lenguaje ni un modelo generativo multimodal, sino un modelo de visión puramente de image-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de superresolución (Real-ESRGAN x4plus, familia RRDB/ESRGAN) |
| Parametros totales | no disponible (el repo ocupa 0.0 GB y no se detalla el conteo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | 16-bit (FP16) en el paquete Core ML; no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Core ML package (`.mlpackage` / Core ML), librería `coreml` |
| Entrada | Tensor `image` 1×3×256×256, RGB, rango 0 a 1 |
| Salida | Tensor `upscaled` 1×3×1024×1024, RGB, rango 0 a 1 |
| Factor de escala | 4× |
| Plataforma | macOS 15 o superior |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Real-ESRGAN x4plus, una red de superresolución basada en bloques RRDB (Residual in Residual Dense Block) con una etapa de upsampling que escala la imagen 4×. El modelo original se entrenó con un esquema de degradación sintética de segundo orden (ruido gaussiano, desenfoque, compresión JPEG y reescalado) para generalizar a imágenes reales degradadas, y utiliza una combinación de pérdidas L1, perceptual (VGG) y adversarial (GAN) para mejorar el detalle percibido.

Esta ficha corresponde únicamente a la conversión a Core ML realizada por leogaudin, no al entrenamiento original. La model card indica que el script de conversión es `scripts/convert_fast_model.py` dentro del repositorio de OpenRestore, y que el paquete se exporta en precisión de 16 bits para macOS 15 o posterior. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, el número de tokens (no aplica) ni procesos de RLHF/DPO (no aplica).

## Capacidades

- Superresolución de imagen 4×: transforma una entrada de 256×256 en una salida de 1024×1024.
- Restauración de imágenes degradadas: el modelo base está diseñado para manejar ruido, desenfoque y artefactos de compresión.
- Procesamiento image-to-image con tensores RGB normalizados en el rango 0 a 1.
- Ejecución nativa en macOS 15+ mediante Core ML, con posible aceleración por Neural Engine o GPU de Apple Silicon.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de pensamiento (thinking mode), visión general ni audio.

## Casos de uso

- Ampliación de fotografías en aplicaciones de escritorio para macOS: el modelo recibe un recorte de 256×256 y devuelve 1024×1024, integrándose en un flujo de mosaico (tiling) para ampliar imágenes completas con Core ML y sin dependencias de PyTorch.
- Restauración de imágenes antiguas o escaneadas: al estar entrenado sobre degradaciones sintéticas, reduce ruido y artefactos de compresión JPEG en documentos y fotos digitalizadas antes de su archivado.
- Mejora de miniaturas y previsualizaciones en gestores de fotos: se aplica a imágenes de baja resolución para generar vistas previas nítidas de 4× en tiempo de carga.
- Preparación de activos para impresión o pantallas de alta densidad: amplía recortes pequeños a resoluciones utilizables en retículas Retina sin reescalado bicúbico.
- Integración en pipelines de visión por computador: como paso previo de preprocesado en macOS para mejorar la resolución de entradas antes de tareas de detección o segmentación.
- Aplicaciones de edición y retoque en macOS: como filtro de mejora puntual sobre selecciones de 256×256 dentro de OpenRestore u otras apps nativas.
- Procesado por lotes en local: al ejecutarse en Core ML sobre Apple Silicon, permite ampliar colecciones de imágenes sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No se documentan métricas PSNR, SSIM, LPIPS ni comparativas numéricas para esta conversión Core ML en la model card proporcionada. Tampoco se indica latencia ni throughput medidos en Apple Silicon.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete Core ML en FP16 y la entrada fija de 256×256 sugieren un consumo moderado, apto para memoria unificada de Apple Silicon.
- GPU recomendadas: no se especifican; el destino declarado es macOS 15 o superior, lo que implica Apple Silicon (M1 y posteriores) o Macs Intel compatibles con macOS 15.
- Cabe en GPU de consumo: sí, en principio cualquier Mac con macOS 15 y Neural Engine o GPU integrada; no se detalla compatibilidad con GPUs NVIDIA o AMD en otras plataformas.
- Opciones de despliegue: Core ML (librería `coreml`), a través de la app OpenRestore o de cualquier aplicación macOS que cargue el paquete `.mlpackage`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Real-ESRGAN x4plus (Core ML, este repo) | Superresolución CNN | 4× | macOS 15+ (Core ML) | BSD-3-Clause | Hugging Face (leogaudin) |
| Real-ESRGAN x4plus (original, PyTorch) | Superresolución CNN | 4× | Multiplataforma (PyTorch) | BSD-3-Clause | GitHub xinntao/Real-ESRGAN |
| Real-ESRGAN x2plus (original) | Superresolución CNN | 2× | Multiplataforma (PyTorch) | BSD-3-Clause | GitHub xinntao/Real-ESRGAN |
| SwinIR (superresolución) | Transformer | 2×/4× | Multiplataforma (PyTorch) | MIT (según repo) | GitHub JingyunLiang/SwinIR |

La comparativa se limita a modelos de la misma familia o tarea; no se dispone de datos de rendimiento numérico para establecer diferencias cuantitativas entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Entrada fija de 256×256: para imágenes mayores es necesario aplicar tiling o recortes, con posibles costuras si no se solapan los parches.
- Plataforma restringida: el paquete Core ML solo es ejecutable en macOS 15 o superior; no sirve en Linux, Windows ni entornos de servidor sin Core ML.
- Precisión FP16: puede introducir diferencias menores frente a la versión original en FP32, no cuantificadas en la documentación.
- Riesgo de artefactos: como todo modelo GAN de superresolución, puede generar texturas plausibles pero inexistentes en zonas muy degradadas (alucinación visual).
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; debe conservarse el aviso de copyright de Xintao Wang (2021).
- Repo sin descargas ni likes y con tamaño reportado de 0.0 GB: conviene verificar la integridad y el contenido real del paquete antes de usarlo en producción.
- No se documentan sesgos ni evaluación cualitativa en la información disponible.
- No apta para tareas de texto, razonamiento, código ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/leogaudin/real-esrgan-x4plus-coreml
- Repositorio original Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Aplicación OpenRestore (referenciada en la model card; script `scripts/convert_fast_model.py`): no se proporciona URL directa en la información disponible.
