# mobilint/skresnext50_32x4d_ra_in1k

## Resumen

`mobilint/skresnext50_32x4d_ra_in1k` es una conversión y validación del modelo de clasificación de imágenes `skresnext50_32x4d.ra_in1k` publicado originalmente por el proyecto `timm` (PyTorch Image Models) de Hugging Face. Mobilint redistribuye el checkpoint en su formato propietario MXQv7, orientado a su acelerador Aries-RB, y publica los resultados de su "release check" sobre el conjunto de validación de ImageNet-1k.

Arquitectura: SE-ResNeXt-50 32x4d con pesos inicializados mediante "ResNet Strikes Back" (receta `ra` de entrenamiento con aumento de datos agresivo). El modelo está pensado para tareas de clasificación de imágenes en el espacio de ImageNet-1k (1000 clases), con una precisión top-1 reportada de 0,79846 sobre 50 000 muestras.

Es relevante para desarrolladores que despliegan modelos de visión en hardware de borde o aceleradores especializados de Mobilint, ya que el repo incluye el MXQ compilado y los modos de inferencia soportados (`single`, `multi`, `global4`, `global8`), además de la verificación de retención de precisión frente al modelo original (99,63 % de retención de top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNeXt-50 32x4d (CNN con bloques ResNeXt y Squeeze-and-Excitation), receta de entrenamiento "ResNet Strikes Back" (`ra`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos de inferencia `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (clasificación de imágenes, sin etiquetas de idioma) |
| Licencia | Apache-2.0 (checkpoint y código timm) |
| Formato de pesos | MXQv7 (ONNX/compilado para Aries-RB); tamaño del repo 0,1 GB (117 865 915 bytes) |

## Arquitectura y entrenamiento

El modelo base es un SE-ResNeXt-50 con factor de cardinalidad 32 y ancho 4d, una CNN residual que sustituye las convoluciones estándar por convoluciones agrupadas (grouped convolutions) y añade módulos Squeeze-and-Excitation para recalibración de canales. La variante `ra_in1k` corresponde a la receta "ResNet Strikes Back" de `timm`, que emplea un esquema de aumento de datos y regularización más agresivo que el entrenamiento clásico, con ajuste de hiperparámetros y cosido de fases de entrenamiento para mejorar la precisión en ImageNet-1k.

Los datos de entrenamiento declarados en la model card son ImageNet-1k. No se detalla el número de tokens (no aplica) ni la composición exacta del dataset más allá de la referencia a ImageNet-1k. No se menciona RLHF/DPO (no aplica a un clasificador de imágenes). La innovación destacable de esta publicación no está en la arquitectura sino en el pipeline de compilación de Mobilint: el checkpoint se convierte a MXQv7 y se valida con su toolchain (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-fb9bcb42`), reportando una retención de top-1 del 99,63 % respecto al modelo original.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de características visuales (el backbone SE-ResNeXt-50 es reutilizable para tareas downstream, aunque esta publicación no lo documenta explícitamente).
- Inferencia compilada para el acelerador Aries-RB de Mobilint en cuatro modos: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües (es un clasificador de imágenes).
- No dispone de modo "thinking" ni de etiquetas think (no aplica).

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el modelo se carga en formato MXQv7 y se ejecuta con los modos `single`/`multi`/`global4`/`global8` según el presupuesto de latencia y paralelismo del acelerador; es adecuado porque el checkpoint ya está compilado y validado para esa plataforma.
- Etiquetado automático de datasets de imagen: usar el modelo para pre-anotar imágenes con las 1000 clases de ImageNet-1k antes de una revisión humana, aprovechando su precisión top-1 de ~79,8 %.
- Filtrado y moderación de contenido visual en pipelines de ingesta: clasificar imágenes entrantes en categorías amplias (animales, objetos, escenas) para enrutar o descartar antes de un modelo más costoso.
- Backbone para transfer learning en visión: congelar o afinar el SE-ResNeXt-50 para tareas de clasificación más específicas (defectos industriales, especies, productos) cuando se dispone del checkpoint original en timm.
- Clasificación en dispositivos de borde: el tamaño del repo (0,1 GB) y la compilación MXQ lo hacen apto para despliegues con memoria limitada en aceleradores Mobilint.
- Benchmarking y validación de toolchains: usar el modelo como referencia para verificar que una nueva versión del compilador de Mobilint mantiene la precisión top-1 (retención del 99,63 % documentada).
- Detección de duplicados y búsqueda visual aproximada: emplear las características del backbone para indexar imágenes y recuperar vecinos cercanos en un espacio de 1000 clases.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50 000 muestras) | Top-1 accuracy | 0,79846 | Release check 1.5.1, run `20261205T111608Z-fb9bcb42`, toolchain `2ce0bc8a4676` |
| ImageNet-1k (val, 50 000 muestras) | Retencion de top-1 frente al original | 99,6257 % | `retention_percent.top1_accuracy` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint MXQ ocupa 117 865 915 bytes (~112 MiB) y el repo completo 0,1 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: el formato MXQv7 está orientado al acelerador Aries-RB de Mobilint; no se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) en la información proporcionada.
- Cabe en GPU consumer: no disponible (el checkpoint publicado es MXQv7, no un formato estándar como safetensors o GGUF; para GPU consumer habría que usar el checkpoint original de timm).
- Opciones de despliegue: runtime de Mobilint para Aries-RB (librería `mobilint`); para el checkpoint original de timm se podría usar PyTorch, ONNX Runtime o TensorRT, aunque no se documenta en esta ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/skresnext50_32x4d_ra_in1k | no disponible | imagen (224x224 típico) | 0,79846 (reportado) | Apache-2.0 | Hugging Face (MXQv7) |
| timm/skresnext50_32x4d.ra_in1k | no disponible | imagen | no disponible en esta ficha | Apache-2.0 | Hugging Face (safetensors) |
| ResNet-50 (timm, `ra_in1k`) | no disponible | imagen | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| ConvNeXt-Tiny (timm) | no disponible | imagen | no disponible en esta ficha | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas; las filas de alternativas se incluyen solo como referencia de categoría y no deben interpretarse como cifras verificadas.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre ImageNet-1k, hereda los sesgos de etiquetado y de representación de ese dataset (clases desbalanceadas, sesgos geográficos y culturales en las categorías).
- Riesgo de alucinación: no aplica en el sentido generativo, pero el clasificador puede asignar etiquetas incorrectas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no aplica contexto textual; las etiquetas de salida son las 1000 clases de ImageNet-1k en inglés, sin soporte multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia; la model card advierte de que la licencia del código timm (Apache-2.0) sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registraron términos del dataset en el onboarding.
- Caveat importante para producción: el checkpoint publicado está en formato MXQv7 y depende del runtime de Mobilint y del acelerador Aries-RB; no es directamente portable a PyTorch/ONNX sin usar el checkpoint original de timm. Verificar la versión de toolchain (`2ce0bc8a4676`) y de release check (1.5.1) al reproducir los resultados.
- El modelo está congelado en 1000 clases; para etiquetas personalizadas requiere reentrenamiento o fine-tuning del backbone original.
- No se documentan métricas de calibración, robustez ante perturbaciones ni comportamiento en dominios distintos de ImageNet.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/skresnext50_32x4d_ra_in1k
- Checkpoint original timm: https://huggingface.co/timm/skresnext50_32x4d.ra_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta arxiv de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/skresnext50_32x4d_ra_in1k
