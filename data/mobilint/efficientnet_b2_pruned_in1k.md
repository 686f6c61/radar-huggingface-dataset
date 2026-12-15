# mobilint/efficientnet_b2_pruned_in1k

## Resumen

`efficientnet_b2_pruned_in1k` es una variante podada del clasificador de imagenes EfficientNet-B2, originalmente entrenado sobre ImageNet-1k y distribuido por el proyecto `timm` (PyTorch Image Models) de Hugging Face. El modelo que nos ocupa es una publicacion de Mobilint que empaqueta el checkpoint en su formato propietario MXQ (version MXQv7), orientado a la aceleracion en hardware ARIES-RB mediante la libreria `mobilint`.

Se trata de un modelo de vision por computador puramente discriminativo: recibe una imagen RGB y devuelve una distribucion de probabilidad sobre las 1.000 clases de ImageNet-1k. No es un modelo generativo ni multimodal; su interes radica en su eficiencia computacional (arquitectura EfficientNet con compound scaling y poda de canales) y en la disponibilidad de un artefacto ya compilado para despliegue en el acelerador ARIES-RB, con modos de ejecucion `single`, `multi`, `global4` y `global8`.

La relevancia actual es acotada pero practica: para equipos que despliegan clasificacion de imagenes en el hardware de Mobilint, este repositorio ofrece un binario verificado con metricas reproducibles (top-1 de 0,79336 sobre las 50.000 imagenes de validacion de ImageNet) y licencia Apache-2.0 heredada del checkpoint original de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B2 (CNN con compound scaling y poda de canales) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 precompilado; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (clasificacion de imagenes; etiquetas en ingles de ImageNet-1k) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); checkpoint original en formato `timm` (PyTorch) |
| Tarea | Clasificacion de imagenes (ImageNet-1k, 1.000 clases) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Tamano del artefacto | 12.631.721 bytes (SHA-256 `6a47fd974990a4d6e1337e46e794a2c70f84e95d0c276cb9ff1cff64d325c2b0`) |
| Libreria | `mobilint` |
| Hardware objetivo | ARIES-RB |

## Arquitectura y entrenamiento

EfficientNet-B2 es una red neuronal convolucional disenada mediante compound scaling, que escala de forma conjunta profundidad, anchura y resolucion de entrada segun un coeficiente fijo (en B2, aproximadamente 1,1). La variante `pruned` reduce canales en los bloques MBConv (Mobile Inverted Bottleneck con Squeeze-and-Excitation), lo que disminuye el coste computacional a cambio de una ligera perdida de precision respecto al EfficientNet-B2 completo.

El entrenamiento original se realizo sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imagenes de entrenamiento y 50.000 de validacion) dentro del ecosistema `timm`. La model card no documenta el numero exacto de tokens (no aplica, es vision), la composicion del dataset mas alla de ImageNet-1k, ni si se emplearon tecnicas de aumento de datos especificas, destilacion o ajuste fino posterior. Tampoco se detalla el proceso de poda (criterio de seleccion de canales, porcentaje podado, si hubo reentrenamiento tras la poda).

La innovacion practica de esta publicacion no esta en la arquitectura sino en el empaquetado: el checkpoint se compila a MXQv7 para el acelerador ARIES-RB de Mobilint, con cuatro modos de ejecucion que permiten intercambiar latencia y uso de recursos. El proceso de compilacion se valida mediante un "release check" reproducible (release 1.5.1, run `20261205T111608Z-1a3165c5`, toolchain `2ce0bc8a4676`).

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre imagenes RGB individuales (modo `single`) o en lotes (modos `multi`, `global4`, `global8`).
- Extraccion de caracteristicas visuales intermedias si se accede al checkpoint original de `timm` (no documentado para el artefacto MXQ).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision-lenguaje.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (las etiquetas de salida son las clases en ingles de ImageNet-1k).
- No dispone de modo de pensamiento ni etiquetas think.
- No procesa audio ni video.

## Casos de uso

