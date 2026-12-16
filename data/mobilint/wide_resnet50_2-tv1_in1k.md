# mobilint/Wide_ResNet50_2.tv1_in1k

## Resumen

Wide_ResNet50_2.tv1_in1k es una version cuantizada y compilada del modelo de clasificacion de imagenes Wide ResNet-50-2 de torchvision (timm/wide_resnet50_2.tv_in1k), publicada por Mobilint para su plataforma de aceleracion Aries-RB. El modelo original es una red neuronal convolucional (CNN) de tipo ResNet con el bloque "wide" duplicado en anchura, entrenada sobre ImageNet-1k; esta ficha distribuye el artefacto compilado en formato propietario MXQv7, no los pesos en PyTorch o safetensors.

El paquete incluye el binario MXQ (70.292.669 bytes, SHA-256 b8a35593510342637e77440db4311774d525c77ab5441ceea36b12bcc2cdf6f6) junto con metadatos de evaluacion de la release check 1.5.1, que reporta una precision top-1 de 0,78394 sobre las 50.000 imagenes de validacion de ImageNet. La retencion de precision respecto al modelo base es del 99,885 %, lo que indica una perdida minima por la cuantizacion asimetrica (variante c0923-asym-qronos).

Su relevancia es acotada pero clara: sirve como referencia de despliegue de un clasificador CNN clasico cuantizado sobre hardware Aries-RB, con modos de ejecucion single, multi, global4 y global8. No es un modelo generativo ni un LLM, por lo que no aplica la mayoria de las secciones tipicas de una ficha de modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet "wide" (Wide ResNet-50-2, bloques residuales con anchura duplicada) |
| Parametros totales | no disponible (el modelo base timm/wide_resnet50_2.tv_in1k tiene aproximadamente 68,9 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | Cuantizacion asimetrica, variante "c0923-asym-qronos"; formato MXQv7 |
| Idiomas soportados | no disponible (no aplica; etiquetas de clase de ImageNet en ingles) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); el modelo base esta en formato timm/PyTorch |
| Tamano del repositorio | 0,8 GB |
| Tamano del artefacto MXQ | 70.292.669 bytes (~67 MiB) |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| Pipeline | image-classification |
| Modelo base | timm/wide_resnet50_2.tv_in1k (relacion: quantized) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Wide ResNet-50-2, una ResNet-50 en la que se duplica el numero de canales por bloque (factor de anchura 2), lo que incrementa la capacidad representativa a costa de mas parametros y FLOPs. El modelo base procede de torchvision (https://github.com/pytorch/vision) y fue entrenado sobre ImageNet-1k con el pipeline estandar de timm; la model card no detalla el numero de tokens, la composicion del dataset ni si hubo tecnicas de aumento o regularizacion especificas.

La innovacion de esta publicacion no esta en el entrenamiento sino en la compilacion: Mobilint convierte el modelo a su formato MXQv7 mediante un toolchain con hash 2ce0bc8a4676 (release 1.5.1) y lo evalua con un protocolo reproducible (imagenet-top1@1 sobre el conjunto val/all-50000). La cuantizacion asimetrica "c0923-asym-qronos" reduce el modelo a ~67 MiB manteniendo el 99,885 % de la precision top-1 del original. Los modos single, multi, global4 y global8 permiten repartir la inferencia entre distintos numeros de nucleos o instancias del acelerador Aries-RB.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (protocolo imagenet-top1@1).
- Inferencia sobre hardware Aries-RB en cuatro modos de ejecucion: single, multi, global4 y global8.
- Ejecucion cuantizada en formato MXQv7 con precision top-1 de 0,78394 sobre 50.000 muestras de validacion.
- No soporta generacion de texto, codigo, matematicas, vision-lenguaje, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador de imagenes.
- No dispone de modo "thinking", audio ni capacidades multilingues.

## Casos de uso

- Clasificacion de imagenes en produccion sobre aceleradores Aries-RB: el artefacto MXQv7 se carga directamente en el runtime de Mobilint y ofrece 0,78394 de top-1 en ImageNet, suficiente para tareas de etiquetado generico de imagenes en el borde.
- Filtrado y moderacion de contenido visual: como clasificador de 1.000 clases, puede usarse como primera etapa para detectar categorias sensibles antes de pasar a un modelo mas costoso.
- Organizacion automatica de bibliotecas de fotos o catalogos de producto: la inferencia en modo single o multi permite procesar lotes de imagenes con baja latencia en dispositivos Aries-RB.
- Benchmarking de hardware y toolchain: el paquete incluye metadatos de release check (run 20261205T091501Z-89dbf94b) que permiten reproducir la evaluacion y comparar el rendimiento de distintas versiones del compilador o de los modos de ejecucion.
- Validacion de pipelines de cuantizacion: la retencion del 99,885 % de top-1 sirve como referencia para medir el impacto de la cuantizacion asimetrica en un CNN clasico.
- Clasificacion embebida de bajo consumo: con ~67 MiB de artefacto, el modelo cabe en memoria de dispositivos con recursos limitados y puede ejecutarse en modo global8 para maximizar el paralelismo.
- Investigacion en vision por computador: util como baseline cuantizado para comparar arquitecturas CNN frente a ViT en tareas de clasificacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,78394 | val/all-50000 | Release check 1.5.1, run 20261205T091501Z-89dbf94b |
| ImageNet-1k | Retencion de top-1 vs. base | 99,885 % | val/all-50000 | Respecto al modelo sin cuantizar |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto MXQ ocupa ~67 MiB, por lo que la huella de memoria es pequena, pero no se especifica el consumo exacto del runtime.
- GPU recomendadas: el modelo esta compilado para la plataforma Aries-RB de Mobilint; no se indica compatibilidad con GPU convencionales (A100, H100, RTX 4090) ni con CPU.
- Cabe en GPU de consumo: no disponible; no se confirma soporte en GPUs consumer.
- Opciones de despliegue: runtime de Mobilint para Aries-RB en los modos single, multi, global4 y global8; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador CNN en formato MXQ).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Wide_ResNet50_2.tv1_in1k | no disponible (~68,9 M en el base) | no aplica | Top-1 0,78394 en ImageNet-1k (cuantizado) | BSD-3-Clause | Hugging Face, formato MXQv7 |
| timm/wide_resnet50_2.tv_in1k | ~68,9 M (dato no confirmado en la informacion) | no aplica | no disponible en la informacion | no disponible | Hugging Face, formato timm/PyTorch |
| Otras variantes cuantizadas de ResNet-50 | no disponible | no aplica | no disponible | no disponible | no disponible |

