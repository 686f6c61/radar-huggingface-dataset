# mobilint/ShuffleNet_V2_X0_5_IMAGENET1K_V1

## Resumen

ShuffleNet_V2_X0_5_IMAGENET1K_V1 es una adaptación del modelo ShuffleNetV2 con factor de ancho 0,5 y pesos preentrenados en ImageNet-1K, publicada por Mobilint como artefacto listo para su compilación y despliegue en su cadena de herramientas. El modelo original procede del repositorio `pytorch/vision`, y en este repositorio se distribuye en formato MXQ, el formato de pesos propio de Mobilint para su runtime.

Se trata de un clasificador de imágenes CNN ligero, diseñado para inferencia de bajo coste computacional en dispositivos con recursos limitados. Su relevancia radica en que permite ejecutar un clasificador de 1.000 clases con un presupuesto de parámetros y operaciones muy reducido, y en que la release check publicada reporta una precisión top-1 de 0,59838 sobre los 50.000 ejemplos de validación de ImageNet, con una retención del 98,82 % respecto al modelo de referencia.

La publicación incluye metadatos de compilación, modos de núcleo soportados (`single`, `multi`, `global4`, `global8`) y hashes de verificación, lo que facilita la reproducibilidad del artefacto en pipelines de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ShuffleNetV2 (CNN con channel shuffle y bloques de unidades duales), variante X0_5 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 compilado; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (artefacto de 2.404.565 bytes); origen ONNX segun etiquetas del repo |

## Arquitectura y entrenamiento

El modelo es una red convolucional ShuffleNetV2 con factor de ancho 0,5, la variante mas pequena de la familia. ShuffleNetV2 introduce unidades duales con un camino de identidad y un camino de transformacion, y sustituye las convoluciones agrupadas por un mecanismo de *channel shuffle* que mezcla la informacion entre grupos de canales a bajo coste. El factor de ancho 0,5 reduce a la mitad los canales de las capas respecto a la variante base, lo que disminuye de forma marcada el numero de operaciones y de parametros.

Los pesos proceden de `pytorch/vision` y fueron entrenados sobre ImageNet-1K (1.000 clases). La model card no detalla el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de ajuste adicionales; esa informacion no esta disponible. El artefacto publicado por Mobilint es el resultado de una release check (version 1.5.1, run `20261205T091459Z-41a5fc6b`, toolchain `2ce0bc8a4676`) que compila el modelo a MXQv7 y evalua su precision sobre el conjunto de validacion completo de ImageNet (50.000 muestras).

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1K.
- Inferencia de bajo coste computacional, adecuada para dispositivos con presupuesto reducido de CPU/GPU/NPU.
- Ejecucion en los modos de nucleo `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- Verificacion de integridad mediante SHA-256 del artefacto MXQ.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de vision generativa ni de etiquetas think.

## Casos de uso

- Clasificacion de imagenes en el borde: el modelo puede ejecutarse en dispositivos con recursos limitados para etiquetar fotografias en 1.000 categorias, aprovechando su reducido tamano de artefacto (2,4 MB en MXQ).
- Filtrado y triaje de contenidos: en pipelines de moderacion o catalogacion, sirve como primera etapa para descartar o etiquetar imagenes antes de pasar a modelos mas costosos.
- Indexado y organizacion de bibliotecas de imagenes: permite asignar categorias a grandes volumenes de imagenes con un coste de inferencia minimo.
- Verificacion de pipelines de compilacion: el artefacto y sus hashes permiten validar que una toolchain de Mobilint reproduce la precision esperada (top-1 0,59838) antes de desplegar otros modelos.
- Prototipado de aplicaciones de vision: base rapida para experimentar con clasificacion de imagenes en entornos de desarrollo sin requerir GPU de gran capacidad.
- Benchmark de referencia en hardware de bajo consumo: util para medir latencia y throughput de un runtime o acelerador con un modelo CNN pequeno y bien caracterizado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,59838 | ImageNet val | 50.000 |
| Retencion top-1 | 98,82 % | ImageNet val | 50.000 |

Los datos provienen de la release check 1.5.1 (run `20261205T091459Z-41a5fc6b`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ ocupa 2.404.565 bytes (aproximadamente 2,4 MB), por lo que el modelo es muy ligero.
- GPU recomendadas: no disponible; el modelo esta orientado a los modos de nucleo del runtime de Mobilint, no se especifican GPU concretas.
- Cabe en GPU de consumo: si, por su reducido tamano, aunque no se detallan modelos concretos.
- Opciones de despliegue: runtime de Mobilint con formatos MXQv7 y modos `single`, `multi`, `global4`, `global8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un CNN de clasificacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShuffleNet_V2_X0_5_IMAGENET1K_V1 (Mobilint, MXQ) | no disponible | no aplica | 0,59838 | BSD-3-Clause | Hugging Face (mobilint) |
| ShuffleNetV2 X0_5 (pytorch/vision, referencia) | no disponible | no aplica | no disponible en la informacion | BSD-3-Clause | torchvision |
| Otras variantes ShuffleNetV2 (X1_0, X1_5, X2_0) | no disponible | no aplica | no disponible en la informacion | BSD-3-Clause | torchvision |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo solo realiza clasificacion de imagenes en las 1.000 clases de ImageNet-1K; no es un modelo generativo ni multimodal.
- La precision top-1 de 0,59838 es moderada y puede ser insuficiente para aplicaciones que requieran alta exactitud; conviene validar en el dominio concreto de uso.
- No se detallan sesgos conocidos ni el comportamiento del modelo fuera de la distribucion de ImageNet; esa informacion no esta disponible.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de dominio.
- La licencia BSD-3-Clause permite uso comercial con atribucion y sin endoso; deben respetarse las condiciones de la licencia.
- El artefacto esta en formato MXQv7 y depende del runtime de Mobilint; no es directamente portable a otros frameworks sin conversion.
- La model card no detalla esquemas de cuantizacion ni requisitos de hardware concretos, lo que limita la planificacion de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ShuffleNet_V2_X0_5_IMAGENET1K_V1
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ShuffleNet_V2_X0_5_IMAGENET1K_V1
- Origen del modelo (pytorch/vision): https://github.com/pytorch/vision
