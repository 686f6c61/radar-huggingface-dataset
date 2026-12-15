# mobilint/hgnetv2_b6_ssld_stage2_ft_in1k

## Resumen

`hgnetv2_b6_ssld_stage2_ft_in1k` es un clasificador de imagenes basado en la arquitectura HGNetV2 (variante B6), publicado por mobilint en Hugging Face como un artefacto compilado para su runtime propietario y su linea de aceleradores Aries-RB. El modelo no es un modelo de lenguaje: es una red neuronal convolucional de vision entrenada para clasificacion de imagenes sobre ImageNet-1k, derivada del checkpoint original de la libreria `timm` (`timm/hgnetv2_b6.ssld_stage2_ft_in1k`).

El artefacto publicado contiene los pesos en formato MXQv7 bajo el directorio `aries-rb/`, junto con metadatos de compilacion y verificacion de release. Segun la model card, el modelo alcanza una precision top-1 de 0,86166 sobre las 50.000 muestras de validacion de ImageNet, con una retencion del 99,77 % respecto al modelo original.

Su relevancia es practica: permite desplegar un clasificador de imagenes de alta precision en hardware Aries-RB de mobilint sin necesidad de recompilar desde PyTorch, con pesos ya cuantizados y validados en cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGNetV2 (variante B6), red neuronal convolucional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | MXQv7 (formato propietario de mobilint); no se detallan niveles de bit |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (directorio `aries-rb/`); el checkpoint original de timm esta en safetensors/PyTorch |
| Tamano del artefacto | 81.832.988 bytes (aproximadamente 78 MiB) |
| SHA-256 | `a90b08d9715ba28728d9e2411edbd7cb5cdb38846b692fcb4537c71730d3b14c` |
| Tarea | Clasificacion de imagenes (ImageNet-1k, 1.000 clases) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |

## Arquitectura y entrenamiento

El modelo se basa en HGNetV2, una familia de redes convolucionales eficientes disenada por Baidu para tareas de vision. La variante B6 es la de mayor capacidad de la familia y utiliza bloques convolucionales con conexiones residuales y normalizacion de grupo. El checkpoint original pertenece a la libreria `timm` (PyTorch Image Models) y sigue el esquema de entrenamiento `ssld_stage2_ft_in1k`: preentrenamiento con el metodo SSLD (Self-Supervised Learning Distillation) sobre ImageNet-22k y posterior ajuste fino sobre ImageNet-1k.

La model card no detalla el numero de parametros, la composicion exacta del dataset ni hiperparametros de entrenamiento. Lo que si documenta es el proceso de compilacion y verificacion realizado por mobilint: el checkpoint fue convertido a MXQv7 con el toolchain `2ce0bc8a4676` en la release 1.5.1 (run `20261205T111608Z-670245eb`) y evaluado sobre las 50.000 imagenes de validacion de ImageNet, obteniendo una top-1 de 0,86166 y una retencion del 99,773 % respecto al modelo de referencia. Se soportan cuatro esquemas de inferencia (`single`, `multi`, `global4`, `global8`), lo que sugiere distintas estrategias de reparto o paralelismo sobre el acelerador.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia compilada para el runtime de mobilint y aceleradores Aries-RB.
- Cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) para adaptar el despliegue al hardware disponible.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es exclusivamente un modelo de vision.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene capacidades multilingues ni de procesamiento de lenguaje.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion sobre aceleradores Aries-RB: el artefacto MXQv7 ya compilado permite desplegar un clasificador con 86,17 % de top-1 en ImageNet sin recompilar desde PyTorch, reduciendo el tiempo de integracion.
- Moderacion de contenido visual: usar la salida de 1.000 clases como senal auxiliar para filtrar categorias sensibles en pipelines de subida de imagenes.
- Etiquetado automatico de catalogos de producto: clasificar imagenes de inventario en categorias predefinidas para prellenar metadatos en sistemas de gestion.
- Filtrado previo en pipelines de vision: actuar como primera etapa de clasificacion para descartar imagenes irrelevantes antes de pasar a modelos mas costosos (deteccion, segmentacion, OCR).
- Clasificacion en el borde (edge): el tamano del artefacto (aproximadamente 78 MiB) y los modos de ejecucion `global4`/`global8` lo hacen adecuado para dispositivos con recursos limitados donde no cabe un modelo de vision de mayor tamano.
- Benchmarking de hardware: servir como carga de referencia para medir throughput y latencia de los aceleradores Aries-RB en tareas de clasificacion.
- Investigacion en compresion y cuantizacion: comparar la retencion del 99,77 % del artefacto MXQv7 frente al checkpoint original de timm para evaluar el impacto de la cuantizacion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,86166 | ImageNet (validacion) | 50.000 |
| Retencion top-1 | 99,773 % | ImageNet (validacion) | 50.000 |

Los datos provienen de la release check 1.5.1 (run `20261205T111608Z-670245eb`, toolchain `2ce0bc8a4676`). No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto ocupa aproximadamente 78 MiB, por lo que el consumo de memoria del modelo es reducido y el grueso del consumo dependera del tamano de lote y de las activaciones.
- GPU recomendadas: el artefacto esta compilado para aceleradores Aries-RB de mobilint; no se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) en el formato MXQv7.
- Cabe en GPU consumer: no disponible para el formato MXQv7; el checkpoint original de timm en PyTorch puede ejecutarse en GPU consumer, pero no se aportan cifras de VRAM.
- Opciones de despliegue: runtime de mobilint con soporte MXQv7 y modos `single`, `multi`, `global4`, `global8`; para el checkpoint original, la libreria `timm` sobre PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hgnetv2_b6_ssld_stage2_ft_in1k (mobilint, MXQv7) | no disponible | no aplica | 0,86166 | Apache-2.0 | Hugging Face, runtime mobilint |
| timm/hgnetv2_b6.ssld_stage2_ft_in1k (original) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face, PyTorch/timm |
| Otras variantes HGNetV2 (B0-B5) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face, timm |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros fabricantes (por ejemplo, EfficientNet o ConvNeXt) en parametros, contexto y rendimiento. La comparativa se limita al checkpoint original de timm y a las demas variantes de la familia HGNetV2.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto ni lenguaje natural; no debe usarse para tareas de generacion o razonamiento.
- El artefacto publicado esta en formato MXQv7 y compilado para el runtime de mobilint; no es directamente portable a otros frameworks sin reconversion.
- La licencia Apache-2.0 cubre el codigo de timm y el checkpoint declara Apache-2.0, pero la model card indica que los terminos del dataset de entrenamiento (ImageNet-1k, ImageNet-22k) no fueron verificados en el onboarding; conviene revisar las condiciones de uso de ImageNet para aplicaciones comerciales.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea en clases ambiguas o fuera de distribucion.
- Sesgos conocidos: no disponibles; hereda los sesgos de ImageNet-1k en cuanto a representacion de clases y dominios visuales.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no procesa lenguaje.
- Para produccion, verificar que el hardware objetivo sea compatible con el runtime de mobilint y con los modos de ejecucion declarados.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/hgnetv2_b6_ssld_stage2_ft_in1k
- Checkpoint original de timm: https://huggingface.co/timm/hgnetv2_b6.ssld_stage2_ft_in1k
- Repositorio de timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el repositorio de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hgnetv2_b6_ssld_stage2_ft_in1k
