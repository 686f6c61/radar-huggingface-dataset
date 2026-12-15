# mobilint/semnasnet_075_rmsp_in1k

## Resumen
`semnasnet_075_rmsp_in1k` es un modelo de clasificación de imágenes publicado por Mobilint, derivado del checkpoint `timm/semnasnet_075.rmsp_in1k` del repositorio `pytorch-image-models` (timm) de Hugging Face. Pertenece a la familia MNASNet, una arquitectura de red neuronal convolucional ligera diseñada mediante búsqueda de arquitecturas neuronales (NAS) para obtener un buen compromiso entre precisión y coste computacional en dispositivos con recursos limitados.

El modelo se distribuye en formato MXQv7, un formato propietario de Mobilint asociado a su toolchain y a su plataforma `aries-rb`, con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`. El checkpoint original está entrenado sobre ImageNet-1k y alcanza un 72,79 % de top-1 accuracy en el conjunto de validación completo (50 000 muestras), con una retención del 99,73 % respecto al checkpoint de referencia.

Su relevancia radica en que permite ejecutar clasificación de imágenes de bajo coste en hardware acelerado de Mobilint, manteniendo la licencia Apache-2.0 del upstream. No obstante, la información pública disponible es escasa y no se documentan parámetros exactos, contexto ni idiomas, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MNASNet (red neuronal convolucional, familia mnasnet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos single, multi, global4, global8) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (tamaño 4 259 426 bytes); SHA-256 4728beef2d23a380846d73b911ffbcedbe53e0fb020bf08e32c5c2bed83fef43 |

## Arquitectura y entrenamiento
La arquitectura corresponde a MNASNet, una red convolucional generada mediante Neural Architecture Search (NAS) con el objetivo de optimizar latencia y precisión en plataformas móviles. El sufijo `075` indica el factor de escala de la variante (aproximadamente 0,75 del ancho base de la familia MNASNet), y `rmsp` hace referencia a la configuración de reducción y muestreo espacial usada en el checkpoint de timm.

El entrenamiento se realizó sobre ImageNet-1k, según declara la model card del upstream. No se documenta el número exacto de épocas, la composición completa del dataset, ni si hubo fases de ajuste fino con RLHF/DPO (no aplicable en visión). La evaluación reportada por Mobilint corresponde a una release check (versión 1.5.1, run `20261205T111608Z-7c24a142`, toolchain `2ce0bc8a4676`) sobre las 50 000 muestras de validación de ImageNet, con top-1 accuracy de 0,72792.

## Capacidades
- Clasificación de imágenes en 1 000 clases de ImageNet-1k.
- Extracción de características visuales (representaciones intermedias) si el runtime lo permite.
- Ejecución en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso
- Clasificación de imágenes en el borde (edge): el modelo puede etiquetar imágenes en dispositivos con hardware Mobilint (`aries-rb`) usando el formato MXQv7, adecuado por su tamaño reducido (≈4,3 MB) y su naturaleza convolucional ligera.
- Filtrado y moderación de contenido visual: integrado en pipelines que descartan o etiquetan imágenes antes de su almacenamiento, aprovechando la inferencia de bajo coste.
- Organización automática de galerías y catálogos: clasificación de fotos en categorías ImageNet como paso previo a un sistema de búsqueda o indexación.
- Preprocesado en pipelines de visión por computador: uso del modelo como extractor de características o clasificador base antes de etapas más costosas.
- Validación de calidad en líneas de producción: detección de categorías de producto o de defectos visuales cuando las clases coinciden con las de ImageNet.
- Investigación y benchmarking en hardware Mobilint: el modelo sirve como referencia reproducible (release check con SHA-256 y run_id) para comparar el rendimiento del runtime `aries-rb` en los distintos modos de ejecución.
- Prototipado de aplicaciones de visión en entornos con restricciones de memoria: el tamaño de 4,3 MB facilita su despliegue en dispositivos embebidos.

## Benchmarks y rendimiento

| Dataset | Metrica | Valor | Protocolo |
|---|---|---|---|
| ImageNet (val, 50 000 muestras) | Top-1 accuracy | 0,72792 (72,79 %) | imagenet/imagenet-top1@1 |
| Retención respecto al checkpoint de referencia | Top-1 accuracy | 99,734 % | release check 1.5.1 |

No se han publicado resultados adicionales de benchmarks (top-5, latencia, throughput) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible explícitamente; el peso en disco es de 4,26 MB en formato MXQv7, por lo que el consumo de memoria en inferencia es muy reducido.
- GPU recomendadas: no disponible; el modelo está orientado al runtime `aries-rb` de Mobilint, no a GPU de propósito general documentadas.
- Cabe en GPU consumer: no hay datos específicos; por tamaño, es viable en cualquier GPU consumer, pero no se documenta compatibilidad con CUDA/ROCm.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 y modos `single`, `multi`, `global4`, `global8`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imágenes).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semnasnet_075_rmsp_in1k (Mobilint) | no disponible | no aplica | 72,79 % | Apache-2.0 | Hugging Face (MXQv7) |
| timm/semnasnet_075.rmsp_in1k | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 (checkpoint) | Hugging Face (timm) |
| Otras variantes MNASNet (p. ej. mnasnet_100) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 (timm) | Hugging Face (timm) |

La comparativa se limita al upstream de timm porque no se han proporcionado datos de modelos alternativos en la información disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre ImageNet-1k hereda los sesgos de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir clasificaciones erróneas o poco calibradas fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin contexto textual ni idiomas).
- Restricciones de licencia: Apache-2.0 en el checkpoint y en el código de timm; la publicación por parte de Mobilint no otorga derechos adicionales. No se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar para uso comercial.
- Caveat para producción: el formato MXQv7 es propietario y depende del toolchain y runtime de Mobilint (`aries-rb`); no es portable a otros frameworks sin conversión. Además, el modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que su validación comunitaria es nula.
- La model card no documenta parámetros, latencia ni compatibilidad con GPUs estándar, lo que limita su evaluación fuera del ecosistema Mobilint.

## Enlaces
- Hugging Face: https://huggingface.co/mobilint/semnasnet_075_rmsp_in1k
- Upstream timm: https://huggingface.co/timm/semnasnet_075.rmsp_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/semnasnet_075_rmsp_in1k
