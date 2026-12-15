# mobilint/efficientnet_es_pruned_in1k

## Resumen

`efficientnet_es_pruned_in1k` es una variante podada de EfficientNet-ES (EfficientNet-EdgeTPU-Small) entrenada sobre ImageNet-1k y empaquetada en formato MXQ por Mobilint para su despliegue en el acelerador ARIES-RB. El modelo original procede del repositorio `pytorch-image-models` (timm) de Hugging Face, y esta publicacion es una conversion lista para inferencia en hardware de Mobilint, no un modelo entrenado desde cero por el autor de la ficha.

Se trata de una red convolucional de clasificacion de imagenes de un solo uso, orientada a entornos de borde con presupuesto computacional muy ajustado: el artefacto MXQ pesa 7.251.024 bytes (aproximadamente 7 MB), lo que la hace adecuada para clasificacion de baja latencia en dispositivos con poca memoria. La evaluacion publicada por Mobilint sobre las 50.000 imagenes de validacion de ImageNet reporta una precision top-1 de 0,74856, con una retencion del 99,80 % respecto al checkpoint de referencia.

La relevancia actual es acotada pero clara: sirve como referencia reproducible de un flujo de compilacion y evaluacion (release check 1.5.1, toolchain `2ce0bc8a4676`) para modelos de vision en el runtime de Mobilint, con modos de ejecucion `single`, `multi`, `global4` y `global8`. No es un modelo de lenguaje ni soporta tareas generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-ES (EfficientNet-EdgeTPU-Small), red convolucional, variante podada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (artefacto en formato MXQv7; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin interfaz de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (artefacto `aries-rb/`); el checkpoint original de timm no se distribuye en este repo |
| Tamano del artefacto | 7.251.024 bytes (SHA-256 `f099dcec5d7a3d50ceabdecbf4776917b0db7b925af0025d963d4df1be7534c1`) |
| Tarea | image-classification (ImageNet-1k, 1000 clases) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Libreria | mobilint |
| Fecha de creacion | 2026-12-15 |

## Arquitectura y entrenamiento

La arquitectura subyacente es EfficientNet-ES, una red convolucional de la familia EfficientNet disenada originalmente para aceleradores EdgeTPU, con bloques de convolucion separable en profundidad y escalado compuesto de profundidad, anchura y resolucion. La variante `pruned` implica que se han eliminado canales o bloques del modelo base, reduciendo el coste computacional a cambio de una ligera perdida de precision. El modelo original esta implementado en `pytorch-image-models` (timm) de Hugging Face.

El entrenamiento se realizo sobre ImageNet-1k segun la model card del checkpoint upstream. No se dispone de informacion sobre el numero de tokens, epocas, recetas de aumento de datos, regularizacion, ni sobre si hubo destilacion o ajuste fino adicional tras el podado. Tampoco se documenta el metodo de podado (magnitud, canales estructurados, etc.) ni el porcentaje de reduccion aplicado.

La innovacion tecnica relevante no esta en el modelo en si, sino en el pipeline de publicacion: Mobilint compila el checkpoint a su formato propietario MXQv7 y lo valida con un release check reproducible (version 1.5.1, run `20261205T111608Z-3b89f395`, toolchain `2ce0bc8a4676`), registrando hashes del conjunto de evaluacion y de la lista de muestras. El esquema de compilacion declara `inference_scheme: all`.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k.
- Inferencia en un unico paso (no generativa, sin decodificacion autoregresiva).
- Ejecucion en cuatro modos de compilacion del runtime de Mobilint: `single`, `multi`, `global4` y `global8`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de texto: la salida es una distribucion sobre clases.
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de vision generativa, audio o video.

## Casos de uso

- Clasificacion de imagenes en el borde con ARIES-RB: el artefacto MXQ de 7 MB cabe en memoria reducida y permite etiquetar fotogramas o imagenes individuales en dispositivos con presupuesto de computo limitado, usando el modo `single` para maxima simplicidad.
- Prefiltrado en pipelines de vision: usar el modelo como primera etapa para descartar imagenes sin interes (por ejemplo, filtrar capturas de camara antes de enviarlas a un modelo mayor), aprovechando su bajo coste y su precision top-1 de 0,74856.
- Clasificacion por lotes de alto rendimiento: los modos `multi`, `global4` y `global8` permiten procesar lotes con distinto grado de paralelismo, adecuados para servidores de ingestion de imagenes donde prima el throughput sobre la latencia individual.
- Validacion de pipelines de compilacion: el modelo sirve como caso de prueba reproducible (release check con hashes de dataset y toolchain) para verificar que una version del runtime de Mobilint produce resultados consistentes antes de desplegar modelos mayores.
- Clasificacion en aplicaciones de camara o IoT: con 7 MB de peso y arquitectura EfficientNet-ES, es viable en dispositivos con memoria muy limitada para tareas de etiquetado generico de escenas o productos.
- Prototipado de sistemas de recuperacion de imagenes: generar embeddings o etiquetas top-1 para indexar un corpus de imagenes antes de aplicar busqueda semantica o filtros por categoria.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,74856 | 50.000 muestras de validacion | Release check 1.5.1, run `20261205T111608Z-3b89f395`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retencion top-1 | 99,797 % | 50.000 muestras | Respecto al checkpoint de referencia |

No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, latencia, throughput) ni comparaciones con modelos alternativos dentro de la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto MXQ ocupa 7.251.024 bytes, por lo que el peso en memoria es de unos 7 MB mas las activaciones intermedias, no cuantificadas en la informacion proporcionada.
- GPU recomendadas: el modelo esta compilado para el acelerador ARIES-RB de Mobilint; no se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con CPU.
- Cabe en GPU de consumo: no disponible; no se declara soporte para GPUs de consumo.
- Opciones de despliegue: runtime de Mobilint con el formato MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables a este artefacto).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientnet_es_pruned_in1k (Mobilint, MXQ) | no disponible | no aplica | 0,74856 (release check) | apache-2.0 | Hugging Face, formato MXQv7 para ARIES-RB |
| efficientnet_es_pruned.in1k (timm, checkpoint original) | no disponible | no aplica | no disponible en esta ficha | apache-2.0 | Hugging Face, pesos timm |
| EfficientNet-ES (sin podar, familia EdgeTPU) | no disponible | no aplica | no disponible | apache-2.0 | timm / TensorFlow Hub |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia, formato y disponibilidad. No se han encontrado en la informacion disponible otros modelos de la misma categoria con metricas verificables para contrastar.

