# mobilint/hgnetv2_b2_ssld_stage2_ft_in1k

## Resumen

`hgnetv2_b2_ssld_stage2_ft_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura HGNetV2 (variante B2), publicado por Mobilint como artefacto compilado en formato MXQv7 para su plataforma de aceleracion ARIES-RB. El checkpoint original procede de la libreria `timm` (Hugging Face pytorch-image-models), donde se entrena con destilacion SSLD sobre ImageNet-22k y se ajusta fino sobre ImageNet-1k.

El modelo resuelve tareas de clasificacion de imagen a nivel de ImageNet-1k (1000 clases), con una precision top-1 de 0,81854 medida sobre las 50.000 muestras del conjunto de validacion. Su relevancia practica no esta en la arquitectura en si, sino en que Mobilint distribuye una version compilada y verificada (hash SHA-256, retencion de precision del 99,40 % respecto al modelo de referencia) lista para desplegar en su runtime, con soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`.

Es un modelo pequeno (el fichero MXQ ocupa 12.722.876 bytes, unos 12,7 MB) y de licencia Apache-2.0, pensado para inferencia de vision en el borde o en aceleradores dedicados, no para generacion de texto ni tareas multimodales generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGNetV2 (variante B2), red convolucional de clasificacion de imagenes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto precompilado en formato MXQv7) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para ARIES-RB); checkpoint original en timm |
| Tamano del artefacto | 12.722.876 bytes (~12,7 MB) |
| SHA-256 | 31d44f788c6ae5c506475266d46cc55b937222a183ed23a53de85ca8d78bd31b |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| Dataset de evaluacion | ImageNet (val, 50.000 muestras) |
| Top-1 accuracy | 0,81854 |
| Retencion de precision | 99,395 % |

## Arquitectura y entrenamiento

HGNetV2 es una familia de redes neuronales convolucionales eficientes disenada por Baidu (PaddleClas) y reimplementada en `timm`. La variante B2 emplea bloques convolucionales con conexiones residuales y modulos de atencion ligera, optimizada para un buen compromiso entre precision y coste computacional. El sufijo `ssld_stage2_ft_in1k` indica el regimen de entrenamiento: destilacion auto-supervisada (SSLD, Self-Supervised Learning Distillation) en una primera fase sobre ImageNet-22k, seguida de ajuste fino (fine-tuning) sobre ImageNet-1k.

Mobilint no entrena el modelo desde cero: toma el checkpoint de `timm`, lo compila a su formato MXQv7 para el acelerador ARIES-RB y publica el artefacto junto con una verificacion de release (release check 1.5.1, run `20261205T111608Z-9bc5b1f4`, toolchain `2ce0bc8a4676`). La evaluacion se realiza sobre las 50.000 imagenes de validacion de ImageNet con protocolo `imagenet-top1@1`, obteniendo 0,81854 de top-1 y una retencion del 99,395 % frente al modelo de referencia. No se documentan en la informacion disponible detalles sobre tecnicas de cuantizacion, poda ni destilacion adicional aplicadas durante la compilacion.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Inferencia optimizada para el acelerador ARIES-RB mediante el runtime de Mobilint.
- Ejecucion en cuatro modos de core: `single`, `multi`, `global4` y `global8`, lo que permite escalar el paralelismo segun el numero de nucleos disponibles.
- Artefacto verificado con hash SHA-256 y metricas de retencion de precision, orientado a despliegues reproducibles.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modos de pensamiento: es exclusivamente un modelo de vision por clasificacion.

## Casos de uso

- Clasificacion de imagenes en el borde: el artefacto de 12,7 MB cabe en memoria de aceleradores de bajo consumo, por lo que puede ejecutarse en dispositivos ARIES-RB para etiquetar imagenes localmente sin enviar datos a la nube.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias ImageNet para descartar o priorizar contenido antes de un pipeline de revision humana.
- Etiquetado automatico de datasets: pre-anotar grandes colecciones de imagenes con las 1000 clases de ImageNet para acelerar la curacion de datos de entrenamiento.
- Sistemas de vision en produccion industrial: inspeccion visual de productos o componentes donde las clases relevantes se mapean a categorias de ImageNet (por ejemplo, tipos de materiales o defectos genericos).
- Benchmarking de hardware y runtime: el modelo sirve como carga de referencia para medir latencia y throughput de los modos `single`, `multi`, `global4` y `global8` en ARIES-RB.
- Clasificacion en pipelines de CI/CD de modelos: al estar verificado con hash y con metricas de retencion, puede usarse como prueba de regresion para validar que una nueva version del toolchain no degrada la precision.
- Aplicaciones de busqueda visual: generar etiquetas de clase para indexar imagenes y habilitar busquedas filtradas por categoria.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,81854 | val, 50.000 muestras |
| ImageNet-1k | Retencion de precision | 99,395 % | frente al modelo de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 12,7 MB, por lo que el peso en memoria es muy reducido.
- GPU recomendadas: el artefacto esta compilado para el acelerador ARIES-RB de Mobilint; no se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: no disponible; el formato MXQv7 no es un formato estandar de GPU consumer.
- Opciones de despliegue: runtime de Mobilint para ARIES-RB (libreria `mobilint`), con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de clasificacion de imagenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hgnetv2_b2_ssld_stage2_ft_in1k (este) | no disponible | no aplica | 0,81854 (MXQv7, ARIES-RB) | Apache-2.0 | Hugging Face (mobilint) |
| hgnetv2_b2.ssld_stage2_ft_in1k (timm) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras variantes HGNetV2 (B0, B1, B3, B4) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |
| Otras CNN de clasificacion ImageNet (ResNet, EfficientNet, ConvNeXt) | no disponible | no aplica | no disponible | variable | Hugging Face (timm) |

La comparativa se limita al modelo upstream de `timm` y a otras variantes de la misma familia; no se dispone de cifras de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1000 clases de ImageNet-1k; cualquier categoria fuera de ese conjunto no se reconoce correctamente.
- Riesgo de alucinacion en el sentido de falsos positivos: una imagen fuera de distribucion siempre recibe una de las 1000 etiquetas, sin opcion de "desconocido".
- Sesgos conocidos: los heredados de ImageNet-1k y de ImageNet-22k (sesgos de representacion por clase, geografia y contexto de captura); no se documentan analisis de sesgo en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de `timm` sigue siendo aplicable y la publicacion no concede derechos adicionales; no se registraron terminos de dataset en el onboarding.
- El artefacto esta compilado para ARIES-RB en formato MXQv7; no es portable a otros runtimes sin reconversion.
- No se documentan detalles de cuantizacion ni de perdida de precision por modo de ejecucion (`single`, `multi`, `global4`, `global8`); la retencion del 99,395 % corresponde al modo evaluado en el release check.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/hgnetv2_b2_ssld_stage2_ft_in1k
- Modelo upstream en timm: https://huggingface.co/timm/hgnetv2_b2.ssld_stage2_ft_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hgnetv2_b2_ssld_stage2_ft_in1k
