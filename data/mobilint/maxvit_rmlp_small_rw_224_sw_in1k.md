# mobilint/maxvit_rmlp_small_rw_224_sw_in1k

## Resumen

`mobilint/maxvit_rmlp_small_rw_224_sw_in1k` es una conversión y verificación de despliegue del conocido clasificador de imágenes MaxViT-Small (`maxvit_rmlp_small_rw_224.sw_in1k`) del repositorio `pytorch-image-models` (timm) de Hugging Face, publicada por Mobilint. No es un modelo nuevo: es un artefacto empaquetado en el formato propietario MXQv7 (extensión `.mxq`) que Mobilint usa para su acelerador NPU Aries-RB, acompañado de un informe de verificación de precisión sobre ImageNet-1k.

El modelo original es un clasificador de imágenes de 224x224 píxeles con arquitectura MaxViT (híbrido de atención local por ventanas y atención global por bloques, con Relative Multi-Layer Perceptron y pesos preentrenados con esquema `rw` de timm). Se entrenó sobre ImageNet-1k (1000 clases) y su interés aquí es doble: por un lado, sirve como referencia de precisión top-1 (84,308 % sobre las 50 000 imágenes de validación de ImageNet-1k, con una retención del 99,79 % respecto al original); por otro, demuestra el flujo de compilación de Mobilint para llevar modelos timm a su NPU.

La relevancia práctica es acotada: no está pensado para inferencia en GPU o CPU con PyTorch, sino para ejecutarse en hardware Aries-RB mediante la librería `mobilint`. Quien busque el modelo clásico debe usar el checkpoint de timm; quien tenga hardware Mobilint encontrará aquí un artefacto ya validado y con hash publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MaxViT (MaxViT-Small, variante `rmlp` con Relative Multi-Layer Perceptron) |
| Parámetros totales | no disponible en la información proporcionada |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes, entrada 224x224) |
| Tipos de cuantización | no disponible; el artefacto se distribuye compilado en formato MXQv7 con modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (tarea de visión; etiquetas de clase en inglés estándar de ImageNet-1k) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara `apache-2.0`) |
| Formato de pesos | MXQv7 (`.mxq`, 100 689 732 bytes); el upstream timm usa safetensors/PyTorch |

## Arquitectura y entrenamiento

MaxViT combina dos mecanismos de atención en un mismo bloque: atención por ventanas locales (que restringe el coste cuadrático a parches dentro de una ventana) y atención global por bloques (*grid attention*), que reduce la resolución espacial antes de aplicar atención completa. Esto da un modelo híbrido tipo transformer con coste lineal aproximado respecto a la resolución y buen compromiso entre precisión y eficiencia en clasificación de imágenes. La variante `rmlp` sustituye el MLP estándar por un Relative Multi-Layer Perceptron, y el sufijo `rw` indica el esquema de pesos preentrenados de timm (pesos ajustados con recetas de *weight decay* y regularización propias del zoo). La entrada es de 224x224 píxeles.

