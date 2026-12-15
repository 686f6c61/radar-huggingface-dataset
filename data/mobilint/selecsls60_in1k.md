# mobilint/selecsls60_in1k

## Resumen

`mobilint/selecsls60_in1k` es una redistribución del clasificador de imágenes SelecSLS60 entrenado sobre ImageNet-1k, originalmente publicado en la librería `timm` (pytorch-image-models) de Hugging Face. El repositorio lo empaqueta en formato MXQv7 (MXQ) para su ejecución en el runtime `aries-rb` de Mobilint, con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).

Se trata de una red convolucional de la familia SelecSLS (Selective Structured Lightweight Skip-connections), diseñada para clasificación de imágenes con un equilibrio entre precisión y coste computacional. El checkpoint declarado alcanza un 77,91 % de top-1 accuracy sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,89 % respecto al modelo de referencia tras la compilación al formato MXQ.

Su relevancia es acotada: no es un modelo de propósito general ni un modelo de lenguaje, sino un artefacto de despliegue para el hardware/software de Mobilint. Resulta útil para quien necesite ejecutar clasificación ImageNet en ese stack concreto, pero no aporta información sobre arquitectura interna, datos de entrenamiento más allá de ImageNet-1k ni hiperparámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN SelecSLS (family `selecsls`, variante `selecsls60`); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en formato MXQv7; no se detallan esquemas de cuantización) |
| Idiomas soportados | no disponible (clasificación de imágenes; sin etiquetas de idioma) |
| Licencia | cc-by-4.0 (checkpoint); código timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (MXQ); tamaño 34.641.139 bytes; SHA-256 `2933aae1cd9d2ce18f2e15de56e1b87632b7c719d08eb78c7c877010afa6e7a0` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SelecSLS, una arquitectura convolucional propuesta en el trabajo *"SelecSLS Net: Selective Structured Lightweight Skip-connections"* (Mehta et al.), caracterizada por conexiones skip selectivas y estructuradas que reducen el coste de memoria y cómputo frente a ResNet y DenseNet manteniendo precisión competitiva en clasificación. La variante `selecsls60` corresponde a la configuración de 60 capas de la familia.

El entrenamiento se realizó sobre ImageNet-1k según la model card. No se documentan en la información disponible el número de épocas, el esquema de aumento de datos, la función de pérdida, ni si hubo destilación o ajuste fino posterior. Tampoco se detalla el proceso de compilación a MXQv7 más allá de la referencia al release check 1.5.1 (run `20261205T111608Z-7afee079`, toolchain `2ce0bc8a4676`) con esquema de inferencia `all`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia en cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`.
- Ejecución en el runtime `aries-rb` de Mobilint mediante el formato MXQv7.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No dispone de tool calling, function calling ni capacidades de agente.
- No hay capacidades multilingües ni de audio.
- No se documentan modos especiales (thinking, visión aumentada, etc.).

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el artefacto MXQv7 está compilado para el runtime `aries-rb`, por lo que se puede desplegar directamente sin conversión adicional en entornos que usen ese stack.
- Etiquetado automático de datasets: usar el modelo para pre-anotar imágenes con las 1.000 clases de ImageNet y acelerar la curación de conjuntos de datos.
- Filtrado y moderación de contenido por categoría: aplicar el clasificador como primera etapa para descartar o enrutar imágenes según su clase predicha antes de un modelo más costoso.
- Búsqueda visual por similitud: emplear las representaciones intermedias del backbone (si el runtime las expone) para indexar imágenes y recuperar vecinos cercanos.
- Control de calidad en pipelines de visión: comparar las predicciones del modelo MXQ frente al checkpoint original de `timm` para detectar regresiones tras la compilación (la retención declarada es del 99,89 % en top-1).
- Benchmarking de hardware: usar el modelo como carga de trabajo estándar para medir latencia y throughput de `aries-rb` en los distintos modos (`single`, `multi`, `global4`, `global8`).
- Prototipado de clasificadores personalizados: partir del checkpoint como inicialización y aplicar ajuste fino en dominios específicos (si el formato MXQ permite exportar de vuelta a pesos estándar; no disponible en la información).

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Protocolo |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,7791 | `imagenet/imagenet-top1@1` |
| ImageNet-1k (val, 50.000 muestras) | Retención top-1 tras compilación | 99,8923 % | release check 1.5.1 |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares dentro del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto pesa 34.641.139 bytes (≈ 33 MiB) en formato MXQv7, lo que sugiere un modelo pequeño, pero no se documenta el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El runtime objetivo es `aries-rb` de Mobilint; no se especifican GPU convencionales compatibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime `aries-rb` (librería `mobilint`) con el artefacto MXQv7. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Familia | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mobilint/selecsls60_in1k` | SelecSLS | no disponible | no aplica | 0,7791 (val 50k) | cc-by-4.0 (checkpoint) / Apache-2.0 (timm) | Hugging Face, formato MXQv7 |
| `timm/selecsls60.in1k` | SelecSLS | no disponible | no aplica | no disponible en la información | cc-by-4.0 (checkpoint) / Apache-2.0 (timm) | Hugging Face, pesos PyTorch |
| Otras variantes SelecSLS de `timm` (p. ej. `selecsls42b`, `selecsls84`) | SelecSLS | no disponible | no aplica | no disponible en la información | cc-by-4.0 (checkpoint) / Apache-2.0 (timm) | Hugging Face, pesos PyTorch |

La comparativa se limita a la familia SelecSLS porque no se han proporcionado datos de modelos alternativos (ResNet, EfficientNet, MobileNet) en la información disponible.

## Limitaciones y advertencias

- Modelo especializado en clasificación de imágenes ImageNet-1k; no es un modelo de lenguaje ni de propósito general.
- No se documentan sesgos conocidos, pero al estar entrenado solo con ImageNet-1k hereda los sesgos de etiquetado y distribución de ese dataset.
- Riesgo de alucinación no aplica en el sentido habitual; sí existe riesgo de clasificación errónea fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no aplica (modelo de visión).
- Restricciones de licencia: el checkpoint declara cc-by-4.0, que permite uso comercial con atribución; el código de `timm` es Apache-2.0. La model card advierte de que "la licencia upstream sigue siendo aplicable; la publicación no otorga derechos adicionales". No se registraron términos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un uso comercial.
- El artefacto está en formato MXQv7 y depende del runtime `aries-rb`; no es portable a otros stacks sin conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No se documentan hiperparámetros, datos de entrenamiento detallados ni métricas adicionales; la evaluación se limita a top-1 sobre ImageNet val.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/selecsls60_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/selecsls60.in1k/blob/af5402c7432b3d7ea5b8f90b1b1e3ef067e54fef/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/selecsls60_in1k
