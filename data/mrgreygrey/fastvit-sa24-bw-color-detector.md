# MrGreyGrey/fastvit-sa24-bw-color-detector

## Resumen

FastViT-SA24 Black & White vs. Color Image Detector es un modelo de clasificación binaria de imágenes desarrollado por el usuario MrGreyGrey, construido mediante fine-tuning de la arquitectura FastViT-SA24 de Apple (`apple/fastvit_sa24`). Su tarea es distinguir fotografías en blanco y negro (monocromo) de fotografías en color, incluyendo casos complejos como tonos sepia, virados fríos o cálidos, imágenes duotono y fotografías en color con saturación extremadamente baja donde los heurísticos clásicos basados en píxeles (`R == G == B` o umbrales de saturación HSV) fallan.

El modelo opera a resolución 512×512 en RGB, tiene 20,59 millones de parámetros y se distribuye en formatos SafeTensors con configuración `timm`, checkpoint PyTorch (`.pth`) y paquete Core ML optimizado para Apple Neural Engine. Está pensado para flujos de trabajo fotográficos como culling, ordenación y clasificación automática de archivos.

Su relevancia radica en que resuelve un problema real de producción —la clasificación fiable de fotografías con gradación compleja— con una arquitectura híbrida eficiente y despliegue ligero en Apple Silicon y GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastViT-SA24 (Vision Transformer híbrido con bloques RepMixer y re-parameterización estructural) |
| Parametros totales | 20.589.890 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada de imagen 512×512 RGB) |
| Tipos de cuantizacion | FP32 (checkpoint PyTorch), SafeTensors FP32, Core ML FP16 |
| Idiomas soportados | No aplica (clasificación de imágenes; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors, PyTorch `.pth`, Core ML `.mlpackage` |

## Arquitectura y entrenamiento

El modelo se basa en `fastvit_sa24`, una arquitectura híbrida de Apple que combina bloques de atención con bloques `RepMixer` (convolucionales con re-parameterización estructural), lo que permite fusionar ramas en inferencia para reducir latencia en CPU/GPU. La entrada es una imagen RGB de 512×512 con normalización ImageNet y recorte central del 90 % con interpolación bicúbica.

El fine-tuning se realizó sobre un dataset privado balanceado de 138.563 fotografías de alta resolución (133.563 de entrenamiento y 5.000 de validación), diseñado explícitamente para evitar atajos triviales: se emparejaron presets de Lightroom con múltiples pipelines de códec (`OpenCV`, `PIL 4:4:4`, `PIL 4:2:0`) para que la red no aprendiera a depender de matrices de cuantización JPEG ni de umbrales uniformes de saturación. El entrenamiento partió de los pesos oficiales de ImageNet-1K de `fastvit_sa24`, con `AdamW` (`lr=4e-5`, warmup lineal y decaimiento coseno), `CrossEntropyLoss` con `label_smoothing=0.03` y momentum de `BatchNorm2d` estabilizado en `0.02`.

## Capacidades

- Clasificación binaria de imágenes: `bw` (clase 0) frente a `color` (clase 1).
- Detección robusta de blanco y negro puro digital (R=G=B) con distintas fórmulas de mezcla de canales (Rec.601, Rec.709, luminancia LAB, simulaciones de filtros de color).
- Reconocimiento de blanco y negro con virados cálidos, sepia clásico, cianotipia, selenium y duotono.
- Reconocimiento de imágenes en color con gradación cálida o fría, bajo contraste, negros levantados y altas luces comprimidas.
- Manejo de casos límite: retratos estilo Dragan, tonos editoriales apagados, iluminación mixta o escenas oscuras con cromaticidad sutil.
- Tolerancia a grano de película y texturas de alto ISO en monocromo.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de imagen puro).
- Inferencia optimizada mediante fusión de ramas RepMixer (`reparameterize_model`) y exportación a Core ML con normalización ImageNet y Softmax embebidos para Apple Neural Engine.

## Casos de uso

- Culling fotográfico automático: el modelo clasifica lotes de miles de imágenes para separar archivos en blanco y negro de los de color antes de la selección en Lightroom o Capture One, evitando falsos positivos en fotos con virados o desaturaciones extremas.
- Ordenación y etiquetado de archivos: integración en pipelines de gestión documental o DAM (Digital Asset Management) para etiquetar automáticamente fotografías históricas, de archivo o de stock como monocromas o en color.
- Detección de gradación en producción editorial: verificación de que una serie fotográfica mantiene coherencia cromática (por ejemplo, confirmar que un reportaje entregado como "blanco y negro" no contiene imágenes en color despistadas).
- Filtrado previo a pipelines de restauración: decidir si una imagen debe pasar por un modelo de colorización (si es B&W) o por un modelo de mejora de color (si ya es color), evitando aplicar el pipeline incorrecto.
- Automatización en aplicaciones de escaneo y digitalización: clasificar fotografías escaneadas de álbumes familiares o archivos históricos para separar material monocromo del color sin intervención manual.
- Integración en apps de fotografía para Apple Silicon: despliegue del paquete Core ML en aplicaciones macOS/iOS que aprovechan el Apple Neural Engine para clasificar imágenes en el dispositivo con baja latencia y sin conexión.
- Control de calidad en imprenta o laboratorio: verificar que las pruebas de impresión o los negativos digitalizados cumplen la especificación de monocromía antes de tirada.

