# mobilint/DeiT3_Small_Patch16_384

## Resumen

DeiT3_Small_Patch16_384 es un modelo de clasificación de imágenes basado en la arquitectura DeiT III (Data-efficient image Transformer, tercera generación) en su variante Small con parches de 16x16 y resolución de entrada de 384x384 píxeles. El modelo original procede de la librería `timm` (pytorch-image-models) de Hugging Face, y esta ficha corresponde a la versión cuantizada y empaquetada por Mobilint para su despliegue en su runtime propietario `mobilint` sobre aceleradores ARIES-RB.

El artefacto publicado no contiene pesos en formato estándar (safetensors o GGUF), sino un fichero en formato MXQv7 de 27.748.643 bytes (aproximadamente 27,7 MB) que representa el modelo cuantizado listo para inferencia en el hardware de Mobilint. Según la model card, el modelo alcanza una precisión top-1 de 0,83386 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,94 % respecto al modelo de referencia.

Su relevancia radica en que demuestra un flujo de cuantización y despliegue de transformers de visión sobre hardware especializado, con modos de ejecución configurables (`single`, `multi`, `global4`, `global8`) y métricas de release check trazables mediante hashes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT III, variante Small, patch 16x16, resolución 384x384) |
| Parametros totales | no disponible (el modelo base DeiT3-Small ronda los 22 M, pero no se indica en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes; entrada 384x384 px) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos soportados: single, multi, global4, global8 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (27.748.643 bytes, SHA-256 43e14491be1a89148964d068940aeccaadb9569b56755d6f78b108e6dee117bc) |

## Arquitectura y entrenamiento

El modelo base es DeiT III Small con patch de 16x16 y resolución de entrada 384x384, publicado por Facebook AI (Meta) dentro de la familia `timm` bajo el identificador `timm/deit3_small_patch16_384.fb_in1k`. DeiT III es un transformer de visión puro (sin convoluciones) entrenado con recetas de destilación y aumento de datos sobre ImageNet-1k, y la variante de 384 píxeles aplica fine-tuning a mayor resolución para mejorar la precisión top-1.

La versión publicada por Mobilint es una cuantización del modelo base (`base_model_relation: quantized`) empaquetada en formato MXQv7 para su toolchain de compilación. La model card indica que el artefacto se generó con la release 1.5.1 del release check (run `20261205T091500Z-74996f68`, toolchain hash `2ce0bc8a4676`) y que soporta cuatro modos de ejecución en el runtime: `single`, `multi`, `global4` y `global8`. No se detallan en la información disponible los datos exactos de entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO (no aplica a un clasificador de imágenes).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia sobre entradas de 384x384 píxeles con parches de 16x16.
- Ejecución en cuatro modos de compilación/runtime: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelización o agregación en el hardware ARIES-RB.
- Integración con el runtime `mobilint` y el toolchain de compilación de Mobilint.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de imágenes).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación visual.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores ARIES-RB: el modelo se despliega con el runtime `mobilint` para etiquetar imágenes en 1.000 categorías de ImageNet con una precisión top-1 de 0,83386, adecuado para pipelines de visión en edge o servidor con hardware dedicado.
- Moderación y filtrado de contenido visual: usar la salida top-1/top-k para clasificar imágenes entrantes en categorías predefinidas y activar reglas de revisión o bloqueo en plataformas con gran volumen de subidas.
- Organización automática de bibliotecas de imágenes: etiquetado masivo de fotos o assets en un CMS o DAM (Digital Asset Management) aprovechando la resolución 384x384 para capturar detalle fino.
- Control de calidad industrial: clasificación de piezas o defectos en líneas de inspección visual donde se requiere baja latencia y el modelo cuantizado cabe en el acelerador ARIES-RB.
- Clasificación en dispositivos edge: al tratarse de un transformer Small cuantizado en un fichero de ~27,7 MB, es viable en entornos con memoria limitada y sin GPU de gran tamaño.
- Benchmark y validación de toolchains de cuantización: el artefacto incluye métricas de retención (99,94 %) y hashes de evaluación, por lo que sirve como referencia reproducible para comparar versiones del compilador de Mobilint.
- Filtrado previo en pipelines de visión más complejos: usar la etiqueta top-1 como señal de enrutamiento antes de pasar la imagen a un modelo mayor (detección, segmentación o VLM).

## Benchmarks y rendimiento

| Metrica | Valor | Dataset / protocolo |
|---|---|---|
| Top-1 accuracy | 0,83386 | ImageNet, 50.000 muestras (imagenet-top1@1) |
| Retención top-1 respecto al modelo de referencia | 99,94486527950907 % | ImageNet, 50.000 muestras |

Datos del release check 1.5.1, run `20261205T091500Z-74996f68`, toolchain `2ce0bc8a4676`. No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 27.748.643 bytes (~27,7 MB), por lo que el peso en memoria es muy reducido.
- GPU recomendadas: el modelo está empaquetado para el runtime `mobilint` y el acelerador ARIES-RB; no se indica compatibilidad con GPUs convencionales (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: no disponible (el formato MXQv7 es propietario y no se documenta su ejecución en CUDA/ROCm).
- Opciones de despliegue: runtime `mobilint` con los modos `single`, `multi`, `global4` y `global8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes en formato propietario).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion entrada | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/DeiT3_Small_Patch16_384 (esta ficha) | no disponible (base DeiT3-Small) | 384x384 | 0,83386 (release check) | Apache 2.0 | MXQv7, runtime mobilint |
| timm/deit3_small_patch16_384.fb_in1k | no disponible en la ficha | 384x384 | no disponible en la ficha | Apache 2.0 | PyTorch / timm |
| Otras variantes DeiT III (Small/Base) | no disponible en la ficha | 224 o 384 | no disponible en la ficha | Apache 2.0 | PyTorch / timm |

La comparativa se limita al modelo base declarado (`timm/deit3_small_patch16_384.fb_in1k`) y a variantes de la misma familia; no se dispone de datos numéricos de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1.000 clases de ImageNet; no genera texto ni responde a instrucciones, por lo que no debe usarse como modelo conversacional.
- El formato MXQv7 es propietario de Mobilint y está ligado al runtime `mobilint` y al hardware ARIES-RB; no es directamente portable a PyTorch, ONNX Runtime, vLLM o llama.cpp sin reconversión.
- La cuantización introduce una pérdida mínima pero no nula: la retención top-1 es del 99,94 %, lo que implica una degradación de aproximadamente 0,056 puntos porcentuales frente al modelo de referencia.
- No se documentan sesgos específicos del modelo ni del dataset de evaluación más allá de ImageNet-1k, que tiene sesgos conocidos de dominio y anotación.
- No se especifican requisitos de licencia adicionales más allá de Apache 2.0, pero el uso comercial del artefacto MXQv7 puede depender de los términos del runtime `mobilint` y del hardware ARIES-RB, no detallados en la ficha.
- La información de benchmarks se limita a un único release check; no hay datos de latencia, throughput ni comportamiento en dominios fuera de ImageNet.
- El repositorio tiene un tamaño de 0,4 GB pese a que el fichero MXQv7 ocupa ~27,7 MB, lo que sugiere artefactos adicionales no descritos en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/DeiT3_Small_Patch16_384
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en el repositorio de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/DeiT3_Small_Patch16_384
- Repositorio mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv
