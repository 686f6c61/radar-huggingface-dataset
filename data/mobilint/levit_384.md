# mobilint/LeViT_384

## Resumen

LeViT_384 es un modelo de clasificación de imágenes de la familia LeViT (Vision Transformer eficiente), publicado en Hugging Face por mobilint como una versión cuantizada del modelo base `timm/levit_384.fb_dist_in1k`. El paquete distribuye los pesos en formato MXQ (MXQv7) dentro de la carpeta `aries-rb/`, orientado a la aceleración de inferencia en el hardware ARIES-RB de mobilint mediante su librería `mobilint`.

El modelo está pensado para ejecutar clasificación de imágenes ImageNet con 1.000 clases manteniendo la precisión del modelo original tras la cuantización: según la model card, alcanza un top-1 de 0,82466 sobre las 50.000 muestras de validación de ImageNet, lo que representa una retención del 99,85 % respecto al modelo base. La relevancia práctica reside en que permite desplegar un clasificador ViT compacto (repo de 0,1 GB) en un acelerador específico con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).

La ficha se elabora a partir de la información disponible en el repositorio; no consta documentación adicional sobre datos de entrenamiento, arquitectura interna detallada ni benchmarks comparativos más allá del resultado de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer eficiente (familia LeViT), modelo base `timm/levit_384.fb_dist_in1k` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificación de imágenes, no texto) |
| Tipos de cuantizacion | cuantización propia del formato MXQv7; niveles concretos no disponibles |
| Idiomas soportados | no disponible (no aplica: clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQ (MXQv7) en carpeta `aries-rb/`; modelo base en safetensors en timm |
| Tamaño del repositorio | 0,1 GB (peso MXQ de 46.734.131 bytes) |
| Pipeline | image-classification |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del peso | `05c87b49a791088749d0e023a47034688416b655c5d65171dc5d66102e3588c2` |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en el repositorio. El modelo es una versión cuantizada de `timm/levit_384.fb_dist_in1k`, un Vision Transformer de la familia LeViT publicada en el repositorio `pytorch-image-models` (timm). LeViT se caracteriza por combinar convoluciones en etapas tempranas con mecanismos de atención en etapas posteriores para reducir el coste computacional frente a ViT estándar, y el sufijo `fb_dist_in1k` indica que el checkpoint original fue destilado por Facebook AI sobre ImageNet-1k.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset (más allá de ImageNet-1k), ni si hubo fases de RLHF/DPO (no aplicables en clasificación). Tampoco detalla el procedimiento de cuantización ni los parámetros exactos de calibración. La única información de entrenamiento/evaluación disponible es el resultado del release check 1.5.1 (run `20261205T091501Z-125b3fc8`, toolchain `2ce0bc8a4676`) sobre las 50.000 muestras de validación de ImageNet.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia cuantizada en formato MXQv7 para el acelerador ARIES-RB de mobilint.
- Cuatro modos de ejecución configurables: `single`, `multi`, `global4` y `global8`.
- Integración con la librería `mobilint` (campo `library_name: mobilint`).
- No consta soporte de tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni capacidades multilingües: el modelo es exclusivamente un clasificador de imágenes.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware ARIES-RB: el modelo se ejecuta mediante la librería `mobilint` en el acelerador ARIES-RB, con pesos MXQ precompilados y modos de ejecución seleccionables según el presupuesto de latencia y memoria.
- Filtrado y etiquetado automático de catálogos de imágenes: con un top-1 de 0,82466 en ImageNet, es adecuado para preetiquetar grandes volúmenes de imágenes en las 1.000 clases estándar antes de una revisión humana.
- Moderación de contenido por categoría visual: como clasificador genérico de ImageNet puede usarse como primera etapa para detectar categorías de objetos y animales antes de aplicar modelos específicos de moderación.
- Sistemas de visión embebidos en el borde: al tratarse de un ViT compacto cuantizado (peso de ~46,7 MB), encaja en dispositivos con memoria limitada donde no cabe un ViT grande.
- Pipeline de búsqueda y recuperación de imágenes: generar etiquetas de clase para indexar imágenes y habilitar filtros por categoría en motores de búsqueda internos.
- Evaluación y benchmarking de la cadena de herramientas de mobilint: el repositorio incluye el release check con protocolo y hashes de evaluación, útil para validar versiones del toolchain y comparar la retención de precisión tras la cuantización.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,82466 | Release check 1.5.1, run `20261205T091501Z-125b3fc8` |
| Retención frente al modelo base | Top-1 accuracy | 99,845 % | Calculado por el release check |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el peso MXQ ocupa 46.734.131 bytes (~44,6 MiB), por lo que el modelo es muy ligero en memoria.
- GPU recomendadas: el paquete está orientado al acelerador ARIES-RB de mobilint; no se documentan GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 y la librería `mobilint` sugieren ejecución en el hardware propietario, no en CUDA genérico.
- Opciones de despliegue: librería `mobilint` con los modos `single`, `multi`, `global4` y `global8`. No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/LeViT_384 | no disponible | no aplica | Top-1 ImageNet 0,82466 | Apache 2.0 | Hugging Face (formato MXQ) |
| timm/levit_384.fb_dist_in1k | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 (según timm) | Hugging Face / timm (safetensors) |
| Otros clasificadores ViT de tamaño similar | no disponible | no aplica | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base `timm/levit_384.fb_dist_in1k`, del que se indica una retención de precisión del 99,845 % tras la cuantización. No hay datos de otros clasificadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo realiza clasificación de imágenes en las 1.000 clases de ImageNet-1k; no es un modelo generativo ni multimodal.
- Riesgo de sesgo heredado del dataset ImageNet-1k y del checkpoint base destilado, no documentado en la model card.
- Riesgo de alucinación en el sentido de falsos positivos de clase: como todo clasificador cerrado, asignará siempre una de las 1.000 etiquetas aunque la imagen no pertenezca a ninguna.
- La cuantización reduce la precisión en un 0,155 % en top-1 según la retención reportada; no se documenta el impacto en top-5 ni en clases minoritarias.
- El formato MXQv7 y la librería `mobilint` implican dependencia del hardware ARIES-RB; la portabilidad a otras plataformas no está garantizada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `timm/levit_384.fb_dist_in1k` y de los pesos destilados originales.
- No se documentan requisitos de preprocesado (normalización, resolución de entrada) en la información disponible; deben consultarse en el repositorio de timm.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/LeViT_384
- Repositorio de referencia del modelo base (timm): https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/LeViT_384
- Modelo base en timm: https://huggingface.co/timm/levit_384.fb_dist_in1k