El entrenamiento del checkpoint original es sobre ImageNet-1k, según declara la model card (1000 clases, sin términos de dataset registrados en el onboarding de Mobilint). No se documentan en la información disponible el número de tokens/imágenes vistas, la composición exacta del dataset, ni si hubo RLHF/DPO (no aplica en clasificación). La conversión de Mobilint no reentrena: compila el grafo a MXQv7 y valida la precisión resultante. Según el informe de release check 1.5.1 (run `20261205T111608Z-0d47faff`, toolchain `2ce0bc8a4676`), sobre las 50 000 muestras de validación de ImageNet se obtiene una precisión top-1 de 0,84308, con una retención del 99,79 % respecto al modelo de referencia.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (entrada 224x224).
- Extracción de características visuales (el backbone MaxViT es reutilizable, aunque esta ficha solo documenta la cabeza de clasificación).
- Ejecución en NPU Aries-RB de Mobilint mediante la librería `mobilint`, con modos de compilación `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente discriminativo de visión.
- No incluye modo *thinking*, visión generativa, audio ni detección/segmentación (solo etiqueta de clase global).

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint Aries-RB: el artefacto MXQv7 ya está compilado y validado (top-1 84,308 % en ImageNet-1k), por lo que se puede desplegar directamente con la librería `mobilint` sin pasar por PyTorch.
- Filtrado y moderación de contenido visual en el borde: al ser un modelo pequeño (repo de 0,1 GB) y ejecutarse en NPU de bajo consumo, es adecuado para preclasificar imágenes en dispositivos o gateways antes de enviarlas a un modelo mayor.
- Etiquetado automático de catálogos de producto: las 1000 clases de ImageNet cubren categorías de objetos cotidianos, animales, vehículos y escenas, suficientes para un primer etiquetado masivo de imágenes de inventario.
- Búsqueda visual por similitud: usando las características del backbone MaxViT como embedding y comparando con índice vectorial, se pueden construir sistemas de recuperación de imágenes por contenido.
- Control de calidad en líneas de inspección: clasificación de piezas o defectos visuales reentrenando la cabeza sobre un dataset propio, aprovechando el backbone preentrenado en ImageNet-1k.
- Benchmark de referencia para validar el toolchain de Mobilint: el informe de release check (run `20261205T111608Z-0d47faff`, toolchain `2ce0bc8a4676`) y el SHA-256 publicado permiten comprobar que una nueva versión del compilador no degrada la precisión.
- Prototipado de pipelines de visión en investigación: comparar la precisión de MaxViT-Small frente a otros backbones timm antes de decidir la arquitectura definitiva.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50 000 muestras) | Top-1 accuracy | 0,84308 (84,308 %) | Release check 1.5.1, run `20261205T111608Z-0d47faff`, toolchain `2ce0bc8a4676` |
| ImageNet-1k (val) | Retención top-1 | 99,7917 % | Respecto al checkpoint de referencia timm |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que además no aplican a un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQv7 ocupa 100 689 732 bytes (aproximadamente 96 MiB), lo que da una cota inferior del espacio de pesos; el consumo real depende de los buffers de activación y del modo de compilación.
- GPU recomendadas: no aplica; el artefacto está compilado para la NPU Aries-RB de Mobilint y se ejecuta con la librería `mobilint`, no con CUDA.
- Cabe en GPU de consumo: no aplica al artefacto MXQv7. El checkpoint original de timm (MaxViT-Small, 224x224) es lo bastante pequeño para ejecutarse en GPU de consumo, pero esta ficha no documenta requisitos de VRAM para esa ruta.
- Opciones de despliegue: librería `mobilint` sobre Aries-RB con los modos `single`, `multi`, `global4` y `global8`. Para el modelo original, el repositorio `pytorch-image-models` (timm) es la vía de referencia; no se documentan aquí despliegues con vLLM, llama.cpp, Ollama o TGI (no aplican a clasificación de imágenes).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mobilint/maxvit_rmlp_small_rw_224_sw_in1k` (este) | no disponible | 224x224 | no aplica | 84,308 % (release check 1.5.1) | Apache-2.0 | MXQv7 para Aries-RB |
| `timm/maxvit_rmlp_small_rw_224.sw_in1k` | no disponible | 224x224 | no aplica | no disponible en esta ficha | Apache-2.0 | safetensors/PyTorch (timm) |
| Otros backbones timm (ConvNeXt, Swin, ViT) | no disponible | 224x224 | no aplica | no disponible | Apache-2.0 en su mayoría | timm |

La comparativa se limita al modelo upstream y a la familia timm porque la información proporcionada no incluye resultados de terceros. La diferencia clave entre este artefacto y el checkpoint de timm no es de precisión (la retención es del 99,79 %), sino de formato y hardware objetivo: MXQv7 para Aries-RB frente a pesos PyTorch/safetensors para GPU o CPU.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo entrenado por Mobilint: cualquier mejora o corrección debe hacerse en el checkpoint upstream de timm y recompilarse.
- El formato MXQv7 es propietario y solo se ejecuta con la librería `mobilint` sobre hardware Aries-RB; no es portable a GPU, CPU ni a otros aceleradores sin reconversión.
- Precisión top-1 de 84,308 % sobre ImageNet-1k: es un clasificador de 1000 clases fijas, no un modelo abierto de vocabulario; no detecta objetos fuera de esas clases ni localiza su posición.
- Sesgos conocidos: los hereda de ImageNet-1k (sesgo hacia categorías occidentales, desbalance de clases, etiquetas ruidosas). No se documentan análisis de sesgo específicos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay riesgo de clasificación errónea en imágenes fuera de distribución o con oclusiones; la confianza del softmax no debe interpretarse como calibración fiable sin validación propia.
- Limitaciones de contexto e idioma: la entrada es una imagen de 224x224; no hay ventana de contexto textual ni soporte multilingüe.
- Licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que los términos del dataset de entrenamiento (ImageNet-1k) no se registraron en el onboarding; conviene revisar las condiciones de uso de ImageNet-1k antes de un despliegue comercial.
- Caveat de producción: el artefacto se publica con 0 descargas y 0 likes y fue creado el 2026-12-15; verificar el SHA-256 (`1078b048c9e06dcf6308d8774982a78a3e7913f5f126ab75c9440780214b5303`) antes de desplegar y comprobar que la versión del toolchain (`2ce0bc8a4676`) coincide con la del entorno de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/maxvit_rmlp_small_rw_224_sw_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/maxvit_rmlp_small_rw_224.sw_in1k/blob/21d6eaffb198621571f868e06a5ed3bae6861e8e/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxvit_rmlp_small_rw_224_sw_in1k
