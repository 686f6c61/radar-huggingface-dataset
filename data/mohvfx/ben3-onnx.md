# mohvfx/ben3-onnx

## Resumen

BEN3 ONNX es una conversión al formato ONNX del modelo de segmentación BEN3, desarrollada por el usuario mohvfx para el plugin `ai.photocraft.plugins.ben3_remove_bg` de la aplicación PhotoCraft Companion. El modelo realiza eliminación de fondos de alta resolución de forma local: recibe una imagen RGB de 1024x1024 píxeles y devuelve una máscara alfa que permite recortar productos, retratos y objetos del fondo. La relevancia de esta ficha radica en que documenta un artefacto de inferencia listo para producción (ONNX Runtime en CPU, con soporte opcional de DirectML) con validación numérica explícita frente al checkpoint original de PyTorch.

La arquitectura subyacente de BEN3 no se detalla en la model card; lo que sí se documenta es que el modelo está construido sobre DINOv3, el backbone de visión auto-supervisado de Meta, y que la licencia del artefacto es la DINOv3 License. El fichero pesa 455,6 MiB en fp32, con entrada fija de [batch, 3, 1024, 1024] y salida [batch, 1, 1024, 1024]. No se especifican parámetros totales, longitud de contexto (no aplica, es un modelo de visión) ni idiomas soportados.

El interés técnico de esta conversión reside en su paridad numérica con el modelo original: la model card reporta una diferencia máxima absoluta de 1,69e-06 en el forward crudo, cero píxeles distintos en la máscara uint8 e IoU de 1,000 frente al checkpoint de PyTorch. Es, por tanto, un ejemplo de exportación ONNX verificada, más que un modelo novedoso desde el punto de vista arquitectónico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de segmentación construido sobre DINOv3) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión image-to-image) |
| Tipos de cuantizacion | No disponible (artefacto publicado en fp32) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | DINOv3 License (license_name: dinov3); BEN3 original bajo MIT |
| Formato de pesos | ONNX (IR 8, opset 17, fp32, fichero único sin datos externos) |
| Tamano del fichero | 477.779.410 bytes (455,6 MiB) |
| Entrada | `image` [batch, 3, 1024, 1024], float32, rango 0..1 |
| Salida | `mask` [batch, 1, 1024, 1024], float32, alfa |
| SHA-256 | `96a68785f07b4122ff4d2c3d6d638386f7db4cd175420c1a4df6454778bf3897` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de BEN3 ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo único documentado es que el modelo se construye sobre DINOv3, el backbone de visión de Meta publicado bajo su licencia canónica del 14 de agosto de 2025, y que la tarea es segmentación image-to-image con salida de máscara alfa.

La innovación técnica destacable de este artefacto no está en el entrenamiento, sino en la exportación: se ha verificado la paridad entre el ONNX y el checkpoint oficial de PyTorch con diferencia máxima absoluta de 1,69e-06, cero píxeles distintos en la máscara uint8 e IoU de 1,000. También se validó la consistencia con batch de 2 (diferencia 0,0) y la re-exportación a 224 y 512 píxeles (IoU 1,000 en ambos casos). A nivel de pipeline anfitrión, se reporta una diferencia media de alfa de 0,125 con IoU 0,99940 a 768x768, y de 0,045 con IoU 0,99988 a 1600x1200.

## Capacidades

- Segmentación de imágenes y eliminación de fondos: genera una máscara alfa de primer plano a partir de una imagen RGB.
- Procesamiento de productos, retratos y objetos genéricos, según la descripción del autor.
- Salida de recorte alfa listo para composición (foreground extraction).
- Inferencia local mediante ONNX Runtime en CPU, con soporte opcional de DirectML (no validado de forma independiente; revierte a CPU si falla).
- Entrada de resolución fija de 1024x1024 píxeles.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión descriptiva, audio ni generación de texto.

## Casos de uso

