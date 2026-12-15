# mobilint/hardcorenas_e_miil_green_in1k

## Resumen

`hardcorenas_e_miil_green_in1k` es un modelo de clasificacion de imagenes publicado por Mobilint, derivado del checkpoint `hardcorenas_e.miil_green_in1k` del repositorio `timm` (PyTorch Image Models) de Hugging Face. La variante `miil_green` corresponde a un reentrenamiento de la familia HardCoRe-NAS sobre ImageNet-1k con la receta de entrenamiento de MIIL, y se distribuye aqui en formato MXQv7, el formato de pesos propietario de Mobilint para su toolchain de compilacion y despliegue en aceleradores Aries-RB.

El modelo resuelve el problema de clasificacion de imagenes a nivel de imagen (top-1) sobre las 1.000 clases de ImageNet. Su relevancia practica no esta en la arquitectura en si, sino en que Mobilint publica una version precompilada y verificada (release check 1.5.1) con metricas reproducibles: 0,771 de top-1 sobre las 50.000 imagenes de validacion de ImageNet, con una retencion del 99,12 % respecto al modelo de referencia. Esto lo convierte en un bloque de vision listo para integrar en pipelines de inferencia sobre hardware Aries-RB, con soporte para cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).

Al tratarse de un modelo de vision de proposito especifico, no es un modelo de lenguaje: no tiene ventana de contexto, no genera texto y no soporta tool calling. Su utilidad se limita a tareas de clasificacion y, por extension, a tareas derivadas como etiquetado, filtrado o preprocesado de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de la familia HardCoRe-NAS (variante `hardcorenas_e`), segun el checkpoint de origen en `timm` |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en formato MXQv7 con modos de compilacion `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | No disponible (modelo de clasificacion de imagenes; las etiquetas son las 1.000 clases de ImageNet-1k) |
| Licencia | Apache-2.0 (declarada en la model card del checkpoint; el codigo de `timm` es Apache-2.0) |
| Formato de pesos | MXQv7 (artefacto de 9.970.126 bytes, SHA-256 `112669a0c376c8742563f2d9ac07f6a4ad247514f001d5711b5290dafe4fcaa4`); checkpoints originales de `timm` en formato PyTorch |
| Tamano del artefacto | 9.970.126 bytes (aproximadamente 9,5 MiB) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de evaluacion | ImageNet-1k, conjunto de validacion completo (50.000 muestras) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `hardcorenas_e`, un modelo convolucional de la familia HardCoRe-NAS. HardCoRe-NAS es un metodo de busqueda de arquitecturas neuronales (NAS) con restricciones de hardware que produce redes convolucionales con un compromiso controlado entre precision y coste computacional. La variante `e` es una de las configuraciones de la familia, y el sufijo `miil_green` indica que el checkpoint fue reentrenado con la receta de entrenamiento del grupo MIIL sobre ImageNet-1k. La model card no detalla el numero de capas, los canales, el numero de parametros ni el regimen de entrenamiento (epocas, aumento de datos, optimizador o regularizacion).

El artefacto distribuido por Mobilint no es el checkpoint original de `timm`, sino una compilacion a MXQv7 generada por su toolchain. La model card documenta el proceso de verificacion: release check 1.5.1, ejecucion `20261205T111608Z-a5924f44`, toolchain `2ce0bc8a4676`, con esquema de inferencia `all`. El resultado es un binario de 9.970.126 bytes con SHA-256 verificable, lo que permite reproducir la evaluacion y auditar la integridad del artefacto. No se documenta en la informacion disponible si hubo destilacion, poda o cuantizacion adicional durante la compilacion, ni que precision numerica usan los modos `global4` y `global8`.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k, con una precision top-1 de 0,771 sobre el conjunto de validacion completo.
- Inferencia sobre imagenes individuales o lotes, segun el modo de compilacion seleccionado (`single`, `multi`, `global4`, `global8`).
- Ejecucion en el runtime de Mobilint para aceleradores Aries-RB mediante la libreria `mobilint`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, audio ni video.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido de modelos de lenguaje: las etiquetas de salida son las clases de ImageNet-1k.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Etiquetado automatico de catalogos de producto: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen, lo que permite preclasificar inventarios y reducir el trabajo manual de revision. Es adecuado porque el coste por imagen es bajo y la precision top-1 de 0,771 es suficiente para una primera pasada con revision humana posterior.
- Filtrado de contenido en pipelines de ingesta: antes de almacenar o publicar imagenes, el modelo descarta o marca categorias no deseadas. Su tamano reducido (menos de 10 MiB en MXQv7) permite ejecutarlo en el borde de la red sin ocupar recursos significativos.
- Preprocesado para sistemas de recuperacion multimodal: las etiquetas de ImageNet sirven como metadatos para indexar y filtrar imagenes antes de pasarlas a un modelo de vision-lenguaje mas costoso, reduciendo el numero de llamadas a modelos grandes.
- Control de calidad en lineas de produccion industrial: clasificacion de piezas o productos en categorias conocidas para detectar articulos fuera de especificacion, siempre que las clases relevantes esten cubiertas por ImageNet-1k o se haya hecho un ajuste fino previo.
- Moderacion de imagenes en foros y plataformas: deteccion de categorias sensibles o no permitidas como primer filtro, con escalado a revision humana o a un clasificador especializado cuando la confianza sea baja.
- Benchmarking y validacion de hardware: el modelo sirve como carga de referencia para medir latencia y throughput de aceleradores Aries-RB en los distintos modos de compilacion (`single`, `multi`, `global4`, `global8`), gracias a que la evaluacion esta documentada y es reproducible.
- Clasificacion de imagenes medicas o cientificas solo tras ajuste fino: el checkpoint base no esta entrenado para dominios especializados, pero puede usarse como inicializacion para transferencia de aprendizaje en conjuntos de datos propios.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,771 | Validacion completa (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-a5924f44`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retencion top-1 | 99,11554481411015 % | Validacion completa | Respecto al modelo de referencia del release check |

