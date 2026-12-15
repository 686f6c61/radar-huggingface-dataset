# mobilint/edgenext_xx_small_in1k

## Resumen

`mobilint/edgenext_xx_small_in1k` es una publicacion de Mobilint que empaqueta el clasificador de imagenes `edgenext_xx_small.in1k` procedente de la libreria `timm` (pytorch-image-models) en formato propietario MXQ (MXQv7), pensado para su despliegue en el runtime Aries-RB de Mobilint. No es un modelo nuevo entrenado por Mobilint, sino una conversion y verificacion de un checkpoint upstream ya existente, con artefactos de compilacion para distintos modos de ejecucion (`single`, `multi`, `global4`, `global8`).

El modelo resuelve clasificacion de imagenes en ImageNet-1k (1000 clases) con una arquitectura EdgeNeXt, disenada para eficiencia en dispositivos con recursos limitados. Segun la release check 1.5.1 ejecutada sobre las 50000 muestras de validacion de ImageNet, obtiene una top-1 accuracy de 0,71172, con una retencion del 99,015 % respecto al checkpoint de referencia.

Su relevancia es acotada: el repositorio no contiene pesos en safetensors ni GGUF, sino un artefacto MXQ de 4 101 062 bytes (aproximadamente 4 MB), lo que lo hace interesante unicamente para quien vaya a desplegar sobre el runtime Aries-RB de Mobilint. Para el resto de flujos (PyTorch, ONNX Runtime, TensorRT) conviene acudir al checkpoint original de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EdgeNeXt (CNN hibrida con atencion, familia `edgenext_xx_small`) |
| Parametros totales | no disponible (el artefacto MXQ ocupa 4 101 062 bytes; el numero de parametros no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen unica) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; no se detalla esquema de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | MIT (checkpoint); el codigo de `timm` es Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto propietario de Mobilint); no se publican safetensors, GGUF ni ONNX en este repo |
| Tarea | image-classification (ImageNet-1k, 1000 clases) |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `58d2463a3ef8de513e3e4c44832019ccd1eeb23912150d613c388484c969a16a` |

## Arquitectura y entrenamiento

EdgeNeXt es una arquitectura de vision que combina bloques convolucionales con un modulo de atencion ligero (SDSA, *split depth-wise transpose attention*), orientada a reducir el coste computacional frente a ViT puros manteniendo capacidad de modelado global. La variante `xx_small` es la mas pequena de la familia y esta pensada para inferencia en dispositivos con presupuesto de computo muy ajustado.

El entrenamiento corresponde al checkpoint upstream `timm/edgenext_xx_small.in1k`, entrenado sobre ImageNet-1k. La model card no documenta el numero de tokens, la composicion del dataset ni si hubo etapas de ajuste fino adicionales; solo indica que los datos de entrenamiento son `imagenet-1k`. No se registraron terminos de dataset especificos durante el onboarding.

La aportacion de Mobilint es la compilacion del checkpoint a MXQv7 con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) y la verificacion de precision mediante una release check (version 1.5.1, run `20261205T111608Z-e044e8cb`, toolchain `2ce0bc8a4676`). El campo `retention_percent` de 99,015 % para top-1 indica la fidelidad del artefacto compilado frente al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Inferencia de imagen unica (no hay componente de texto ni de multiples modalidades).
- Ejecucion en el runtime Aries-RB de Mobilint en cuatro modos precompilados.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento explicito ni salida de etiquetas think.
- No soporta vision generativa, deteccion, segmentacion ni audio: unicamente etiquetado top-1/top-k.

## Casos de uso

