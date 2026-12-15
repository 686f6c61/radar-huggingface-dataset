# mobilint/resnext50d_32x4d_bt_in1k

## Resumen

`mobilint/resnext50d_32x4d_bt_in1k` es una red convolucional ResNeXt-50 con cardinalidad 32 y ancho de grupo 4, entrenada sobre ImageNet-1k y redistribuida por Mobilint en formato MXQv7 para su acelerador ARIES-RB. No es un modelo de lenguaje ni un transformer: es un clasificador de imagenes de proposito general, derivado del checkpoint `timm/resnext50d_32x4d.bt_in1k` del repositorio `pytorch-image-models`.

La relevancia de esta publicacion es de despliegue, no de investigacion: Mobilint empaqueta el checkpoint original en un formato compilado (MXQ, 70.345.807 bytes, SHA-256 `2b0b331c...`) con modos de ejecucion `single`, `multi`, `global4` y `global8`, y publica una verificacion de release con una precision top-1 de 0,80564 sobre las 50.000 imagenes de validacion de ImageNet, lo que supone una retencion del 99,89 % respecto al modelo de referencia.

El modelo resulta util para quien necesite clasificacion de imagenes en el hardware de Mobilint con pesos ya compilados y trazabilidad de la evaluacion, o como referencia de un backbone CNN clasico de ~25 millones de parametros con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNeXt-50 (32x4d), red convolucional con bloques residuales agrupados |
| Parametros totales | no disponible en la informacion proporcionada (ResNeXt-50 32x4d de timm ronda los 25 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es un MXQv7 compilado |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 (codigo timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (artefacto compilado para ARIES-RB); el checkpoint original de timm esta en formato PyTorch/safetensors, no incluido aqui |
| Tamano del repositorio | 0,1 GB |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de entrenamiento | ImageNet-1k |
| Esquema de inferencia | `all` |

## Arquitectura y entrenamiento

ResNeXt-50 32x4d es una CNN de 50 capas organizada en cuatro etapas de bloques residuales con convoluciones agrupadas: 32 grupos (cardinalidad) de 4 canales cada uno (ancho de grupo), lo que da 128 canales intermedios por bloque. Es la variante "d" de ResNeXt, con un diseno de bloque mas profundo que la version original. El entrenamiento se realizo sobre ImageNet-1k con el recetario de `timm` (augmentacion, optimizador y schedule estandar del proyecto `pytorch-image-models`); la informacion disponible no detalla numero de epocas, tokens ni si hubo tecnicas adicionales como destilacion o recorte de pesos.

La innovacion relevante de esta ficha no esta en la arquitectura, sino en el pipeline de publicacion de Mobilint: el checkpoint se compila a MXQv7 con un esquema de inferencia `all` y se valida mediante un release check reproducible (release 1.5.1, run `20261205T111608Z-11405855`, toolchain `2ce0bc8a4676`). El JSON adjunto incluye hashes del conjunto de evaluacion (`annotation_sha256` y `sample_list_sha256`), lo que permite auditar la evaluacion.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales intermedias (backbone CNN) si se usa el checkpoint original de timm.
- Inferencia compilada para el acelerador ARIES-RB en cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision-lenguaje ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion sobre ARIES-RB: el artefacto MXQv7 esta listo para cargarse en el runtime de Mobilint sin conversion adicional, con precision top-1 verificada de 0,80564 sobre ImageNet val.
- Filtrado y moderacion de contenido visual: un clasificador de 1.000 clases puede actuar como primera etapa para descartar o etiquetar imagenes antes de modelos mas costosos.
- Etiquetado automatico de catalogos de producto: las clases de ImageNet cubren categorias de objetos, animales y escenas utiles para preclasificacion en comercio electronico.
- Backbone para transfer learning: partiendo del checkpoint original de timm, se puede reentrenar la cabeza de clasificacion para dominios especificos (defectos industriales, especies, documentos).
- Benchmark de hardware: al publicarse con hashes de evaluacion y toolchain, sirve para comparar el rendimiento del compilador de Mobilint frente a la ejecucion en PyTorch.
- Deteccion de imagenes fuera de dominio: la confianza del clasificador permite marcar entradas que no pertenecen a ninguna de las 1.000 clases antes de pasarlas a un pipeline mayor.
- Seleccion de imagenes para entrenamiento: usar el modelo para puntuar y priorizar muestras en un dataset propio antes de anotarlas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| Top-1 accuracy | 0,80564 | ImageNet val (50.000 muestras) | `imagenet/imagenet-top1@1` |
| Retencion top-1 | 99,885935 % | ImageNet val | respecto al modelo de referencia |
| Tamano del artefacto | 70.345.807 bytes | no aplica | MXQv7 |
| SHA-256 | `2b0b331c1267ab3744cbc196126c172957f32a4d911880fe183aef52c164dedb` | no aplica | no aplica |

No se han publicado en la informacion disponible resultados de top-5, latencia, throughput ni comparativas con otros backbones en el mismo hardware.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El artefacto MXQv7 ocupa unos 70 MB, por lo que la huella en memoria es reducida, pero no se especifica el consumo exacto del runtime.
- GPU recomendadas: no disponible. El destino declarado es el acelerador ARIES-RB de Mobilint; no se mencionan GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; el formato MXQv7 es propietario y no se indica que sea ejecutable en CUDA.
- Opciones de despliegue: runtime de Mobilint con soporte de los modos `single`, `multi`, `global4` y `global8`. Para el checkpoint original de timm se podria usar PyTorch, ONNX Runtime o TensorRT, pero esos formatos no se publican en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnext50d_32x4d_bt_in1k | no disponible (ResNeXt-50 32x4d, ~25 M en timm) | imagen 224x224 (estandar timm) | 0,80564 (verificado en release check) | Apache-2.0 | MXQv7 para ARIES-RB |
| timm/resnext50d_32x4d.bt_in1k | ~25 M | imagen 224x224 | no disponible en esta informacion | Apache-2.0 | PyTorch/safetensors en Hugging Face |
| ResNet-50 (timm) | ~25 M | imagen 224x224 | no disponible en esta informacion | Apache-2.0 | PyTorch/safetensors |
| ConvNeXt-Tiny (timm) | ~28 M | imagen 224x224 | no disponible en esta informacion | Apache-2.0 | PyTorch/safetensors |

La comparativa se limita a la familia de backbones CNN de tamano similar; no se han proporcionado cifras de los modelos alternativos para esta ficha.

## Limitaciones y advertencias

- El artefacto publicado es un MXQv7 propietario: no es portable a PyTorch, ONNX Runtime, TensorRT ni llama.cpp, y solo es ejecutable en el runtime y hardware de Mobilint.
- La evaluacion se limita a top-1 sobre ImageNet val; no hay datos de top-5, robustez, calibracion ni sesgo.
- El modelo clasifica exclusivamente las 1.000 clases de ImageNet-1k; cualquier entrada fuera de ese dominio se forzara a una de esas clases con posible alta confianza.
- Los sesgos de ImageNet-1k (desequilibrio de clases, sesgos geograficos y culturales del dataset) se heredan sin mitigacion documentada.
- La licencia Apache-2.0 cubre el codigo de timm y el checkpoint segun la model card; no se registraron terminos del dataset de entrenamiento en el onboarding, lo que conviene revisar antes de un uso comercial estricto.
- No hay informacion sobre latencia, throughput ni consumo energetico en ARIES-RB, por lo que no se puede planificar capacidad de produccion solo con esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnext50d_32x4d_bt_in1k
- Checkpoint original de timm: https://huggingface.co/timm/resnext50d_32x4d.bt_in1k/tree/041d48a668ca9af6895528bb0084800d02e25a4b
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnext50d_32x4d_bt_in1k
