# gatheluck/siglip2-giant-nyuv2-dpt

## Resumen

SigLIP 2 Giant DPT for NYUv2 Metric Depth es un cabezal DPT (Dense Prediction Transformer) entrenado sobre el vision tower de Google SigLIP 2 Giant para estimación de profundidad métrica monocular sobre el conjunto de datos NYUv2. Lo desarrolla el equipo Vision Model Baselines de gatheluck y forma parte de un esfuerzo de reproducibilidad asociado al artículo *Revisiting Vision Model Baselines in the Deep Learning Era*, en concreto a la Figura 3 y al Suplemento C.3.

El repositorio no contiene un modelo completo autónomo, sino únicamente los parámetros del cabezal DPT aprendido (48 tensores, 77.128.234 bytes por checkpoint, en bfloat16). Para la inferencia es necesario descargar por separado el vision tower oficial de SigLIP 2 Giant (revisión fijada `1c8015dd461630ba471a9e1a382c80dbb8d3a0a0`) y reconstruir la arquitectura de la tarea con el código público fijado del proyecto.

Su relevancia es metodológica: publica tres semillas independientes (seed-0, seed-1, seed-2) con 30 épocas completadas cada una, checksums SHA-256 y una verificación de equivalencia píxel a píxel con la implementación nativa, lo que facilita la reproducción exacta de resultados de depth estimation métrica en interiores. El rendimiento reportado es un RMSE no alineado de 0,480 ± 0,001 m sobre el split de test oficial de 654 imágenes de NYUv2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal DPT sobre vision tower SigLIP 2 Giant (ViT patch 16, 384 px) |
| Parametros totales | No disponible (el repo solo contiene el cabezal DPT: 48 tensores, 77.128.234 bytes por checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible (pesos almacenados en bfloat16) |
| Idiomas soportados | No disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | MIT (tensores del equipo); pesos base, dataset y software upstream bajo sus propias licencias |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo combina un vision transformer SigLIP 2 Giant con un cabezal DPT ligero. El cabezal lee las salidas crudas de los bloques de vision en los índices basados en cero [9, 19, 29, 39], cada uno con 1.536 canales, sobre una rejilla de 14 × 14 para la entrada de evaluación de 224 píxeles. Incluye normalización por tap, proyecciones, bloques de fusión y convoluciones de salida con anchura 512. El cabezal aplica softplus y suma 0,001 tras el redimensionado, siguiendo la receta nativa de DPT.

El entrenamiento se realizó durante 30 épocas por semilla sobre NYUv2, con tres semillas independientes para estimar variabilidad. La entrada de evaluación se redimensiona a 224 × 224 y la profundidad se expresa en metros. La métrica del artículo es RMSE no alineado con máscara de validez y recorte adoptados. No se detalla en la información disponible la composición exacta del dataset de entrenamiento, el número de tokens vistos ni si hubo técnicas de ajuste fino adicionales más allá del entrenamiento supervisado del cabezal.

## Capacidades

- Estimación de profundidad métrica monocular en interiores (salida en metros) a partir de una imagen RGB.
- Predicción densa por píxel sobre una rejilla de 14 × 14 para entradas de 224 × 224.
- Reproducibilidad controlada: tres semillas con checksums SHA-256 y verificación de equivalencia numérica frente a la implementación nativa.
- Uso como cabezal de evaluación (readout) sobre el vision tower SigLIP 2 Giant congelado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de procesamiento de texto.
- No incluye modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la entrada RGB.

## Casos de uso

- Reproducción de experimentos académicos: permite replicar exactamente la Figura 3 y el Suplemento C.3 del artículo *Revisiting Vision Model Baselines in the Deep Learning Era* usando las tres semillas y los checksums publicados.
- Evaluación comparativa de vision towers: sirve como cabezal de referencia (readout) para medir la calidad de representaciones de SigLIP 2 Giant frente a otros backbones en depth estimation.
- Benchmark de profundidad en interiores: útil para comparar métodos de depth estimation métrica sobre el split oficial de 654 imágenes de NYUv2 con una métrica RMSE no alineada bien definida.
- Estudio de variabilidad entre semillas: las tres ejecuciones independientes permiten analizar la estabilidad del entrenamiento del cabezal DPT con desviación estándar muestral reportada (0,001 m).
- Prototipado de percepción 3D en robótica de interiores: la salida métrica en metros sobre escenas indoor puede alimentar pipelines de navegación o reconstrucción, siempre que se acepte la resolución de evaluación de 224 × 224.
- Verificación de implementaciones: el ejemplo de carga y la comprobación píxel a píxel (50.176 píxeles por imagen coincidentes) permiten validar reconstrucciones propias de la arquitectura DPT.
- Docencia y formación: caso práctico de cabezal DPT sobre un transformer de visión moderno con protocolo de evaluación reproducible.

## Benchmarks y rendimiento

| Split de referencia | Metrica | Media ± SD muestral (3 semillas) | Verificacion |
|---|---|---|---|
| Test oficial NYUv2 (654 imagenes) | RMSE no alineado (m) | 0,480 ± 0,001 | 3 imagenes de test por semilla |

La verificación de salida comparó las predicciones crudas de profundidad frente a la implementación nativa en tres imágenes del split de test oficial por semilla, con coincidencia exacta en los 50.176 píxeles por imagen. El RMSE reportado proviene de la evaluación completa original; la comprobación de archivos no repitió la evaluación de 654 imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El cabezal DPT ocupa unos 77 MB por checkpoint en bfloat16, pero el vision tower SigLIP 2 Giant debe cargarse aparte y domina el consumo de memoria.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del vision tower Giant, se requiere una GPU con memoria suficiente para cargar el backbone completo además del cabezal.
- ¿Cabe en GPU de consumo? No disponible; depende del vision tower base, no del cabezal.
- Opciones de despliegue: carga manual con PyTorch y Safetensors según el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/siglip2-giant-nyuv2-dpt | Cabezal DPT de 77 MB + vision tower SigLIP 2 Giant | Entrada 224 × 224 | RMSE no alineado 0,480 m en NYUv2 | MIT (cabezal) | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de otros cabezales DPT sobre NYUv2 con los que establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El repositorio contiene solo el cabezal DPT; no es un modelo autónomo y requiere descargar el vision tower SigLIP 2 Giant por separado desde la revisión fijada.
- La implementación pública puede requerir mapeo de nombres de parámetros respecto a la implementación original de entrenamiento.
- La evaluación se realiza a 224 × 224, resolución baja para aplicaciones de profundidad de alta precisión.
- El modelo está entrenado y evaluado en NYUv2 (interiores); su generalización a exteriores u otras cámaras no está documentada.
- Riesgo de sesgo hacia las escenas, iluminación y distribución de NYUv2; no se reportan análisis de sesgo.
- Posibles errores en superficies reflectantes, transparentes o con poca textura, habituales en depth estimation monocular, aunque no se documentan explícitamente.
- Licencia MIT para los tensores del equipo, pero los pesos base, el dataset y el software upstream se obtienen por separado y están sujetos a sus propias licencias y avisos (ver NOTICE).
- No se han publicado resultados de benchmarks más allá del RMSE en NYUv2 en la información disponible.
- El modelo no procesa texto ni lenguaje; no debe emplearse en tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-nyuv2-dpt
- Vision tower base (snapshot fijado): https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Guía de reproducción del paper: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/PAPER_REPRODUCTION_GUIDE.md#figure-3--unified-readout-and-adaptation
- Protocolo de evaluación: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_DPT_v2.md
- Código fijado del proyecto: https://github.com/gatheluck/VisionModelBaselines/tree/7329a77fa924ad5ad48f38d20e016256da8f87d1
- Construcción del modelo: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/downstream/revised_tasks.py
- Dataset NYU Depth Dataset V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
