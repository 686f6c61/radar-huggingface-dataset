# berkimren/bioprinted-lattice-strand-pore-yolo11s-seg-640-v1

## Resumen
bioprinted-lattice-strand-pore-yolo11s-seg-640-v1 es un modelo de segmentación de instancias derivado de Ultralytics YOLO11S-SEG, desarrollado por el usuario berkimren y publicado en Hugging Face. Su tarea concreta es segmentar dos clases morfológicas —filamento (strand) y poro (pore)— en imágenes cenitales de redes impresas en biopresión con Pluronic F127 y GelMA, una tarea habitual en control de calidad de bioimpresión y en ingeniería de tejidos.

El modelo resuelve un vacío práctico: la ausencia de detectores específicos y ligeros para caracterizar geométricamente retículas bioimpresas (continuidad de filamentos, tamaño y número de poros) a partir de microscopía o imagen macro. Al estar construido sobre YOLO11S-SEG, ofrece una arquitectura de segmentación de instancias en una sola etapa, con un peso reducido y un coste de inferencia bajo, entrenado a 640 px.

Es relevante ahora porque los autores han liberado junto al modelo el conjunto de datos subyacente bajo CC BY 4.0 con DOI en Zenodo, lo que permite reproducibilidad y reentrenamiento. El entrenamiento se realizó en la plataforma EVREN con pesos preentrenados en COCO y hasta 100 épocas en una sola GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11S-SEG (segmentación de instancias en una etapa, variante small) |
| Parámetros totales | No disponible (la variante S de YOLO11-SEG se suele situar en ~10 M, dato no declarado en la model card) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantización | No disponible (pesos `best.pt` en formato PyTorch; no se declaran cuantizaciones) |
| Idiomas soportados | No aplica (modelo de imagen); no disponible para texto |
| Licencia | AGPL-3.0 (pesos, por haber sido generados con Ultralytics YOLO); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt`, archivo `best.pt` descargable por Hugging Face Hub) |

## Arquitectura y entrenamiento
Se trata de una red YOLO11S-SEG de Ultralytics, es decir, un detector YOLO11 en su variante small con cabeza de segmentación de instancias que produce simultáneamente cajas delimitadoras y máscaras por objeto. El entrenamiento parte de pesos preentrenados en COCO, con resolución de entrada de 640 px y un máximo de 100 épocas sobre una única GPU en la plataforma EVREN.

Los datos provienen del conjunto `berkimren/bioprinted-lattice-strand-pore-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.23689927), formado por 384 imágenes de 1280x1024 px y 1.443 polígonos etiquetados: 923 de la clase strand y 520 de la clase pore. Los polígonos originales provienen de LabelMe; las máscaras se asistieron con SAM 2 y se corrigieron manualmente. Se descartaron 891 fragmentos inferiores a 30 px². Las imágenes TIFF se convirtieron a JPEG con calidad 95 y la partición se hizo por condición de impresión sobre 64 condiciones, con reparto 270 / 60 / 54 (semilla 42). No se menciona RLHF ni ajuste por preferencias, algo esperable en un modelo puramente visual.

## Capacidades
- Segmentación de instancias de dos clases: filamento (`strand`) y poro (`pore`) en imágenes de retículas bioimpresas.
- Producción simultánea de cajas delimitadoras y máscaras a nivel de objeto.
- Entrada de imagen a 640 px, compatible con la API de predicción de Ultralytics.
- Funcionamiento en una sola etapa, apto para procesar lotes grandes de imágenes de microscopía sin pipeline en dos fases.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión dedicado).
- No incluye modo de pensamiento ni salidas tipo etiquetas think; la respuesta es directamente la segmentación.

