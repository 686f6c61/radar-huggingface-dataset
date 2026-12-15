# mobilint/nfnet_l0_ra2_in1k

## Resumen

`mobilint/nfnet_l0_ra2_in1k` es un checkpoint de clasificacion de imagenes basado en la arquitectura NFNet-L0, derivado del modelo original `timm/nfnet_l0.ra2_in1k` de la libreria `pytorch-image-models` (timm). Lo publica la organizacion mobilint como una conversion empaquetada en su formato propietario MXQv7, orientada a su toolchain de compilacion e inferencia (mencionada como "aries-rb" y "mobilint").

El modelo resuelve la tarea de clasificacion de imagenes en 1.000 clases de ImageNet-1k. Su relevancia practica no esta en la arquitectura en si (que es un clasificador convolucional ya conocido y ampliamente disponible en timm), sino en que viene precompilado y verificado contra el toolchain de mobilint, con metricas de retencion de precision documentadas y modos de ejecucion definidos (`single`, `multi`, `global4`, `global8`).

El repositorio ocupa aproximadamente 0,1 GB y el artefacto principal pesa 57.600.298 bytes (~55 MB). No es un modelo de lenguaje: no genera texto ni soporta instrucciones, y su uso se limita a inferencia de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NFNet-L0 (Normalizer-Free Network, convolucional, sin normalizacion por lotes) |
| Parametros totales | no disponible (el checkpoint MXQ compilado ocupa 57.600.298 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica) |
| Tipos de cuantizacion | no disponible (formato compilado MXQv7; no se detallan precisiones) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint); el modelo original upstream esta en formato timm/PyTorch |

## Arquitectura y entrenamiento

NFNet (Normalizer-Free Network) es una familia de redes convolucionales que elimina las capas de normalizacion por lotes (BatchNorm), sustituyendolas por tecnicas de escalado de pesos y ajuste de la tasa de aprendizaje (Scaled Weight Standardization, entre otras). Esto permite entrenar con lotes grandes sin comprometer la precision y mejora la estabilidad en inferencia. La variante L0 es la mas pequena de la familia y corresponde a un regimen de computo bajo.