## Limitaciones y advertencias

- Modelo de clasificacion de imagenes: no genera texto, no responde preguntas y no admite prompts; cualquier uso fuera de clasificacion en 1000 clases de ImageNet requiere reentrenamiento o ajuste fino.
- Precision top-1 de 0,74856: el margen de error es sustancial (aproximadamente un 25 % de fallos top-1 en ImageNet), por lo que no es adecuado para decisiones criticas sin verificacion adicional.
- El podado reduce la precision respecto al modelo base; no se documenta la magnitud exacta de la perdida ni el metodo de podado.
- Sesgos: no se documentan analisis de sesgo ni de robustez; los modelos entrenados en ImageNet-1k heredan los sesgos de etiquetado y distribucion de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en clases fuera de la distribucion de entrenamiento.
- Restricciones de licencia: apache-2.0 en el checkpoint y en el codigo de timm; la model card indica que la publicacion no concede derechos adicionales y que los terminos del dataset de entrenamiento (ImageNet-1k) no se registraron en el onboarding, lo que conviene verificar antes de uso comercial.
- Dependencia de hardware: el artefacto esta en formato MXQv7 y compilado para ARIES-RB; no se declara portabilidad a otras plataformas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye los pesos originales de timm, solo el artefacto MXQ.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/efficientnet_es_pruned_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/efficientnet_es_pruned.in1k/blob/d93f19dc2c67a81d5eaca1d9a21ca682dd888fa5/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientnet_es_pruned_in1k
