# mobilint/rexnetr_300_sw_in12k_ft_in1k

## Resumen

`mobilint/rexnetr_300_sw_in12k_ft_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura ReXNet-R (variante de 300 capas de la familia ReXNet, disenada para maximizar la eficiencia de representacion en redes convolucionales). El checkpoint original procede de la libreria `timm` (PyTorch Image Models) de Hugging Face, y ha sido empaquetado y validado por Mobilint para su despliegue en su plataforma de aceleracion `aries-rb` en formato MXQv7.

El modelo ha sido preentrenado en ImageNet-12k y ajustado fino en ImageNet-1k, lo que le permite ofrecer una precision top-1 de 0,84272 sobre el conjunto de validacion completo de ImageNet (50 000 muestras). Es relevante porque Mobilint publica el artefacto compilado junto con una verificacion de release reproducible (release 1.5.1), lo que facilita la integracion en pipelines de inferencia en hardware dedicado sin necesidad de recompilar el grafo.

Al tratarse de una red convolucional pura de clasificacion, no dispone de ventana de contexto ni de capacidades generativas: su proposito es exclusivamente la clasificacion de imagenes estaticas en 1 000 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReXNet-R (CNN, variante de 300 capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 compilado; modos soportados: `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para `aries-rb`); el checkpoint original de `timm` esta en safetensors/PyTorch |

## Arquitectura y entrenamiento

ReXNet-R es una red neuronal convolucional disenada para corregir el fenomeno de "representational bottleneck" tipico de las CNN profundas, mediante un diseno equilibrado de canales por capa y funciones de activacion mejoradas. La variante `rexnetr_300` corresponde a una configuracion de 300 capas, orientada a maximizar la precision dentro de la familia ReXNet. El modelo se entreno en dos fases: preentrenamiento en ImageNet-12k (aproximadamente 12 000 clases) y ajuste fino posterior en ImageNet-1k, de ahi el sufijo `sw_in12k_ft_in1k`.

No se dispone de informacion sobre el numero exacto de tokens/imagenes vistas durante el entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de aumento de datos especificas mas alla de las estandar de `timm`. Tampoco se documenta el uso de destilacion, poda ni cuantizacion durante el entrenamiento. El artefacto publicado por Mobilint es el resultado de compilar el checkpoint de `timm` con su toolchain (hash `2ce0bc8a4676`) y verificar la retencion de precision tras la compilacion: se reporta una retencion del 99,657 % respecto al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en 1 000 clases de ImageNet-1k.
- Inferencia sobre imagenes estaticas individuales; no soporta video ni secuencias.
- Ejecucion en hardware `aries-rb` de Mobilint mediante el runtime `mblt` en formato MXQv7.
- Modos de ejecucion soportados: `single`, `multi`, `global4` y `global8` (distintas estrategias de paralelizacion/agrupacion de inferencia).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de procesamiento de lenguaje natural.
- No dispone de modo "thinking" ni de salidas estructuradas mas alla del vector de logits de 1 000 clases.

## Casos de uso

- Clasificacion automatica de imagenes en produccion sobre aceleradores `aries-rb`: el modelo se carga como artefacto MXQv7 ya compilado, evitando la recompilacion del grafo y permitiendo desplegar un clasificador de 1 000 clases con precision top-1 del 84,3 % en el conjunto de validacion de ImageNet.
- Etiquetado previo en pipelines de datos: usar el modelo como primer filtro para asignar clases ImageNet a grandes volumenes de imagenes antes de un etiquetado humano o de un modelo mas costoso.
- Moderacion de contenido basada en categorias visuales: clasificar imagenes entrantes en categorias conocidas de ImageNet (por ejemplo, armas, animales, objetos) como senal auxiliar en sistemas de moderacion.
- Sistema de recomendacion visual: extraer la clase predicha como caracteristica categorica para alimentar un motor de recomendacion o de busqueda por similitud.
- Control de calidad en linea de produccion: inspeccionar imagenes de producto o de planta para detectar categorias no conformes, aprovechando la baja latencia esperada de una CNN de 300 capas en hardware dedicado.
- Benchmark de referencia para validar el toolchain de Mobilint: el modelo se publica con un `release_check` reproducible (run `20261205T111608Z-a9d79131`) que sirve para verificar que una nueva version del compilador o del runtime mantiene la precision top-1 esperada.
- Clasificacion en dispositivos de borde con `aries-rb`: al ser un artefacto compilado de ~42,6 MB, es adecuado para despliegues con memoria limitada donde no cabe un modelo de vision de mayor tamano.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet (val, 50 000 muestras) | Top-1 accuracy | 0,84272 | Release check 1.5.1, run `20261205T111608Z-a9d79131`, toolchain `2ce0bc8a4676` |
| Retencion tras compilacion | Top-1 accuracy retention | 99,657 % | Respecto al modelo de referencia |

No se han publicado resultados adicionales de benchmarks (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 42 644 253 bytes (~42,6 MB), por lo que el peso en memoria es reducido.
- GPU recomendadas: no disponible; el artefacto esta compilado especificamente para el acelerador `aries-rb` de Mobilint, no para GPU genericas.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el formato MXQv7 no es un formato estandar de PyTorch/ONNX y requiere el runtime `mblt`.
- Opciones de despliegue: runtime `mblt` de Mobilint sobre `aries-rb`; para el checkpoint original de `timm` puede usarse PyTorch o exportarse a ONNX (el tag `onnx` aparece en los metadatos del repo, aunque el artefacto principal es MXQv7).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/rexnetr_300_sw_in12k_ft_in1k` | no disponible | no aplica | 0,84272 | Apache-2.0 | Hugging Face (artefacto MXQv7) |
| `timm/rexnetr_300.sw_in12k_ft_in1k` | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (checkpoint original) |
| Otras variantes ReXNet de `timm` | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face |

La comparativa con alternativas de la misma categoria (por ejemplo, EfficientNet, RegNet o ConvNeXt en `timm`) no se incluye porque no se dispone de sus resultados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes en las 1 000 clases de ImageNet-1k; no generaliza a categorias fuera de ese conjunto sin reentrenamiento.
- No dispone de capacidades generativas, de razonamiento ni de procesamiento de lenguaje natural.
- El artefacto publicado esta compilado para el acelerador `aries-rb` de Mobilint; no es directamente ejecutable en GPU genericas sin usar el checkpoint original de `timm`.
- La licencia Apache-2.0 cubre el codigo de `timm` y el checkpoint declara `apache-2.0`, pero no se ha registrado un analisis de terminos del dataset de entrenamiento (ImageNet-1k / ImageNet-12k); conviene revisar las condiciones de uso de ImageNet para uso comercial.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrio de clases, sesgos culturales y de representacion).
- No se documentan metricas de calibracion, robustez ante perturbaciones ni comportamiento fuera de distribucion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La fecha de creacion del repositorio (2026-12-15) y el `run_id` del release check (20261205) son posteriores a la fecha actual; deben tratarse como metadatos del artefacto y no como garantia de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/rexnetr_300_sw_in12k_ft_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/rexnetr_300.sw_in12k_ft_in1k/blob/524b9020be9649c58f7b4c48e52def228b97ea08/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/rexnetr_300_sw_in12k_ft_in1k
