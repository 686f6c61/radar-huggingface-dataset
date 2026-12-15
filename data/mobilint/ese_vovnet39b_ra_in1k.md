# mobilint/ese_vovnet39b_ra_in1k

## Resumen

`mobilint/ese_vovnet39b_ra_in1k` es una conversión y validación del checkpoint `timm/ese_vovnet39b.ra_in1k`, un clasificador de imágenes basado en la arquitectura VoVNet39b entrenado con el esquema de augmentación RandAugment sobre ImageNet-1k. El modelo original procede del repositorio `pytorch-image-models` (timm) de Hugging Face, y esta variante la publica mobilint como artefacto ONNX/MXQ empaquetado para su toolchain de despliegue, con modos de ejecución `single`, `multi`, `global4` y `global8`.

El interés de esta ficha radica en que no es un modelo nuevo, sino una reevaluación reproducible de un backbone clásico de visión por computador: mobilint documenta un `top1_accuracy` de 0,80128 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,72 % respecto al checkpoint de referencia, y publica el hash SHA-256 del binario (28.215.520 bytes) junto con el identificador de la ejecución de validación. Es, por tanto, un artefacto orientado a integración en producción (compilación y cuantización para aceleradores), no un modelo de propósito general.

La licencia declarada es Apache-2.0 tanto para el código de timm como para la model card del checkpoint, lo que facilita su uso comercial, aunque la model card advierte de que no se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) durante la incorporación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoVNet39b (CNN con bloques OSA, One-Shot Aggregation) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de mobilint; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (28.215.520 bytes); el checkpoint upstream de timm está en formato PyTorch |
| Tarea | image-classification |
| Dataset de entrenamiento | ImageNet-1k |
| Entrada | imagen (resolución no especificada en la información disponible) |
| Librería | mobilint |

## Arquitectura y entrenamiento

VoVNet (VoVNet39b) es una red convolucional diseñada para visión por computador que sustituye la concatenación densa de DenseNet por bloques OSA (One-Shot Aggregation), en los que las capas intermedias se agregan una sola vez al final del bloque. Esta disposición reduce el coste de memoria y el número de operaciones frente a DenseNet manteniendo una buena propagación de gradientes, lo que la hace adecuada para inferencia en aceleradores con presupuesto de memoria limitado.

El sufijo `ra_in1k` indica que el checkpoint fue entrenado sobre ImageNet-1k con RandAugment como política de augmentación de datos, siguiendo la receta de la familia de modelos de timm. La información disponible no detalla el número de épocas, el tamaño de lote, la resolución de entrenamiento ni si se aplicaron técnicas adicionales como mixup, cutmix o destilación. Tampoco se documenta el proceso de conversión a MXQv7 ni los detalles de calibración para los modos `global4` y `global8`, más allá de que la validación se ejecutó con la toolchain `2ce0bc8a4676` y la release 1.5.1.

## Capacidades

- Clasificación de imágenes en 1.000 categorías de ImageNet-1k (predicción top-1 y top-k).
- Extracción de características visuales como backbone convolucional (la información disponible no detalla la dimensionalidad de las features).
- Inferencia en modo `single`, `multi`, `global4` y `global8` según el esquema de compilación de mobilint.
- Ejecución en formato MXQv7 mediante la librería `mobilint`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de visión generativa: es un clasificador discriminativo.

## Casos de uso

- Clasificación de imágenes en pipelines de producción: el modelo ofrece un `top1_accuracy` de 0,80128 sobre ImageNet val, suficiente para tareas de etiquetado automático de imágenes en catálogos, control de calidad visual o moderación de contenido genérico.
- Backbone para transfer learning: al ser un checkpoint timm con licencia Apache-2.0, puede servir como extractor de características congelado o fine-tuneado en dominios específicos (medicina, industria, retail) cuando no se dispone de presupuesto para modelos más grandes.
- Despliegue en aceleradores mobilint: el formato MXQv7 y los modos `global4`/`global8` están pensados para compilar el grafo y ejecutarlo en el hardware de mobilint, lo que permite integrar el clasificador en dispositivos con recursos limitados.
- Filtrado previo en sistemas multimodales: usar VoVNet39b como etapa rápida de clasificación para descartar o enrutar imágenes antes de pasarlas a un modelo de visión-lenguaje más costoso.
- Detección de contenido no deseado en plataformas: clasificación en 1.000 clases de ImageNet como primera barrera para marcar categorías sensibles antes de una revisión humana.
- Benchmarking de toolchains de compilación: el artefacto incluye hash, run_id y métricas de retención, por lo que es útil como referencia reproducible para validar conversiones y cuantizaciones en la toolchain de mobilint.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | top-1 accuracy | 0,80128 | Release check 1.5.1, run `20261205T111608Z-ad422cce`, toolchain `2ce0bc8a4676` |
| Retencion frente al checkpoint de referencia | top-1 accuracy retention | 99,7187 % | Respecto al modelo original de timm |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El binario MXQv7 ocupa 28.215.520 bytes (aproximadamente 27 MiB), lo que sugiere un modelo compacto, pero no se especifica el consumo en ejecución.
- GPU recomendadas: no disponible. El artefacto está orientado a la toolchain de mobilint y a sus aceleradores; no se documenta compatibilidad con A100, H100, RTX 4090 u otras GPU convencionales.
- Cabe en GPU de consumo: no disponible. Por el tamaño del binario es plausible que quepa en cualquier GPU moderna, pero no hay confirmación en la información disponible.
- Opciones de despliegue: librería `mobilint` con formato MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM y no aplican a este clasificador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/ese_vovnet39b_ra_in1k | VoVNet39b | no disponible | no aplica | 0,80128 (segun release check) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/ese_vovnet39b.ra_in1k | VoVNet39b | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face, formato PyTorch |
| Otras variantes VoVNet de timm (p. ej. ese_vovnet19b) | VoVNet | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

La información disponible solo permite comparar con el checkpoint upstream de timm, del que este artefacto es una conversión. No se han proporcionado datos de otros clasificadores comparables (ResNet, EfficientNet, ConvNeXt) en la información de la búsqueda.

## Limitaciones y advertencias

- Es un clasificador de imágenes de propósito general entrenado exclusivamente sobre ImageNet-1k; no es un modelo de lenguaje ni soporta tareas de generación, razonamiento o diálogo.
- Sesgos conocidos: los derivados de ImageNet-1k (sesgo hacia categorías occidentales, desbalance de clases, posibles sesgos demográficos en personas). La información disponible no documenta un análisis específico de sesgos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que no se registraron términos del dataset de entrenamiento (ImageNet-1k) durante la incorporación, por lo que conviene revisar las condiciones de uso de ImageNet antes de un despliegue comercial.
- El formato MXQv7 es propietario de mobilint y requiere su toolchain; no es directamente cargable con frameworks estándar como PyTorch o ONNX Runtime sin conversión.
- La información disponible no detalla la resolución de entrada, el preprocesado exacto ni los parámetros de calibración de los modos cuantizados, lo que dificulta reproducir el resultado de 0,80128 fuera de la toolchain documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se publicó en 2026; se trata de un artefacto reciente con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/ese_vovnet39b_ra_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/ese_vovnet39b.ra_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ese_vovnet39b_ra_in1k
