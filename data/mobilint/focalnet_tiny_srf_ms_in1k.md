# mobilint/focalnet_tiny_srf_ms_in1k

## Resumen

`focalnet_tiny_srf_ms_in1k` es un modelo de clasificación de imágenes de la familia FocalNet, publicado por Mobilint como conversión a su formato propietario MXQ (MXQv7) del checkpoint original de `timm` (`focalnet_tiny_srf.ms_in1k`). FocalNet (Focal Modulation Networks) sustituye la auto-atención por una modulación focal jerárquica que combina contexto local y global mediante operaciones de agregación y modulación, lo que reduce el coste computacional frente a un ViT estándar manteniendo una precisión competitiva en ImageNet-1k.

El checkpoint está entrenado sobre ImageNet-1k (1.000 clases) y alcanza un top-1 accuracy de 0,81986 sobre las 50.000 muestras de validación, según la comprobación de release 1.5.1 de Mobilint. La variante `tiny` con configuración `srf` (sparse receptive field) y entrenamiento `ms` (multi-scale) corresponde al modelo más pequeño de la familia FocalNet, con unos 28,4 millones de parámetros.

Su relevancia práctica es acotada: no es un modelo nuevo, sino una redistribución empaquetada para el runtime de aceleradores de Mobilint (`aries-rb`), con modos de ejecución `single`, `multi`, `global4` y `global8`. Resulta útil para quien necesite desplegar clasificación de imágenes en hardware Mobilint sin reconvertir el checkpoint original de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FocalNet (Focal Modulation Network), variante tiny, configuracion srf (sparse receptive field) y ms (multi-scale) |
| Parametros totales | Aproximadamente 28,4 M (valor de referencia de la familia FocalNet tiny; no se indica explicitamente en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen de 224x224 en la configuracion estandar de timm) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en formato MXQv7 propio de Mobilint |
| Idiomas soportados | No aplica (clasificacion de imagenes) |
| Licencia | MIT (checkpoint); el codigo de timm es Apache-2.0 |
| Formato de pesos | MXQ (MXQv7); el checkpoint original de timm esta en safetensors |

## Arquitectura y entrenamiento

FocalNet sustituye el mecanismo de self-attention por una modulacion focal: en cada bloque se aplica primero una agregacion jerarquica del contexto (convoluciones con distintos campos receptivos, de ahi "sparse receptive field") y despues una modulacion elemento a elemento sobre las características de la consulta. Esto evita calcular la matriz de atencion N x N y reduce el coste respecto a un ViT de tamaño comparable. La variante `ms` indica entrenamiento con escalas multiples de imagen, y `tiny` es la configuracion mas pequena de la familia (profundidades 2-2-6-2, dimensiones 96-192-384-768 en la implementacion de referencia).

