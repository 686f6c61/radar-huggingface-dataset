# 21f1003882/dlp-week10-mosquito

## Resumen

El modelo `21f1003882/dlp-week10-mosquito` es un sistema de visión por computador en dos etapas para la detección y clasificación de especies de mosquitos en fotografías de ciencia ciudadana del proyecto Mosquito Alert. Lo desarrolla el usuario 21f1003882 como entrega de la semana 10 de un curso de deep learning (asignación `dlp-26-t-3-week-10-assignment`), y resuelve el problema de localizar el insecto en la imagen y asignarle una de seis categorías taxonómicas.

Técnicamente no es un modelo único, sino un pipeline: un detector YOLO11-L monoclase localiza la caja del mosquito y dos familias de clasificadores EVA02 (Base/14 y Large/14 a 448 px) predicen la especie a partir de un recorte cuadrado centrado en esa caja. El sistema combina cinco modelos EVA02-Base entrenados por folds y un EVA02-Large entrenado con todas las imágenes, promediando sus probabilidades con test-time augmentation de cuatro vistas.

Es relevante porque demuestra una receta práctica y reproducible para clasificación fine-grained de insectos vectores con datos ruidosos de ciencia ciudadana, alcanzando un 98,0 % de accuracy de especie y un 96,5 % de acierto de caja (IoU ≥ 0,5) en el fold de validación. Su tamaño de repositorio es de 1,5 GB y la licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector YOLO11-L (Ultralytics) + clasificadores EVA02-Base/14 y EVA02-Large/14 (timm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | Pesos de clasificadores en float16; detector en formato Ultralytics `.pt` (no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | AGPL-3.0 (los pesos EVA02 de partida son MIT) |
| Formato de pesos | `.pt` (Ultralytics) para el detector; `.safetensors` (float16) para los clasificadores; configuración en `.json` |
| Resolución de entrada | Detector a 640 px; clasificadores a 448 px sobre recorte de 1,5× el lado largo de la caja |
| Clases | aegypti, albopictus, anopheles, culex, culiseta, japonicus/koreicus |
| Tamaño del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

El detector es un YOLO11-L de Ultralytics afinado desde `yolo11l.pt` con una sola clase, a 640 px, durante 40 épocas con batch 16, mosaic 0.3, volteos horizontal y vertical y sin rotación; las imágenes se reescalaron a un máximo de 1.024 px en el lado largo. A partir de la caja de mayor confianza se recorta un cuadrado centrado de 1,5 veces el lado largo de la caja sobre la imagen original, que alimenta a los clasificadores.

Los clasificadores se construyen con `timm.create_model(name, num_classes=6)` y se cargan desde los `.safetensors` correspondientes. EVA02-Base/14 se entrenó 12 épocas con AdamW, learning rate 4e-5, layer decay 0,75, Mixup/CutMix, label smoothing 0,1 y EMA de pesos; EVA02-Large/14 se entrenó 10 épocas con batch 16, learning rate 2e-5, layer decay 0,85 y drop path 0,15. La validación cruzada usa 5 folds estratificados por clase y agrupados por hash de fichero para evitar fugas por imágenes duplicadas. La inferencia aplica test-time augmentation con cuatro vistas (identidad, volteo horizontal, volteo vertical y ambos) y promedia la media de cada familia de clasificadores.

## Capacidades

- Detección de la caja del mosquito en fotografías de ciencia ciudadana con un detector monoclase.
- Clasificación fine-grained en seis categorías de especie o grupo taxonómico.
- Ensemble multi-modelo: cinco EVA02-Base por fold más un EVA02-Large entrenado con todos los datos.
- Test-time augmentation con cuatro vistas geométricas para estabilizar las predicciones.
- Salida de probabilidades por clase y caja con confianza, apta para generar un `submission.csv`.
- Robustez ante imágenes duplicadas gracias a la agrupación por hash en la validación.
- No soporta tool calling, agentes, texto, audio ni razonamiento multi-paso; es exclusivamente un modelo de visión.

## Casos de uso

- Monitorización de vectores en salud pública: procesar lotes de fotos ciudadanas de Mosquito Alert para detectar presencia de *Aedes aegypti* o *Aedes albopictus* y priorizar inspecciones en campo.
- Aplicaciones móviles de ciencia ciudadana: integrar el pipeline para que el usuario reciba una identificación de especie con caja de localización sobre la foto enviada, usando el detector a 640 px y el clasificador a 448 px.
- Filtrado y triaje de datasets entomológicos: usar la confianza del detector y del clasificador para descartar imágenes sin mosquito o con especies fuera de las seis clases soportadas.
- Investigación en ecología de vectores: generar etiquetas automáticas sobre grandes volúmenes de imágenes para estudiar distribución estacional y geográfica por especie.
- Validación cruzada de anotaciones humanas: comparar la predicción del ensemble con etiquetas manuales y marcar discrepancias para revisión experta.
- Sistemas de alerta temprana: alimentar un backend que agregue detecciones por región y especie y dispare avisos cuando aparezca una especie invasora como *japonicus/koreicus*.
- Docencia y reproducibilidad: servir como referencia de pipeline de dos etapas con YOLO + EVA02 y validación agrupada por hash para cursos de deep learning.

## Benchmarks y rendimiento

Los resultados publicados provienen del fold 0 (1.505 imágenes de entrenamiento no vistas por el detector ni por los clasificadores del fold 0):

| Metrica | Valor |
|---|---|
| Accuracy de especie (con cajas predichas) | 98,0 % |
| Caja con IoU ≥ 0,5 respecto a la etiqueta | 96,5 % |
| Especie correcta y caja con IoU ≥ 0,5 | 94,75 % |
| Kaggle public leaderboard (estos pesos) | 0,91 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,5 GB y los clasificadores están en float16, por lo que la inferencia completa requiere cargar simultáneamente el detector YOLO11-L y los seis clasificadores EVA02.
- GPU recomendadas: no documentadas por el autor; por el tamaño de los modelos, una GPU con al menos 8-12 GB de VRAM es un punto de partida razonable para ejecutar el pipeline completo, aunque no está confirmado.
- GPU de consumo: probablemente viable en RTX 3060/4060 o superiores, sin dato oficial del autor.
- Opciones de despliegue: el autor proporciona `infer.py` y `inference.ipynb`; el detector usa Ultralytics y los clasificadores se cargan con `timm` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el pipeline combina YOLO11-L (detección) con EVA02 (clasificación), ambos componentes open source ampliamente usados, pero no se han publicado comparaciones directas con otros sistemas de clasificación de mosquitos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dlp-week10-mosquito | no disponible | no aplica | 98,0 % accuracy especie (fold 0) | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo reconoce seis clases; un mosquito de otra especie se asignará a una de las seis categorías existentes.
- El detector es monoclase y devuelve una única caja por imagen (la de mayor confianza), por lo que falla en imágenes con varios mosquitos.
- Entrenado con fotos de ciencia ciudadana de Mosquito Alert; el rendimiento puede degradarse con imágenes de otras fuentes, cámaras o condiciones de iluminación distintas.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza, especialmente en clases visualmente próximas o imágenes de baja calidad.
- La licencia AGPL-3.0 del detector (derivado de Ultralytics YOLO11) impone obligaciones de copyleft que pueden afectar a su uso en productos comerciales cerrados.
- El modelo no procesa texto ni mantiene conversaciones; no debe presentarse como un modelo de lenguaje.
- No se documentan sesgos demográficos ni geográficos, pero el dataset de origen condiciona la distribución de especies.
- Los resultados de 98,0 % y 96,5 % corresponden a un único fold de validación; no hay evaluación en un conjunto de test independiente más allá del leaderboard de Kaggle (0,91).

## Enlaces

- Hugging Face: https://huggingface.co/21f1003882/dlp-week10-mosquito
- Repositorio de Ultralytics YOLO11 (dependencia del detector): https://github.com/ultralytics/ultralytics
- timm (librería de los clasificadores EVA02): https://github.com/huggingface/pytorch-image-models
- Proyecto Mosquito Alert (origen de los datos): https://www.mosquitoalert.com
- No se han encontrado en la información disponible enlaces a papers, blogs o demos adicionales.