La unica comparativa solida que permite la informacion es frente al modelo base timm/wide_resnet50_2.tv_in1k, del que este artefacto es una version cuantizada con una retencion de precision del 99,885 %. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto esta en formato propietario MXQv7 y solo es utilizable con el runtime de Mobilint sobre Aries-RB; no es cargable directamente en PyTorch, ONNX Runtime, TensorRT ni otros frameworks sin reconversion.
- La model card no documenta sesgos del modelo base ni del proceso de cuantizacion; al tratarse de un clasificador ImageNet, hereda los sesgos de las clases y del dataset original.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en clases ambiguas o fuera de distribucion; la top-1 de 0,78394 implica un 21,6 % de errores en ImageNet.
- No hay informacion sobre el rendimiento en dominios distintos de ImageNet (imagenes medicas, satelitales, etc.).
- La licencia BSD-3-Clause permite uso comercial con atribucion, pero conviene verificar las condiciones del runtime y del hardware Aries-RB, que no se detallan en la model card.
- El modelo no soporta texto, audio ni tareas multimodales; cualquier uso fuera de clasificacion de imagenes requiere otro modelo.
- El repositorio tiene 9 descargas y 0 likes, lo que sugiere una adopcion muy limitada y poca validacion comunitaria.
- La fecha de actualizacion indicada (2026-12-16) es posterior a la de creacion (2025-12-10); conviene comprobar la version del toolchain (2ce0bc8a4676) antes de reproducir resultados.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Wide_ResNet50_2.tv1_in1k
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/Wide_ResNet50_2_IMAGENET1K_V1
- Codigo fuente del modelo base (torchvision): https://github.com/pytorch/vision
- Modelo base en Hugging Face: https://huggingface.co/timm/wide_resnet50_2.tv_in1k
