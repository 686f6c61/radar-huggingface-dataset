# mobilint/tf_efficientnetv2_b2_in1k

## Resumen

`mobilint/tf_efficientnetv2_b2_in1k` es un paquete de despliegue publicado por Mobilint que contiene el clasificador de imagenes EfficientNetV2-B2 de la libreria `timm` (Hugging Face pytorch-image-models), convertido al formato propietario MXQv7 para su ejecucion en el runtime de Mobilint (etiqueta `aries-rb`). No es un modelo entrenado por Mobilint: es una reempaquetado del checkpoint `timm/tf_efficientnetv2_b2.in1k` entrenado sobre ImageNet-1k, con pesos compilados y verificados mediante su proceso de release check.

El modelo resuelve clasificacion de imagenes de proposito general (1000 clases de ImageNet) con un coste computacional moderado, adecuado para inferencia en dispositivos edge o aceleradores dedicados. Su relevancia practica radica en que ofrece un artefacto listo para produccion con precision top-1 verificada de 0,798 sobre las 50.000 imagenes de validacion de ImageNet, junto con modos de ejecucion configurables (`single`, `multi`, `global4`, `global8`) que permiten ajustar el uso de recursos del acelerador.

Al tratarse de una conversion de un modelo de vision de tamano contenido (EfficientNetV2-B2), no dispone de capacidades de generacion de texto, razonamiento ni tool calling; su ambito es exclusivamente la clasificacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-B2 (red convolucional con bloques Fused-MBConv y MBConv, escalado compuesto) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 (14.456.424 bytes) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin etiquetas de idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (runtime Mobilint); origen timm en PyTorch/safetensors |

## Arquitectura y entrenamiento

EfficientNetV2-B2 es una red neuronal convolucional de la familia EfficientNetV2, que combina bloques Fused-MBConv en las primeras etapas con bloques MBConv en las posteriores, junto con escalado compuesto de profundidad, anchura y resolucion. El checkpoint original procede de `timm` (Hugging Face pytorch-image-models) y fue entrenado sobre ImageNet-1k, segun indica la model card. No se documenta en la informacion disponible el numero de tokens ni la composicion detallada del dataset, ni si se aplicaron tecnicas de ajuste adicionales como destilacion o fine-tuning progresivo.

La publicacion de Mobilint no modifica la arquitectura: reempaqueta los pesos en MXQv7 y los compila para su runtime, con un esquema de inferencia `all` y cuatro modos de ejecucion soportados (`single`, `multi`, `global4`, `global8`). El artefacto fue validado mediante un release check (version 1.5.1, run `20261205T111608Z-7341ca05`, toolchain `2ce0bc8a4676`) sobre el conjunto de validacion completo de ImageNet.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k.
- Inferencia optimizada para el runtime de Mobilint en el objetivo `aries-rb`, con modos `single`, `multi`, `global4` y `global8`.
- Ejecucion en formato MXQv7 con hash SHA-256 verificable (`e8af24e49074bfda539b1b1f31b3fc4b91f808a29b5524eaa10b4d38857c803e`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en dispositivos edge: el modelo puede ejecutarse en el runtime de Mobilint sobre hardware `aries-rb` para etiquetar imagenes localmente con una precision top-1 de 0,798, sin necesidad de enviar datos a la nube.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias de ImageNet permite construir un primer nivel de triaje antes de un modelo mas costoso o de revision humana.
- Organizacion automatica de bibliotecas de imagenes: etiquetar lotes de fotografias para indexacion, busqueda o agrupacion por categoria con un coste de inferencia bajo.
- Preprocesado en pipelines de vision: usar el modelo como extractor de etiquetas o caracteristicas previo a etapas de deteccion, segmentacion o recuperacion.
- Validacion de calidad en entornos industriales: clasificar imagenes de producto o de linea de produccion en categorias conocidas para detectar desviaciones.
- Benchmarking de despliegue: servir como referencia reproducible (top-1 0,798 sobre 50.000 muestras) para comparar el rendimiento de distintos modos de ejecucion (`single`, `multi`, `global4`, `global8`) en el acelerador objetivo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,798 | ImageNet (validacion) | 50.000 |
| Retencion top-1 | 99,49 % | ImageNet (validacion) | 50.000 |

Los datos proceden del release check 1.5.1 (run `20261205T111608Z-7341ca05`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados comparativos frente a otros modelos ni metricas adicionales como top-5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto MXQv7 ocupa 14.456.424 bytes (aproximadamente 13,8 MiB), por lo que el modelo es muy ligero en almacenamiento.
- GPU recomendadas: no disponible; el artefacto esta orientado al runtime de Mobilint y al objetivo `aries-rb`, no a GPU de proposito general.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para RTX 4090, A100, H100 ni similares en la informacion proporcionada.
- Opciones de despliegue: runtime de Mobilint con formato MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje y no aplican a este artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/tf_efficientnetv2_b2_in1k | no disponible | no aplica | top-1 0,798 (ImageNet, 50.000 muestras) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/tf_efficientnetv2_b2.in1k | no disponible | no aplica | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, checkpoint timm |
| Otras variantes EfficientNetV2 (B0, B1, B3) | no disponible | no aplica | no disponible en la informacion proporcionada | Apache-2.0 (timm) | Hugging Face, timm |

La comparativa se limita a la familia de origen, ya que la informacion proporcionada no incluye datos de otros modelos de clasificacion de imagenes.

## Limitaciones y advertencias

- El modelo solo realiza clasificacion en las 1000 clases de ImageNet-1k; no generaliza a categorias fuera de ese conjunto sin reentrenamiento.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza, especialmente en imagenes fuera de distribucion o de clases poco representadas.
- Sesgos conocidos: no se documentan en la informacion disponible, pero hereda los sesgos del dataset ImageNet-1k utilizado en el entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; la model card indica que la publicacion no otorga derechos adicionales sobre la licencia upstream de timm.
- El artefacto esta empaquetado en formato propietario MXQv7 y depende del runtime de Mobilint; no es directamente cargable en PyTorch, ONNX Runtime ni otras herramientas estandar sin el toolchain correspondiente.
- No se documentan terminos de uso del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un despliegue comercial.
- No dispone de capacidades de texto, razonamiento ni agentes; no debe evaluarse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnetv2_b2_in1k
- Checkpoint upstream timm: https://huggingface.co/timm/tf_efficientnetv2_b2.in1k/blob/b8fba01d75a7934f019a9250378cf041afa5cd20/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnetv2_b2_in1k
