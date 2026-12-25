# berkimren/bacterial-colonies-agar-yolo26s-seg-640-v1

## Resumen

`bacterial-colonies-agar-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el usuario berkimren para detectar y segmentar colonias bacterianas sobre placas de agar. El objetivo es automatizar la lectura de placas de Petri en microbiología, diferenciando 8 especies bacterianas (Efae, Sepi, Kpne, Saur, Kaer, Paer, Ecoli y Spyo) más una clase "contaminante", para un total de 9 clases.

Se trata de un modelo pequeño de la familia YOLO26 ("s" de small) ajustado desde pesos preentrenados en COCO, a resolución de 640 px y durante hasta 100 épocas sobre una única GPU. El conjunto de entrenamiento es reducido: 111 imágenes RGB de 1800x1224 px derivadas de escaneos hiperespectrales, con 1.128 polígonos anotados.

Su relevancia es práctica: demuestra un flujo de trabajo completo de segmentación de instancias aplicado a microbiología con un modelo YOLO ligero, pero los resultados son todavía preliminares (mAP@50 de caja de 62,2 % y mAP@50-95 de 48,3 %) y con un desequilibrio claro entre clases, además de una limitación explícita de uso: solo para investigación, no para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (CNN de detección y segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`, cargado con la librería Ultralytics) |

## Arquitectura y entrenamiento

Arquitectura YOLO26S-SEG de Ultralytics, un detector/segmentador de instancias de tipo red convolucional de una sola etapa que predice cajas y máscaras por instancia. El modelo se inicializó desde pesos preentrenados en COCO y se ajustó a resolución de 640 px durante un máximo de 100 épocas en una sola GPU, en la plataforma EVREN.

