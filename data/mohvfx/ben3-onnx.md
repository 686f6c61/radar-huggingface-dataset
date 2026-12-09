# mohvfx/ben3-onnx

## Resumen

BEN3 ONNX es una conversión a formato ONNX del modelo de segmentación BEN3, orientado específicamente a la eliminación de fondos (background removal) de imágenes en local. Lo publica el usuario mohvfx como artefacto para el plugin `ai.photocraft.plugins.ben3_remove_bg` de la aplicación PhotoCraft Companion, dentro de su módulo `native_ai`. No es un modelo de lenguaje: es un modelo de imagen a imagen que recibe una imagen RGB y devuelve una máscara alfa de primer plano.

El modelo subyacente, BEN3, está desarrollado por PramaLLC y se distribuye bajo licencia MIT en su repositorio original. Esta versión ONNX incorpora componentes derivados de DINOv3 de Meta, lo que impone la licencia DINOv3 sobre el artefacto redistribuido. El binario ocupa 455,6 MiB en fp32 y opera con entradas fijas de 1024x1024 píxeles.

Su relevancia es acotada: se trata de un artefacto de despliegue concreto para una aplicación de escritorio, no de un modelo de propósito general. Resulta útil para quien necesite ejecutar segmentación de fondos de alta resolución en CPU mediante ONNX Runtime sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación basado en DINOv3, según atribución del autor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 1024x1024) |
| Tipos de cuantizacion | fp32 (único formato publicado) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | DINOv3 License (license_name: dinov3); modelo base BEN3 bajo MIT |
| Formato de pesos | ONNX (IR 8, opset 17, fp32, archivo único sin datos externos) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su atribución a DINOv3 y su naturaleza de segmentación imagen a imagen. La model card describe la tarea como `segmentation` con tipo `image-to-image`, con una entrada `image` de forma `[batch, 3, 1024, 1024]` en float32 normalizada a 0..1 y una salida `mask` de forma `[batch, 1, 1024, 1024]` en float32 representando el canal alfa.

No se proporcionan datos sobre el conjunto de entrenamiento, número de tokens o imágenes, composición del dataset ni procesos de ajuste (RLHF, DPO u otros). La conversión a ONNX se validó contra el checkpoint oficial de PyTorch: la diferencia absoluta máxima en forward crudo es de 1,69e-06, con cero píxeles distintos en la máscara uint8 e IoU de 1,000. También se verificó consistencia en lotes de tamaño 2 y paridad en el pipeline del host (IoU 0,99940 a 768x768 y 0,99988 a 1600x1200).

## Capacidades

- Eliminación de fondos de imágenes: genera una máscara alfa de primer plano a partir de una imagen RGB.
- Segmentación de productos, retratos y objetos, según describe el autor.
- Salida de recorte alfa (alpha cutout) lista para composición.
- Procesamiento por lotes (batch) en una sola pasada.
- Inferencia local mediante ONNX Runtime en CPU, con soporte opcional de DirectML.
- Entrada de alta resolución fija de 1024x1024 píxeles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Eliminación de fondos en fotografía de producto: el modelo recibe la imagen a 1024x1024 y devuelve una máscara alfa que permite aislar el producto para catálogos de comercio electrónico, aprovechando la paridad validada con el checkpoint original.
- Retoque de retratos en aplicaciones de escritorio: integrado en el plugin de PhotoCraft, permite separar al sujeto del fondo de forma local sin enviar imágenes a servidores externos, lo que resulta adecuado por privacidad.
- Automatización de pipelines de diseño gráfico: la salida alfa puede alimentar herramientas de composición que necesiten recortes limpios de objetos para maquetas o materiales promocionales.
- Procesamiento por lotes de imágenes en CPU: con un rendimiento de aproximadamente 10-12 segundos por imagen de 1024 px en una CPU de 6 núcleos, es viable para colas de trabajo no interactivas en equipos sin GPU.
- Preprocesado para otros modelos de visión: la máscara generada puede usarse para aislar regiones de interés antes de pasarlas a clasificadores o detectores posteriores.
- Herramientas de edición offline: al ejecutarse mediante ONNX Runtime sin dependencias de red, encaja en aplicaciones de escritorio que deban funcionar sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de validación de la conversión a ONNX:

| Metrica | Valor |
|---|---|
| Diferencia absoluta maxima (ONNX vs PyTorch, forward crudo) | 1,69e-06 |
| Pixeles distintos en mascara uint8 | 0 |
| IoU de mascara | 1,000 |
| Consistencia en lote de 2 | 0,0 |
| IoU en reexportacion a 224 y 512 | 1,000 |
| Paridad de pipeline a 768x768 (dif. media alfa / IoU) | 0,125 / 0,99940 |
| Paridad de pipeline a 1600x1200 (dif. media alfa / IoU) | 0,045 / 0,99988 |
| Tiempo de inferencia en CPU (6 nucleos, 1024 px) | ~10-12 s por imagen |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el binario fp32 ocupa 455,6 MiB, por lo que en GPU requeriría al menos ese espacio más memoria de activaciones para entradas de 1024x1024.
- GPU recomendadas: no especificadas. El autor menciona DirectML como opción no validada independientemente, con retroceso a CPU en caso de fallo.
- CPU: validado en CPU de escritorio de 6 núcleos con un rendimiento de 10-12 segundos por imagen de 1024 px.
- Cabe en GPU de consumo: probablemente sí por tamaño del binario, aunque no hay validación publicada al respecto.
- Opciones de despliegue: ONNX Runtime (CPU; DirectML opcional). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 10-12 s por imagen en la CPU de referencia; sin datos de GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de segmentación o eliminación de fondos (como REMBG, U2Net, SAM u otros), ni datos de rendimiento que permitan establecer una comparación fundamentada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en segmentación y eliminación de fondos; no es un modelo de lenguaje ni de propósito general.
- Entrada fija de 1024x1024 píxeles; la exportación a 512 px está documentada pero no validada.
- DirectML no ha sido validado de forma independiente y recurre a CPU en caso de fallo.
- Rendimiento en CPU limitado: 10-12 segundos por imagen de 1024 px, poco adecuado para flujos interactivos en tiempo real.
- Licencia DINOv3: el artefacto redistribuido está sujeto a la licencia de DINOv3 de Meta, con condiciones de redistribución aprobadas (C1-C5) que deben respetarse; conviene revisar los términos antes de uso comercial.
- El modelo base BEN3 es MIT, pero la combinación con componentes DINOv3 impone restricciones adicionales.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas al no tratarse de un modelo de texto.
- El repositorio de Hugging Face se declara como única fuente autorizada del binario; no se distribuyen binarios vía GitHub Releases.
- Escaso historial de uso (29 descargas, 1 like) y ausencia de pipeline declarado, lo que limita la confianza en su madurez para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohvfx/ben3-onnx
- Repositorio BEN3 (PramaLLC): https://github.com/PramaLLC/BEN3
- Modelo BEN3 en Hugging Face: https://huggingface.co/PramaLLC/BEN3
- DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Código del plugin: https://github.com/mohvfx/photocraft-ben3
- Release del plugin v1.0.0: https://github.com/mohvfx/photocraft-ben3/releases/tag/v1.0.0
