# mobilint/mixnet_xl_ra_in1k

## Resumen

`mobilint/mixnet_xl_ra_in1k` es una adaptación del clasificador de imágenes MixNet-XL (variante `ra_in1k`, entrenada con RandAugment sobre ImageNet-1K) publicada por Mobilint en su librería propietaria `mobilint` y compilada a formato MXQv7 para su hardware de aceleración Aries-RB. No es un modelo de lenguaje ni un modelo generativo: es una red convolucional de clasificación de imágenes en 1.000 clases, derivada del checkpoint original de `timm` (`timm/mixnet_xl.ra_in1k`).

El modelo se distribuye como artefacto compilado (29.495.716 bytes, SHA-256 `41d46d86...fee50`) acompañado de una "release check" (versión 1.5.1, run `20261205T111608Z-443d2cfd`, toolchain `2ce0bc8a4676`) que evalúa el modelo sobre las 50.000 muestras de validación de ImageNet y reporta una precisión top-1 de 0,799, con una retención del 99,29 % respecto al modelo de referencia.

Su relevancia es acotada pero clara: sirve como referencia reproducible de despliegue de MixNet-XL en el stack de Mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`, y con la licencia Apache-2.0 heredada del código de `timm`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su fecha de creación es 2026-12-15.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MixNet (familia MixNet de factorización de convoluciones, variante XL) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (artefacto compilado MXQv7; no se detallan esquemas de cuantización) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para `mobilint`, con carpeta `aries-rb/`); el upstream en `timm` se distribuye en formato PyTorch |

## Arquitectura y entrenamiento

MixNet es una familia de redes convolucionales que introduce "MixConv": convoluciones de grupo con distintos tamaños de kernel aplicadas en paralelo dentro de un mismo bloque y fusionadas, lo que reduce el coste computacional frente a una convolución única de kernel grande manteniendo capacidad expresiva. La variante XL es la de mayor profundidad y anchura de la familia. La etiqueta `ra_in1k` indica que el entrenamiento utilizó RandAugment como política de aumento de datos sobre ImageNet-1K (1.000 clases).

El checkpoint de origen es `timm/mixnet_xl.ra_in1k` del repositorio `huggingface/pytorch-image-models` (commit `0e7cf42cdcac75cd71bc91cf51a1617d9ec82988`). Mobilint no ha reentrenado el modelo: lo ha compilado a MXQv7 y lo ha validado con su propia release check. No se documentan en la información disponible el número de épocas, el optimizador, la composición exacta del dataset más allá de ImageNet-1K ni si hubo destilación o ajuste posterior. La evaluación reportada se ejecuta sobre `imagenet/val/all-50000` con protocolo `imagenet/imagenet-top1@1` y anotaciones verificadas por SHA-256 (`f80f13d5...80673` para anotaciones y `3d4b3ee1...990c6` para la lista de muestras).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K.
- Inferencia en cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`, orientados al hardware Aries-RB de Mobilint.
- Ejecución compilada con esquema de inferencia `all` (campo `compile.inference_scheme`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un clasificador discriminativo.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde (edge) sobre aceleradores Aries-RB: el artefacto MXQv7 está compilado específicamente para ese hardware, por lo que se usaría como modelo de referencia para validar el pipeline de compilación y despliegue en dicho acelerador.
- Etiquetado automático de imágenes para curación de datasets: con una top-1 de 0,799 sobre ImageNet-1K, el modelo es adecuado para preetiquetar lotes grandes y filtrar por confianza antes de una revisión humana.
- Moderación de contenido visual en categorías genéricas: al cubrir las 1.000 clases de ImageNet, puede emplearse como primera capa de cribado para detectar categorías de riesgo (armas, animales peligrosos, ciertos objetos) antes de un clasificador específico.
- Control de calidad en líneas de producción industrial: clasificación de piezas o productos en categorías predefinidas cuando el conjunto de clases es fijo y se dispone de hardware Mobilint.
- Benchmarking de cuantización y compilación: el campo `retention_percent` (99,29 % de retención top-1) permite usarlo como caso de prueba para medir la pérdida de precisión introducida por la compilación a MXQv7 frente al checkpoint original de `timm`.
- Investigación en visión por computador con modelos ligeros: MixNet-XL es una alternativa de bajo coste frente a ResNet o EfficientNet para experimentos de clasificación con restricciones de cómputo, siempre que se use el checkpoint original de `timm` o el artefacto MXQv7 en el hardware soportado.
- Selección previa en pipelines de búsqueda visual: como extractor de etiquetas para indexar imágenes antes de aplicar un modelo de recuperación más costoso.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo / conjunto |
|---|---|---|
| Top-1 accuracy | 0,799 | `imagenet/imagenet-top1@1` sobre `imagenet/val/all-50000` |
| Retención top-1 | 99,28919375683468 % | Respecto al modelo de referencia (release check 1.5.1) |
| Muestras evaluadas | 50.000 | Conjunto de validación de ImageNet |

Los datos provienen de la release check 1.5.1 (run `20261205T111608Z-443d2cfd`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto pesa 29.495.716 bytes (aproximadamente 28,1 MiB) en formato MXQv7 compilado; el tamaño en memoria de trabajo no se detalla.
- GPU recomendadas: no disponible. El modelo está compilado para el acelerador Aries-RB de Mobilint, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible. No se documenta ejecución en RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: librería `mobilint` con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/mixnet_xl_ra_in1k` | no disponible | Clasificación de imágenes, 1.000 clases | Top-1 0,799 (ImageNet val, 50.000 muestras) | Apache-2.0 | Hugging Face, formato MXQv7 para Aries-RB |
| `timm/mixnet_xl.ra_in1k` | no disponible | Clasificación de imágenes, 1.000 clases | No disponible en la información proporcionada | Apache-2.0 (checkpoint) | Hugging Face, formato PyTorch |
| Otras variantes MixNet (m, l) | no disponible | Clasificación de imágenes, 1.000 clases | No disponible en la información proporcionada | Apache-2.0 (timm) | Hugging Face, formato PyTorch |

La única comparativa directa documentada es con el checkpoint upstream de `timm`, del que este artefacto deriva y respecto al cual retiene el 99,29 % de la precisión top-1 tras la compilación. No se dispone de datos para comparar con ResNet, EfficientNet u otras familias.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1.000 clases fijas: no puede generalizar a categorías fuera de ImageNet-1K sin reentrenamiento o ajuste fino.
- Riesgo de sesgo heredado de ImageNet-1K: el conjunto de entrenamiento tiene una distribución demográfica y de objetos sesgada, lo que puede degradar el rendimiento en dominios no representados (imágenes médicas, industriales, satelitales, etc.).
- Riesgo de alucinación en el sentido de falsos positivos de alta confianza: como todo clasificador softmax, puede asignar probabilidades altas a clases incorrectas en imágenes fuera de distribución.
- Restricción de despliegue: el artefacto MXQv7 está compilado para el hardware Aries-RB de Mobilint; no se documenta su ejecución en GPU convencionales ni en CPU.
- La licencia Apache-2.0 cubre el código de `timm` y el checkpoint declara Apache-2.0, pero la model card indica que "no se registró un hallazgo de términos del dataset" para ImageNet-1K; conviene revisar los términos de uso de ImageNet antes de un despliegue comercial.
- El repositorio no presenta descargas ni likes y fue creado el 2026-12-15, por lo que no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan los parámetros totales, el esquema de cuantización ni el tamaño en memoria en tiempo de ejecución, lo que dificulta estimar requisitos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mixnet_xl_ra_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/mixnet_xl.ra_in1k/tree/0e7cf42cdcac75cd71bc91cf51a1617d9ec82988
- Model card upstream: https://huggingface.co/timm/mixnet_xl.ra_in1k/blob/0e7cf42cdcac75cd71bc91cf51a1617d9ec82988/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mixnet_xl_ra_in1k
