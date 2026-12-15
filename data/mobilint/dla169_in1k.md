# mobilint/dla169_in1k

## Resumen

dla169_in1k es un modelo de clasificacion de imagenes basado en la arquitectura DLA (Deep Layer Aggregation), originalmente implementado en la libreria timm (pytorch-image-models) de Hugging Face y redistribuido por Mobilint como un artefacto compilado en formato MXQv7 para su plataforma de aceleracion Aries-RB. El modelo se entrena sobre ImageNet-1k y resuelve la tarea estandar de clasificacion de imagenes en 1.000 categorias, con una precision top-1 de 0,7845 sobre el conjunto de validacion completo de 50.000 muestras.

La relevancia de esta publicacion es fundamentalmente de despliegue: no se trata de un modelo nuevo, sino de una version empaquetada y verificada para ejecucion en el hardware de Mobilint, con modos de ejecucion single, multi, global4 y global8, y una retencion de precision del 99,67 % respecto al modelo de referencia. El checkpoint ocupa aproximadamente 57,3 MB (0,1 GB de repositorio), lo que lo hace adecuado para inferencia en dispositivos con recursos limitados.

Es importante senalar que este es un modelo de vision por computador, no un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y las secciones de esta ficha relativas a esas capacidades se documentan como no disponibles o no aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA (Deep Layer Aggregation), variante dla169 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato MXQv7 compilado; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | bsd-3-clause (checkpoint); codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); origen timm en PyTorch |
| Tarea | Clasificacion de imagenes (ImageNet-1k, 1.000 clases) |
| Tamano del artefacto | 57.274.182 bytes (aprox. 57,3 MB) |
| SHA-256 | f3f5169eafe88767c77fd1cc55cf1e512a5e8578d3faeb5dbe659a6ae237c6bf |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| Version de release check | 1.5.1 (run 20261205T111608Z-1e7a050f) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura DLA (Deep Layer Aggregation), una red convolucional que agrega caracteristicas de forma jerarquica mediante conexiones de agregacion profunda entre bloques de distintas resoluciones. La variante dla169 corresponde a la configuracion de mayor profundidad de la familia DLA en timm. El modelo original se entrena sobre el conjunto de datos ImageNet-1k (1.000 clases), segun indica la model card.

La publicacion de Mobilint no aporta detalles adicionales sobre el proceso de entrenamiento (numero de tokens o imagenes, composicion del dataset, tecnicas de aumento de datos, regularizacion o ajuste fino). Tampoco se documenta si hubo destilacion, pruning o cuantizacion durante la compilacion al formato MXQv7. Lo unico verificable es que el artefacto compilado mantiene un 99,67 % de la precision top-1 del modelo de referencia, lo que sugiere una perdida minima por la compilacion.

## Capacidades

- Clasificacion de imagenes en 1.000 categorias de ImageNet-1k.
- Inferencia en cuatro modos de ejecucion (single, multi, global4, global8) sobre la plataforma Aries-RB de Mobilint.
- Ejecucion como artefacto compilado MXQv7, orientado a despliegue en hardware especifico.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo de pensamiento ni capacidades de audio.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Aries-RB: el modelo se despliega como artefacto MXQv7 y clasifica imagenes en las 1.000 clases de ImageNet con una precision top-1 de 0,7845, adecuado para tareas de etiquetado automatico en entornos con aceleracion dedicada.
- Filtrado y moderacion de contenido visual: al clasificar imagenes en categorias predefinidas, puede integrarse en pipelines de revision para detectar contenido no deseado antes de su publicacion.
- Sistemas de vision embebidos: con un artefacto de 57,3 MB y modos de ejecucion de baja latencia (single, multi), es apto para dispositivos con memoria limitada que requieran clasificacion local sin conexion.
- Clasificacion de productos en comercio electronico: permite asignar categorias a imagenes de catalogo de forma automatica, reduciendo el trabajo manual de etiquetado.
- Analisis de imagenes en aplicaciones de campo: en escenarios de inspeccion o monitorizacion donde se necesita clasificar rapidamente capturas en categorias conocidas, el modelo ofrece inferencia local en hardware dedicado.
- Benchmarking y validacion de la plataforma Aries-RB: el artefacto incluye metricas de release check (precision top-1 y retencion del 99,67 %), por lo que sirve como referencia para evaluar el rendimiento de la cadena de compilacion MXQv7.
- Prototipado de pipelines de vision: al derivar de timm, permite comparar el comportamiento del modelo compilado frente al checkpoint original en PyTorch antes de desplegar en produccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dataset de evaluacion | ImageNet (conjunto de validacion completo, 50.000 muestras) |
| Precision top-1 | 0,7845 |
| Retencion de precision top-1 | 99,67 % |
| Protocolo | imagenet/imagenet-top1@1 |
| Release check | 1.5.1, run 20261205T111608Z-1e7a050f |
| Toolchain | 2ce0bc8a4676 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 57,3 MB, por lo que la huella de memoria es reducida, pero no se documenta el consumo exacto en ejecucion.
- GPU recomendadas: el modelo esta compilado para la plataforma Aries-RB de Mobilint; no se especifican GPU comerciales compatibles (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible; la ejecucion esta orientada al hardware Aries-RB, no a GPU de proposito general.
- Opciones de despliegue: libreria mobilint con artefacto MXQv7 y modos single, multi, global4 y global8; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje y no aplican).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision top-1 (ImageNet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dla169_in1k (Mobilint, MXQv7) | no disponible | no aplica | 0,7845 | bsd-3-clause (checkpoint) | Hugging Face (mobilint/dla169_in1k) |
| dla169.in1k (timm, original) | no disponible | no aplica | no disponible en la informacion | bsd-3-clause (checkpoint), Apache-2.0 (codigo) | Hugging Face (timm/dla169.in1k) |
| Otras variantes DLA de timm (dla102, dla60, etc.) | no disponible | no aplica | no disponible en la informacion | bsd-3-clause / Apache-2.0 | Hugging Face (timm) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Es un modelo de clasificacion de imagenes: no genera texto ni mantiene conversaciones; cualquier uso como modelo de lenguaje es invalido.
- La precision top-1 de 0,7845 implica un 21,55 % de errores en ImageNet-1k; en aplicaciones criticas debe acompanarse de umbrales de confianza o revision humana.
- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse sobre ImageNet-1k hereda los sesgos de dicho dataset (desequilibrio de clases, sesgos geograficos y culturales en las imagenes).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede asignar clases incorrectas con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: el checkpoint declara bsd-3-clause y el codigo timm es Apache-2.0; la publicacion de Mobilint no otorga derechos adicionales. El uso comercial esta permitido bajo bsd-3-clause, pero debe verificarse el cumplimiento de ambas licencias.
- Caveat de despliegue: el artefacto MXQv7 esta compilado para la plataforma Aries-RB; no es portable a GPU generica sin recompilacion desde el checkpoint original de timm.
- No se documentan los terminos del dataset ImageNet-1k en el onboarding, lo que puede afectar a usos comerciales del modelo derivado.
- La informacion sobre parametros, cuantizacion y latencia no esta disponible, lo que limita la evaluacion precisa de requisitos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/dla169_in1k
- Checkpoint original en timm: https://huggingface.co/timm/dla169.in1k/blob/2b607768486e0235fba090936666258c99f35459/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/dla169_in1k
