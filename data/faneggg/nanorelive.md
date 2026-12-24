# faneggg/NanoRelive

## Resumen

NanoRelive es un modelo de video-to-video orientado a la síntesis de vistas novedosas (novel-view synthesis) y la reconstrucción 3D a partir de video. Lo desarrolla el autor faneggg junto con los investigadores Yue Chen, Xingyu Chen, Kaicheng Yu, Gerard Pons-Moll y Yuliang Xiu, y se publica bajo el identificador faneggg/NanoRelive en Hugging Face, junto al artículo arXiv:2612.27224, código en GitHub y una demo interactiva en navegador con WebGPU.

El modelo permite "mover la cámara después de grabar": procesa un video una sola vez para construir una escena 4D de gaussianas editable y un conjunto de tokens de escena compactos; después, un refinador de video sintetiza nuevas vistas empleando vistas renderizadas, referencias locales, los tokens de escena y el historial generado en un único paso de denoising por bloque. Es relevante porque combina reconstrucción 3D, edición de objetos y generación de video de forma interactiva, algo poco habitual en los modelos orientados a vídeo publicados hasta ahora.

El checkpoint publicado corresponde a la actualización de entrenamiento 12.000 e incluye dos ficheros de pesos: `scene_builder.safetensors` (368 tensores FP32, 468,37 MB) y `generator.safetensors` (1.041 tensores FP32, 6,54 GB), con un total de 7,01 GB en el repositorio. La arquitectura del refiner se inicializa desde InSpatio-World 1.5 y la del backbone de escena desde LoopViM Stage 4 Conv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de escena (inicializado desde LoopViM Stage 4 Conv) + refiner de video con atención a tokens de escena (inicializado desde InSpatio-World 1.5), basado en representación de escena 4D gaussiana y autoencoder de video Wan 2.1 tiny (taew2_1, congelado) |
| Parametros totales | No disponible en número de parámetros; el checkpoint contiene 368 tensores FP32 (scene builder) y 1.041 tensores FP32 (refiner), 7,01 GB en total |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos publicados están en FP32; la inferencia de la demo usa BF16) |
| Idiomas soportados | No disponible (modelo de video, no de texto) |
| Licencia | Licencia mixta `nanorelive-component-terms`: refiner de video bajo CC BY 4.0 y scene builder bajo CC BY-NC 4.0; el código NanoRelive bajo Apache 2.0 |
| Formato de pesos | safetensors (FP32); requiere además `weights.json` con tamaños y checksums SHA-256, y el autoencoder `taew2_1.pth` de Wan 2.1 tiny |

## Arquitectura y entrenamiento

NanoRelive combina dos componentes entrenados conjuntamente. El scene builder (backbone de escena afinado y encoder de imagen) procesa el video de entrada y construye una escena 4D de gaussianas editable junto a tokens de escena compactos. El refiner de video, con atención a tokens de escena, sintetiza nuevas vistas empleando vistas renderizadas, referencias locales, los propios tokens de escena y el historial generado, en un único paso de denoising por bloque. El backbone de escena se inicializó desde LoopViM Stage 4 Conv y el refiner desde InSpatio-World 1.5.

El entrenamiento conjunto se realizó sobre 16 GPU NVIDIA H100 durante 12.000 actualizaciones con un lote global de 32 escenas. Se aplicó supervisión de imagen y geometría al encoder de imagen y a las 30 ramas de atención a tokens de escena; el autoencoder de video permaneció congelado. El checkpoint se seleccionó por la menor puntuación media LPIPS-VGG sobre 538 escenas de validación. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO, algo poco habitual en modelos de video generativo.

## Capacidades

- Síntesis de vistas novedosas en video a partir de un clip grabado, con un único proceso de reconstrucción previo.
- Reconstrucción 3D y escena 4D editable mediante gaussianas.
- Renderizado interactivo de la escena desde nuevas cámaras (vista gaussiana en bruto o vista refinada).
- Control temporal: congelar la acción mientras se mueve la cámara o seleccionar momentos concretos del video.
- Edición de objetos en 3D y generación de detalles plausibles en superficies no vistas.
- Refinado de video en un único paso de denoising por bloque, orientado a inferencia en tiempo real.
- Exportación a MP4 (por ejemplo, videos silenciosos 832 × 480 H.264 en la demo offline).
- Comparación lado a lado entre el render gaussiano y el resultado refinado en el mismo instante y punto de vista (visor interactivo).
- Soporte de vision/3D, no de texto; no hay tool calling, function calling, agentes ni capacidades multilingües descritas.

## Casos de uso

- **Revisión de grabaciones desde otro ángulo**: reprocesar un video grabado con una sola cámara y generar nuevas vistas para análisis post-producción, aprovechando la escena 4D reconstruida y el refiner de video.
- **Edición de objetos en post-producción**: eliminar o sustituir objetos de una escena antes de exportar el MP4, ya que la escena reconstruida es editable y el refiner genera detalles plausibles en superficies no visibles.
- **Congelación de acción ("bullet time" barato)**: seleccionar un instante del clip mediante el control temporal y mover la cámara alrededor, útil en videoclips, deportes o demostraciones de producto.
- **Visualización y demo interactivas en navegador**: usar el visor con WebGPU (`python -m nanorelive.viewer`) para que un usuario explore una escena reconstruida en tiempo real y compare el render gaussiano con el refinado.
- **Prototipado de previz y cámaras virtuales**: probar trayectorias de cámara sobre material real antes de rodar, usando la demo offline con una ruta de cámara predefinida y exportando a MP4 832 × 480.
- **Generación de datasets sintéticos con geometría consistente**: producir vistas adicionales de un clip para entrenar otros modelos de visión, con supervisión de geometría disponible durante el entrenamiento del modelo.
- **Investigación en representaciones 4D gaussianas**: reutilizar `scene_builder.safetensors` para reconstrucción de escenas y experimentar con el refiner por separado, dado que los pesos se distribuyen divididos por componente.

