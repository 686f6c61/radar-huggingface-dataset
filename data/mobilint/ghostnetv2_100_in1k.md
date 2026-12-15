# mobilint/ghostnetv2_100_in1k

## Resumen

`mobilint/ghostnetv2_100_in1k` es un artefacto de despliegue para clasificacion de imagenes derivado del checkpoint `timm/ghostnetv2_100.in1k` de la libreria `pytorch-image-models` (timm). El modelo original es GhostNetV2-100, una red convolucional ligera de la familia GhostNetV2 disenada para clasificacion de imagenes con un coste computacional bajo, entrenada sobre ImageNet-1k. Esta publicacion concreta la realiza mobilint y no distribuye pesos en formato PyTorch, sino un binario compilado en formato propietario MXQv7 (16.548.003 bytes) para su toolchain de inferencia, junto con metadatos de evaluacion.

El artefacto es relevante porque documenta un resultado medido de forma reproducible: top-1 accuracy de 0,74472 sobre las 50.000 imagenes de validacion de ImageNet-1k, con una retencion del 99,08 % respecto al modelo de referencia, obtenido con la release check 1.5.1 del toolchain de mobilint. No es un modelo de lenguaje ni multimodal generativo: es un clasificador de imagenes de proposito general, pensado para integracion en pipelines de vision por computador con requisitos de huella reducida.

Su interes practico es limitado fuera del ecosistema mobilint: el repositorio tiene 0 descargas y 0 likes, el tamano declarado es 0,0 GB y la libreria necesaria (`mobilint`) no es estandar. Quien busque GhostNetV2-100 en un formato portable deberia acudir al checkpoint original de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN GhostNetV2 (variante 100, width multiplier 1.0) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye compilado en MXQv7 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (binario compilado de mobilint); el upstream es un checkpoint PyTorch de timm |

Datos adicionales del artefacto:

| Campo | Valor |
|---|---|
| Tamano del binario | 16.548.003 bytes (SHA-256 `c2043fae24ceda523bc4bad6a423d0daf0ec9ffbb51eff00865a74d565495fb5`) |
| Modos de inferencia soportados | `single`, `multi`, `global4`, `global8` |
| Esquema de compilacion | `inference_scheme: all` |
| Release check | 1.5.1, run `20261205T111608Z-7cd02479`, toolchain `2ce0bc8a4676` |
| Variante | `baseline-setcal` |
| Dataset de entrenamiento | ImageNet-1k |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

GhostNetV2 es una red neuronal convolucional disenada para clasificacion de imagenes eficiente. Su innovacion principal respecto a GhostNet es el modulo DFC (Decoupled Fully Connected attention), que introduce un mecanismo de atencion de bajo coste para capturar dependencias de largo alcance en mapas de caracteristicas sin el coste cuadratico de la self-attention. La variante `100` corresponde al multiplicador de ancho base de 1.0. La arquitectura combina bloques Ghost (que generan mapas de caracteristicas "fantasma" mediante operaciones lineales baratas a partir de un subconjunto de convoluciones) con el modulo DFC en la etapa final.

