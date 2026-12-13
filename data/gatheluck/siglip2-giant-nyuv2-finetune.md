# gatheluck/siglip2-giant-nyuv2-finetune

## Resumen

SigLIP 2 Giant fine-tuned para estimación de profundidad sobre NYUv2 es un modelo de visión resultado del ajuste fino del codificador visual de google/siglip2-giant-opt-patch16-384, desarrollado por el equipo Vision Model Baselines (cuenta gatheluck). El modelo añade una cabeza de profundidad de un único canal de salida y se entrena durante 30 épocas sobre el conjunto NYU Depth V2, un dataset de interiores con pares RGB-D. El repositorio contiene únicamente el estado completo de inferencia de cada semilla; se excluyen imágenes de entrenamiento, anotaciones, estado del optimizador y la torre de texto.

El problema que resuelve es la estimación de profundidad monocular en interiores: dado un único fotograma RGB, el modelo predice un mapa de profundidad métrico en el rango 0,1–10 metros. Es relevante como referencia reproducible de fine-tuning para tareas densas de visión, ya que publica tres semillas con métricas por semilla y un protocolo de ajuste documentado, lo que permite evaluar la variabilidad del entrenamiento.

El modelo base SigLIP 2 Giant emplea un transformer de visión con parches de 16×16 y resolución de entrada de 384×384, con atención OPT en el codificador. El repositorio pesa 7,0 GB e incluye tres ficheros safetensors (uno por semilla). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (SigLIP 2 Giant, parches 16×16, resolución 384) con cabeza de profundidad de 1 canal |
| Parametros totales | no disponible (repo de 7,0 GB con tres semillas; el tamaño exacto del modelo no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual; la torre de texto se excluye del export) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (la torre de texto no se incluye; la tarea es puramente visual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tres ficheros, seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El modelo parte del codificador visual de SigLIP 2 Giant (google/siglip2-giant-opt-patch16-384), un transformer de visión con parches de 16×16 y entrada de 384×384 que emplea atención de tipo OPT. Sobre este codificador se añade una cabeza de profundidad con una única salida, que produce un mapa denso de profundidad por imagen. El export contiene 658 entradas de estado y requiere la configuración visual original de SigLIP 2 Giant para reconstruir la arquitectura.

El ajuste fino se realizó durante 30 épocas sobre NYU Depth V2 siguiendo el protocolo BASIC5_FINETUNE_v1 del proyecto Vision Model Baselines. Se entrenaron tres semillas independientes (0, 1 y 2) y se publican los pesos finales de cada una. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de NYUv2, ni si se aplicaron técnicas de RLHF o DPO (no procede en una tarea de regresión densa). Tampoco se detalla si se congeló el codificador o se ajustó completo.

La evaluación reportada usa RMSE no alineado sobre profundidades válidas en el rango 0,1–10 m, con un split de test de 654 imágenes. El autor advierte que el campo primario del paper emplea escalado por mediana por imagen, una evaluación distinta, por lo que las cifras no son directamente comparables con las del paper original.

## Capacidades

- Estimación de profundidad monocular densa a partir de una imagen RGB de interiores.
- Predicción de mapas de profundidad métricos en el rango 0,1–10 m.
- Salida de un canal por píxel (mapa de profundidad), no texto ni etiquetas.
- No soporta tool calling ni function calling (es un modelo puramente visual).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: la torre de texto se excluye del export.
- No dispone de modo thinking, visión multimodal ni audio: solo entrada visual y salida de profundidad.
- Reproducibilidad por semilla: tres checkpoints independientes permiten estimar la varianza del entrenamiento.

## Casos de uso

- Reconstrucción 3D de interiores: a partir de un fotograma RGB se obtiene un mapa de profundidad métrico que puede proyectarse a nube de puntos para levantamiento de escenas indoor.
- Robotica móvil en interiores: el modelo proporciona profundidad densa a partir de una cámara monocular, útil para evitación de obstáculos en robots con presupuesto de sensores limitado.
- Realidad aumentada: inserción de objetos virtuales con oclusión correcta usando la profundidad estimada de la escena.
- Preprocesado para segmentación y detección: la profundidad sirve como canal adicional en pipelines de percepción que operan sobre NYUv2 o dominios similares.
- Evaluación de baselines de visión: al publicar tres semillas con métricas por semilla, sirve como referencia reproducible para comparar protocolos de fine-tuning en tareas densas.
- Investigación en estimación de profundidad monocular: punto de partida para ablaciones sobre el codificador SigLIP 2 Giant y la cabeza de profundidad.
- Generación de datos sintéticos de profundidad para aumentar datasets de interiores con pares RGB-profundidad.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test de NYUv2 (654 imágenes), RMSE no alineado en metros, rango 0,1–10 m:

| Semilla | RMSE (m) ↓ | Fichero |
|---|---:|---|
| 0 | 1,961586 | weights/seed-0.safetensors |
| 1 | 2,070625 | weights/seed-1.safetensors |
| 2 | 1,912164 | weights/seed-2.safetensors |
| Media ± desviación (n = 3) | 1,981 ± 0,081 | Supplementary Table 26 |

El autor indica que estas cifras son las evaluaciones originales de la última época y que no son directamente comparables con el campo primario del paper, que usa escalado por mediana por imagen. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repo pesa 7,0 GB con tres semillas, por lo que cada checkpoint ronda los 2,3 GB en safetensors, lo que sugiere un modelo de aproximadamente 1,1–1,2 mil millones de parámetros en fp32 o algo más en fp16. Cabe en GPUs de consumo con 8 GB o más.
- GPU recomendadas: RTX 3060/4060 (8–12 GB) para inferencia en fp16; A100 o H100 para entrenamiento o evaluación por lotes a gran escala.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090.
- Opciones de despliegue: carga con safetensors y PyTorch (load_file + load_state_dict con strict=True); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/siglip2-giant-nyuv2-finetune | no disponible (repo 7,0 GB, 3 semillas) | Imagen 384×384 | Profundidad monocular (NYUv2) | Apache 2.0 | Hugging Face |
| google/siglip2-giant-opt-patch16-384 (base) | no disponible | Imagen 384×384 | Visión-lenguaje (contrastivo) | Apache 2.0 | Hugging Face |
| Depth Anything (variantes) | no disponible en esta información | Imagen variable | Profundidad monocular | no disponible en esta información | no disponible en esta información |

No se dispone en la información proporcionada de métricas comparables de otros modelos de profundidad sobre el mismo protocolo (RMSE no alineado, rango 0,1–10 m, split de 654 imágenes), por lo que la comparación numérica queda como no disponible.

## Limitaciones y advertencias

- El modelo se entrena exclusivamente sobre NYUv2 (interiores); el rendimiento en escenas exteriores o dominios distintos no está documentado y probablemente se degrade.
- La evaluación reportada usa RMSE no alineado; el autor advierte que no es comparable con el campo primario del paper (escalado por mediana por imagen).
- Solo se publican los pesos finales de cada semilla; no se incluyen datos de entrenamiento, anotaciones ni estado del optimizador, lo que limita la reproducibilidad completa del entrenamiento.
- El export excluye la torre de texto, por lo que no puede usarse para tareas visión-lenguaje.
- Riesgo de alucinación en regiones sin textura o con superficies reflectantes, habitual en estimación de profundidad monocular; no se documentan análisis de error por región.
- Sesgos conocidos: no documentados en la información disponible; al entrenar solo con NYUv2, puede heredar sesgos de composición de escenas indoor de ese dataset.
- Licencia Apache 2.0 permite uso comercial, pero el fichero NOTICE debe conservarse por las modificaciones sobre SigLIP 2 Giant.
- No se documentan requisitos de precisión numérica ni comportamiento en cuantización; usar los pesos en el formato original para reproducir las métricas publicadas.
- El check de export comparó 50.176 valores de salida por imagen a 224×224 en tres imágenes reales, pero no repitió la evaluación completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-nyuv2-finetune
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Configuración visual original: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Protocolo de fine-tuning BASIC5_FINETUNE_v1: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_FINETUNE_v1.md
- Dataset NYU Depth V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
- Paper de referencia (Silberman et al., ECCV 2012): https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
