# Dura-S/reco-yolo26s-football

## Resumen

reco-yolo26s-football es un detector de objetos YOLO26s publicado por Dura-S, entrenado específicamente para localizar balón, jugadores y árbitros en partidos de fútbol amateur grabados con una instalación fija de dos cámaras ojo de pez. El modelo no es un detector genérico de fútbol: forma parte del proyecto reco, un stitcher panorámico deportivo de código abierto sobre GPU, y sus detecciones alimentan la cámara virtual que decide hacia dónde mira el vídeo exportado. Se distribuye como checkpoint de producción del pipeline reco.

Se trata de un modelo de la familia Ultralytics YOLO26 en variante "s" (small), exportado también a ONNX, con tres clases en un orden no COCO (person=0, ball=1, referee=2). El repositorio ocupa aproximadamente 0,1 GB y la model card no publica el número de parámetros ni la longitud de contexto, ya que no aplica a un detector. La relevancia actual radica en que es un ejemplo de modelo vertical, entrenado sobre un dominio muy estrecho (una única geometría de cámara, un único tipo de campo) y con métricas desglosadas por clase y por umbral de confianza, algo poco habitual en checkpoints deportivos.

La información disponible es deliberadamente limitada: el autor no publica el dataset de entrenamiento por contener imágenes de menores, y advierte explícitamente de que el modelo no debe usarse como detector general de fútbol. Los resultados se ofrecen con salvedades metodológicas claras, incluyendo un test de significación estadística sobre la detección del balón.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos originales y ONNX) |
| Idiomas soportados | no aplica (modelo de visión sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | pesos Ultralytics (.pt) y ONNX |
| Clases | person (0), ball (1), referee (2) |
| Resolución de entrenamiento | 1920x1920 (tiles) |
| Resolución de entrada nativa | 3840x2880 (frame de cámara, letterbox a 1920x1920) |
| Tamaño del repositorio | ~0,1 GB |
| Pipeline HF | object-detection |
| Librería | ultralytics |

## Arquitectura y entrenamiento

La arquitectura es un detector YOLO26 en escala "s" de Ultralytics, es decir, una red de una etapa con backbone y cuello convolucionales y cabecera de detección densa. No hay componente transformer ni módulo de lenguaje; el modelo consume imágenes y devuelve cajas con clase y confianza. El checkpoint seleccionado corresponde a la época 259 de 300, elegido sobre el conjunto de validación.

El entrenamiento se realizó sobre 1632 tiles (1384 de entrenamiento y 248 de validación), dos por frame de cámara: dos recortes solapados de 2880x2880 reescalados a 1920x1920. Los tiles de entrenamiento contienen 15 889 instancias de persona, 1322 de balón y 1098 de árbitro; los de validación, 2768, 266 y 185 respectivamente. El desbalance es severo: el balón es el objeto más raro y eso se refleja en las métricas. Las etiquetas se generaron inicialmente con un modelo profesor y se revisaron y corrigieron manualmente en Label Studio. No se publica el dataset por contener imágenes de menores en fútbol amateur.

El punto crítico del diseño es la coherencia de dominio: todas las imágenes provienen de una única instalación de dos cámaras ojo de pez con geometría, distorsión de lente y reproducción de color constantes. El modelo no ha sido expuesto a otras condiciones, lo que explica su buen rendimiento en su dominio y su falta de robustez fuera de él. La model card describe dos modos de inferencia: un pase único sobre el frame completo con letterbox a 1920x1920 (escala 0,5), que es el que usa la aplicación reco, y un modo de dos tiles que reproduce las condiciones de entrenamiento (escala 0,667) a coste doble de inferencia.

## Capacidades

- Detección de personas (jugadores) en imágenes de fútbol amateur con cámara fija ojo de pez.
- Detección de balón, con recall limitado en balones pequeños (por debajo de 12 píxeles).
- Detección de árbitros como clase separada de persona, lo que permite filtrarlos del seguimiento.
- Salida de cajas delimitadoras con clase y confianza, compatible con el ecosistema Ultralytics y con ONNX Runtime.
- Integración en pipelines de seguimiento y cámara virtual: las detecciones del balón determinan el encuadre del vídeo exportado.
- Ejecución sobre frames individuales de cámara, antes del stitching panorámico.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un detector puro.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Producción de vídeo deportivo automatizado: el modelo alimenta la cámara virtual de reco, de modo que el encuadre exportado sigue al balón sin operador. Es su caso de uso de producción real y el único validado de extremo a extremo.
- Seguimiento de jugadores y árbitros en directo: la clase referee separada permite excluir a los árbitros de las estadísticas de posesión o de los mapas de calor de jugadores.
- Etiquetado asistido de nuevos partidos: las detecciones sirven como preetiquetado para revisión humana en Label Studio, replicando el flujo con el que se construyó el propio dataset.
- Análisis táctico básico en fútbol base: detección de posiciones de jugadores por frame para generar mapas de ocupación de campo en instalaciones con la misma geometría de cámara.
- Recorte automático de momentos de juego: usando la confianza de detección del balón como señal para marcar tramos con balón en juego frente a pausas.
- Validación de calidad de una instalación de captura: comparar las detecciones del modelo con las esperadas permite detectar desalineaciones de cámara o cambios de iluminación que degradan el pipeline.
- Docencia e investigación en visión por computador aplicada al deporte: ejemplo reproducible de modelo vertical con métricas por clase, umbral y test de significación, útil para estudiar el efecto del desbalance de clases en objetos pequeños.

## Benchmarks y rendimiento

Conjunto de validación de 248 tiles reservados, inferencia con `imgsz=1920`, checkpoint de la época 259:

| Clase | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|
| Todas | 0,852 | 0,825 | 0,862 | 0,685 |
| person | 0,953 | 0,947 | 0,970 | 0,803 |
| ball | 0,751 | 0,636 | 0,682 | 0,465 |
| referee | 0,851 | 0,892 | 0,935 | 0,786 |

Mismos 248 tiles, versión anterior del repositorio:

| Clase | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|
| Todas | 0,795 | 0,780 | 0,800 | 0,615 |
| person | 0,891 | 0,915 | 0,947 | 0,766 |
| ball | 0,858 | 0,643 | 0,737 | 0,501 |
| referee | 0,635 | 0,784 | 0,717 | 0,580 |

Test sobre un partido no visto, 200 frames de cámara, 94 balones anotados dentro del área de juego, inferencia con dos tiles y umbral 0,10:

| Métrica | Esta versión | Versión anterior |
|---|---|---|
| Balones encontrados | 64/94 (68 %) | 70/94 (74 %) |
| Balones encontrados a conf 0,50 | 59 % | 57 % |
| Cajas falsas en el campo a 0,10 | 12 | 25 |
| Cajas falsas en el campo a 0,50 | 2 | 2 |
| Balones de menos de 12 px encontrados | 8/28 | 12/28 |

Salvedades declaradas por el autor: el conjunto de validación también sirvió para seleccionar el checkpoint, por lo que las cifras de esta versión son ligeramente optimistas; la diferencia en balones encontrados no es estadísticamente significativa (test de signos por pares: 4 balones solo de esta versión, 10 solo de la anterior, p = 0,18); las etiquetas del test se generaron a partir de predicciones de modelo y se sabe que omiten algunos balones sueltos en el campo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un YOLO26s a 1920x1920 se requiere una GPU con memoria suficiente para activaciones de esa resolución, muy por encima de lo habitual a 640x640.
- GPU recomendadas: no disponibles en la información proporcionada. El proyecto reco se describe como stitcher panorámico sobre GPU, pero no se detallan modelos concretos.
- Cabe en GPU de consumo: no confirmado en la información disponible; la resolución de entrada de 1920x1920 es el factor limitante principal.
- Opciones de despliegue: Ultralytics (nativo, formato .pt) y ONNX Runtime (exportación ONNX incluida en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de visión.
- Latencia y throughput: no disponibles. La model card solo indica que el modo de dos tiles duplica el coste de inferencia respecto al pase único.
- Almacenamiento: el repositorio completo ocupa aproximadamente 0,1 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Resolución de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reco-yolo26s-football | YOLO26s especializado | 3 (person, ball, referee) | 1920x1920 (tiles de 2880x2880) | AGPL-3.0 | Hugging Face |
| YOLO26s preentrenado en COCO | YOLO26s genérico | 80 (COCO) | 640x640 estándar | AGPL-3.0 | Ultralytics |
| Versión anterior de este repositorio | YOLO26s especializado | 3 | 1920x1920 | AGPL-3.0 | Reemplazada por esta versión |

No se dispone de datos comparativos con otros detectores deportivos especializados en la información proporcionada. Frente al YOLO26s genérico de COCO, la diferencia relevante no es solo la especialización de clases sino el régimen de resolución: este checkpoint está entrenado a 1920x1920 sobre recortes de 2880x2880, lo que lo hace apto para objetos pequeños en imágenes grandes, a costa de un coste computacional muy superior al del modelo base. Frente a su versión anterior, mejora de forma clara en persona y árbitro (mAP50-95 de 0,803 y 0,786 frente a 0,766 y 0,580) y reduce cajas falsas a umbral bajo (12 frente a 25), a cambio de un rendimiento en balón aproximadamente igual o ligeramente inferior en precisión.

## Limitaciones y advertencias

- Modelo de dominio estrecho: entrenado exclusivamente con una instalación de dos cámaras ojo de pez de fútbol amateur. No es un detector general de fútbol ni de deportes.
- No debe alimentarse con panoramas ya stitchados: la geometría reproyectada, la distorsión corregida, la relación de aspecto y la escala de objeto son distintas de las de entrenamiento.
- El balón es la clase débil: recall de 0,636 y mAP50-95 de 0,465 en validación, con solo 8 de 28 balones de menos de 12 píxeles detectados en el test externo.
- La escala nativa (recortes de 1920x1920 sin reescalar) encuentra más balones pequeños pero también más cajas falsas (botas blancas, logotipos redondos en chaquetas); no es la configuración de entrenamiento.
- Métricas de validación ligeramente optimistas por selección de checkpoint sobre el mismo conjunto.
- El test externo de balón no muestra mejora significativa frente a la versión anterior (p = 0,18) y sus etiquetas se generaron a partir de predicciones de modelo, con omisiones conocidas.
- El dataset de entrenamiento no se publica por contener imágenes de menores grabadas sin expectativa de difusión pública. No debe solicitarse.
- Licencia AGPL-3.0: el uso en servicios en red implica obligaciones de liberación del código fuente derivado; conviene revisar el cumplimiento antes de integrarlo en un producto comercial cerrado.
- Riesgo de alucinación en sentido figurado: falsos positivos en objetos redondos o blancos del entorno, especialmente a umbrales de confianza bajos.
- Sin información publicada sobre sesgos demográficos, robustez a condiciones de iluminación adversas, lluvia o cambios de equipación.
- Sin datos publicados de latencia, throughput ni requisitos de VRAM, lo que dificulta el dimensionamiento previo del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dura-S/reco-yolo26s-football
- Proyecto reco (video-stitcher): https://github.com/reco-project/video-stitcher
- Ultralytics (framework YOLO): https://github.com/ultralytics/ultralytics
- Label Studio (herramienta de anotación citada): https://labelstud.io
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