## Benchmarks y rendimiento

La model card no publica resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K, PSNR, LPIPS, FID, etc.). Sí indica que el checkpoint se seleccionó por la menor puntuación media LPIPS-VGG sobre 538 escenas de validación, pero sin cifras concretas.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el checkpoint ocupa 7,01 GB en FP32 (6,54 GB el refiner y 468,37 MB el scene builder). La inferencia de la demo usa BF16; no se especifica la VRAM mínima.
- **GPU recomendadas**: la demo offline exige una NVIDIA GPU con soporte BF16, lo que incluye H100 (usadas en entrenamiento), A100, RTX 4090 y similares.
- **¿Cabe en consumer GPU?**: presumiblemente sí en tarjetas con BF16 y memoria suficiente (por ejemplo RTX 4090 con 24 GB), aunque no hay cifras oficiales en la información disponible.
- **Despliegue**: código propio de NanoRelive (`python -m nanorelive.demo`, `python -m nanorelive.viewer`); requiere además el autoencoder `taew2_1.pth` de Wan 2.1 tiny. El visor interactivo se ejecuta en navegador con WebGPU.
- **Latencia y throughput**: no disponibles. El modelo se presenta como de "replay interactivo en tiempo real" y refina en un único paso de denoising por bloque, pero sin datos numéricos publicados.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros / tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoRelive (este modelo) | — | 7,01 GB en FP32 (368 + 1.041 tensores) | No disponible | Mixta: CC BY 4.0 (refiner) + CC BY-NC 4.0 (scene builder) | Hugging Face, GitHub, demo web |
| InSpatio-World 1.5 | Base del refiner | No disponible | No disponible | No disponible en la información | Hugging Face (`inspatio/world-1.5`) |
| LoopViM Stage 4 Conv | Base del backbone de escena | No disponible | No disponible | No disponible en la información | Hugging Face (`Inception3D/LoopViM`) |
| Wan 2.1 tiny (taew2_1) | Autoencoder congelado usado | No disponible | No disponible | No disponible en la información | Repositorio `taehv` de madebyollin |

No se dispone en la información proporcionada de otros modelos comparables de novel-view synthesis interactiva con licencia y benchmarks homogéneos, por lo que no es posible hacer una comparativa de rendimiento rigurosa.

## Limitaciones y advertencias

- **Licencia no comercial en una parte**: el scene builder se publica bajo CC BY-NC 4.0 (heredada de LoopViM), lo que restringe su uso comercial; solo el refiner (CC BY 4.0) permite uso comercial con atribución. El código sí es Apache 2.0. Hay que revisar la licencia completa en el fichero LICENSE del repositorio.
- **Riesgo de artefactos de generación**: los grandes movimientos de cámara exponen superficies no vistas en el video original, que el refiner sintetiza de forma plausible pero no necesariamente fiel a la realidad. El artículo muestra ejemplos en la Figura 29.
- **Reaparición parcial tras ediciones grandes**: tras eliminar objetos, partes del objeto eliminado pueden volver a aparecer.
- **Dependencia del autoencoder externo**: el funcionamiento completo requiere descargar `taew2_1.pth` desde un repositorio de terceros (taehv), lo que añade una dependencia y posibles condiciones de licencia adicionales.
- **Sin datos de identidad ni biometría descritos**: no hay información sobre sesgos ni idiomas; el modelo no procesa texto.
- **Idiomas y contexto**: no disponibles; no aplica texto ni multilingüismo.
- **Casos no triviales**: la demo offline funciona con una ruta de cámara predefinida; la interacción libre depende del visor con WebGPU, lo que exige navegador compatible.
- **Nuevo en el ecosistema**: 0 descargas y 5 likes en el momento de la consulta; no hay comunidad ni documentación de terceros que valide comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faneggg/NanoRelive
- Página del proyecto: https://fanegg.github.io/nanorelive-page/
- Demo interactiva: https://fanegg.github.io/nanorelive-page/play/
- Artículo arXiv: https://arxiv.org/abs/2612.27224
- PDF del artículo (Figura 29, limitaciones): https://arxiv.org/pdf/2612.27224#page=22
- Código en GitHub: https://github.com/fanegg/NanoRelive
- Guía de entrenamiento: https://github.com/fanegg/NanoRelive/blob/main/docs/training.md
- Guía de evaluación: https://github.com/fanegg/NanoRelive/blob/main/docs/evaluation.md
- Guía del visor interactivo: https://github.com/fanegg/NanoRelive/blob/main/docs/replay.md#interactive-viewer
- Documentación de datos y selección de checkpoint: https://github.com/fanegg/NanoRelive/blob/main/docs/data.md#checkpoint-selection
- Licencia del modelo: https://huggingface.co/faneggg/NanoRelive/blob/main/LICENSE
- Licencia del código: https://github.com/fanegg/NanoRelive/blob/main/LICENSE
- Autoencoder Wan 2.1 tiny (taew2_1.pth): https://raw.githubusercontent.com/madebyollin/taehv/1a88a7dcafa06f46866661c0d687654aafa5521b/taew2_1.pth
- InSpatio-World 1.5: https://huggingface.co/inspatio/world-1.5
- LoopViM Stage 4 Conv: https://huggingface.co/Inception3D/LoopViM/tree/main/loopvim-stage4-conv-final
- Licencia LoopViM: https://huggingface.co/Inception3D/LoopViM#license
- CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