No se han publicado en la informacion disponible resultados de top-5, latencia, throughput ni comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El artefacto MXQv7 ocupa 9.970.126 bytes (aproximadamente 9,5 MiB), lo que sugiere un consumo de memoria muy bajo, pero no se documenta la huella real en el acelerador.
- GPU recomendadas: el modelo esta compilado para aceleradores Aries-RB de Mobilint mediante la libreria `mobilint`. No se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con CPU.
- Cabe en GPU de consumo: no disponible. La informacion no confirma ejecucion sobre GPU de consumo; el artefacto esta orientado al runtime de Mobilint.
- Opciones de despliegue: runtime de Mobilint con la libreria `mobilint` y el formato MXQv7. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas orientadas a modelos de lenguaje y no aplican a este caso.
- Latencia y throughput estimados: no disponibles. La model card solo documenta precision, no tiempos de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/hardcorenas_e_miil_green_in1k` | No disponible | No aplica | 0,771 | Apache-2.0 | Hugging Face, formato MXQv7 para Aries-RB |
| `timm/hardcorenas_e.miil_green_in1k` | No disponible | No aplica | No disponible en la informacion proporcionada | Apache-2.0 (declarada en la model card) | Hugging Face, checkpoint PyTorch |
| Otras variantes HardCoRe-NAS de `timm` (p. ej. `hardcorenas_a` a `hardcorenas_f`) | No disponible | No aplica | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, checkpoints PyTorch |
| Otros clasificadores convolucionales de ImageNet en `timm` (ResNet, EfficientNet, etc.) | No disponible | No aplica | No disponible en la informacion proporcionada | Apache-2.0 o similar segun modelo | Hugging Face, checkpoints PyTorch |

La comparativa se limita a modelos de la misma familia y al checkpoint de origen, porque la informacion proporcionada no incluye resultados de benchmarks de alternativas. No se dispone de datos para comparar parametros, latencia ni precision frente a ResNet, EfficientNet u otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada. Al estar entrenado sobre ImageNet-1k, hereda los sesgos de ese conjunto de datos en cuanto a representacion de clases, contextos geograficos y demografia.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero el clasificador puede asignar una clase con alta confianza a imagenes fuera de distribucion o ambiguas. No se documenta calibracion de probabilidades ni umbrales de confianza recomendados.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene ventana de contexto. Las etiquetas de salida son las 1.000 clases de ImageNet-1k en ingles; no hay soporte multilingue.
- Restricciones de licencia: la licencia declarada es Apache-2.0, que permite uso comercial con atribucion y sin garantia. La model card advierte de que la publicacion no otorga derechos adicionales y que la licencia upstream de `timm` sigue siendo aplicable. No se registraron terminos especificos del conjunto de datos de entrenamiento (ImageNet-1k) en el onboarding, lo que es un caveat a revisar antes de uso comercial.
- Caveat de despliegue: el artefacto esta en formato MXQv7 y depende del runtime de Mobilint y de aceleradores Aries-RB. No es portable a otros entornos sin reconversion, y no se documenta el procedimiento de conversion.
- Caveat de evaluacion: la precision de 0,771 corresponde a un unico release check con un protocolo concreto (`imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000`). No hay intervalos de confianza ni evaluaciones en otros conjuntos.
- Caveat de dominio: el modelo esta entrenado para las 1.000 clases de ImageNet-1k. Cualquier uso en dominios especializados (medicina, industria, satelite) requiere ajuste fino o validacion previa.
- Caveat de version: la model card referencia el release 1.5.1 y un toolchain concreto; cambios de version del runtime o del toolchain pueden alterar el comportamiento del artefacto compilado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/hardcorenas_e_miil_green_in1k
- Checkpoint de origen en `timm`: https://huggingface.co/timm/hardcorenas_e.miil_green_in1k/tree/63c43481f5249866ee8f6bb5b65c216c52e5667e
- README del checkpoint de origen: https://huggingface.co/timm/hardcorenas_e.miil_green_in1k/blob/63c43481f5249866ee8f6bb5b65c216c52e5667e/README.md
- Repositorio `pytorch-image-models` (timm): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hardcorenas_e_miil_green_in1k
