# FrankImLate/detector

## Resumen

FutbolEye detector es un modelo de detección de objetos basado en YOLO26, desarrollado por el usuario FrankImLate, especializado en identificar jugadores, porteros, árbitros y el balón en grabaciones de fútbol broadcast. Forma parte del proyecto FutbolEye, una pipeline que transforma clips cortos de fútbol televisado en vídeo anotado y un resumen.

El modelo resuelve la tarea de detección de entidades en escenas deportivas, distinguiendo cuatro clases (ball, goalkeeper, player y referee) sobre imágenes de 1280 píxeles. Se entrenó sobre la versión 20 del dataset público de Roboflow `football-players-detection-3zvbc`, exportado en formato YOLO26, con 100 épocas y un tamaño de lote de 16.

Es relevante para desarrolladores que necesitan un detector especializado en fútbol con métricas públicas verificables (mAP50 de 90,7 % y mAP50-95 de 61,3 % en el split de test) y con pesos disponibles en Hugging Face bajo licencia AGPL-3.0. El autor lo orienta a uso de portfolio e investigación, y advierte explícitamente contra usos de apuestas o vigilancia de personas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (base `yolo26s.pt`, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (detección de objetos sobre imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión; etiquetas de clase en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Ultralytics (`library_name: ultralytics`, repo de 0.0 GB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26 en su variante `s`, una familia de detectores de objetos de una sola etapa del ecosistema Ultralytics. Se entrenó con tamaño de imagen 1280 durante 100 épocas, con parada temprana de paciencia 20, tamaño de lote 16, semilla 0 y probabilidad de flip horizontal de 0,5. El resultado es un detector de cuatro clases: ball, goalkeeper, player y referee.

Los datos de entrenamiento proceden de la versión 20 del dataset de Roboflow Universe `roboflow-jvuqo/football-players-detection-3zvbc`, exportado en formato YOLO26. Los fotogramas originales provienen del DFL Bundesliga Data Shootout de Kaggle, cuyo uso está marcado como "Competition-Use Only". La licencia CC BY 4.0 del dataset cubre las anotaciones, no las imágenes. No hay información sobre técnicas de aumentación adicionales más allá del flip horizontal, ni de procesos de RLHF o DPO (no aplicables a un detector).

## Capacidades

- Detección de objetos en fotogramas de vídeo de fútbol broadcast.
- Identificación de cuatro clases: `ball`, `goalkeeper`, `player` y `referee`.
- Localización con cajas delimitadoras y puntuaciones de confianza.
- Integración directa con la librería Ultralytics para inferencia y entrenamiento.
- Uso como módulo de la pipeline FutbolEye para anotar vídeo y generar resúmenes.
- Inferencia sobre imágenes fijas o secuencias de vídeo extraídas a 1280 píxeles de entrada.

## Casos de uso

- Análisis de grabaciones de fútbol amateur: el modelo permite etiquetar jugadores y árbitros en vídeo de clubes modestos, como hace la demo de FutbolEye con grabaciones de un club de categorías inferiores, aunque el autor advierte que no hay etiquetas para evaluar su precisión en ese dominio.
- Generación de estadísticas de presencia en clips: sobre vídeos cortos de transmisión, la detección de ball y player permite cuantificar cuántos jugadores aparecen por fotograma y si el balón está visible, un paso previo a un resumen automático.
- Investigación académica en visión por computador deportiva: con métricas públicas (mAP50 de 90,7 %, mAP50-95 de 61,3 %) y un split de test definido, sirve como línea base reproducible frente a otros detectores de la misma tarea.
- Prototipado de portafolio técnico: un desarrollador puede cargar los pesos con Ultralytics y obtener bounding boxes sobre un clip en pocas líneas, lo que resulta adecuado para demostraciones de portfolio tal como indica el autor.
- Etiquetado asistido de nuevos datasets de fútbol: las cajas generadas sirven como propuesta inicial para anotadores humanos, con la salvedad de la baja recall del balón (63,3 %) y de que la precisión sobre kits o iluminación poco frecuentes puede degradarse.
- Análisis de ángulos de cámara y planos de transmisión: comparando la tasa de detección de player, referee y goalkeeper entre planes (cámara aérea, plano medio, repetición), se puede estudiar qué planos dificultan la detección.
- Monitorización en tiempo real de partidos propios: al ser un detector YOLO, puede ejecutarse en GPU consumer, lo que permite montar un pipeline local de publicación de resúmenes automáticos; el autor excluye explícitamente su uso para apuestas o vigilancia de personas.

## Benchmarks y rendimiento

Datos tomados del split de test retenido del dataset:

| Metrica | Valor |
|---|---|
| mAP50 | 90,7 % |
| mAP50-95 | 61,3 % |
| Recall del balón | 63,3 % |

| Clase | mAP50 | mAP50-95 | Precision | Recall |
|---|---|---|---|---|
| ball | 72,0 % | 31,5 % | 88,4 % | 63,3 % |
| goalkeeper | 93,1 % | 69,3 % | 91,4 % | 89,5 % |
| player | 98,9 % | 76,5 % | 96,9 % | 98,6 % |
| referee | 98,7 % | 67,8 % | 91,5 % | 96,4 % |

No se publican comparativas frente a otros modelos en la ficha del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información del modelo. Al tratarse de una variante `s` de YOLO a 1280 píxeles, la memoria necesaria es moderada y cabe previsiblemente en GPU consumer, pero no hay cifras confirmadas.
- GPU recomendadas: no disponibles. El uso típico de Ultralytics admite GPU con soporte CUDA; GPU datacenter como A100 o H100 no aportan ventaja señalada en la información.
- Cabe en GPU consumer: no confirmado de forma explícita; el modelo no cuantifica sus requisitos.
- Opciones de despliegue: Ultralytics como librería principal (`library_name: ultralytics`), exportación a formatos compatibles con Ultralytics (no se especifican formatos concretos). No se menciona soporte verificado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Familia | Clases | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FutbolEye detector (FrankImLate/detector) | YOLO26s | ball, goalkeeper, player, referee | imagen 1280 px | AGPL-3.0 | Hugging Face, 289 descargas |
| Otros modelos de detección de jugadores en HF | no disponible | no disponible | no disponible | no disponible | no disponible |
| Detector genérico COCO (YOLO26s base) | YOLO26s | 80 clases COCO (incluye person y sports ball) | imagen | AGPL-3.0 | Ultralytics |

El dataset público `roboflow-jvuqo/football-players-detection-3zvbc` y la variante base `yolo26s.pt` son referencias directas para replicar el entrenamiento; no se dispone de comparativas de rendimiento publicadas por el autor.

## Limitaciones y advertencias

- Las métricas del modelo solo cubren fotogramas de fútbol broadcast. La demo de FutbolEye se ejecuta sobre grabaciones de un club de categorías inferiores, pero no hay etiquetas para medir la precisión en ese dominio.
- El balón es la clase más débil: recall de 63,3 % en test y mAP50-95 de 31,5 %. El autor advierte de que la caja del balón con mayor confianza en un fotograma suele ser un zapato brillante.
- El dataset es pequeño, por lo que equipaciones poco frecuentes, condiciones de iluminación inusuales y ángulos de cámara atípicos pueden resolverse mal.
- Licencia AGPL-3.0: si se usa en un servicio en red, la licencia obliga a ofrecer el código fuente de ese servicio a sus usuarios.
- Los fotogramas originales del dataset provienen del DFL Bundesliga Data Shootout, marcado "Competition-Use Only"; la licencia CC BY 4.0 solo cubre las anotaciones, no las imágenes. El repositorio contiene únicamente los pesos.
- Uso prohibido por el autor: apuestas deportivas, vigilancia de jugadores y decisiones sobre personas reales.
- No hay información sobre cuantización, latencia ni idiomas; el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrankImLate/detector
- Proyecto FutbolEye: https://github.com/francoMarini/futbol-eye
- Dataset de Roboflow: `roboflow-jvuqo/football-players-detection-3zvbc` (versión 20)
- DFL Bundesliga Data Shootout en Kaggle: https://www.kaggle.com/competitions/dfl-bundesliga-data-shootout
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