- Eliminación de fondos en fotografía de producto: el modelo recibe la imagen a 1024x1024 y devuelve una máscara alfa que se compone sobre un fondo neutro para catálogos de e-commerce, sin depender de servicios en la nube.
- Recorte de retratos para aplicaciones de edición fotográfica: integrado en PhotoCraft Companion como plugin nativo, permite separar al sujeto del fondo de forma local, preservando la privacidad del usuario.
- Procesamiento por lotes en escritorio: al ejecutarse vía ONNX Runtime en CPU (10-12 s por imagen de 1024 px en un CPU de 6 núcleos), encaja en flujos de trabajo offline donde no hay GPU disponible.
- Preprocesado para pipelines de visión por computador: la máscara alfa puede alimentar etapas posteriores de clasificación, detección o composición que requieran aislar el objeto de interés.
- Automatización de diseño gráfico: generación de recortes con transparencia para plantillas de marketing, banners o materiales promocionales a partir de fotos de producto.
- Integración en plugins de aplicaciones de escritorio con aceleración DirectML opcional: el artefacto está empaquetado como fichero único ONNX sin datos externos, lo que simplifica su distribución y carga en tiempo de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de texto ni de razonamiento. La model card sí incluye métricas de validación de la conversión:

| Metrica | Resultado |
|---|---|
| Diferencia maxima absoluta ONNX vs PyTorch (forward crudo) | 1,69e-06 |
| Pixeles distintos en mascara uint8 | 0 |
| IoU de mascara vs checkpoint oficial | 1,000 |
| Consistencia con batch de 2 | 0,0 |
| Re-exportacion a 224 px (IoU) | 1,000 |
| Re-exportacion a 512 px (IoU) | 1,000 |
| Paridad a 768x768 (diferencia media de alfa / IoU) | 0,125 / 0,99940 |
| Paridad a 1600x1200 (diferencia media de alfa / IoU) | 0,045 / 0,99988 |
| Tiempo de inferencia en CPU de 6 nucleos (1024 px) | ~10-12 s por imagen |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado (CPU). En GPU, el fichero fp32 de 455,6 MiB requiere al menos ~0,5 GB de memoria, más overhead del runtime.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) con al menos 1-2 GB de memoria libre debería poder cargar el modelo.
- Cabe en GPU de consumo: sí, por tamaño de fichero (menos de 0,5 GB), aunque el autor no reporta cifras de latencia en GPU.
- Opciones de despliegue: ONNX Runtime en CPU (modo validado), DirectML opcional (no validado de forma independiente, con fallback a CPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ~10-12 s por imagen de 1024 px en un CPU de escritorio de 6 núcleos. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| BEN3 ONNX (este artefacto) | Segmentación / eliminación de fondos | 1024x1024 RGB | DINOv3 License | Hugging Face (mohvfx/ben3-onnx) |
| BEN3 (original, PramaLLC) | Segmentación / eliminación de fondos | No disponible | MIT (sujeto a terceros) | Hugging Face (PramaLLC/BEN3) y GitHub |
| DINOv3 (Meta) | Backbone de visión auto-supervisado | No disponible | DINOv3 License | GitHub (facebookresearch/dinov3) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- La arquitectura, el número de parámetros y los datos de entrenamiento no están documentados en la model card.
- La licencia es la DINOv3 License, no MIT: el uso comercial está sujeto a los términos de dicha licencia, y la redistribución se aprueba "con condiciones" (C1-C5 implementadas según el autor).
- El modelo original BEN3 es MIT, pero está sujeto a los términos de licencias de terceros aplicables (DINOv3).
- Resolución de entrada fija de 1024x1024: no se documenta soporte para otras resoluciones en el artefacto publicado (la exportación a 512 px es solo documentación).
- DirectML no está validado de forma independiente y revierte a CPU en caso de fallo, lo que puede degradar la latencia de forma imprevisible.
- Latencia alta en CPU (~10-12 s por imagen), poco adecuada para aplicaciones interactivas en tiempo real sin GPU.
- No hay información sobre sesgos, riesgo de alucinación (no aplica a segmentación, pero sí posibles fallos de segmentación en objetos ambiguos) ni limitaciones idiomáticas.
- No se han publicado métricas de calidad de segmentación (mIoU, F1) sobre datasets de referencia; solo se valida la paridad con el checkpoint original.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-03, por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mohvfx/ben3-onnx
- Repositorio BEN3 original: https://github.com/PramaLLC/BEN3
- Modelo BEN3 en Hugging Face: https://huggingface.co/PramaLLC/BEN3
- DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Release del plugin: https://github.com/mohvfx/photocraft-ben3/releases/tag/v1.0.0
- Código fuente del plugin: https://github.com/mohvfx/photocraft-ben3
