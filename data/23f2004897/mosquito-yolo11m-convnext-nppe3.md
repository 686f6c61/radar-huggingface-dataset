# 23f2004897/mosquito-yolo11m-convnext-nppe3

## Resumen

Mosquito detector + species classifier es un sistema de visión por computador en dos etapas publicado por el usuario 23f2004897 en Hugging Face, orientado a la detección de mosquitos y la clasificación de seis especies (aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus). Combina un detector YOLO11m ajustado a 640 px con un clasificador ConvNeXt-Small entrenado sobre recortes de 384 px, y fusiona ambas salidas para asignar la especie final.

El modelo resuelve un problema de vigilancia entomológica: identificar automáticamente qué mosquito aparece en una imagen, algo relevante para programas de control de vectores (dengue, malaria, Zika). Es un modelo pequeño (repositorio de 0,2 GB) y de reciente publicación (diciembre de 2026), pero con muy poca tracción (38 descargas, 0 likes) y documentación mínima, lo que lo sitúa como un artefacto experimental más que como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida en dos etapas: detector YOLO11m + clasificador ConvNeXt-Small (`convnext_small.in12k_ft_in1k_384`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica, tarea visual) |
| Licencia | no disponible |
| Formato de pesos | `detector.pt` (PyTorch/Ultralytics) y `classifier.safetensors` |

## Arquitectura y entrenamiento

El pipeline consta de dos modelos encadenados. Primero, un detector YOLO11m ajustado a resolución de 640 px que localiza la caja del mosquito; después, un clasificador ConvNeXt-Small (inicializado desde `convnext_small.in12k_ft_in1k_384`) que recibe un recorte cuadrado de 384 px alrededor de la caja y predice la especie. La clase final se obtiene mediante una mezcla ponderada `0.9 * clasificador + 0.1 * detector`, y la confianza final es el producto `det * cls`.

Las imágenes se redimensionan previamente para que su lado mayor mida 1024 px. Todos los hiperparámetros se almacenan en un `config.json` incluido en el repositorio. No se documenta el número de tokens, el conjunto de datos de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO (no aplica en un modelo de visión). Tampoco se especifica el esquema de aumento de datos ni el número de épocas.

## Capacidades

- Detección de objetos (cajas delimitadoras) sobre imágenes de mosquitos mediante YOLO11m.
- Clasificación de especie en seis clases: aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus.
- Fusión de las predicciones del detector y del clasificador con ponderación 0,9/0,1.
- Procesamiento de imágenes con redimensionado a lado mayor de 1024 px.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica).

## Casos de uso

- Vigilancia entomológica en salud pública: el sistema permite procesar imágenes de trampas o capturas y clasificar automáticamente la especie, lo que ayuda a priorizar intervenciones en zonas con presencia de vectores de dengue (aegypti) o malaria (anopheles).
- Monitorización con trampas inteligentes: integrado en cámaras de bajo coste que capturan imágenes periódicas, el detector localiza el insecto y el clasificador asigna la especie, generando alertas cuando aparece una especie de riesgo.
- Investigación de campo: los equipos pueden fotografiar muestras y obtener una clasificación preliminar antes de la confirmación por entomólogos, reduciendo el tiempo de triaje.
- Control de calidad en laboratorio: verificación automática de lotes de imágenes anotadas para detectar errores de etiquetado en datasets de entrenamiento.
- Educación y divulgación: aplicación móvil o web que permite a usuarios identificar mosquitos comunes a partir de una foto.
- Análisis retrospectivo de archivos fotográficos: procesar grandes volúmenes de imágenes históricas para estimar la distribución de especies en una región.
- Integración en pipelines de datos de salud: el formato de salida (caja + especie + confianza) permite alimentar bases de datos epidemiológicas.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son de validación con una caja por imagen:

| Métrica | Valor |
|---|---|
| mAP@0.5:0.95 | 0,5333 |
| mAP@0.5 | 0,7224 |

No se han publicado resultados de benchmarks adicionales (precisión por clase, matriz de confusión, F1, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño del repositorio (0,2 GB) y la arquitectura (YOLO11m + ConvNeXt-Small), es plausible que quepa en GPUs de consumo, pero no hay cifras oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo sugiere que podría ejecutarse en GPUs de gama media, pero no hay datos publicados.
- Opciones de despliegue: `ultralytics` para el detector (`ultralytics.YOLO`) y `timm` para el clasificador; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia arquitectónica, el modelo emplea YOLO11m (familia Ultralytics) y ConvNeXt-Small (familia ConvNeXt de Meta), pero no se han publicado comparativas con otros detectores de mosquitos ni con modelos de clasificación entomológica.

## Limitaciones y advertencias

- Documentación muy escasa: no se especifica licencia, idiomas, dataset de entrenamiento ni procedencia de las imágenes.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinación y falsos positivos: al ser un pipeline de dos etapas con fusión ponderada, los errores del detector se propagan al clasificador; no se documentan métricas por clase ni umbrales de confianza recomendados.
- El rendimiento reportado (mAP@0.5 = 0,7224) es moderado y se ha medido con una sola caja por imagen, lo que no refleja escenarios con múltiples insectos o imágenes de baja calidad.
- Sin información sobre sesgos: no se conoce la distribución geográfica ni la composición del dataset de entrenamiento, por lo que el rendimiento fuera del dominio de entrenamiento es incierto.
- Modelo experimental: 38 descargas y 0 likes indican que no ha sido validado por la comunidad.
- No apto para diagnóstico entomológico definitivo sin revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/23f2004897/mosquito-yolo11m-convnext-nppe3
