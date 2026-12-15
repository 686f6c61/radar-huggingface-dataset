# mobilint/eca_nfnet_l1_ra2_in1k

## Resumen

`eca_nfnet_l1_ra2_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes ECA-NFNet-L1 (variante `ra2_in1k` de la familia NFNet) publicado originalmente por la librería `timm` de Hugging Face. El repositorio, mantenido por mobilint, distribuye el checkpoint en formato MXQv7 (cuantizado para el runtime `aries-rb` de mobilint) junto con metadatos de verificación de release, y está etiquetado como `onnx` e `image-classification`.

El modelo resuelve clasificación de imágenes en ImageNet-1k (1000 clases), con una precisión top-1 reportada de 0,83676 sobre las 50.000 muestras de validación. Su relevancia es de infraestructura más que algorítmica: sirve como artefacto reproducible y verificado (SHA-256, run de release, toolchain) para desplegar un backbone NFNet preentrenado en el runtime de mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`.

No es un modelo generativo ni multimodal: es un clasificador de imágenes puro, sin capacidades de texto, tool calling ni agentes. La ficha refleja esa naturaleza y marca como "no disponible" todo lo que la model card no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NFNet (Normalizer-Free ResNet) con ECA pooling, variante `eca-pool-a16-setcal` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | MXQv7 (formato propietario de mobilint); no se documentan otros |
| Idiomas soportados | no disponible (clasificación de imágenes, sin idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); etiqueta `onnx` en el repo; tamano 87.610.427 bytes (~0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es NFNet (Normalizer-Free Network), una familia de redes convolucionales que elimina las capas de normalización por lotes (BatchNorm) y las sustituye por escalado adaptativo de pesos y funciones de activación con gradientes acotados, lo que permite entrenar con lotes grandes sin normalización. La variante concreta es `eca_nfnet_l1_ra2_in1k`: nivel L1 de la familia, con pooling ECA (Efficient Channel Attention) y el esquema de aumento de datos `ra2` (RandAugment 2) aplicado durante el preentrenamiento en ImageNet-1k.

El entrenamiento se realizó sobre ImageNet-1k (1000 clases) según la model card upstream de `timm`. No se documentan en la información disponible el número de tokens (no aplica), la composición detallada del dataset, ni si hubo fases de ajuste fino adicionales. La innovación técnica destacable del empaquetado es el formato MXQv7 y los modos de ejecución `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o lotes en el runtime `aries-rb` de mobilint. El release check 1.5.1 reporta una retención de precisión top-1 del 99,58 % respecto al modelo de referencia, lo que indica que la cuantización introduce una pérdida mínima.

## Capacidades

- Clasificación de imágenes en ImageNet-1k (1000 clases) con precisión top-1 de 0,83676 sobre 50.000 muestras de validación.
- Extracción de características visuales (backbone convolucional NFNet), reutilizable para tareas downstream si se dispone de los pesos en un formato estándar.
- Ejecución en el runtime `aries-rb` de mobilint con cuatro modos: `single`, `multi`, `global4` y `global8`.
- Verificación de integridad mediante SHA-256 (`bfc623949840a43b8e4aaf63ab7f1f6c5a5bbfe5f426f51c523d9e68dba5b7e9`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión-lenguaje, tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni modo de pensamiento (thinking): es un clasificador de visión puro.

## Casos de uso

- Clasificación de imágenes en producción con el runtime de mobilint: el modelo se despliega en `aries-rb` en modo `single` o `multi` para etiquetar imágenes en 1000 clases con una precisión top-1 verificada de 0,83676, adecuado cuando se necesita un artefacto reproducible con hash y run de release auditables.
- Backbone para transfer learning en tareas visuales downstream: al ser un NFNet preentrenado en ImageNet-1k, puede servir como extractor de características congelado o fine-tuned para clasificación de dominios específicos (defectos industriales, especies, productos), siempre que se obtengan los pesos en un formato entrenable.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en categorías ImageNet para prefiltrar antes de un modelo más costoso o para enrutar contenido.
- Indexación y búsqueda visual: extracción de características del backbone para construir índices de similitud y búsqueda por imagen en catálogos o archivos.
- Validación de pipelines de cuantización: el par de precisión top-1 (0,83676) y retención (99,58 %) sirve como referencia para comprobar que una nueva versión del toolchain de mobilint no degrada la precisión.
- Benchmarking de hardware de inferencia: al ser un modelo de ~87,6 MB con precisión conocida, es útil para medir latencia y throughput de aceleradores o NPUs en cargas de clasificación de imágenes.
- Automatización de etiquetado en datasets: preetiquetado masivo de imágenes con las 1000 clases ImageNet para acelerar la curación de datos antes de revisión humana.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,83676 | 50.000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-13625a90`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | retención top-1 | 99,58 % | — | Respecto al modelo de referencia tras cuantización MXQv7 |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El artefacto pesa 87.610.427 bytes (~87,6 MB) en MXQv7, por lo que la huella de memoria del modelo es del orden de decenas de MB; la memoria total depende del tamaño de lote y de las activaciones intermedias.
- GPU recomendadas: no disponible. El runtime `aries-rb` de mobilint está orientado a aceleradores propios de mobilint; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible. Al ser un modelo de ~88 MB es plausible que quepa en cualquier GPU de consumo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: runtime `aries-rb` de mobilint (modos `single`, `multi`, `global4`, `global8`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes). El repo está etiquetado como `onnx`, pero no se detalla el pipeline de exportación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/eca_nfnet_l1_ra2_in1k` | no disponible | no aplica | ImageNet top-1 0,83676 | Apache-2.0 | Hugging Face (repo mobilint) |
| `timm/eca_nfnet_l1.ra2_in1k` (upstream) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 (checkpoint) | Hugging Face (repo timm) |
| Otras variantes NFNet de timm (p. ej. `nfnet_l0`, `eca_nfnet_l0`) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (repo timm) |

La comparativa numérica con alternativas de la misma categoría (ResNet, EfficientNet, ConvNeXt) no está disponible en la información proporcionada. La diferencia principal frente al upstream de `timm` es el empaquetado en MXQv7 para `aries-rb` y la verificación de release, no la arquitectura ni el entrenamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse en ImageNet-1k hereda los sesgos de etiquetado y representación de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de distribución (el modelo solo predice entre las 1000 clases de ImageNet-1k).
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin texto); la salida es una etiqueta de clase, no una descripción.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia. La model card indica que la licencia upstream de `timm` (Apache-2.0) sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registró un finding de términos del dataset (ImageNet-1k), por lo que conviene revisar los términos de uso de ImageNet para usos comerciales.
- Caveats para producción: el formato MXQv7 y el runtime `aries-rb` son propietarios de mobilint; la portabilidad a otros stacks no está documentada. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación (2026-12-15) es posterior a la del release check (2026-12-05), lo que sugiere un artefacto recién publicado sin validación comunitaria. No se documentan parámetros totales ni requisitos de hardware, lo que dificulta la planificación de capacidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/eca_nfnet_l1_ra2_in1k
- Modelo upstream en timm: https://huggingface.co/timm/eca_nfnet_l1.ra2_in1k/blob/5343cd4600ff29507e34235fc02663c181431044/README.md
- Repositorio de código timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/eca_nfnet_l1_ra2_in1k