El entrenamiento se realizo sobre ImageNet-1k, segun declara la model card. No se dispone de informacion sobre el numero de tokens, epocas, recetas de aumento de datos, uso de destilacion, ni sobre tecnicas de optimizacion posteriores al preentrenamiento. Tampoco se documenta en la informacion proporcionada ningun proceso de RLHF o DPO, lo cual es esperable en un clasificador discriminativo. El artefacto publicado por mobilint no es el modelo entrenado en si, sino el resultado de compilar el checkpoint de timm con su toolchain, lo que anade una capa de transformacion (calibracion de escalas, `baseline-setcal`) cuyos detalles no se especifican.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas de imagen (backbone convolucional reutilizable en tareas aguas abajo, aunque no se documenta en esta publicacion).
- Inferencia en cuatro modos de ejecucion declarados: `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision generativa, audio ni modo de pensamiento.
- No se documenta soporte de deteccion, segmentacion ni clasificacion multietiqueta.

## Casos de uso

- Clasificacion de imagenes de producto en catalogos de comercio electronico: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen, util como etiquetado previo o como filtro de calidad en pipelines de ingestion masiva, con un binario de ~16,5 MB que cabe en memoria de dispositivos embebidos.
- Triaje en aplicaciones de camara o video en el borde: al ser una CNN ligera, puede ejecutarse en hardware con recursos limitados para descartar fotogramas irrelevantes antes de enviarlos a un modelo mayor o a un servicio en la nube.
- Moderacion preliminar de contenido visual: clasificacion rapida de categorias de objetos para enrutar imagenes hacia revisiones especializadas o hacia modelos de vision de mayor capacidad.
- Control de calidad en lineas de produccion industrial: clasificacion de piezas o estados de producto en categorias predefinidas cuando las clases de interes coinciden o se aproximan a las de ImageNet-1k.
- Extraccion de embeddings para busqueda visual o agrupamiento: el backbone puede emplearse para generar representaciones de imagen que alimenten un indice vectorial, siempre que se valide la calidad de las representaciones en el dominio objetivo.
- Benchmarking y validacion de toolchains de compilacion: el artefacto incluye metadatos de evaluacion reproducibles (run, hash de toolchain, SHA-256 del binario), lo que lo hace util como caso de prueba para verificar que una integracion de inferencia reproduce el 0,74472 de top-1 declarado.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo | Conjunto |
|---|---|---|---|
| Top-1 accuracy | 0,74472 | imagenet/imagenet-top1@1 | imagenet/val/all-50000 (50.000 muestras) |
| Retencion de top-1 respecto a la referencia | 99,0793 % | — | — |

No se han publicado resultados de benchmarks adicionales en la informacion disponible (no hay top-5, ni comparativas con otras arquitecturas dentro de esta publicacion).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el binario MXQv7 ocupa 16.548.003 bytes (~16,5 MB), por lo que la huella de pesos es muy reducida y el consumo dominante sera el de las activaciones y el runtime.
- GPU recomendadas: no disponible. El artefacto esta compilado para el toolchain de mobilint (`aries-rb`), por lo que la compatibilidad depende del soporte de ese runtime y no de CUDA generico.
- Cabe en GPU de consumo: previsiblemente si por tamano de pesos, pero no se documenta compatibilidad con RTX 4090, RTX 3090 ni GPUs de gama de entrada.
- Opciones de despliegue: libreria `mobilint` con el runtime asociado a MXQv7. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime, pese a que la etiqueta `onnx` aparece en los tags del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/ghostnetv2_100_in1k (este) | no disponible | no aplica | 0,74472 (medido) | apache-2.0 | HF, formato MXQv7, 0 descargas |
| timm/ghostnetv2_100.in1k | no disponible | no aplica | no disponible en esta ficha | apache-2.0 | HF, checkpoint PyTorch de timm |
| Otras CNN ligeras de ImageNet-1k (p. ej. MobileNetV3, EfficientNet-B0) | no disponible | no aplica | no disponible en esta ficha | variable | amplia disponibilidad en timm y ONNX |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada; el unico dato de rendimiento verificable es el top-1 de 0,74472 de este artefacto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada. Al estar entrenado sobre ImageNet-1k, hereda las limitaciones de cobertura y balance de ese conjunto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza en clases fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto. Su alcance se limita a las 1.000 clases de ImageNet-1k.
- Restricciones de licencia: apache-2.0 declarada en la model card del checkpoint y en el codigo de timm; la publicacion no concede derechos adicionales. No se registro un hallazgo sobre los terminos del dataset de entrenamiento (ImageNet-1k), lo que conviene verificar antes de un uso comercial.
- El formato MXQv7 es propietario del toolchain de mobilint: sin ese runtime el binario no es utilizable, y no se garantiza portabilidad a ONNX, PyTorch ni otros formatos.
- El repositorio presenta 0 descargas y 0 likes y un tamano declarado de 0,0 GB, lo que sugiere un artefacto de publicacion reciente o de uso interno; no hay evidencia de mantenimiento ni de soporte de la comunidad.
- Los modos `single`, `multi`, `global4` y `global8` no se describen en detalle; su semantica y su impacto en latencia o precision no estan documentados.
- No se dispone de informacion sobre calibracion, cuantizacion efectiva ni degradacion de precision respecto al checkpoint original de timm.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/ghostnetv2_100_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/ghostnetv2_100.in1k/blob/3e3d01b9fc8b45425af4a4e800575849f6cdbf38/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia del codigo de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ghostnetv2_100_in1k