El entrenamiento upstream se realizo sobre ImageNet-1k (1,28 millones de imagenes de entrenamiento, 50.000 de validacion en 1.000 clases). El sufijo `ra2_in1k` indica que se aplico un esquema de aumentacion de datos RandAugment con dos operaciones (`ra2`) sobre ImageNet-1k. No se dispone en la informacion proporcionada de detalles sobre el numero de epocas, la composicion exacta del dataset ni si hubo tecnicas adicionales como destilacion o ajuste fino. La publicacion de mobilint no reporta entrenamiento propio: es una conversion del checkpoint de timm.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k (top-1 accuracy de 0,82696 sobre las 50.000 muestras de validacion segun el release check).
- Extraccion de caracteristicas visuales (representaciones intermedias) si se accede a las capas del modelo original.
- Inferencia compilada en el formato MXQv7 de mobilint, con modos de ejecucion `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo de pensamiento (thinking mode), audio ni video.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware mobilint: el checkpoint viene precompilado en MXQv7 y verificado contra el toolchain (release check 1.5.1), lo que permite desplegarlo directamente en los aceleradores o NPU de mobilint sin pasar por el flujo de compilacion desde PyTorch.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias de ImageNet para descartar o etiquetar contenido antes de almacenarlo o mostrarlo, aprovechando la baja huella de memoria (~55 MB).
- Etiquetado automatico de catalogos de producto: asignar categorias aproximadas a imagenes de inventario o e-commerce usando las clases de ImageNet como taxonomia base, con un modelo ligero que cabe en dispositivos de borde.
- Preprocesado para pipelines de vision mas complejos: usar el modelo como extractor de caracteristicas o como filtro rapido que descarte imagenes irrelevantes antes de pasar a un modelo mayor (deteccion, segmentacion, VLM).
- Clasificacion en dispositivos de borde (edge): al ser un NFNet-L0 con un artefacto de ~55 MB, es adecuado para camaras inteligentes, drones o sensores industriales que clasifican escenas localmente sin conexion a la nube.
- Validacion y benchmarking de toolchains de compilacion: el repositorio documenta el SHA-256, el run_id del release check y la retencion de precision (99,93 % respecto al modelo de referencia), por lo que sirve como caso de prueba reproducible para verificar la fidelidad de una compilacion MXQ.
- Investigacion en arquitecturas sin normalizacion: como punto de partida para experimentos que comparan NFNet con ResNet o ConvNeXt en regimenes de bajo computo, dado que el checkpoint upstream es de acceso publico en timm.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto |
|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,82696 (82,70 %) | validacion, 50.000 muestras |
| ImageNet-1k | retencion de top-1 tras compilacion | 99,9299 % | respecto al modelo de referencia |

Los datos provienen del release check 1.5.1 de mobilint (run `20261205T111608Z-eb5610cc`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de top-5, throughput ni latencia, ni comparativas con otros modelos en el mismo documento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 57.600.298 bytes (~55 MB), por lo que la huella de memoria del modelo es del orden de decenas de MB, mas las activaciones de inferencia (no cuantificadas).
- GPU recomendadas: no disponible. El formato MXQv7 y la libreria `mobilint` apuntan a hardware y toolchain de mobilint (mencionado como "aries-rb"), no a GPU convencionales.
- Cabe en GPU de consumo: no se documenta soporte para GPU consumer (RTX 4090, etc.) en la informacion proporcionada. El modelo upstream en timm puede ejecutarse en cualquier GPU con PyTorch, pero esta publicacion concreta esta orientada a la toolchain de mobilint.
- Opciones de despliegue: toolchain de mobilint (libreria `mobilint`, formato MXQv7, modos `single`, `multi`, `global4`, `global8`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican a este modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ImageNet-1k top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/nfnet_l0_ra2_in1k | no disponible | no aplica | 0,82696 (release check mobilint) | apache-2.0 | Hugging Face, formato MXQv7 |
| timm/nfnet_l0.ra2_in1k | no disponible en la informacion | no aplica | no disponible en la informacion | apache-2.0 | Hugging Face, formato timm/PyTorch |
| Otras variantes NFNet (F1-F6) | no disponible | no aplica | no disponible | apache-2.0 (timm) | Hugging Face / timm |
| Otros clasificadores ligeros de timm (p. ej. ResNet, ConvNeXt) | no disponible | no aplica | no disponible | variable (MIT/Apache-2.0) | Hugging Face / timm |

La comparativa se limita al modelo upstream de timm, que es la fuente directa. No se dispone de datos de benchmarks de alternativas en la informacion proporcionada, por lo que no se incluyen cifras comparativas que no esten respaldadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada. Al estar entrenado solo con ImageNet-1k, hereda los sesgos de clase y de representacion de ese dataset (desequilibrio entre categorias, sesgos geograficos y culturales en las imagenes).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en clasificacion: el modelo siempre asigna una de las 1.000 clases, incluso ante imagenes fuera de dominio, con confianza potencialmente alta e incorrecta.
- Limitaciones de contexto o idioma: no procesa lenguaje; las etiquetas de salida estan en ingles (nombres de clases de ImageNet). No hay soporte multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantia. La model card advierte de que la licencia upstream de timm (codigo Apache-2.0) sigue siendo aplicable y que la publicacion no concede derechos adicionales. No se registraron terminos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un uso comercial.
- Caveat de produccion: el formato MXQv7 es propietario de mobilint y requiere su toolchain y hardware compatible; no es portable a stacks estandar como PyTorch, ONNX Runtime o TensorRT sin reconversion. Si se necesita portabilidad, conviene usar el checkpoint upstream de timm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es 2026-12-15; es una publicacion reciente y sin validacion comunitaria.
- La informacion de parametros totales, cuantizacion y latencia no esta disponible, lo que limita la planificacion de capacidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/nfnet_l0_ra2_in1k
- Modelo upstream en timm: https://huggingface.co/timm/nfnet_l0.ra2_in1k/blob/caf266b27d9f5b05b87bffd0fba0207b45dd86ec/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/nfnet_l0_ra2_in1k
