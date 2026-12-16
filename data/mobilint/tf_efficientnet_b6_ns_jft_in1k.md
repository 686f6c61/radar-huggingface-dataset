# mobilint/tf_efficientnet_b6_ns_jft_in1k

## Resumen

`mobilint/tf_efficientnet_b6_ns_jft_in1k` es una conversión al formato MXQ de Mobilint del checkpoint `tf_efficientnet_b6.ns_jft_in1k` de la librería `timm` (Hugging Face PyTorch Image Models). Se trata de un clasificador de imágenes EfficientNet-B6 entrenado con Noisy Student y preentrenamiento JFT, posteriormente ajustado sobre ImageNet-1k. El modelo original lo mantiene el equipo de `timm`, mientras que esta publicación la realiza Mobilint como artefacto compilado para sus aceleradores ARIES-RB.

Su relevancia es práctica: no es un modelo nuevo, sino un paquete de despliegue. El repositorio incluye el modelo compilado en MXQv7 (56.894.774 bytes, aproximadamente 0,1 GB) junto con una verificación de release (release check 1.5.1, run `20261205T111608Z-2d200e66`) que reporta una precisión top-1 de 0,85958 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,42 % respecto al modelo de referencia. Esto permite a desarrolladores que trabajan con hardware Mobilint disponer de un clasificador de imágenes listo para ejecutar sin pasar por el proceso de compilación.

El modelo cubre la tarea de clasificación de imágenes en 1.000 clases (ImageNet-1k) y se distribuye bajo licencia Apache-2.0. No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B6 (red convolucional con escalado compuesto), variante Noisy Student con preentrenamiento JFT |
| Parametros totales | no disponible (el checkpoint compilado ocupa 56.894.774 bytes en MXQv7) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet-1k en inglés) |
| Licencia | Apache-2.0 (código de timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (formato compilado de Mobilint); el checkpoint original de timm está en formato PyTorch/safetensors, no incluido en este repo |

## Arquitectura y entrenamiento

EfficientNet-B6 es una red neuronal convolucional que aplica escalado compuesto uniforme de profundidad, anchura y resolución. La variante `ns_jft_in1k` corresponde al esquema Noisy Student: un modelo profesor se entrena primero con datos etiquetados y datos no etiquetados de JFT, y el estudiante se entrena con ruido (dropout, data augmentation, stochastic depth) sobre las predicciones del profesor. El ajuste final se realiza sobre ImageNet-1k, lo que explica la precisión top-1 reportada de 0,85958.

El paquete de Mobilint no modifica la arquitectura: compila el checkpoint de timm a MXQv7 con el esquema de inferencia `all` y lo valida con su toolchain (hash `2ce0bc8a4676`). El JSON de release check documenta el conjunto de evaluación (`imagenet/val/all-50000`), hashes de anotaciones y de lista de muestras, y la retención del 99,42 % en top-1. No se documentan en la información disponible detalles sobre hiperparámetros de entrenamiento, número de tokens o pasos, ni sobre el proceso de destilación más allá de lo que implica el nombre del checkpoint.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre imágenes individuales o por lotes, según los modos soportados (`single`, `multi`, `global4`, `global8`).
- Ejecución compilada para aceleradores ARIES-RB de Mobilint mediante la librería `mobilint`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, audio ni tool calling.
- No dispone de modo de pensamiento ni de capacidades de agentes.
- Capacidad multilingüe: no aplica; las etiquetas de salida son las clases de ImageNet-1k.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el modelo se carga en formato MXQv7 y se ejecuta con la librería `mobilint` en aceleradores ARIES-RB, evitando recompilar el checkpoint de timm en cada despliegue.
- Etiquetado automático de conjuntos de datos: usar el clasificador para preetiquetar imágenes con las 1.000 clases de ImageNet-1k y reducir el trabajo manual de anotación antes de un ajuste fino posterior.
- Moderación de contenido por categoría visual: integrar el modelo en un pipeline que filtre imágenes por clase (por ejemplo, armas, animales, vehículos) como primera capa de triaje antes de una revisión humana.
- Sistemas de búsqueda y organización de imágenes: generar etiquetas de clase para indexar catálogos fotográficos o bibliotecas de medios y habilitar búsqueda por categoría.
- Control de calidad en líneas de inspección visual: clasificar productos o piezas en categorías conocidas y detectar desviaciones respecto a las clases esperadas en un entorno industrial.
- Validación de pipelines de despliegue: usar el release check documentado (top-1 0,85958 sobre 50.000 muestras de ImageNet) como referencia para verificar que la compilación y el runtime de Mobilint producen resultados correctos tras una actualización de toolchain.
- Benchmarking de aceleradores: emplear el modelo como carga de trabajo estándar de clasificación de imágenes para medir latencia y throughput en ARIES-RB con los distintos modos de ejecución.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,85958 | ImageNet-1k (val) | 50.000 |
| Retención top-1 | 99,4216845173379 % | ImageNet-1k (val) | 50.000 |

Datos del release check 1.5.1, run `20261205T111608Z-2d200e66`, toolchain `2ce0bc8a4676`, protocolo `imagenet/imagenet-top1@1`. No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint compilado ocupa 56.894.774 bytes (aproximadamente 54 MB), pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: el artefacto está orientado a aceleradores ARIES-RB de Mobilint; no se documenta compatibilidad con GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no disponible; la información no indica soporte para CUDA ni para GPUs de consumo.
- Opciones de despliegue: librería `mobilint` con el formato MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/tf_efficientnet_b6_ns_jft_in1k | no disponible (MXQv7, 54 MB) | no aplica | 0,85958 (reportado en release check) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/tf_efficientnet_b6.ns_jft_in1k | no disponible en la información | no aplica | no disponible en la información | apache-2.0 (según model card) | Hugging Face, checkpoint original de timm |
| EfficientNet-B6 estándar (sin Noisy Student) | no disponible en la información | no aplica | no disponible en la información | no disponible | no disponible |

La comparativa se limita al checkpoint original de timm, del que deriva este paquete. No se dispone de datos de otros clasificadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes: no genera texto ni responde instrucciones; cualquier uso fuera de clasificación en las 1.000 clases de ImageNet-1k requiere reentrenamiento.
- Sesgos: no se documentan análisis de sesgo; al estar entrenado sobre ImageNet-1k y JFT, hereda los sesgos de etiquetado y de representación de esos conjuntos.
- Riesgo de error: la precisión top-1 reportada es 0,85958, lo que implica aproximadamente un 14 % de errores en validación de ImageNet; en dominios distintos la precisión puede degradarse.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de timm sigue siendo aplicable y esta publicación no concede derechos adicionales. No se registró un hallazgo sobre los términos del dataset de entrenamiento (imagenet-1k).
- Formato propietario: el artefacto está en MXQv7 y depende de la librería `mobilint` y de hardware ARIES-RB; no es directamente utilizable en un entorno PyTorch estándar sin el checkpoint original de timm.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es inexistente.
- Los modos de ejecución (`single`, `multi`, `global4`, `global8`) no están documentados en detalle en la información disponible; su comportamiento y su impacto en precisión o latencia no se especifican.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnet_b6_ns_jft_in1k
- Checkpoint original de timm: https://huggingface.co/timm/tf_efficientnet_b6.ns_jft_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnet_b6_ns_jft_in1k