- Clasificacion de imagenes en el borde con ARIES-RB: el artefacto MXQv7 esta compilado especificamente para este acelerador, por lo que se puede desplegar sin conversion adicional usando la libreria `mobilint` y los modos `single` o `multi` segun el throughput requerido.
- Filtrado previo en pipelines de vision: usar el modelo como primera etapa para descartar imagenes irrelevantes (por ejemplo, separar fotos de producto de imagenes de fondo) antes de pasar a un modelo mas costoso.
- Moderacion de contenido basica: clasificar imagenes entrantes en categorias de ImageNet para detectar contenido potencialmente sensible antes de su publicacion, con la salvedad de que las clases de ImageNet no cubren todas las categorias de riesgo.
- Etiquetado automatico de datasets: generar pseudo-etiquetas top-1 sobre grandes volumenes de imagenes para preentrenar o prefiltrar conjuntos de datos propios, aprovechando el top-1 de 0,79336 en ImageNet-1k como referencia de calidad.
- Control de calidad industrial: clasificar imagenes de producto en linea de produccion (defecto/no defecto, categoria de pieza) tras un ajuste fino sobre el checkpoint original de `timm`, ya que el artefacto MXQ no permite reentrenamiento directo.
- Organizacion de bibliotecas fotograficas: indexar y agrupar imagenes por clase dominante en aplicaciones de gestion de medios, usando el modo `global8` para maximizar el throughput en lotes grandes.
- Benchmarking de hardware: emplear el modelo como carga de referencia para medir latencia y throughput de ARIES-RB en los cuatro modos soportados, dado que las metricas de precision estan fijadas y son reproducibles.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,79336 | ImageNet-1k (validacion) | 50.000 |
| Retencion de top-1 respecto al modelo de referencia | 99,289 % | ImageNet-1k | 50.000 |

No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) en la informacion disponible. La metrica de retencion del 99,289 % sugiere que la poda apenas degrada la precision respecto al checkpoint EfficientNet-B2 original de `timm`, aunque la model card no explicita cual es el valor de referencia exacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El artefacto MXQv7 ocupa 12.631.721 bytes (aproximadamente 12 MB), lo que sugiere un modelo muy ligero en memoria, pero no se detalla el consumo en runtime.
- GPU recomendadas: el artefacto esta compilado para el acelerador ARIES-RB de Mobilint; no se documenta soporte para GPU convencionales (NVIDIA A100, H100, RTX 4090) en esta publicacion.
- Cabe en GPU consumer: no disponible para el artefacto MXQ. El checkpoint original de `timm` (EfficientNet-B2 podado) es lo bastante pequeno para ejecutarse en cualquier GPU consumer con PyTorch, pero no se proporcionan cifras concretas.
- Opciones de despliegue: libreria `mobilint` con los modos `single`, `multi`, `global4` y `global8` sobre ARIES-RB. Para el checkpoint original de `timm` se podria usar PyTorch, ONNX Runtime o TensorRT, aunque no se documenta en esta model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientnet_b2_pruned_in1k (Mobilint, MXQ) | no disponible | Imagen RGB (resolucion no especificada) | 0,79336 | Apache-2.0 | Hugging Face, formato MXQv7 para ARIES-RB |
| EfficientNet-B2 (timm, original) | no disponible | Imagen RGB | no disponible en esta ficha | Apache-2.0 | Hugging Face (`timm/efficientnet_b2.ra_in1k`) |
| EfficientNet-B0 (timm) | no disponible | Imagen RGB | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| ResNet-50 (timm) | no disponible | Imagen RGB | no disponible en esta ficha | Apache-2.0 | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica rigurosa con alternativas; los valores de los modelos comparables no estan incluidos en la model card y no se inventan.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de ImageNet-1k, un dataset con clases desbalanceadas y sesgo geografico hacia paises occidentales; el modelo puede clasificar peor imagenes de regiones o culturas subrepresentadas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo siempre asigna una de las 1.000 clases con una probabilidad, incluso ante imagenes fuera de dominio; es necesario aplicar umbrales de confianza o deteccion de out-of-distribution.
- Limitaciones de contexto o idioma: no procesa texto; las etiquetas de salida estan en ingles. No cubre clases fuera de ImageNet-1k sin ajuste fino.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte que la licencia del codigo de `timm` (Apache-2.0) y la del checkpoint (Apache-2.0 declarada) siguen siendo aplicables y la publicacion no concede derechos adicionales. No se registraron terminos especificos del dataset ImageNet-1k en el onboarding, lo que conviene verificar antes de un uso comercial a gran escala.
- Caveat para produccion: el artefacto MXQv7 esta ligado al hardware ARIES-RB y a la libreria `mobilint`; no es portable a otras plataformas sin reconversion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.
- La poda puede degradar el rendimiento en clases minoritarias de ImageNet aunque la top-1 global se mantenga; no se documenta un desglose por clase.
- No se documenta el proceso de cuantizacion del artefacto MXQ, por lo que se desconoce si la precision reportada (0,79336) corresponde a pesos en punto flotante o cuantizados.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/efficientnet_b2_pruned_in1k
- Checkpoint original de `timm`: https://huggingface.co/timm/efficientnet_b2_pruned.in1k/blob/b0eb9f4d985f7422ade6b4b78fb765a5ffe62bbd/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientnet_b2_pruned_in1k
