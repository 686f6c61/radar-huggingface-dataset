# mobilint/maxxvit_rmlp_nano_rw_256_sw_in1k

## Resumen

`maxxvit_rmlp_nano_rw_256_sw_in1k` es una exportación en formato MXQ (v7) del conocido modelo de clasificación de imágenes MaxViT en su variante nano, originalmente publicado por el proyecto `timm` (PyTorch Image Models) de Hugging Face y reempaquetado por Mobilint para su plataforma de aceleración NPU Aries-RB. El modelo resuelve la tarea de clasificación de imágenes sobre las 1.000 clases de ImageNet-1k, y su relevancia radica en que permite ejecutar un backbone híbrido convolucional-transformer de forma eficiente sobre hardware de borde especializado.

La arquitectura corresponde a MaxViT (Multi-Axis Vision Transformer) con el bloque de mezcla de tokens RMLP (Residual MLP) y configuración "nano" a resolución de entrada 256x256, con atención de ventana de desplazamiento ("sw", shifted window). El checkpoint original de `timm` está bajo licencia Apache-2.0 y se entrenó sobre ImageNet-1k. El artefacto publicado por Mobilint pesa aproximadamente 37,9 MB y reporta una precisión top-1 de 0,82904 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,83 % respecto al modelo de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MaxViT (Multi-Axis Vision Transformer) con bloque RMLP, ventana desplazada, resolución 256x256 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 256x256) |
| Tipos de cuantización | no disponible (formato MXQ v7 propietario de Mobilint) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQ v7 (exportación para Aries-RB); el checkpoint original de timm está en safetensors/PyTorch |

## Arquitectura y entrenamiento

MaxViT es un backbone híbrido que combina bloques convolucionales y bloques de atención de múltiples ejes (atención de ventana local y atención de cuadrícula global). La variante "nano" reduce el número de canales y bloques respecto a configuraciones mayores, y el sufijo "rmlp" indica el uso de bloques de mezcla de tokens basados en MLP residual en lugar de MLP estándar. La configuración "256_sw" corresponde a una resolución de entrada de 256x256 píxeles con atención de ventana desplazada.

