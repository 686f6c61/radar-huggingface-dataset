# mobilint/cs3darknet_m_c2ns_in1k

## Resumen

`cs3darknet_m_c2ns_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura CSPNet/Darknet (familia `cs3darknet_m`) y entrenado sobre ImageNet-1k. Lo publica mobilint como artefacto empaquetado para su runtime propietario (tag `aries-rb`), no como checkpoint generico de PyTorch: el repositorio contiene un fichero en formato MXQv7 de 10.512.016 bytes (unos 10,5 MB) y no incluye pesos en safetensors ni GGUF. El modelo original procede del proyecto `pytorch-image-models` (timm) de Hugging Face, en concreto del checkpoint `timm/cs3darknet_m.c2ns_in1k`, y la publicacion de mobilint es una reexportacion compilada de ese checkpoint.

La relevancia es acotada pero concreta: se trata de un clasificador compacto (del orden de decenas de millones de parametros, coherente con un fichero de ~10,5 MB en cuantizacion int8) con una precision top-1 verificada de 0,77374 sobre las 50.000 imagenes de validacion de ImageNet, medida con el release check 1.5.1 de mobilint. Su utilidad principal es el despliegue en hardware de mobilint (modos `single`, `multi`, `global4` y `global8`) para tareas de clasificacion de bajo coste computacional.

No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling. La ficha se adapta por tanto a la categoria de vision por computador (clasificacion de imagen) y las secciones de capacidades, casos de uso y requisitos de hardware se orientan a ese uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CSPNet / Darknet (familia `cs3darknet_m`, categoria declarada `cspnet`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 224x224 px segun el protocolo habitual de timm para `in1k`, no confirmado en la documentacion) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es MXQv7; el fichero ocupa 10.512.016 bytes, lo que sugiere cuantizacion de 8 bits, pero no se declara explicitamente) |
| Idiomas soportados | no disponible (no aplica: clasificacion de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (runtime `mobilint` / `aries-rb`); no se publican safetensors, ONNX ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia CSPNet (Cross Stage Partial Network) aplicada a una columna vertebral Darknet, en la variante `cs3darknet_m` de timm. Es una red convolucional pura para clasificacion de imagen; no hay componentes transformer, MoE ni SSM. La arquitectura CSPNet divide los mapas de caracteristicas en dos ramas y las fusiona al final de cada etapa, lo que reduce el coste de computo y el numero de operaciones de memoria manteniendo capacidad de representacion.

El entrenamiento se realizo sobre ImageNet-1k, segun declara la model card de origen. No se documentan en la informacion disponible el numero de tokens, la composicion exacta del dataset, el numero de epocas, el esquema de aumentos de datos ni si se aplicaron tecnicas de destilacion o ajuste fino posteriores. Tampoco hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.), que no aplican a este tipo de modelo.

El artefacto publicado por mobilint anade una capa de compilacion: el checkpoint se convierte a MXQv7 y se compila con el esquema de inferencia `all`, con soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`. La metrica `retention_percent` de 99,6728 para top-1 indica que la version compilada conserva practicamente toda la precision del modelo de referencia.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k (top-1 de 0,77374 sobre el conjunto de validacion completo).
- Extraccion de caracteristicas visuales de bajo nivel y medio, aprovechable como backbone en tareas derivadas (deteccion, segmentacion, recuperacion de imagen) si se reentrena o se recorta la cabeza clasificadora.
- Inferencia de baja latencia en hardware de mobilint mediante los cuatro modos de ejecucion soportados.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento (thinking), vision de video ni audio.
- No se documentan capacidades de deteccion, segmentacion ni captioning en el artefacto publicado.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware de mobilint: el modelo se carga como MXQv7 en el runtime `aries-rb` y resuelve la etiqueta top-1 de cada imagen con un coste de memoria de unos 10,5 MB, adecuado para dispositivos con recursos limitados.
- Filtrado previo en pipelines de vision: usar el clasificador como primera etapa para descartar imagenes irrelevantes (por ejemplo, separar producto de fondo) antes de pasar a un modelo mayor de deteccion o de vision-lenguaje, reduciendo el coste total del pipeline.
- Moderacion de contenido por categoria: clasificar imagenes entrantes en las 1.000 clases de ImageNet y mapear un subconjunto de clases a politicas de bloqueo o revision, con la ventaja de que el modelo es pequeno y determinista.
- Etiquetado asistido de datasets: preetiquetar grandes volumenes de imagenes con la clase top-1 y la confianza asociada, y revisar manualmente solo los casos de baja confianza, acelerando la construccion de conjuntos propios.
- Backbone para transfer learning: recortar la cabeza de clasificacion y reentrenar sobre un dominio especifico (por ejemplo, defectos de fabricacion o especies vegetales) cuando se necesita un modelo convolucional ligero con licencia Apache-2.0.
- Control de calidad en linea de produccion: clasificar imagenes de piezas o productos en categorias conocidas para detectar desviaciones, ejecutando el modelo en el propio dispositivo de inspeccion.
- Recuperacion de imagen por clase: usar las probabilidades de salida como descriptor semantico de bajo coste para indexar y filtrar catalogos de imagenes antes de una busqueda mas fina.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del release check 1.5.1 de mobilint (run `20261205T111608Z-ee4dba92`, toolchain `2ce0bc8a4676`), evaluado sobre las 50.000 muestras de validacion de ImageNet.

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet, 50.000 muestras) | 0,77374 |
| Retencion de top-1 tras compilacion | 99,6728 % |
| Protocolo | `imagenet/imagenet-top1@1` |
| Conjunto de evaluacion | `imagenet/val/all-50000` |

