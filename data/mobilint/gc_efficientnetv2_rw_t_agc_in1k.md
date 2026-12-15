# mobilint/gc_efficientnetv2_rw_t_agc_in1k

## Resumen

`gc_efficientnetv2_rw_t_agc_in1k` es una redistribución del checkpoint `timm/gc_efficientnetv2_rw_t.agc_in1k` (familia EfficientNetV2 con bloques de convolución global, variante `rw_t` y entrenamiento con AGC — adaptive gradient clipping — sobre ImageNet-1k) publicada por Mobilint en formato propietario MXQv7 para su acelerador Aries-RB. No es un modelo de lenguaje: es un clasificador de imágenes de tipo convolutional, pensado para inferencia de bajo coste en hardware de borde.

El modelo resuelve clasificación de imagen a 1.000 clases de ImageNet con una precisión top-1 de 0,821 medida sobre las 50.000 muestras de validación de ImageNet en la release check 1.5.1 de Mobilint, con una retención del 99,55 % respecto al checkpoint original. Su relevancia es de nicho: sirve como referencia de compilación y despliegue para el runtime de Mobilint, no como alternativa generalista a backbones modernos.

Al tratarse de un artefacto derivado de `timm`, la información técnica disponible se limita a lo declarado en la model card de Mobilint; el número exacto de parámetros, el tamaño de entrada y los detalles de entrenamiento no se especifican en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2 con bloques de convolución global (variante `rw_t`, entrenamiento con AGC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica (clasificador de imagen) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (tarea de visión, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), 26.025.880 bytes; SHA-256 `1194edf505d1d63478bca8f4c2be46ec79ff2469f0d4bfe7b92aa3ccdc61c5f1` |

## Arquitectura y entrenamiento

La arquitectura corresponde a EfficientNetV2, una red convolucional con bloques MBConv/Fused-MBConv y mecanismos de atención por squeeze-and-excitation, en la variante `gc` (global context) que introduce bloques de convolución global para ampliar el campo receptivo efectivo. El sufijo `rw_t` identifica la configuración con pesos reciclados de la variante `t` de EfficientNetV2, y `agc` indica entrenamiento con adaptive gradient clipping, una técnica para estabilizar el entrenamiento de redes profundas con learning rates altos.

El entrenamiento se realizó sobre ImageNet-1k según la model card. No se detalla el número de épocas, el pipeline de aumentos de datos, la resolución de entrenamiento ni si hubo destilación. Mobilint no ha reentrenado el modelo: lo ha convertido al formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release 1.5.1) y lo ha validado con un script de release check.

## Capacidades

- Clasificación de imagen en 1.000 clases de ImageNet (top-1 de 0,821 sobre las 50.000 muestras de validación).
- Inferencia en el acelerador Aries-RB de Mobilint mediante el runtime `mobilint`, con cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`.
- Extracción de características de imagen si se accede a capas intermedias del grafo MXQ, aunque no está documentado en la información disponible.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en el borde con Aries-RB: el modelo está compilado para el acelerador de Mobilint y su tamaño (26 MB) permite cargarlo en memoria de un dispositivo embebido para etiquetar fotogramas o imágenes de sensores en local sin depender de la nube.
- Filtrado previo en pipelines de visión: usar la salida top-1 como etapa de descarte rápido (por ejemplo, separar imágenes de producto de imágenes de fondo) antes de enviar solo las candidatas a un modelo mayor.
- Control de calidad industrial: clasificar piezas o superficies en categorías de defecto definidas como clases de un fine-tuning posterior sobre el backbone congelado.
- Moderación de contenido en primera línea: cribar imágenes por clase antes de un clasificador específico de contenido sensible, aprovechando el coste de inferencia bajo.
- Etiquetado automático de datasets: preetiquetar grandes volúmenes de imágenes con las 1.000 clases de ImageNet para acelerar la anotación manual posterior.
- Benchmark de despliegue: servir como caso de referencia para validar el toolchain de Mobilint (release check 1.5.1) y comparar la retención de precisión (99,55 %) entre el checkpoint `timm` original y el MXQ compilado.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,821 | `imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000` (50.000 muestras) |
| Retención de top-1 respecto al checkpoint original | 99,551 % | Release check 1.5.1, run `20261205T111608Z-eab183ea` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto pesa 26.025.880 bytes (≈26 MB) en formato MXQv7, por lo que la huella de pesos es pequeña; la memoria de activaciones depende de la resolución de entrada, que no se especifica.
- GPU recomendadas: no disponible. El formato MXQv7 está orientado al acelerador Aries-RB de Mobilint; no se declara compatibilidad con GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no disponible. Al no publicarse pesos en safetensors ni ONNX estándar en este repositorio, no se puede ejecutar directamente con PyTorch, llama.cpp u Ollama.
- Opciones de despliegue: runtime `mobilint` sobre Aries-RB, con los modos `single`, `multi`, `global4` y `global8`. Para el checkpoint original en PyTorch, el despliegue habitual sería vía `timm` (fuera de este repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/gc_efficientnetv2_rw_t_agc_in1k` | no disponible | no disponible | 0,821 (release check) | Apache-2.0 | MXQv7 para Aries-RB |
| `timm/gc_efficientnetv2_rw_t.agc_in1k` | no disponible | no disponible | no disponible en la información | Apache-2.0 | PyTorch vía `timm` |
| EfficientNetV2-S (`timm`) | no disponible | no disponible | no disponible en la información | Apache-2.0 | PyTorch vía `timm` |
| ConvNeXt-T (`timm`) | no disponible | no disponible | no disponible en la información | Apache-2.0 | PyTorch vía `timm` |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; solo se conoce la precisión del artefacto de Mobilint.

## Limitaciones y advertencias

- El repositorio no incluye pesos en formatos estándar (safetensors, ONNX, GGUF): solo el MXQv7 propietario, lo que limita su uso fuera del runtime de Mobilint y del acelerador Aries-RB.
- La licencia Apache-2.0 cubre el código de `timm` y, según la model card, el checkpoint; no se registró un análisis de términos del dataset ImageNet-1k en el onboarding, por lo que el uso comercial de los pesos hereda la incertidumbre sobre las condiciones del conjunto de entrenamiento.
- El modelo está entrenado exclusivamente sobre ImageNet-1k: su vocabulario de salida son 1.000 clases fijas y no generaliza a categorías fuera de ese conjunto sin fine-tuning.
- No hay información sobre sesgos de clase, robustez ante dominios desplazados ni comportamiento con imágenes fuera de distribución.
- Es un artefacto de release check con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan la resolución de entrada, la normalización esperada ni el preprocesado; hay que consultar la model card del checkpoint original de `timm` para obtenerlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/gc_efficientnetv2_rw_t_agc_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/gc_efficientnetv2_rw_t.agc_in1k/tree/58c5acd46961e8dc82f4565b4b0c9d98b61bc7bc
- Model card del checkpoint original: https://huggingface.co/timm/gc_efficientnetv2_rw_t.agc_in1k/blob/58c5acd46961e8dc82f4565b4b0c9d98b61bc7bc/README.md
- Repositorio `pytorch-image-models` (timm): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/gc_efficientnetv2_rw_t_agc_in1k