Los datos de entrenamiento provienen del conjunto `berkimren/bacterial-colonies-agar-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.20178469), formado por 111 imágenes RGB de 1800x1224 px derivadas de escaneos hiperespectrales, con 1.128 polígonos. Las máscaras semánticas se dividieron en regiones conectadas y se convirtieron a polígonos, de modo que las colonias en contacto forman un único polígono; las clases agar, placa y fondo se excluyeron. Ocho imágenes corresponden a agar vacío. Se mantuvo el split de origen (85 / 15 / 11, entrenamiento / validación / prueba), aunque la misma placa fotografiada en días distintos aparece en varios splits, lo que puede inflar los resultados. No se documenta uso de RLHF/DPO ni de técnicas de mejora adicionales.

## Capacidades

- Segmentación de instancias de colonias bacterianas en imágenes de placas de agar, con predicción de caja y máscara por instancia.
- Clasificación en 9 clases: Efae, Sepi, Kpne, Saur, Kaer, Paer, Ecoli, Spyo y contaminant.
- Detección de placas vacías (8 imágenes de agar sin colonias en el conjunto).
- Inferencia sobre imagen RGB a 640 px mediante la API de Ultralytics (`model.predict`).
- No soporta texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No se documenta soporte de vídeo, audio ni visión en tiempo real más allá de la inferencia por lotes habitual de YOLO.

## Casos de uso

- Conteo automatizado de colonias en placas de Petri: aplicar el modelo sobre la foto de la placa y contar las instancias segmentadas, útil para laboratorios que procesan muchas placas al día; el modelo devuelve máscaras por colonia.
- Priorización de muestras con alta carga microbiana: usar el recuento y la cobertura de máscara para marcar placas que requieren revisión manual inmediata, dada la precisión de 90,1 % en caja.
- Control de calidad en producción de medios de cultivo: detectar la clase "contaminant" en placas que deberían estar limpias, aunque con la caveat de su recall bajo (25,0 %).
- Investigación en microbiología de alto rendimiento: generar máscaras etiquetadas por especie como paso previo a análisis morfológico o de crecimiento comparativo entre placas.
- Prototipado de sistemas de lectura de placas en entornos de investigación: integrar `best.pt` con Ultralytics en un script de procesado por lotes de carpetas de imágenes.
- Monitorización de crecimiento a lo largo del tiempo: comparar segmentaciones de la misma placa en distintos días para estimar aumento de área colonizada, teniendo en cuenta que el dataset contiene placas repetidas entre días.
- Docencia y generación de anotaciones asistidas: usar las máscaras predichas como punto de partida para revisión y corrección manual en aplicaciones de entrenamiento de anotadores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados independientemente):

| Metrica | Valor |
|---|---|
| Box mAP@50 | 0,62155 |
| Box mAP@50-95 | 0,48348 |

Validación detallada según la model card:

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 62,2 % | 60,2 % |
| mAP@50-95 | 48,3 % | 39,5 % |
| Precision | 90,1 % | 90,1 % |
| Recall | 47,1 % | 47,1 % |

Rendimiento por clase (AP@50 / precision / recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Efae | 98,3 % | 92,0 % | 97,8 % |
| Sepi | 96,0 % | 73,7 % | 93,8 % |
| Kpne | 82,8 % | 81,7 % | 71,4 % |
| Saur | 74,5 % | 70,8 % | 72,7 % |
| Kaer | 59,0 % | 77,0 % | 48,6 % |
| contaminant | 54,4 % | 77,1 % | 25,0 % |
| Paer | 48,1 % | 48,0 % | 50,0 % |
| Ecoli | 21,6 % | 22,2 % | 12,5 % |
| Spyo | 7,1 % | 100,0 % | 0,0 % |

## Requisitos de hardware

- Modelo de tamaño "small" de YOLO26, pensado para inferencia ligera a 640 px; el tamaño del repositorio en Hugging Face aparece como 0,0 GB (redondeo), y no se publica el número exacto de parámetros.
- Al ser un modelo tipo YOLO small, cabe previsiblemente en GPU de consumo (RTX 3060/4070/4090 y similares); no hay cifras oficiales de VRAM en la información disponible.
- Opciones de despliegue: Ultralytics (carga directa de `best.pt` con `YOLO(...)`), exportación a los formatos que soporta Ultralytics; no se indica compatibilidad explícita con vLLM, TGI, llama.cpp ni Ollama (son servidores de modelos de texto y no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información proporcionada (no hay datos de otros modelos de segmentación de colonias bacterianas en el material disponible). Comparación interna con la variante YOLO26 base no disponible.

| Modelo | Parametros | Contexto/Resolucion | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bacterial-colonies-agar-yolo26s-seg-640-v1 | no disponible (familia small) | 640 px | 62,2 % (caja) | AGPL-3.0 | Hugging Face |
| Alternativas de segmentación de colonias | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso solo para investigación; la model card declara explícitamente que no es apta para diagnóstico.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia Enterprise de Ultralytics; los datos de entrenamiento son CC BY 4.0 y exigen atribución a los autores del dataset (Mikulić et al., 2026).
- Riesgo de resultados optimistas: la misma placa fotografiada en días distintos aparece en varios splits del dataset.
- Desequilibrio severo entre clases: Spyo tiene AP@50 de 7,1 % y recall 0,0 %; Ecoli 21,6 %; Paer 48,1 %; la clase contaminant tiene recall de 25,0 %. En la práctica, el modelo es fiable sobre todo para Efae (98,3 %) y Sepi (96,0 %).
- Recall global bajo (47,1 %) con precisión alta (90,1 %): el modelo produce pocas falsas detecciones pero omite muchas colonias.
- Las máscaras semánticas se convirtieron a polígonos agrupando regiones conectadas, por lo que colonias en contacto se tratan como una sola instancia.
- Conjunto de entrenamiento muy pequeño (111 imágenes), lo que limita la generalización a otras condiciones de iluminación, medio de cultivo o cámaras.
- No hay información sobre sesgos, idioma o cuantizaciones; el modelo solo procesa imágenes.
