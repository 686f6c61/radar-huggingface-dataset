# mobilint/swinv2_cr_tiny_ns_224_sw_in1k

## Resumen

`mobilint/swinv2_cr_tiny_ns_224_sw_in1k` es una exportación en formato MXQ del modelo de clasificación de imágenes SwinV2-CR Tiny (variante `ns`, sin destilación, a 224 px), originalmente publicado por el proyecto `timm` (pytorch-image-models) de Hugging Face y entrenado sobre ImageNet-1k. El repositorio lo distribuye el fabricante de aceleradores Mobilint como artefacto listo para su runtime de inferencia, no como pesos entrenables.

El interés práctico del modelo radica en su relación precisión/tamaño: con unos 28,9 M de parámetros y un fichero MXQ de 39,6 MB, alcanza un top-1 de 0,8167 sobre las 50 000 imágenes de validación de ImageNet, con una retención del 99,84 % respecto al checkpoint original. Es, por tanto, un clasificador de imágenes de gama media pensado para despliegue en hardware de borde o aceleradores NPU, no para tareas generativas.

La ficha se centra en el artefacto publicado por Mobilint. La mayoría de los datos de arquitectura y entrenamiento provienen del modelo upstream de `timm`, ya que la model card de esta exportación solo documenta el proceso de compilación, evaluación y verificación de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 con bloques de atención por ventanas desplazadas y reducción de conexiones residuales (SwinV2-CR); variante Tiny, `ns` (sin destilación), resolución 224 |
| Parametros totales | No disponible en la información proporcionada (la nomenclatura Tiny de SwinV2-CR corresponde a ~28,9 M, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada de imagen 224 x 224 px |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en formato MXQv7 con modos de ejecución `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 (código de timm y model card del checkpoint upstream) |
| Formato de pesos | MXQv7 (39 618 087 bytes, SHA-256 `30bd7fcb726034c8b0af77680b0a98562efda8a53cc7dfa5b9de8b0382985958`); el checkpoint original de timm está en safetensors/PyTorch |

## Arquitectura y entrenamiento

SwinV2 es una evolución del Swin Transformer que sustituye la auto-atención estándar por atención por ventanas desplazadas, lo que reduce el coste cuadrático a lineal respecto al número de parches. La variante V2 introduce conexiones residuales escaladas (post-norm con coseno), atención con sesgo logarítmico continuo para extrapolar a resoluciones mayores y un esquema de preentrenamiento con resolución progresiva. El sufijo `cr` indica *cross-resolution* o reducción de conexiones residuales según la implementación de `timm`; el sufijo `ns` indica que el checkpoint no se ha destilado con un profesor más grande.

El entrenamiento documentado es exclusivamente ImageNet-1k, sin datos adicionales ni fases de ajuste con RLHF o DPO (no aplica a un clasificador). La model card no detalla el número de épocas, el optimizador, el esquema de aumento de datos ni el uso de resolución progresiva; esos hiperparámetros deben consultarse en la ficha del checkpoint original de `timm`.

La aportación específica de este repositorio es la compilación a MXQv7 mediante la herramienta de release check 1.5.1 (run `20261205T111608Z-1cd21a2a`, toolchain `2ce0bc8a4676`), con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) y una evaluación reproducible sobre el conjunto de validación completo de ImageNet (50 000 muestras, protocolo `imagenet/imagenet-top1@1`).

## Capacidades

- Clasificación de imágenes a resolución 224 x 224 px en 1 000 clases de ImageNet-1k.
- Extracción de características visuales intermedias (representaciones por parche) si el runtime lo permite, aunque la model card no lo documenta explícitamente.
- Ejecución en cuatro modos de compilación (`single`, `multi`, `global4`, `global8`) que ajustan el reparto de trabajo entre núcleos o unidades del acelerador.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas ni capacidades multimodales más allá de la visión.
- No soporta tool calling, function calling ni flujos de agentes multi-paso.
- No tiene capacidades multilingües: no procesa texto.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con acelerador Mobilint: el artefacto MXQ está compilado para el runtime del fabricante y permite ejecutar inferencia local sin framework de aprendizaje profundo completo, con un fichero de 39,6 MB.
- Filtrado y moderación de contenido visual: clasificar imágenes entrantes en categorías ImageNet como primer filtro antes de un modelo más costoso o de revisión humana.
- Etiquetado automático de catálogos y activos digitales: asignar categorías genéricas a imágenes de inventario, archivos fotográficos o datasets internos para indexación y búsqueda.
- Preprocesado en pipelines de visión: usar las características o la predicción del modelo como señal auxiliar en tareas de detección, recuperación de imágenes o agrupamiento (clustering) por similitud visual.
- Validación de calidad en líneas de producción: clasificación rápida de piezas o productos en cámaras industriales cuando las clases de interés se solapan con las categorías de ImageNet o tras un ajuste fino.
- Benchmark de hardware y validación de toolchain: el repositorio incluye una evaluación reproducible con hashes de anotaciones y de la lista de muestras, útil para verificar que una nueva versión del compilador o del runtime no degrada la precisión (retención medida del 99,84 %).
- Prototipado de sistemas de visión en investigación: punto de partida con pesos Apache-2.0 para experimentos de ajuste fino o comparación de arquitecturas de atención por ventanas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,8167 | ImageNet-1k validación (50 000 muestras) | Release check 1.5.1, run `20261205T111608Z-1cd21a2a`, toolchain `2ce0bc8a4676` |
| Retención top-1 | 99,8386 % | ImageNet-1k validación | Respecto al checkpoint de referencia |
| Protocolo | `imagenet/imagenet-top1@1` | `imagenet/val/all-50000` | SHA-256 de anotaciones `f80f13d5…` y de lista de muestras `3d4b3ee1…` |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el artefacto MXQ ocupa 39,6 MB en disco, por lo que el consumo en memoria del acelerador será del orden de decenas de megabytes más los búferes de activaciones a 224 x 224.
- GPU recomendadas: no disponible. El formato MXQv7 está orientado al runtime de Mobilint y a sus aceleradores (la etiqueta `aries-rb` hace referencia a la familia de hardware del fabricante), no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en RTX 4090, RTX 3090 u otras GPU consumer.
- Opciones de despliegue: runtime de Mobilint con soporte de MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de imágenes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/swinv2_cr_tiny_ns_224_sw_in1k (este) | No disponible (~28,9 M según nomenclatura Tiny) | Imagen 224 x 224 | 0,8167 | Apache-2.0 | MXQv7 en Hugging Face |
| timm/swinv2_cr_tiny_ns_224.sw_in1k | No disponible (~28,9 M) | Imagen 224 x 224 | No disponible en esta ficha | Apache-2.0 | Pesos PyTorch/safetensors en Hugging Face |
| Otras variantes SwinV2 de timm (tiny/small/base) | No disponible | Imagen 224 x 224 o superior | No disponible en esta ficha | Apache-2.0 | Pesos PyTorch/safetensors en Hugging Face |

La comparativa se limita a las variantes de la misma familia porque la información proporcionada no incluye resultados de modelos de otras arquitecturas. El dato diferencial de este repositorio frente al checkpoint de `timm` es el formato compilado MXQv7 y la evaluación reproducible asociada, no una mejora de precisión.

## Limitaciones y advertencias

- El modelo está entrenado únicamente sobre ImageNet-1k: su vocabulario de salida son 1 000 clases genéricas y no cubre categorías específicas de dominio sin ajuste fino.
- Riesgo de sesgo heredado del dataset ImageNet-1k, con desequilibrios conocidos entre clases y sesgos de representación en las anotaciones originales.
- Riesgo de alucinación en el sentido de clasificaciones confiadas pero incorrectas ante imágenes fuera de distribución; no hay mecanismo de abstención documentado.
- La model card no documenta calibración de probabilidades, umbrales de confianza ni comportamiento ante imágenes corruptas o de baja resolución.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación con atribución; sin embargo, la model card advierte de que los términos del dataset de entrenamiento (ImageNet-1k) no se registraron en el proceso de onboarding, por lo que conviene revisar las condiciones de uso de ImageNet para despliegues comerciales.
- El formato MXQv7 ata el artefacto al runtime de Mobilint; no es portable a otros frameworks sin reconvertir desde el checkpoint original de `timm`.
- El repositorio figura con 0 descargas y 0 likes y fue creado el 2026-12-16, por lo que no hay evidencia pública de uso en producción ni de soporte a largo plazo.
- No se documentan requisitos de hardware, latencias ni límites de memoria del runtime, lo que dificulta planificar despliegues sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/swinv2_cr_tiny_ns_224_sw_in1k
- Checkpoint upstream en Hugging Face: https://huggingface.co/timm/swinv2_cr_tiny_ns_224.sw_in1k/blob/3f3619088ba257e58a38212c18b310550697d7a3/README.md
- Código de pytorch-image-models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/swinv2_cr_tiny_ns_224_sw_in1k