El entrenamiento se realizo sobre ImageNet-1k segun la model card. No se documenta en la informacion disponible el numero exacto de epocas, el esquema de aumento de datos ni si hubo destilacion o tecnicas de regularizacion especificas. La redistribucion de Mobilint no reentrena el modelo: empaqueta el checkpoint de `timm` en MXQv7 y verifica la precision resultante (retencion del 99,81 % del top-1 respecto al modelo de referencia).

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Extraccion de características visuales mediante los embeddings intermedios de la red (utilizable como backbone congelado).
- Inferencia en cuatro modos de ejecucion declarados: `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo exclusivamente discriminativo de vision.
- No dispone de modo de vision-lenguaje, audio ni thinking mode.

## Casos de uso

- Clasificacion de imagenes en produccion sobre aceleradores Mobilint: el checkpoint en MXQv7 esta listo para ejecutarse con el runtime `aries-rb` sin conversion adicional, con los modos `single`/`multi`/`global4`/`global8` seleccionables segun el presupuesto de latencia.
- Etiquetado automatico de conjuntos de datos: con un top-1 de 0,82 en ImageNet-1k, el modelo sirve para preetiquetar imagenes en pipelines de curación de datos y reducir el trabajo manual de anotacion.
- Filtrado y moderacion de contenido visual: clasificacion rapida de imagenes en categorias de alto nivel para descartar contenido no deseado antes de etapas mas costosas.
- Backbone congelado para transfer learning: los embeddings intermedios de FocalNet tiny se pueden usar como extractor de características en tareas de clasificacion y recuperacion de imagenes con conjuntos de datos pequenos.
- Clasificacion en el borde (edge): al ser la variante tiny (unos 28 M de parametros), el modelo cabe en dispositivos con recursos limitados y permite inferencia local sin depender de la nube.
- Verificacion de integridad de despliegue: el SHA-256 publicado (`caa1f299...acc6e`, 34.320.809 bytes) permite comprobar que el artefacto desplegado coincide con el validado en la comprobacion de release 1.5.1.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,81986 | ImageNet-1k (val) | 50.000 |
| Retencion top-1 respecto al modelo de referencia | 99,8077 % | ImageNet-1k (val) | 50.000 |

Los datos proceden de la comprobacion de release 1.5.1 de Mobilint (run `20261205T111608Z-21a9ffdf`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de top-5, throughput ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto MXQ ocupa 34.320.809 bytes (unos 32,7 MiB), lo que sugiere un requisito de memoria muy reducido, pero no se documenta la huella en ejecucion.
- GPU recomendadas: el modelo esta empaquetado para el runtime `aries-rb` de Mobilint, orientado a sus aceleradores; no se especifican GPUs NVIDIA compatibles.
- Cabe en GPU de consumo: no disponible como dato explicito; por tamano (variante tiny) es esperable que quepa en cualquier GPU moderna, pero no se confirma en la model card.
- Opciones de despliegue: runtime `mobilint` / `aries-rb` con formato MXQv7. Para el checkpoint original de `timm` en safetensors, las alternativas habituales son PyTorch, ONNX Runtime y TensorRT, aunque no se documentan en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| focalnet_tiny_srf_ms_in1k (este) | ~28,4 M | Imagen 224x224 | 0,81986 (MXQ, medido) | MIT (checkpoint) | Hugging Face, formato MXQv7 |
| focalnet_tiny_srf.ms_in1k (timm, original) | ~28,4 M | Imagen 224x224 | No disponible en la informacion | MIT (checkpoint) | Hugging Face, safetensors |
| Otros backbones tiny de timm (p. ej. ConvNeXt-tiny, Swin-tiny) | No disponible | Imagen 224x224 | No disponible en la informacion | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparativa numerica queda limitada al resultado medido de este checkpoint.

## Limitaciones y advertencias

- Es un modelo exclusivamente de clasificacion de imagenes: no genera texto ni responde preguntas sobre la imagen.
- Riesgo de alucinacion en sentido estricto no aplica, pero si el riesgo de clasificacion erronea con alta confianza en clases fuera de la distribucion de ImageNet-1k.
- El dominio esta limitado a las 1.000 clases de ImageNet-1k; cualquier categoria fuera de ese conjunto se asignara a la clase mas cercana.
- Sesgos heredados del conjunto de entrenamiento ImageNet-1k, con la distribucion y etiquetado propios de dicho dataset.
- La licencia del checkpoint es MIT, pero el codigo de `timm` es Apache-2.0 y la model card advierte de que "la licencia upstream sigue siendo aplicable; la publicacion no otorga derechos adicionales". No se registraron terminos de uso del dataset en el onboarding.
- El artefacto distribuido esta en formato MXQv7, dependiente del runtime de Mobilint; no es portable a otros frameworks sin reconvertir el checkpoint original de `timm`.
- No se documentan requisitos de hardware, latencia ni huella de memoria en ejecucion, lo que dificulta planificar el despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/focalnet_tiny_srf_ms_in1k
- Checkpoint original en timm: https://huggingface.co/timm/focalnet_tiny_srf.ms_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/focalnet_tiny_srf_ms_in1k
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
