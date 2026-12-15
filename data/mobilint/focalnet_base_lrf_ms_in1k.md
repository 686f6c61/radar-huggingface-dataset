# mobilint/focalnet_base_lrf_ms_in1k

## Resumen

`focalnet_base_lrf_ms_in1k` es una conversión al formato MXQ del modelo FocalNet-Base (variante LRF, Large Receptive Field) entrenado sobre ImageNet-1k, publicada por Mobilint dentro de su catálogo `mblt-model-arxiv`. No es un modelo de lenguaje, sino un clasificador de imágenes de propósito general que hereda la arquitectura FocalNet del repositorio `pytorch-image-models` (timm). El repositorio contiene únicamente los pesos en formato MXQ (unos 103 MB) y los metadatos de la verificación de release, sin código de inferencia ni model card extendida más allá del README.

Su relevancia es acotada: sirve como referencia de precisión y como artefacto listo para desplegar en el runtime de Mobilint (modos `single`, `multi`, `global4` y `global8`), con una precisión top-1 declarada de 0,83858 sobre las 50 000 imágenes de validación de ImageNet. Es útil para quien necesite un backbone de clasificación con campo receptivo amplio y licencia permisiva, pero no aporta información sobre entrenamiento, datos de preprocesado ni hiperparámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FocalNet (Focal Modulation Network), variante Base con LRF (Large Receptive Field) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no aplica (entrada de imagen, salida de etiquetas de clase) |
| Licencia | MIT (segun la model card del checkpoint); el codigo de timm es Apache-2.0 |
| Formato de pesos | MXQv7 (103 144 082 bytes, SHA-256 `7deafa76908c5bbb6cddb87675a13de67bb8314696eb14ec11109d2b94297e29`) |

## Arquitectura y entrenamiento

FocalNet sustituye la auto-atención de los transformers de visión por una modulación focal: en lugar de calcular atención densa, agrega el contexto con operadores de pooling jerárquicos y genera modulaciones dependientes de la entrada que ponderan las características. La variante LRF (Large Receptive Field) amplía el alcance espacial de esa modulación, lo que mejora la captura de contexto global sin el coste cuadrático de la auto-atención. El modelo se distribuye como clasificador de ImageNet-1k con 1000 clases.

El entrenamiento se realizó sobre ImageNet-1k, segun la model card. No se han publicado en la informacion disponible el número de parámetros exacto, el número de épocas, la composición del dataset más allá de ImageNet-1k, ni si hubo técnicas de aumento de datos, destilación o ajuste fino adicional. Tampoco se detalla el proceso de conversión a MXQ ni qué implican exactamente los modos `single`, `multi`, `global4` y `global8` (previsiblemente esquemas de compilación o de ejecución en el runtime de Mobilint, pero no se especifica).

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales como backbone (la arquitectura FocalNet es reutilizable para detección y segmentación, aunque este artefacto solo declara la cabeza de clasificación).
- Inferencia en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo de pensamiento ni de salida de texto generativo.

## Casos de uso

- Clasificación de imágenes en producción con el runtime de Mobilint: el artefacto MXQ está compilado y verificado para los modos `single`, `multi`, `global4` y `global8`, por lo que puede desplegarse directamente sin conversión adicional.
- Etiquetado automático de catálogos de producto: con una precisión top-1 del 83,86 % en ImageNet, es adecuado para preetiquetar grandes volúmenes de imágenes y reducir la revisión manual a los casos de baja confianza.
- Backbone para transfer learning: la arquitectura FocalNet con campo receptivo amplio es un punto de partida razonable para tareas de clasificación de dominio específico, reentrenando la cabeza sobre datasets propios.
- Filtrado de contenido en pipelines de datos: clasificación rápida de imágenes para descartar categorías no deseadas antes de un procesamiento más costoso.
- Benchmark de referencia en evaluación de hardware: al publicarse la precisión exacta (0,83858 top-1 sobre 50 000 muestras) y el hash del artefacto, sirve para validar la corrección de una implementación o de un runtime.
- Componente de sistemas de búsqueda visual: usar las representaciones intermedias como embedding para recuperación por similitud, aunque este artefacto no expone una API de embeddings documentada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Protocolo |
|---|---|---|---|
| ImageNet-1k (validacion) | Top-1 accuracy | 0,83858 | `imagenet/imagenet-top1@1`, 50 000 muestras |
| Retencion frente al original | Top-1 accuracy | 100,026 % | release check 1.5.1, run `20261205T111608Z-4be612a9` |

Los datos provienen del release check 1.5.1 con toolchain `2ce0bc8a4676`. No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto pesa 103 MB, lo que sugiere un consumo moderado, pero no se especifica el pico de memoria en ejecución.
- GPU recomendadas: no disponible; el modelo está orientado al runtime de Mobilint y no se documentan GPUs concretas (A100, H100, RTX 4090, etc.).
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: runtime de Mobilint con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje y no aplican).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| focalnet_base_lrf_ms_in1k (este) | no disponible | imagen (clasificacion) | Top-1 0,83858 en ImageNet-1k | MIT | MXQ en Hugging Face |
| timm/focalnet_base_lrf.ms_in1k | no disponible | imagen (clasificacion) | no disponible en esta ficha | MIT (checkpoint) | pesos originales en Hugging Face |
| Otras variantes FocalNet de timm (p. ej. `focalnet_small_lrf.ms_in1k`) | no disponible | imagen (clasificacion) | no disponible en esta ficha | MIT (checkpoint) | pesos originales en Hugging Face |

La comparativa se limita a la familia FocalNet de timm, ya que la informacion disponible no incluye resultados de otros backbones (ConvNeXt, Swin, ViT) para contrastar con cifras verificadas.

## Limitaciones y advertencias

- Solo clasifica en las 1000 clases de ImageNet-1k; no es un modelo de propósito general ni admite prompts en lenguaje natural.
- Riesgo de sesgo heredado de ImageNet-1k: las clases y la distribución del dataset condicionan los errores del modelo en dominios fuera de esa distribución.
- No se documentan datos de preprocesado (tamaño de entrada, normalización, recorte) en la informacion disponible; usarlos incorrectamente degradará la precisión.
- La licencia del checkpoint se declara MIT, pero el código de timm es Apache-2.0 y la model card indica que la licencia upstream sigue siendo aplicable; conviene revisar ambas antes de uso comercial.
- No se registraron términos de uso del dataset en el onboarding, lo que puede ser relevante para despliegues comerciales.
- El artefacto está atado al runtime de Mobilint (formato MXQv7); no es directamente cargable en PyTorch, ONNX Runtime ni TensorFlow sin herramientas de conversión no documentadas.
- No hay información sobre calibración de confianza ni sobre el comportamiento ante imágenes fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/focalnet_base_lrf_ms_in1k
- Checkpoint original en timm: https://huggingface.co/timm/focalnet_base_lrf.ms_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/focalnet_base_lrf_ms_in1k
