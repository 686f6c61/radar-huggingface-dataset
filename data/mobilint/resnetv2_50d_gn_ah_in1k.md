# mobilint/resnetv2_50d_gn_ah_in1k

## Resumen

`mobilint/resnetv2_50d_gn_ah_in1k` es una conversión a formato MXQ del conocido clasificador de imágenes ResNetV2-50d con Group Normalization y pesos preentrenados en ImageNet-1k, originalmente publicado por el proyecto `timm` (huggingface/pytorch-image-models). El modelo lo redistribuye Mobilint dentro de su ecosistema de despliegue para aceleradores propietarios Aries-RB, empaquetando los pesos en el formato MXQv7 que consume su toolchain de compilación.

Se trata de una red convolucional clásica de aproximadamente 25 millones de parámetros, sin capacidades generativas ni de lenguaje: su única tarea es la clasificación de imágenes en las 1000 clases de ImageNet. Su relevancia actual es acotada y muy específica: sirve como referencia de precisión (80,688 % top-1 en ImageNet val) y como artefacto listo para desplegar en hardware Mobilint, no como modelo de propósito general.

La ficha describe tanto el artefacto MXQ redistribuido como el modelo base de `timm` del que deriva, ya que la información pública disponible se centra en el segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNetV2-50d con Group Normalization (pre-activación, cuello de botella) |
| Parametros totales | No disponible en la información proporcionada (del orden de 25 M en la variante `timm` equivalente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en formato MXQv7 compilado para Aries-RB |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (código `timm` Apache-2.0; la model card del checkpoint declara `apache-2.0`) |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`, 76 772 308 bytes, SHA-256 `0705ca3a…c4169cfca`); el upstream `timm` usa safetensors/PyTorch |

## Arquitectura y entrenamiento

La arquitectura es una ResNetV2 de 50 capas en su variante "d" (deep, con tres bloques por etapa) que sustituye Batch Normalization por Group Normalization, lo que la hace menos sensible al tamaño de batch y más estable en entrenamiento. El sufijo `ah_in1k` indica que los pesos proceden del entrenamiento de `timm` con aumento de datos agresivo (AugMix/Repeated Augmentation) sobre ImageNet-1k, con resolución de entrada típica de 224×224 píxeles.

El artefacto de Mobilint no reentrena el modelo: toma el checkpoint de `timm` (commit `f83e4c78…`), lo compila con su toolchain (`2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-739cfa6d`) y lo empaqueta en MXQv7 con modos de ejecución soportados `single`, `multi`, `global4` y `global8`. No hay información sobre cuantización aplicada, calibración ni pérdida de precisión por modo.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de características visuales (embeddings de capas intermedias) si se usa el backbone de `timm`.
- Ejecución en aceleradores Mobilint Aries-RB mediante los modos `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión-lenguaje, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el artefacto MXQ está compilado para Aries-RB, por lo que se puede desplegar directamente sin conversión adicional y obtener la precisión de referencia del 80,688 % top-1.
- Etiquetado automático de datasets visuales: usar el modelo como preetiquetador para ImageNet-like o para filtrar imágenes por clase antes de un entrenamiento posterior.
- Extracción de embeddings para búsqueda visual: emplear las características de la penúltima capa como vector de representación para indexar y recuperar imágenes similares.
- Clasificación de bajo consumo en el borde: al ser una CNN de ~25 M de parámetros, cabe en dispositivos con recursos limitados y ofrece latencia baja frente a modelos basados en transformers.
- Baseline de evaluación de precisión en pipelines de compilación: el release check reporta `top1_accuracy` y `retention_percent` (98,45 %), útil para validar que una nueva versión del toolchain no degrada el modelo.
- Detección de regresiones en cuantización: comparar la precisión del artefacto MXQ frente al checkpoint `timm` original en el conjunto de validación de ImageNet (50 000 muestras).
- Filtrado previo en pipelines de visión más complejos: descartar o priorizar imágenes por clase antes de pasarlas a un modelo mayor (detección, segmentación o VLM).

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,80688 (80,688 %) | val, 50 000 muestras |
| ImageNet-1k | Retención top-1 | 98,45 % | respecto al checkpoint original |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para una ResNetV2-50 de ~25 M de parámetros en fp32 se sitúa en torno a 100-200 MB de pesos más activaciones, pero no hay dato confirmado para el artefacto MXQ.
- GPU recomendadas: no disponible; el artefacto está orientado a aceleradores Mobilint Aries-RB, no a GPU convencionales.
- Compatibilidad con GPU de consumo: el checkpoint `timm` original sí se ejecuta en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) vía PyTorch; el MXQv7 no está pensado para ese entorno.
- Opciones de despliegue: toolchain de Mobilint para Aries-RB (modos `single`, `multi`, `global4`, `global8`); para el modelo base, PyTorch/`timm`, exportación a ONNX y, con conversión adicional, TensorRT u ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnetv2_50d_gn_ah_in1k (MXQ) | No disponible (~25 M en `timm`) | No aplica | 80,688 % (reportado) | Apache-2.0 | Hugging Face, hardware Aries-RB |
| timm/resnetv2_50d_gn.ah_in1k | ~25 M | No aplica | No disponible en esta ficha | Apache-2.0 | Hugging Face, PyTorch |
| ResNet-50 (torchvision) | ~25,6 M | No aplica | ~76,1 % | BSD-3-Clause | torchvision |
| ConvNeXt-Tiny | ~28 M | No aplica | ~82,1 % | MIT | Hugging Face, `timm` |

Los valores de ResNet-50 y ConvNeXt-Tiny son referencias de la literatura y no provienen de la información proporcionada; se incluyen solo como orientación comparativa. No hay datos de benchmarks del artefacto MXQ frente a estas alternativas más allá del top-1 reportado.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no admite texto, audio ni tareas generativas.
- El artefacto MXQv7 está compilado para aceleradores Mobilint Aries-RB; no es portable a GPU o CPU sin el toolchain propietario.
- No se documenta el esquema de cuantización ni la pérdida de precisión por modo de ejecución (`single`, `multi`, `global4`, `global8`).
- La retención del 98,45 % implica una degradación de aproximadamente 1,55 puntos porcentuales respecto al checkpoint original.
- Entrenado solo en ImageNet-1k: sesgos y limitaciones de dominio de las 1000 clases de ImageNet; riesgo de mala generalización fuera de esa distribución.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de dominio.
- Licencia Apache-2.0 en el código `timm` y en la model card del checkpoint; no se registraron términos específicos del dataset ImageNet-1k en el onboarding, por lo que conviene revisar las condiciones de uso de ImageNet para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción ni mantenimiento comunitario.
- No hay información sobre el proceso de compilación, versiones del toolchain compatibles ni soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnetv2_50d_gn_ah_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/resnetv2_50d_gn.ah_in1k/blob/f83e4c784f17a7bd53a25a8a64e72893698e459f/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnetv2_50d_gn_ah_in1k