El checkpoint original fue entrenado por el equipo de `timm` sobre el conjunto de datos ImageNet-1k (1.000 clases). El artefacto publicado por Mobilint es una reexportación a MXQ v7 generada por su pipeline de release check 1.5.1 (run `20261205T111608Z-7f09e160`, toolchain `2ce0bc8a4676`), que admite los modos de ejecución `single`, `multi`, `global4` y `global8` sobre la NPU Aries-RB. No se dispone de información detallada sobre el esquema de entrenamiento (número de épocas, aumento de datos, uso de destilación o regularización) en la información proporcionada.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre hardware NPU Aries-RB mediante el formato MXQ v7 propietario de Mobilint.
- Ejecución en cuatro modos de core declarados: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas ni capacidades multilingües (es un modelo exclusivamente de visión).
- No dispone de tool calling, function calling, soporte de agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo puede desplegarse sobre la NPU Aries-RB de Mobilint para etiquetar imágenes en tiempo real en cámaras o sensores industriales, aprovechando el formato MXQ optimizado para ese acelerador.
- Filtrado y moderación de contenido visual: al clasificar imágenes en 1.000 categorías con una precisión top-1 de ~0,829, puede usarse como primera etapa de un pipeline de moderación para descartar o priorizar contenido antes de un modelo más costoso.
- Indexación y etiquetado automático de catálogos: en comercio electrónico o gestión de activos digitales, el modelo puede asignar etiquetas de categoría a imágenes de producto de forma masiva.
- Preprocesamiento para sistemas de visión más complejos: como backbone congelado o extractor de características en pipelines de detección, segmentación o búsqueda visual por similitud.
- Clasificación de imágenes en entornos con recursos limitados: su tamaño reducido (~37,9 MB en MXQ) y su naturaleza nano lo hacen adecuado para dispositivos con poca memoria y sin GPU dedicada.
- Monitorización de procesos industriales: clasificación de imágenes de inspección visual en líneas de producción donde se requiere baja latencia y despliegue en hardware empotrado.
- Benchmarking y validación de toolchains: el modelo sirve como referencia para verificar la corrección de compiladores y runtimes de NPU, dado que el release check reporta métricas reproducibles sobre ImageNet.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,82904 | 50.000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-7f09e160` |
| ImageNet-1k | Retención top-1 | 99,83 % | 50.000 muestras | Respecto al modelo de referencia |
| — | Top-5 accuracy | no disponible | — | — |

No se han publicado resultados de benchmarks adicionales (por ejemplo, en otros conjuntos o tareas downstream) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ pesa 37.946.556 bytes (~36,2 MiB), por lo que el uso de memoria en el acelerador es reducido.
- GPU recomendadas: no aplica directamente; el artefacto está orientado a la NPU Aries-RB de Mobilint. El checkpoint original de `timm` puede ejecutarse en GPU convencionales (A100, H100, RTX 4090, etc.) mediante PyTorch, aunque no se proporcionan cifras de rendimiento.
- Compatibilidad con GPU de consumo: el checkpoint original de `timm` es lo suficientemente pequeño para caber en cualquier GPU de consumo moderna; no se dispone de cifras concretas de VRAM.
- Opciones de despliegue: runtime de Mobilint para Aries-RB (formato MXQ v7); el checkpoint original de `timm` puede desplegarse con PyTorch, ONNX Runtime o TensorRT, aunque no se documentan en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| maxxvit_rmlp_nano_rw_256_sw_in1k (este) | MaxViT nano + RMLP | no disponible | 256x256 | 0,82904 | Apache-2.0 | MXQ v7 en HF (mobilint); original en timm |
| Otras variantes MaxViT de timm (p. ej. tiny, small, base) | MaxViT | no disponible | 224/256/512 | no disponible en esta ficha | Apache-2.0 | Hugging Face / timm |
| ConvNeXt nano / tiny | CNN moderno | no disponible | 224 | no disponible en esta ficha | Apache-2.0 (timm) | Hugging Face / timm |
| ViT small / base (timm) | Vision Transformer | no disponible | 224 | no disponible en esta ficha | Apache-2.0 (timm) | Hugging Face / timm |

No se dispone de datos comparativos detallados (parámetros, precisión, latencia) de los modelos alternativos en la información proporcionada; la comparativa se limita a la categoría y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre ImageNet-1k, hereda los sesgos de ese conjunto (representación desigual de categorías, sesgos geográficos y culturales en las clases). No se documentan análisis de sesgo específicos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar una clase incorrecta con alta confianza en imágenes fuera de distribución o ambiguas.
- Limitaciones de contexto o idioma: no es un modelo lingüístico; no procesa texto ni idiomas. La entrada está restringida a imágenes de 256x256 píxeles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y sin garantías. El checkpoint original de `timm` declara Apache-2.0; el artefacto MXQ se publica bajo la misma licencia. No se registraron términos específicos del dataset ImageNet-1k en el onboarding, lo que conviene verificar antes de un uso comercial a gran escala.
- Caveats para producción: el formato MXQ v7 es propietario de Mobilint y requiere su runtime y hardware Aries-RB; no es portable a otros aceleradores sin reconversión. El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que su madurez y soporte comunitario son limitados. La fecha de creación del repositorio (2026-12-15) y el tamaño de 0.0 GB reportado en la API de Hugging Face deben interpretarse con cautela.

## Enlaces

- Hugging Face (artefacto Mobilint): https://huggingface.co/mobilint/maxxvit_rmlp_nano_rw_256_sw_in1k
- Checkpoint original en timm: https://huggingface.co/timm/maxxvit_rmlp_nano_rw_256.sw_in1k
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el repositorio mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxxvit_rmlp_nano_rw_256_sw_in1k
