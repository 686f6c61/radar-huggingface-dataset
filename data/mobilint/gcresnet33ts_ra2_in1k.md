# mobilint/gcresnet33ts_ra2_in1k

## Resumen

`mobilint/gcresnet33ts_ra2_in1k` es un modelo de clasificación de imágenes basado en la arquitectura GC-ResNet (Global Context ResNet) con variante `33ts` y configuración de entrenamiento `ra2_in1k` (RandAugment 2 con pesos ImageNet-1k). El checkpoint original proviene del repositorio `timm` de Hugging Face (pytorch-image-models), y esta publicación de `mobilint` lo redistribuye en formato ONNX/MXQ listo para su despliegue en el runtime `aries-rb` de Mobilint.

El modelo resuelve la tarea clásica de clasificación de imágenes en 1.000 clases de ImageNet. Su relevancia radica en que se distribuye como artefacto compilado y verificado (MXQv7, 24,8 MB) con métricas de retención de precisión medidas sobre las 50.000 muestras de validación de ImageNet: `top1_accuracy` de 0,80064, lo que supone una retención del 99,33 % respecto al checkpoint de referencia.

No se trata de un modelo generativo ni multimodal: es un backbone convolucional de visión para inferencia de clasificación, con licencia Apache-2.0 y soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GC-ResNet (Global Context ResNet), variante 33ts con configuracion ra2_in1k |
| Parametros totales | no disponible (tamano del artefacto MXQ: 24.805.369 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | no disponible (no aplica; clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el upstream en timm usa pesos PyTorch/safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura GC-ResNet, una variante de ResNet que incorpora módulos de contexto global (global context) para mejorar la agregación de información espacial en las capas convolucionales. La variante `33ts` corresponde a una configuración de profundidad y anchura específica dentro de la familia GC-ResNet de `timm`, y el sufijo `ra2_in1k` indica que fue entrenado con RandAugment 2 sobre el conjunto ImageNet-1k (1.000 clases).

Los datos de entrenamiento declarados en la model card son ImageNet-1k. No se especifican en la información disponible el número exacto de épocas, la composición detallada del dataset ni si se aplicaron técnicas de regularización adicionales (mixup, cutmix, etc.) más allá de RandAugment 2. El checkpoint se compila y verifica con el toolchain de Mobilint (release 1.5.1, run `20261205T111608Z-6a99c9f5`, hash de toolchain `2ce0bc8a4676`) y se evalúa sobre las 50.000 muestras de validación de ImageNet con protocolo `imagenet/imagenet-top1@1`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet (top-1 accuracy de 0,80064 sobre validación completa).
- Extracción de características visuales como backbone convolucional (compatible con la interfaz de `timm`).
- Inferencia en cuatro modos de ejecución del runtime `aries-rb`: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es multilingüe ni tiene capacidades de lenguaje natural.
- No incluye modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Clasificación de imágenes en producción con el runtime `aries-rb`: el modelo se despliega como artefacto MXQv7 de 24,8 MB y clasifica imágenes en 1.000 categorías con una retención del 99,33 % respecto al checkpoint original, lo que lo hace adecuado para pipelines de inferencia en edge o servidores con aceleradores Mobilint.
- Moderación de contenido visual: como clasificador de 1.000 clases, puede integrarse en un pipeline previo de filtrado para etiquetar imágenes y activar reglas de revisión sobre categorías sensibles, aprovechando su bajo coste de inferencia.
- Etiquetado automático de catálogos de producto: en comercio electrónico, el modelo puede asignar categorías ImageNet a imágenes de inventario como paso de pre-anotación antes de revisión humana.
- Búsqueda visual por similitud: las características extraídas por el backbone GC-ResNet pueden indexarse para recuperación de imágenes similares en bases de datos visuales.
- Clasificación en dispositivos con recursos limitados: el tamaño del artefacto (24,8 MB) y los modos `single`/`multi`/`global4`/`global8` permiten ajustar el consumo de recursos según el hardware disponible en edge.
- Benchmarking y validación de toolchains: el modelo sirve como referencia reproducible para verificar la fidelidad de compiladores y runtimes de inferencia frente al checkpoint de `timm`, dado que se publican hashes SHA-256 y métricas de retención.
- Pre-entrenamiento transferido: como backbone de `timm`, puede reutilizarse como extractor de características con fine-tuning en tareas de visión más específicas (detección, segmentación, clasificación de dominio).

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,80064 | imagenet/imagenet-top1@1, 50.000 muestras de validación |
| Retencion de top-1 accuracy | 99,3349875930521 % | respecto al checkpoint de referencia |
| Release check | 1.5.1, run 20261205T111608Z-6a99c9f5 | toolchain 2ce0bc8a4676 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQv7 ocupa 24.805.369 bytes (aproximadamente 24,8 MB), por lo que el peso en memoria es reducido.
- GPU recomendadas: no disponible; el modelo está orientado al runtime `aries-rb` de Mobilint, no se especifican GPUs concretas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible; al ser un artefacto MXQv7 para `aries-rb`, la compatibilidad depende del soporte del runtime en el hardware objetivo.
- Opciones de despliegue: runtime `aries-rb` (modos `single`, `multi`, `global4`, `global8`); el checkpoint upstream de `timm` puede ejecutarse con PyTorch o exportarse a ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/gcresnet33ts_ra2_in1k | no disponible (artefacto 24,8 MB) | no aplica | top-1 0,80064 en ImageNet | Apache-2.0 | Hugging Face (mobilint) |
| timm/gcresnet33ts.ra2_in1k | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |
| Otras variantes GC-ResNet de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos comparativos de otros modelos de clasificación en la información proporcionada; la comparativa se limita al checkpoint upstream de `timm` del que deriva esta publicación.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre ImageNet-1k; su rendimiento fuera de esas 1.000 clases no está garantizado.
- No se han publicado análisis de sesgos ni evaluaciones de robustez (corrupción, adversariales) en la información disponible.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de distribución o ambiguas.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de `timm` sigue siendo aplicable y esta publicación no concede derechos adicionales.
- No se registraron términos de dataset al incorporar el modelo; el uso de ImageNet-1k puede estar sujeto a las condiciones de su licencia original, que no se detallan.
- El formato MXQv7 y el runtime `aries-rb` son específicos de Mobilint; la portabilidad a otros runtimes requiere partir del checkpoint upstream de `timm`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria nula.
- No se especifican los parámetros totales del modelo ni detalles de cuantización, lo que limita la estimación precisa de requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/gcresnet33ts_ra2_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/gcresnet33ts.ra2_in1k/blob/ce1523f2890a15a3bbb94b7c92f2e6b5a9c5b0b9/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/gcresnet33ts_ra2_in1k