No se han publicado en la informacion disponible resultados de top-5, latencia, throughput ni comparativas con otros modelos en el mismo release check.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 10,5 MB solo para los pesos en MXQv7; el consumo total dependera de los buffers de activacion y del runtime, que no se documentan.
- GPU recomendadas: el artefacto esta compilado para el runtime `aries-rb` de mobilint, por lo que el despliegue previsto es sobre aceleradores de mobilint; no se declara compatibilidad con GPU NVIDIA.
- Cabe en GPU consumer: no disponible. Al no publicarse pesos en safetensors, ONNX ni GGUF, no se puede ejecutar directamente en CUDA con las herramientas habituales.
- Opciones de despliegue: runtime `mobilint` con soporte MXQv7 y modos `single`, `multi`, `global4` y `global8`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables evaluados con el mismo protocolo. Como referencia estructural, el modelo equivale al checkpoint original `timm/cs3darknet_m.c2ns_in1k` de `pytorch-image-models`, del que deriva; la diferencia es el formato (MXQv7 compilado frente a pesos PyTorch) y el runtime objetivo.

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/cs3darknet_m_c2ns_in1k` | no disponible | no aplica | 0,77374 (release check 1.5.1) | Apache-2.0 | MXQv7, runtime mobilint |
| `timm/cs3darknet_m.c2ns_in1k` | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | pesos PyTorch en Hugging Face |
| Otras variantes `cs3darknet` de timm | no disponible | no aplica | no disponible | Apache-2.0 | pesos PyTorch en Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado solo con ImageNet-1k, hereda los sesgos de ese dataset en cuanto a distribucion de clases, sesgos geograficos y de representacion; no se documenta ningun analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo siempre devuelve una de las 1.000 clases con una probabilidad, incluso ante imagenes fuera de dominio; es necesario aplicar umbrales de confianza.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto. La resolucion de entrada no se declara explicitamente en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia. La model card advierte de que la licencia upstream de timm sigue siendo aplicable y de que la publicacion no concede derechos adicionales; no se registraron terminos especificos del dataset ImageNet-1k en el onboarding, lo que conviene verificar antes de un uso comercial a gran escala.
- Caveats para produccion: el artefacto solo es ejecutable en el runtime `mobilint` (MXQv7, tag `aries-rb`); no hay pesos en formatos estandar, por lo que la portabilidad a otras plataformas requiere obtener el checkpoint original de timm. El repositorio ocupa 0,0 GB segun Hugging Face y registra 0 descargas y 0 likes, senal de que es una publicacion reciente y sin validacion externa. La integridad del fichero puede comprobarse con el SHA-256 `cfa26f88677f4edce0fbef6b2e68a30d9a2c3a1c9d5eb16d9abd1f02d155caee`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/cs3darknet_m_c2ns_in1k
- Checkpoint de origen en timm: https://huggingface.co/timm/cs3darknet_m.c2ns_in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/cs3darknet_m_c2ns_in1k