- Clasificacion de imagenes en el borde con runtime Aries-RB: el artefacto MXQ de 4 MB cabe en memoria de dispositivos empotrados y permite etiquetar imagenes localmente sin enviar datos a la nube.
- Filtrado previo en pipelines de vision: usar la salida top-1 como etapa de descarte rapido antes de un modelo mayor (deteccion, segmentacion o VLM), reduciendo el coste computacional del pipeline.
- Moderacion de contenido basica: clasificar imagenes entrantes en categorias de ImageNet para marcar contenido potencialmente sensible antes de revision humana.
- Etiquetado automatico de datasets: pre-anotar grandes volumenes de imagenes con las 1000 clases de ImageNet como punto de partida para anotacion posterior.
- Clasificacion en camaras y sensores industriales: integrar el modelo en dispositivos de inspeccion visual que solo necesitan categorizar escenas o productos entre clases conocidas.
- Benchmarking de hardware: emplear el modelo como carga de referencia para medir latencia y throughput del runtime Aries-RB en los modos `single`, `multi`, `global4` y `global8`.
- Prototipado rapido de aplicaciones de vision: sustituir el checkpoint original de `timm` por esta version compilada cuando el objetivo final es desplegar en hardware Mobilint.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,71172 | ImageNet (val) | 50 000 |
| Retencion top-1 frente a referencia | 99,015 % | ImageNet (val) | 50 000 |

Datos de la release check 1.5.1 (run `20261205T111608Z-e044e8cb`, toolchain `2ce0bc8a4676`). No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ ocupa 4 101 062 bytes (aproximadamente 4 MB), por lo que el modelo es muy ligero y cabe en practicamente cualquier dispositivo con runtime Aries-RB.
- GPU recomendadas: no disponible; el modelo esta empaquetado para el runtime Aries-RB de Mobilint, no para GPUs de proposito general.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para RTX 4090, RTX 3090 ni similares en este repositorio.
- Opciones de despliegue: runtime Aries-RB de Mobilint (unica via documentada). No se publican pesos en formatos compatibles con vLLM, llama.cpp, Ollama, TGI, ONNX Runtime o TensorRT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/edgenext_xx_small_in1k` (este) | no disponible | imagen 224x224 (estandar ImageNet) | 0,71172 (release check) | MIT (checkpoint), Apache-2.0 (timm) | MXQv7 en HF, runtime Aries-RB |
| `timm/edgenext_xx_small.in1k` | no disponible en la informacion | imagen 224x224 | no disponible en la informacion | MIT (checkpoint) | Pesos PyTorch en HF |
| Otras variantes EdgeNeXt de `timm` (`edgenext_small`, `edgenext_base`) | no disponible en la informacion | imagen 224x224 | no disponible en la informacion | MIT / Apache-2.0 | Pesos PyTorch en HF |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros fabricantes (MobileNetV3, EfficientNet, ConvNeXt) en terminos de precision o latencia.

## Limitaciones y advertencias

- El repositorio no contiene pesos en safetensors, GGUF ni ONNX; solo un artefacto MXQv7 propietario, por lo que no es utilizable fuera del runtime Aries-RB de Mobilint.
- La licencia del checkpoint es MIT, pero el codigo de `timm` es Apache-2.0; hay que respetar ambas condiciones en caso de redistribucion.
- No se documentan los terminos del dataset de entrenamiento (ImageNet-1k); en produccion conviene revisar las condiciones de uso de ImageNet para uso comercial.
- El modelo esta limitado a las 1000 clases de ImageNet-1k; no generaliza a categorias fuera de ese vocabulario.
- Riesgo de alucinacion en el sentido de falsos positivos: al ser un clasificador cerrado, siempre asigna una de las 1000 clases, incluso ante imagenes fuera de distribucion.
- Sesgos conocidos: no se documentan sesgos especificos, pero hereda los sesgos de ImageNet-1k (desequilibrio de clases, sesgos demograficos y geograficos del dataset).
- No se publican metricas de calibracion, top-5 ni rendimiento en dominios distintos de ImageNet.
- El numero de parametros y el esquema de cuantizacion del artefacto MXQ no se detallan, lo que dificulta estimar requisitos de memoria con precision.
- La fecha de creacion del repositorio (2026-12-15) y el numero de descargas (0) indican que es una publicacion reciente y sin validacion externa por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/edgenext_xx_small_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/edgenext_xx_small.in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/edgenext_xx_small_in1k
