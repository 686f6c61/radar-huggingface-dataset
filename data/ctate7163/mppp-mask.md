# ctate7163/mppp-mask

## Resumen

`ctate7163/mppp-mask` (renombrado internamente como `rpp_mask`) es un modelo de segmentación de imágenes basado en ConvNeXt-tiny con FPN, desarrollado por ctate7163 para el Rover Photogrammetry Pipeline (RPP). Su tarea es predecir, píxel a píxel, qué regiones de una imagen de las misiones Mars 2020 (Perseverance) y, desde la versión v5, Curiosity (MSL) deben incluirse en la reconstrucción fotogramétrica: terreno y cielo se marcan como "include", mientras que hardware del rover, sombras del rover y objetos artificiales (brazo robótico, brocas, Ingenuity, panza del rover, tubos de muestra) se marcan como "exclude".

El modelo resuelve un problema concreto de structure-from-motion: evitar que elementos del propio rover actúen como puntos de anclaje entre estaciones, lo que distorsionaría la reconstrucción 3D. La versión más reciente, `rpp_mask_v5` (18 de noviembre de 2026), añade soporte para cámaras Navcam y Hazcam de Curiosity y alcanza un IoU de 0,974 en el conjunto de validación independiente `validation_set_v1` (90 fotogramas anotados a mano). El repositorio ocupa 0,5 GB e incluye los checkpoints de las versiones v1 a v5 en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-tiny + FPN (256 canales) + ASPP ligero + decoder con skip a stride 4 |
| Parametros totales | 31,2 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bf16 durante entrenamiento) |
| Idiomas soportados | no aplica (modelo de segmentación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (124.856.764 bytes para v5) |

## Arquitectura y entrenamiento

El modelo emplea un backbone ConvNeXt-tiny seguido de una FPN de 256 canales, un módulo ASPP ligero y un decoder con skip a stride 4. Produce un único logit por píxel; la decisión include/exclude se toma aplicando sigmoide con umbral 0,5, sin dilatación de la región include. Todas las versiones comparten arquitectura y formato de entrada.

El entrenamiento de `rpp_mask_v5` parte de un fine-tune de v5.1 (que a su vez derivaba de `rpp_mask_v3`) y utiliza el conjunto de máscaras v8 con fotogramas de Curiosity añadidos: 4.965 fotogramas de entrenamiento (198 de Curiosity) y 479 de held-out. Se optimizó con AdamW, learning rate 1e-5 con cosine decay y 5 % de warm-up, weight decay 5e-3, batch 4, gradient clipping 1.0 y precisión bf16. La función de pérdida combina BCE y Tversky (α 0,3, β 0,7) excluyendo del cálculo una banda de 2 px en los bordes de las etiquetas. El checkpoint publicado corresponde a la primera época. Como aumentación se aplicaron volteos horizontales, recortes con zoom aleatorio (1–2×) en la mitad de las muestras de Navcam y Hazcam, cambios fotométricos leves en la mitad de las muestras y conversión a gris en el 10 %.

## Capacidades

- Segmentación binaria de imágenes (include/exclude) para fotogrametría en Marte.
- Soporte para cámaras de Mars 2020: Navcam, Mastcam-Z, Front Hazcam y Rear Hazcam.
- Soporte para cámaras de Curiosity (MSL) desde `rpp_mask_v5`: Navcam y Front Hazcam.
- Detección de hardware del rover, sombras del rover, Ingenuity, tubos de muestra y escombros como clase a excluir.
- Salida por píxel con umbral sigmoide configurable (0,5 por defecto).
- No dispone de tool calling, generación de texto, razonamiento multimodal ni capacidades de agente.

## Casos de uso

- Preprocesado de reconstrucción fotogramétrica en Marte: el modelo genera máscaras que eliminan el hardware del rover antes de ejecutar structure-from-motion, evitando que el brazo robótico o la panza del rover actúen como puntos de anclaje entre estaciones y distorsionen la nube de puntos.
- Procesado por lotes de archivos de Perseverance: integrado en RPP, se aplica a cada imagen de las cámaras Navcam, Mastcam-Z y Hazcam para producir máscaras de inclusión antes del pipeline de alineación de bloques.
- Procesado de imágenes de Curiosity: desde `rpp_mask_v5`, el modelo cubre Navcam y Front Hazcam de MSL, permitiendo reutilizar el mismo pipeline de máscaras en datos de la misión Curiosity.
- Validación de calidad en pipelines de investigación: el script `rpp_studies.mask_training.compare_mask_models` permite evaluar distintos checkpoints sobre el mismo conjunto de fotogramas, útil para comparar versiones antes de fijar una versión por defecto.
- Generación de conjuntos de datos etiquetados: las máscaras predichas pueden servir como punto de partida para anotación manual en nuevos conjuntos de imágenes marcianas, reduciendo el esfuerzo de etiquetado.
- Análisis de cobertura y oclusión: las máscaras permiten cuantificar qué porcentaje de cada imagen queda utilizable para reconstrucción, útil para planificar secuencias de imagen y evaluar la calidad de estaciones.

## Benchmarks y rendimiento

Validación en `validation_set_v1` (90 fotogramas anotados a mano, clase exclusión, solo píxeles válidos):

| Cámara | Fotogramas | IoU v3 | IoU v5 | Recall v5 | Precision v5 |
|---|---:|---:|---:|---:|---:|
| Navcam | 25 | 0,972 | 0,976 | 0,984 | 0,992 |
| Mastcam-Z | 29 | 0,961 | 0,962 | 0,984 | 0,977 |
| Front Hazcam | 10 | 0,978 | 0,972 | 0,980 | 0,991 |
| Rear Hazcam | 6 | 0,987 | 0,987 | 0,995 | 0,992 |
| Curiosity Navcam | 14 | 0,971 | 0,983 | 0,989 | 0,993 |
| Curiosity front Hazcam | 6 | 0,934 | 0,968 | 0,978 | 0,990 |
| Todos | 90 | 0,973 | 0,974 | 0,983 | 0,991 |

IoU held-out de `rpp_mask_v5`: 0,978 (clase include, media por batch, lista de test congelada de RPP). La diferencia global frente a v3 es de 0,0017 (intervalo del 95 %: -0,0063 a +0,0091, emparejado por fotograma), sin diferencia significativa. La mejora se concentra en las cámaras de Curiosity, nunca vistas por v3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 31,2 M de parámetros y pesos en safetensors, el modelo es pequeño y cabe holgadamente en GPUs consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2–4 GB de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX o equivalente; no hay datos confirmados en la documentación.
- Opciones de despliegue: el modelo se integra en RPP (repositorio Python) y se carga desde safetensors con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (segmentación para fotogrametría planetaria) en la información disponible. La comparativa interna entre versiones (v1 a v5) se recoge en la sección de benchmarks.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con imágenes de Marte de Perseverance y Curiosity; no se ha validado en otros dominios.
- La validación de `rpp_mask_v5` en cámaras de Curiosity puede compartir secuencias con fotogramas de entrenamiento, por lo que la independencia es menor que en Mars 2020.
- Las máscaras de validación se generaron a partir de la media de tres modelos (v3 y dos ejecuciones no publicadas), lo que puede favorecer a esos modelos frente a v5.
- La variabilidad entre ejecuciones de entrenamiento (0,965–0,971 al final de un schedule completo) es mayor que la diferencia entre v3 y v5.
- En Front Hazcam de Mars 2020, v5 obtiene un IoU ligeramente inferior a v3 (0,972 frente a 0,978).
- El checkpoint publicado de v5 corresponde a la primera época, no al mejor de un schedule completo.
- Licencia Apache 2.0: permite uso comercial con atribución; no se indican restricciones adicionales.
- No se documentan sesgos ni riesgos de alucinación en el sentido de modelos generativos; el riesgo principal es de segmentación errónea en condiciones de iluminación o cámaras no cubiertas.

## Enlaces

- Hugging Face: https://huggingface.co/ctate7163/mppp-mask
- Repositorio RPP: https://github.com/ctate7163/RPP
- Documentación RPP: https://ctate7163.github.io/RPP/
