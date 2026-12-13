# gatheluck/raev2-k7-nyuv2-finetune

## Resumen

RAEv2 K7 (DINOv3-L) fine-tuned for NYUv2 depth estimation es un modelo de visión por computador especializado en estimación de profundidad monocular a partir de imágenes RGB de interiores. Lo desarrolla el equipo Vision Model Baselines (cuenta `gatheluck`) y se publica como un conjunto de pesos fine-tuneados sobre el backbone DINOv3-L, concretamente sobre la variante `facebook/dinov3-vitl16-pretrain-lvd1689m`. El objetivo es proporcionar una línea base reproducible para tareas de estimación de profundidad dentro del ecosistema de los autoencoders de representación (RAEv2).

El modelo no es un generador de texto ni un modelo de lenguaje: es un cabezal de estimación de profundidad sobre un ViT-L/16 preentrenado con DINOv3. La innovación respecto al trabajo original de RAEv2 es que la lectura (readout) K7 promedia las características de parche de las capas 11, 13, 15, 17, 19, 21 y 23 (indexadas desde cero) y añade la media espacial de la capa 23, eliminando por completo el decodificador RAEv2 y el transformer de difusión. Se publican tres semillas (0, 1 y 2) entrenadas durante 30 épocas cada una, con un resultado agregado de RMSE de 0,476 ± 0,002 m en NYUv2.

