# adambarbato/fukidashi-mask

## Resumen

Fukidashi Mask es un modelo de segmentación de imágenes especializado en globos de diálogo (speech bubbles) y sus colas de texto en páginas de manga y cómic. Lo desarrolla el usuario adambarbato como componente del proyecto Yatta, una herramienta de traducción de manga en preparación. El modelo no detecta globos por sí mismo: recibe un recorte ampliado alrededor de un bounding box de globo, una máscara binaria de ese box como canal adicional y predice una máscara binaria nítida que cubre el interior exacto del globo y su cola.

La arquitectura es una U-Net con encoder ConvNeXt-Tiny, exportada a ONNX (opset 17, 121,9 MB) con soporte de batch dinámico. El repositorio ocupa 0,3 GB e incluye además un checkpoint PyTorch saneado para fine-tuning. Es relevante para el preprocesado de pipelines de traducción automática de manga, donde separar globos adyacentes o superpuestos y respetar contornos irregulares (nubes, líneas rotas) es crítico para componer después el texto traducido sin artefactos.

El modelo se distribuye bajo licencia MIT y está pensado para emparejarse con los detectores de globos del mismo autor: `adambarbato/moji-detect-rfdetr` (Apache-2.0) o `adambarbato/moji-detect-deimv2` (no comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ConvNeXt-Tiny |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (exportación ONNX en FP32) |
| Idiomas soportados | no disponible (no aplica; entrada de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) y checkpoint PyTorch (`weights_only=True` seguro) |

Otros datos del repositorio: tamaño del repo 0,3 GB, fichero `model.onnx` de 121,9 MB, `config.json` con metadatos de arquitectura, padding de recorte, normalización y umbral de logits, y `SHA256SUMS` con sumas de verificación.

## Arquitectura y entrenamiento

El modelo sigue un esquema segmentador por prompt de caja: dado un bounding box de globo y la imagen, se recorta una ROI con padding configurable (por defecto `crop_pad_frac = 0.35`, mínimo `crop_min_pad_px = 36`), se redimensiona a la entrada del modelo, se normaliza con media y desviación estándar definidas en `config.json` y se concatena un cuarto canal con la máscara binaria del box objetivo escalada al espacio de entrada. La red es una U-Net con ConvNeXt-Tiny como encoder y devuelve logits por píxel; la máscara binaria se obtiene aplicando un umbral de logit (`logit_threshold` en `config.json`) tras reescalar bilinealmente al tamaño del recorte.

No se dispone de información sobre el número de imágenes o páginas de entrenamiento, la composición del dataset ni si hubo técnicas como RLHF o DPO; nada de eso aplica a un modelo de segmentación. La card indica que se entrenó específicamente para el proyecto Yatta y destaca como innovación de diseño el condicionamiento por caja para separar globos adyacentes o solapados y trazar contornos irregulares (nubes, formas rotas, colas de diálogo).

## Capacidades

- Segmentación binaria de globos de diálogo con precisión de píxel sobre el interior del globo y su cola.
- Separación de globos adyacentes o parcialmente solapados gracias al condicionamiento por bounding box.
- Manejo de contornos irregulares: nubes, bordes dentados y trazados discontinuos.
- Funcionamiento en manga monocromo, manga a color y globos coloreados (los ejemplos de la card cubren los tres casos).
- Inferencia por lotes con batch dinámico en ONNX Runtime, con proveedores CUDA y CPU.
- Integración con detectores de bounding boxes del mismo autor (`adambarbato/moji-detect-rfdetr` y `adambarbato/moji-detect-deimv2`).
- Checkpoint PyTorch disponible para reentrenamiento o ajuste fino.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingües: es un modelo puramente visual.

## Casos de uso

- Pipeline de traducción de manga: tras detectar los globos con `moji-detect-rfdetr`, Fukidashi Mask genera máscaras exactas de cada globo para borrar el texto original (inpainting) y componer la traducción sin contaminar las viñetas vecinas.
- Limpieza y reconstrucción de páginas escaneadas: las máscaras permiten aislar el fondo del globo para rellenarlo con un color liso o textura antes de sobreescribir el texto traducido.
- OCR selectivo: aplicar OCR únicamente a los píxeles marcados por la máscara evita falsos positivos de texto que aparece en cartelas, onomatopeyas o fondos con tramas.
- Separación de globos en páginas con diálogos encadenados: el condicionamiento por box resuelve casos en los que dos globos comparten borde o se solapan parcialmente.
- Etiquetado automático de datasets para modelos de manga: las máscaras generadas sirven como pseudoetiquetas para entrenar modelos de segmentación o inpainting de mayor tamaño.
- Lectura accesible de cómics: la máscara delimita las regiones de texto verbatim para extraer y ordenar diálogos en herramientas de lectura asistida o audiolibros de manga.
- Aplicaciones de edición creativa: recolorear globos, sustituir diálogos en fan translation y generar versiones localizadas manteniendo el estilo de contorno original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El fichero ONNX ocupa 121,9 MB en FP32; la VRAM necesaria para inferencia es baja (unos cientos de MB para el modelo y los tensores intermedios con batch pequeño), aunque no se han publicado mediciones exactas.
- Funciona tanto en GPU con CUDA (proveedor `CUDAExecutionProvider` de ONNX Runtime) como en CPU (`CPUExecutionProvider`).
- Cabe sin problema en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090; también es viable en CPU para procesado por lotes de páginas.
- Despliegue soportado: ONNX Runtime (GPU o CPU), con `onnxruntime-gpu` instalado vía pip; también se puede usar el checkpoint PyTorch para entornos PyTorch.
- Ejecuta con batch dinámico: se pueden pasar varios recortes en una sola llamada al `InferenceSession`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas ni modelos alternativos de segmentación de globos de manga con prompt de caja en la información disponible. Los únicos modelos relacionados son los detectores del mismo autor:

| Modelo | Tarea | Licencia | Relación |
|---|---|---|---|
| fukidashi-mask | Segmentación de globos y colas | MIT | Modelo analizado |
| moji-detect-rfdetr | Detección de bounding boxes de globos | Apache-2.0 | Detector compatible, comercial |
| moji-detect-deimv2 | Detección de bounding boxes de globos | No comercial | Detector compatible |

## Limitaciones y advertencias

- El modelo requiere bounding boxes previos; no detecta globos por sí mismo y falla si el box de entrada es incorrecto.
- La card no documenta composición del dataset de entrenamiento, por lo que no se puede descartar sesgo hacia estilos concretos de dibujo o editoriales.
- Riesgo de alucinación de bordes en globos con tramas densas, texto muy pegado al borde o contornos muy finos; no se han publicado métricas de IoU o Dice para cuantificarlo.
- Limitaciones específicas de manga: no hay información sobre su comportamiento con manhua, manhwa, webtoons verticales o cómics occidentales.
- La licencia MIT permite uso comercial, pero la card recomienda emparejar con `moji-detect-rfdetr` (Apache-2.0) si se quiere evitar la restricción no comercial de `moji-detect-deimv2`.
- El pipeline asume preprocesado concreto (media, desviación estándar, padding y umbral definidos en `config.json`); cambios manuales en esos valores degradan la máscara.
- La card está recortada en el apartado de PyTorch, por lo que no se dispone del procedimiento completo de fine-tuning con el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adambarbato/fukidashi-mask
- Detector comercial: https://huggingface.co/adambarbato/moji-detect-rfdetr
- Detector no comercial: https://huggingface.co/adambarbato/moji-detect-deimv2
- Ejemplos citados en la card (Pixiv): https://www.pixiv.net/en/artworks/147414319
- Ejemplos citados en la card (Pixiv): https://www.pixiv.net/en/artworks/145660964
- Ejemplos citados en la card (Pixiv): https://www.pixiv.net/en/artworks/148058598