## Casos de uso
- Control de calidad en líneas de bioimpresión: procesar cada imagen macro de la retícula recién impresa para contar poros, medir su área y detectar filamentos discontinuos, con un coste de inferencia bajo por imagen.
- Caracterización morfológica de matrices Pluronic F127 y GelMA: extraer máscaras de strand y pore para calcular periodicidad, porosidad aparente y tamaño medio de poro en estudios de optimización de parámetros de impresión.
- Análisis por lotes en microscopía: al aceptar entradas de imagen de forma directa y no requerir un pipeline en dos fases, permite lanzar la inferencia sobre miles de imágenes (384 imágenes y 64 condiciones en el dataset original) en pocos minutos en GPU.
- Integración en notebooks de ingeniería de tejidos: etiquetar automáticamente regiones de interés con el snippet de Ultralytics y exportar máscaras para análisis posterior con scikit-image o OpenCV.
- Segmentación previa como etiquetado asistido: usar las máscaras generadas para proponer anotaciones en nuevas condiciones de impresión y reducir el tiempo de etiquetado manual en LabelMe.
- Monitorización de procesos en tiempo casi real en configuraciones con una GPU de gama media, dado el reducido tamaño de entrada (640 px) y el carácter de una sola etapa del modelo.

## Benchmarks y rendimiento
Datos declarados por el autor en la model card (no verificados por terceros).

| Métrica | Caja (Box) | Máscara (Mask) |
|---|---|---|
| mAP@50 | 97,2 % | 97,4 % |
| mAP@50-95 | 85,0 % | 82,0 % |
| Precisión | 93,3 % | 93,0 % |
| Recall | 91,6 % | 91,6 % |

Resultados por clase:

| Clase | AP@50 | Precisión | Recall |
|---|---|---|---|
| strand | 98,2 % | 92,9 % | 96,5 % |
| pore | 96,2 % | 93,7 % | 86,7 % |

En la model-index también se recogen `box mAP@50 = 0,9717` y `box mAP@50-95 = 0,84989`, coherentes con la tabla. El conjunto de evaluación es el propio split de validación del dataset citado, por lo que estos números no deben extrapolarse a imágenes con otras condiciones de iluminación o de formulación.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32/FP16: no disponible de forma explícita; por el tamaño reducido del modelo y la entrada a 640 px, la inferencia en una sola imagen suele ser viable con equipos de consumo a partir de 4 GB, aunque este dato no está declarado.
- GPU recomendadas: no se indican en la model card. El modelo se entrenó en una única GPU en la plataforma EVREN.
- Cabe en GPU de consumo: plausible en tarjetas tipo RTX 3060/4090 por tamaño de la variante S y de imágenes de 640 px, aunque no hay confirmación del autor.
- Despliegue: vía `ultralytics.YOLO` tras descargar `best.pt` con `huggingface_hub.hf_hub_download`. No se han publicado instrucciones específicas para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de este tipo.
- Latencia y throughput: no disponibles; no se han publicado tasas de FPS ni tiempos de inferencia.

## Comparativa con modelos similares
No se han publicado comparativas contra otros modelos en la información disponible.

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bioprinted-lattice-strand-pore-yolo11s-seg-640-v1 | variante S de YOLO11-SEG | no aplica | box mAP@50 97,2 %; mask mAP@50 97,4 % (split de validación) | AGPL-3.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia AGPL-3.0 en los pesos por haber sido generados con Ultralytics YOLO: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0; es obligatoria la cita a Mo, H. (2026), DOI 10.5281/zenodo.23689927.
- El modelo está especializado en dos clases (strand y pore) y en formulaciones Pluronic F127 y GelMA; no debe esperarse buena generalización a otras células, otros biomateriales o modalidades de imagen sin reentrenar.
- La clase `pore` tiene un recall más bajo (86,7 %) que `strand` (96,5 %), por lo que los poros pequeños o mal definidos pueden perderse.
- Se descartaron fragmentos por debajo de 30 px² en el entrenamiento: el modelo puede ignorar poros u objetos muy pequeños en producción.
- La separación de entrenamiento y validación se hizo por condición de impresión, lo que ayuda a la estimación realista, pero los resultados son sólo sobre este dataset.
- Riesgo de falsos positivos en imágenes con iluminación, escala o enfoque muy diferentes a los de las 384 imágenes originales.
- El modelo no genera texto ni razonamiento: no procede usarlo para tareas fuera de la segmentación de imágenes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/bioprinted-lattice-strand-pore-yolo11s-seg-640-v1
- Dataset asociado: https://huggingface.co/datasets/berkimren/bioprinted-lattice-strand-pore-yoloseg
- DOI de los datos originales: https://doi.org/10.5281/zenodo.23689927
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/biyobaski-izgaralarinda-iplik-ve-gozenek-bolu-yolo11s-seg