Es relevante ahora porque ofrece una receta de fine-tuning ligera y verificable (343 parámetros entrenables, sin estado del optimizador ni anotaciones en la release) que sirve como referencia para comparar arquitecturas de estimación de profundidad y para validar protocolos de fine-tuning sobre backbones DINOv3. El repositorio ocupa 1,8 GB y contiene únicamente los pesos fine-tuneados y el cabezal de tarea guardados por el rango 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/16 (DINOv3) con readout K7 multi-capa y cabezal de tarea de profundidad |
| Parametros totales | no disponible (el repo pesa 1,8 GB; el backbone DINOv3-L es de orden ViT-L) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entradas de 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | DINOv3 License (license: other, license_name: dinov3) |
| Formato de pesos | safetensors (un fichero por semilla: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El modelo parte de DINOv3 ViT-L/16 preentrenado (`facebook/dinov3-vitl16-pretrain-lvd1689m`) y añade un cabezal de estimación de profundidad. La lectura K7 promedia las características de parche de siete capas intermedias (11, 13, 15, 17, 19, 21 y 23, indexadas desde cero) y suma la media espacial de la capa 23. No hay decodificador RAEv2 ni transformer de difusión: la predicción de profundidad se obtiene directamente a partir de las características agregadas del backbone más el cabezal de tarea. El modelo se entrena con entradas de 224 × 224 píxeles.

El entrenamiento se realizó durante 30 épocas por semilla, con tres semillas independientes (0, 1 y 2), siguiendo el protocolo de fine-tuning BASIC5_FINETUNE_v1 del proyecto VisionModelBaselines. La release excluye imágenes, anotaciones, estado del optimizador y software; solo se publican los parámetros fine-tuneados y el cabezal de tarea guardados por el rango 0. El fichero de estado contiene 343 tensores, que corresponden exactamente a los parámetros con `requires_grad=True` del modelo construido con los nombres de parámetro del entrenamiento. La verificación sobre tres imágenes reales por semilla produjo mapas de profundidad idénticos entre los parámetros exportados y el checkpoint original guardado. No se especifica en la información disponible el volumen de tokens ni la composición exacta del dataset más allá del conjunto NYUv2 (Silberman et al., ECCV 2012).

## Capacidades

- Estimación de profundidad monocular a partir de una imagen RGB de interiores, con salida en metros (RMSE evaluado en NYUv2).
- Extracción de características visuales densas mediante el backbone DINOv3-L, reutilizable para otras tareas de visión previo fine-tuning.
- Lectura multi-capa K7 que agrega información de siete capas del transformer, pensada para preservar detalle espacial y semántico.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente visual.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la entrada de imagen.
- Reproducibilidad por semilla: se publican tres ejecuciones independientes con resultados individuales verificables.

## Casos de uso

- Línea base para investigación en estimación de profundidad: sirve como referencia reproducible (tres semillas, RMSE conocido) contra la que comparar nuevas arquitecturas de decodificación o readouts alternativos sobre DINOv3.
- Reconstrucción 3D de interiores: a partir del mapa de profundidad denso se puede generar una nube de puntos o una malla de una escena interior, útil en fotogrametría de bajo coste o en herramientas de diseño de interiores.
- Navegación asistida en robótica móvil indoor: el modelo proporciona profundidad métrica a 224 × 224, suficiente para planificación de trayectorias en espacios interiores con un pipeline ligero.
- Realidad aumentada y sustitución de fondo: la profundidad predicha permite segmentar primer plano y fondo en imágenes de interior para composición en tiempo real.
- Validación de protocolos de fine-tuning: el repositorio documenta el protocolo BASIC5_FINETUNE_v1 y los checksums, lo que lo convierte en un caso de estudio para auditar la reproducibilidad de fine-tunings sobre backbones DINOv3.
- Preentrenamiento para tareas derivadas: las características del backbone fine-tuneado pueden servir de inicialización para tareas de segmentación semántica o detección en interiores, reduciendo el coste de entrenamiento desde cero.
- Evaluación de robustez de autoencoders de representación: al eliminar el decodificador RAEv2 y el transformer de difusión, permite aislar la contribución del backbone frente a la del decodificador en experimentos controlados.

## Benchmarks y rendimiento

Resultados publicados en la model card (RMSE en metros, menor es mejor, entradas de 224 × 224, NYUv2):

| Semilla | RMSE (m) | Fichero |
|---|---:|---|
| 0 | 0,474846 | seed-0.safetensors |
| 1 | 0,478629 | seed-1.safetensors |
| 2 | 0,474524 | seed-2.safetensors |
| Agregado (n = 3) | 0,476 ± 0,002 | Supplementary Table 26 |

Los autores advierten de que las puntuaciones proceden de las ejecuciones originales de entrenamiento y no de una evaluación completa nueva de los parámetros exportados del rango 0. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del backbone (ViT-L/16) y las entradas de 224 × 224, se espera un consumo moderado, apto para GPU de consumo, aunque la cifra exacta no está publicada.
- GPU recomendadas: no especificadas en la información disponible. Por el tipo de backbone, cabría esperar funcionamiento en GPUs de gama media-alta tipo RTX 3090/4090 o A100/H100, pero no se confirma en la model card.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: la model card solo documenta la carga mediante `safetensors.torch.load_file` en PyTorch, con una función `restore` que valida 343 tensores y las formas. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Rendimiento NYUv2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAEv2 K7 (este modelo) | DINOv3 ViT-L/16 + readout K7 + cabezal | 224 × 224 px | RMSE 0,476 ± 0,002 m (n = 3) | DINOv3 License | Pesos safetensors en HF |
| DINOv3 ViT-L/16 base | ViT-L/16 preentrenado | 224 × 224 px | no disponible (no es modelo de profundidad) | DINOv3 License | HF (`facebook/dinov3-vitl16-pretrain-lvd1689m`) |
| RAEv2 original (Singh et al.) | Autoencoder de representación + transformer de difusión | no disponible | no disponible en la información proporcionada | no disponible | Proyecto raev2.github.io |

No se dispone de datos de benchmarks comparables de otras alternativas de estimación de profundidad en la información proporcionada; la comparativa se limita a los elementos documentados en la model card.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en estimación de profundidad de interiores; no es un modelo de lenguaje ni un modelo multimodal general.
- El dominio de entrenamiento es NYUv2 (escenas interiores); el rendimiento en exteriores, escenas nocturnas o imágenes muy alejadas de la distribución de NYUv2 no está documentado.
- Resolución de entrada fija de 224 × 224; la profundidad se predice a esa resolución, lo que limita el detalle fino en escenas grandes.
- Las puntuaciones publicadas provienen de las ejecuciones de entrenamiento originales, no de una reevaluación completa de los pesos exportados; los autores lo advierten explícitamente.
- La release excluye imágenes, anotaciones, estado del optimizador y software, lo que impide reproducir el entrenamiento completo solo con este repositorio.
- Licencia DINOv3 License (license: other); es necesario revisar los términos exactos del fichero LICENSE antes de cualquier uso comercial, ya que no es una licencia permisiva estándar tipo Apache o MIT.
- Riesgo de alucinación en el sentido de predicciones de profundidad plausibles pero incorrectas en regiones ambiguas (superficies reflectantes, texturas repetitivas, oclusiones), inherente a la estimación monocular.
- No se documentan sesgos demográficos ni de otro tipo en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/raev2-k7-nyuv2-finetune
- Backbone DINOv3 base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Proyecto VisionModelBaselines: https://gatheluck.github.io/VisionModelBaselines/
- Protocolo de fine-tuning BASIC5_FINETUNE_v1: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_FINETUNE_v1.md
- Paper RAEv2 (Singh et al., Improved Baselines with Representation Autoencoders): https://raev2.github.io/
- Dataset NYU Depth V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
