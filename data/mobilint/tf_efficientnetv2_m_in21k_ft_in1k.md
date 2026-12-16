# mobilint/tf_efficientnetv2_m_in21k_ft_in1k

## Resumen

`mobilint/tf_efficientnetv2_m_in21k_ft_in1k` es una publicacion de Mobilint del clasificador de imagenes EfficientNetV2-M de la libreria `timm` (PyTorch Image Models), convertido a formato ONNX y empaquetado en su formato propietario MXQv7 para su despliegue sobre el acelerador ARIES-RB. El modelo original se entrena en dos fases: preentrenamiento en ImageNet-21k y ajuste fino en ImageNet-1k, lo que le permite clasificar imagenes en las 1000 clases de ImageNet-1k con una precision top-1 declarada de 0,85592 sobre las 50 000 muestras de validacion.

Se trata de una publicacion de inferencia, no de un modelo de lenguaje: no genera texto, no razona y no soporta tool calling. Su relevancia radica en que Mobilint distribuye un artefacto ya compilado y verificado (release check 1.5.1) con modos de ejecucion `single`, `multi`, `global4` y `global8`, lo que facilita la reproduccion de la evaluacion y el despliegue en hardware especifico. El repositorio ocupa 0,1 GB y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-M (red convolucional con compound scaling y bloques Fused-MBConv/MBConv) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de ImageNet-1k en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para ARIES-RB); ONNX como tag de la publicacion |

## Arquitectura y entrenamiento

EfficientNetV2-M es una red neuronal convolucional de la familia EfficientNetV2, que combina bloques Fused-MBConv en las primeras etapas y MBConv en las posteriores, con escalado compuesto de profundidad, anchura y resolucion. El modelo se preentrena en ImageNet-21k (aproximadamente 14 millones de imagenes y 21 000 clases) y despues se ajusta fino en ImageNet-1k (1000 clases), estrategia habitual en la familia `timm` para mejorar la transferencia y la precision final.

La publicacion de Mobilint no aporta detalles adicionales sobre hiperparametros, numero exacto de tokens o muestras vistas, ni sobre tecnicas de aumento de datos o regularizacion. El artefacto se compila con el esquema de inferencia `all` y se evalua con el protocolo `imagenet/imagenet-top1@1` sobre el conjunto `imagenet/val/all-50000`, con una retencion de precision top-1 del 99,53 % respecto al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales (el backbone EfficientNetV2-M es reutilizable para tareas downstream, aunque la publicacion no lo documenta explicitamente).
- Ejecucion en el acelerador ARIES-RB mediante el runtime de Mobilint, con modos `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion sobre ARIES-RB: el artefacto MXQv7 ya compilado permite desplegar el modelo sin recompilar, con precision top-1 verificada de 0,85592 sobre ImageNet-1k.
- Moderacion de contenido visual: clasificar imagenes entrantes en categorias de ImageNet para filtrar o etiquetar automaticamente en pipelines de ingestion.
- Etiquetado automatico de catalogos: asignar categorias a imagenes de producto o inventario usando las clases de ImageNet como taxonomia base.
- Extraccion de embeddings para busqueda visual: usar el backbone como extractor de caracteristicas y construir un indice vectorial para recuperacion por similitud.
- Filtrado previo en pipelines de vision: descartar imagenes irrelevantes antes de pasar a un modelo mas costoso (deteccion, segmentacion o VLM).
- Validacion de releases de modelos: reproducir la evaluacion declarada (50 000 muestras, top-1 0,85592) para comprobar la integridad del artefacto mediante su SHA-256.
- Benchmarking de hardware: medir latencia y throughput en ARIES-RB con los distintos modos de ejecucion (`single`, `multi`, `global4`, `global8`) para comparar configuraciones.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,85592 | 50 000 muestras de validacion |
| ImageNet-1k | Retencion top-1 vs. referencia | 99,53 % | — |

Datos de la release check 1.5.1 (run `20261205T111608Z-6c972a5c`, toolchain `2ce0bc8a4676`). No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto MXQv7 ocupa 67 887 237 bytes (aproximadamente 65 MB) y esta pensado para el acelerador ARIES-RB.
- GPU recomendadas: no disponibles; el despliegue documentado es sobre ARIES-RB de Mobilint.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: runtime de Mobilint para ARIES-RB con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imagenes).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/tf_efficientnetv2_m_in21k_ft_in1k | no disponible | no aplica | Top-1 0,85592 en ImageNet-1k | Apache-2.0 | Hugging Face (MXQv7, ARIES-RB) |
| timm/tf_efficientnetv2_m.in21k_ft_in1k | no disponible | no aplica | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (PyTorch) |
| Otras variantes EfficientNetV2 (S, L) | no disponible | no aplica | no disponible en la informacion proporcionada | Apache-2.0 (timm) | Hugging Face |

La comparativa se limita al modelo upstream de `timm` y a otras variantes de la familia; no se dispone de datos de rendimiento de los alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto ni soporta tareas de lenguaje.
- Precision top-1 de 0,85592 implica una tasa de error de aproximadamente el 14,4 % en ImageNet-1k; no es adecuado para tareas que requieran precision muy alta sin validacion adicional.
- Sesgos conocidos: no documentados en la informacion proporcionada; los modelos entrenados en ImageNet heredan los sesgos de dicho dataset.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede asignar clases incorrectas con alta confianza en imagenes fuera de distribucion.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; la publicacion de Mobilint no concede derechos adicionales sobre el modelo upstream.
- El artefacto esta compilado para ARIES-RB en formato MXQv7; no es directamente ejecutable en GPU generica sin conversion.
- No se registraron terminos de dataset en el onboarding; el uso de los datos de entrenamiento (ImageNet-21k e ImageNet-1k) puede estar sujeto a sus propias condiciones.
- Idiomas: las etiquetas de salida estan en ingles (clases de ImageNet-1k).

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnetv2_m_in21k_ft_in1k
- Modelo upstream en timm: https://huggingface.co/timm/tf_efficientnetv2_m.in21k_ft_in1k
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnetv2_m_in21k_ft_in1k