## Benchmarks y rendimiento

| Conjunto de evaluación | Split / tamano | Precision (`bw`) | Precision (`color`) | Precision global | Notas |
|---|---|---|---|---|---|
| Validación interna | 5.000 imágenes (2.500 / 2.500) | 100,00 % | 100,00 % | 100,00 % | Incluye sepia, tonos fríos/cálidos, bajo contraste y gradación estilo Dragan |
| `maderix/flickr_bw_rgb` | Benchmark público | 100,00 % | 100,00 % | 100,00 % | Cero errores en todo el dataset público |

El autor advierte que datasets auto-raspados como `BnW-vs-Colored-10K` contienen ruido significativo en las etiquetas (sepia o B&W virado etiquetado como color, fotos de color desvaídas etiquetadas como color), por lo que las métricas automáticas sobre ellos resultan engañosas; la inspección manual cualitativa confirma separación correcta en imágenes ambiguas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en FP32 para el modelo (20,6 M de parámetros) más el tensor de entrada 512×512; en FP16 el peso ronda los 41 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050 en adelante); en entornos de servidor, A100, H100 o L4 son sobredimensionadas pero válidas para lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna; también en Apple Silicon vía MPS o Core ML con Apple Neural Engine.
- Opciones de despliegue: `timm` con `hf-hub` (recomendado), checkpoint `.pth` con PyTorch, Core ML `.mlpackage` para macOS/iOS, exportación a ONNX no documentada pero viable desde `timm`.
- Latencia y throughput: no disponibles en la información proporcionada; el autor menciona que la fusión de ramas RepMixer acelera la inferencia en CPU/GPU, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MrGreyGrey/fastvit-sa24-bw-color-detector | 20,59 M | Imagen 512×512 RGB | 100 % en validación interna y `maderix/flickr_bw_rgb` | Apache 2.0 | Hugging Face, Core ML |
| `apple/fastvit_sa24` (base) | ~20,6 M | Imagen 256×256 (ImageNet) | Clasificación ImageNet-1K, no específica de B&W/color | Apache 2.0 (según repositorio de Apple) | Hugging Face / GitHub de Apple |
| Heurísticos de saturación (HSV / `R==G==B`) | No aplica | No aplica | Falla en sepia, virados y color desaturado | No aplica | Implementación propia |
| Clasificadores binarios genéricos (p. ej. ResNet-50 fine-tuneado) | ~25 M | 224×224 típico | No disponible para esta tarea concreta | Variable | Requiere entrenamiento propio |

No se han identificado en la información disponible otros modelos públicos especializados en detección B&W vs. color con los que comparar directamente.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset de entrenamiento es privado y no se documenta su composición demográfica ni geográfica; el rendimiento en fotografías de dominios muy distintos (científicas, médicas, satelitales, renders 3D) no está evaluado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en imágenes ambiguas (por ejemplo, color extremadamente desaturado o B&W con tinte muy sutil) sin métricas públicas que cuantifiquen la tasa de error en esos casos.
- Limitaciones de contexto o idioma: no procesa texto; la entrada está fijada a 512×512 RGB con recorte central del 90 %, por lo que imágenes con relaciones de aspecto extremas pueden perder información relevante en los bordes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; el modelo base `apple/fastvit_sa24` también se distribuye bajo Apache 2.0 según la información disponible, pero conviene verificar la licencia exacta del repositorio de Apple antes de uso comercial.
- Caveats para producción: las métricas del 100 % proceden de validación interna y de un dataset público concreto; no hay evaluación independiente en conjuntos externos diversos. El autor advierte explícitamente sobre el ruido de etiquetas en datasets públicos como `BnW-vs-Colored-10K`, lo que dificulta la comparación objetiva con otras soluciones. El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrGreyGrey/fastvit-sa24-bw-color-detector
- Modelo base: https://huggingface.co/apple/fastvit_sa24
- Dataset público de evaluación: https://huggingface.co/datasets/maderix/flickr_bw_rgb
- Repositorio de FastViT (Apple): no disponible en la información proporcionada
- Paper de FastViT: no disponible en la información proporcionada
- Demo o Space: no disponible en la información proporcionada
