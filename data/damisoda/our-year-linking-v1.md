# Damisoda/our-year-linking-v1

## Resumen

our-year-linking-v1 es un adaptador LoRA de bajo rango (397 KB, 8 tensores) entrenado sobre el modelo de reconocimiento de lugares MegaLoc (gberton/MegaLoc) para una tarea muy concreta: decidir si dos fotografías tomadas de forma independiente corresponden al mismo espacio físico. No es un modelo generativo ni un LLM: es un extractor de características visuales especializado en "place recognition" o "same-environment linking", orientado a agrupar fotografías de dos personas distintas que han estado en el mismo sitio.

El adaptador lo publica el usuario Damisoda bajo licencia CC BY-SA 4.0 y se apoya en el backbone DINOv2 que MegaLoc incorpora internamente. La innovación no está en el tamaño (el LoRA es minúsculo) sino en el pipeline de decisión: puntuaciones de similitud chamfer bidireccional entre parches de 768 dimensiones, umbrales calibrados (0,611 para enlace directo, 0,631 para puente) y un enrutador que clasifica cada par de fotos como enlace directo, puente, consulta o descarte.

Es relevante ahora porque demuestra un patrón útil para la comunidad: adaptar un modelo de visión ya existente con un LoRA mínimo y un pipeline determinista para resolver una tarea de producto (agrupar recuerdos compartidos) sin reentrenar el backbone. La model card documenta además con inusual rigor las limitaciones, el origen de los datos y la justificación de la licencia elegida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre MegaLoc (backbone DINOv2 ViT con atención en bloques 8-11); extracción de parches 23x23 con características de 768 dimensiones |
| Parametros totales | No disponible (el LoRA pesa 397 KB con 8 tensores; el backbone MegaLoc no se redistribuye en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto); entrada de imagen 322x322 píxeles, 529 parches |
| Tipos de cuantizacion | No disponible (se distribuye en formato de checkpoint LoRA, sin cuantizaciones publicadas) |
| Idiomas soportados | No aplica (modelo de imagen); la documentación está en coreano |
| Licencia | CC BY-SA 4.0 para pesos LoRA y configuración; MIT para el código; MegaLoc MIT; DINOv2 Apache-2.0 |
| Formato de pesos | `linking_v1_lora.ckpt` (checkpoint de LoRA) + `config.json` + `linking_v1.py` + `train_report.json` + `TRAINING_DATA.md`; el backbone se descarga aparte de gberton/MegaLoc en formato safetensors |

## Arquitectura y entrenamiento

El adaptador se inserta en las proyecciones qkv de atención de los bloques 8 a 11 del backbone MegaLoc, que a su vez emplea un ViT DINOv2. El entrenamiento consistió en 2.000 pasos con semilla 0 (run_f1), usando exclusivamente 463 panoramas y 37 recortes de personas, sin fotografías reales de los miembros del equipo (estas se reservaron para selección y validación). El LoRA resultante contiene solo 8 tensores y ocupa 397 KB.

La arquitectura de inferencia no es un simple clasificador: la imagen se redimensiona a 322x322 (bicúbica, tras rotación EXIF y reducción a 1280 en el lado largo), se divide en 529 parches de 14 píxeles y se extraen características L2-normalizadas de 768 dimensiones. La puntuación entre dos fotos es la media de similitud chamfer bidireccional entre sus parches, con opción de excluir parches mayoritariamente ocupados por personas mediante una máscara. La decisión final la toma un enrutador con umbrales calibrados.

## Capacidades

- Extracción de características visuales por parche (768 dimensiones, 529 parches por imagen) para reconocimiento de lugares.
- Puntuación de similitud entre pares de imágenes mediante chamfer bidireccional, con matriz (N, N) de salida.
- Enrutamiento de pares en cuatro categorías: enlace directo, puente, consulta de confirmación y descarte, con umbrales configurables.
- Agrupación de fotografías en conjuntos del mismo espacio mediante `router.groups`.
- Exclusión de regiones ocupadas por personas mediante máscara opcional (generada externamente, p. ej. con macOS Vision).
- Preprocesamiento integrado: rotación EXIF, redimensionado y normalización ImageNet.
- No soporta tool calling, generación de texto, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de extracción de características.
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades multimodales más allá de la imagen.

## Casos de uso

- Agrupación de recuerdos compartidos entre dos personas: dado un conjunto de fotos de dos usuarios con marcas de tiempo, el pipeline filtra candidatos por intervalo temporal (120 minutos, con desfase de 30 minutos entre personas) y usa el modelo para decidir qué fotos pertenecen al mismo lugar, generando álbumes conjuntos.
- Organización automática de bibliotecas fotográficas personales: el modelo puntúa pares de imágenes y agrupa las que corresponden a un mismo espacio, útil para etiquetado o deduplicación por escena.
- Verificación de coincidencia en aplicaciones de citas o networking: comprobar si dos usuarios han estado realmente en el mismo sitio a partir de fotos independientes, con el enrutador decidiendo entre enlace directo, puente o consulta de confirmación.
- Detección de lugares recurrentes en estudios longitudinales: agrupar fotografías tomadas en distintos momentos para identificar espacios visitados repetidamente, aprovechando la robustez a cambios de ángulo (hasta 56 % de acierto en el rango 120-180°).
- Enriquecimiento de metadatos en plataformas de viajes: asignar automáticamente una etiqueta de "espacio" a fotos sin geolocalización, usando la similitud entre parches como señal.
- Moderación o auditoría de contenido visual: comprobar si dos imágenes comparten escenario físico, por ejemplo para detectar duplicados o suplantaciones, siempre dentro de la ventana temporal de candidatos.
- Investigación en reconocimiento visual de lugares: servir como punto de partida reproducible (LoRA pequeño, pipeline documentado y umbrales calibrados) para experimentar con adaptaciones de MegaLoc a tareas de enlace entre imágenes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre ETH3D (datos públicos no usados en entrenamiento), tasa de acierto por diferencia de orientación entre las dos fotos, en porcentaje:

| Modelo | 0-30° | 30-60° | 60-90° | 90-120° | 120-180° |
|---|---|---|---|---|---|
| MegaLoc sin entrenar | 98,6 | 91,7 | 51,4 | 36,2 | 29,1 |
| our-year-linking-v1 | 99,4 | 94,9 | 67,2 | 60,0 | 56,0 |

Otras métricas reportadas:
- Fotos reales de 38 imágenes (selección de modelo): de 75 pares del mismo lugar, 63 se enlazan automáticamente; de 628 pares distintos, 5 falsos positivos.
- Lugares nuevos (6 sitios, 22 fotos, sin cambiar configuración): todas las fotos del mismo lugar quedan en un único grupo y 0 agrupaciones erróneas con lugares distintos.
- Validación de consistencia: la puntuación de `linking_v1.py` coincide con la demo del equipo en 12 fotos ETH3D (4 escenas), con diferencia máxima de 0,0.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un ViT con backbone MegaLoc y entrada de 322x322, la inferencia cabe holgadamente en GPUs de consumo (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño del backbone, una RTX 3060 o superior debería ser suficiente para lotes pequeños.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del backbone y la resolución de entrada.
- Despliegue: el autor proporciona un script Python (`linking_v1.py`) que carga el backbone desde Hugging Face, aplica el LoRA y expone `preprocess`, `patch_features`, `same_env_scores`; requiere `torch`, `safetensors`, `huggingface_hub`, `pillow` y `numpy`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles. La model card menciona una ejecución en MacBook con 5 imágenes, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| our-year-linking-v1 | LoRA de 397 KB sobre MegaLoc | Imagen 322x322, 529 parches | Enlace de mismo espacio | CC BY-SA 4.0 (pesos), MIT (código) | Hugging Face, 0 descargas |
| MegaLoc (gberton/MegaLoc) | No disponible | No disponible | Reconocimiento de lugares | MIT | Hugging Face |
| DINOv2 (Meta) | No disponible | No disponible | Extracción de características visuales | Apache-2.0 | Hugging Face / Meta |
| Modelos de place recognition tipo NetVLAD o CosPlace | No disponible | No disponible | Reconocimiento de lugares | Varía | Repositorios académicos |

No se dispone de comparativas cuantitativas con alternativas más allá de la comparación con MegaLoc sin entrenar incluida en la model card. Los datos de MegaLoc y DINOv2 en esta tabla son de referencia general y no provienen de la información proporcionada.

## Limitaciones y advertencias

- El modelo debe usarse únicamente dentro de candidatos ya filtrados por marca de tiempo; sin ese filtro, en una prueba con 60 fotos, cuatro restaurantes oscuros acabaron encadenados en un mismo grupo.
- Si una persona ocupa la mayor parte de la imagen, la puntuación solo supera el umbral en torno a 0,02, lo que reduce la fiabilidad.
- No se ha evaluado con fotografías reales de exterior; la evaluación con imágenes reales se limita a 38 y 22 fotos.
- La máscara de personas se generó con macOS Vision; usar otro modelo de segmentación en servidor puede alterar las puntuaciones (pendiente de validación).
- Reentrenar con la misma configuración produce umbrales que oscilan entre 0,587 y 0,624; al cambiar de modelo hay que recalibrar los umbrales.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos en la agrupación (5 de 628 pares en la evaluación).
- Licencia CC BY-SA 4.0 en los pesos: obliga a compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial propietario; el código es MIT.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: no hay evidencia de uso en producción ni validación externa.
- La documentación está en coreano, lo que puede dificultar su adopción por parte de equipos hispanohablantes.
- El backbone MegaLoc no se incluye en el repositorio y debe descargarse aparte verificando el hash sha256 indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Damisoda/our-year-linking-v1
- Modelo base MegaLoc: https://huggingface.co/gberton/MegaLoc
- Documentación v1 en el repositorio Our-year: https://github.com/Rewind-Us/Our-year/blob/develop/ml/linking/v1/README.md
- Router del pipeline: https://github.com/Rewind-Us/Our-year/blob/develop/ml/linking/v1/router.py
- Pipeline de agrupación por tiempo: https://github.com/Rewind-Us/Our-year/blob/develop/ml/linking/v1/pipeline.py
- Dataset ETH3D: https://www.eth3d.net/
