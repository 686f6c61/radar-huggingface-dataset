# JANOWN/clash-royale-detector

## Resumen

Clash Royale arena detector es un conjunto de modelos de visión por computador publicados por el usuario JANOWN en Hugging Face, orientados a la detección e identificación de unidades en la arena del videojuego Clash Royale. El repositorio combina dos etapas: detectores YOLOv8 (versiones v5 a v10, con arquitecturas nano y small) que localizan unidades sobre un recorte de arena de 568x896 píxeles, y un clasificador de recortes de segunda etapa basado en DINOv2 ViT-S/14 que asigna la carta concreta a cada caja detectada. El conjunto de etiquetas cubre 208 clases, incluyendo tropas, edificios, hechizos, evoluciones, héroes y campeones del juego a fecha de octubre de 2026.

El proyecto está pensado como investigación amateur para alimentar un bot que juega con el mazo Hog 2.6, y no tiene afiliación con Supercell. Su relevancia radica en la combinación de un pipeline en dos fases (detección seguida de clasificación fina) entrenado con datos reales de partidas de YouTube verificados manualmente, más 30.000 fotogramas sintéticos generados sobre arenas reales para cubrir las cartas menos frecuentes. El tamaño total del repositorio es de aproximadamente 0,2 GB y la licencia es "other", sin términos comerciales explícitos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n / YOLOv8s (deteccion) + DINOv2 ViT-S/14 con cabeza lineal (clasificacion de recortes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | other |
| Formato de pesos | best.pt (PyTorch) para los detectores; pesos del clasificador en el directorio crop_classifier/ |

## Arquitectura y entrenamiento

El pipeline se divide en dos etapas. La primera son detectores YOLOv8 entrenados sobre recortes de arena de 568x896 píxeles con `imgsz` 800, en versiones que van de v5 a v9 con backbone nano (YOLOv8n, 187 clases en v9) y v10 con backbone small (YOLOv8s, 187 clases). El orden de clases sigue el `classes.txt` del dataset, que solo añade clases nuevas al final para mantener la validez de los identificadores antiguos. La segunda etapa es un clasificador de recortes basado en DINOv2 ViT-S/14 con los últimos 4 bloques ajustados y una cabeza lineal, entrada de 112x112 píxeles, muestreo balanceado por clase, label smoothing de 0,1 y 12 épocas de entrenamiento en CPU; distingue 170 clases más una clase `drop` para recortes que no son unidades.

Los datos de entrenamiento provienen del dataset SudhishNeel/clash-royale-detection: 18.995 pistas de vídeo de YouTube verificadas manualmente, 8.505 pistas casi idénticas rellenadas automáticamente a partir de esas etiquetas, y 30.000 fotogramas sintéticos de arena real con recortes de unidades y superposiciones de hechizos, más de un tercio con combates solapados. 173 de las 208 clases tienen etiquetas procedentes de partidas reales. El clasificador publicado el 2026-10-09 se entrenó con 24.421 pistas etiquetadas. No se menciona uso de RLHF, DPO ni datos de preferencias, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Detección de objetos sobre la arena de Clash Royale con 187 clases en los detectores v5-v10.
- Clasificación fina de recortes de unidades en 170 clases más `drop` mediante DINOv2 ViT-S/14.
- Distinción explícita entre cartas base y sus variantes héroe (por ejemplo, Hero Musketeer frente a Musketeer) y evoluciones (Evo Electro Giant).
- Cobertura de tropas, edificios, hechizos, evoluciones, héroes y campeones del juego a fecha de octubre de 2026.
- Salida con puntuación de confianza utilizable para filtrar predicciones (el autor recomienda descartar por debajo de 0,5).
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Automatización de bots de juego: el detector localiza las unidades en pantalla y el clasificador identifica la carta, lo que permite a un bot tipo Hog 2.6 tomar decisiones de contramedida en tiempo real sobre el recorte de arena.
- Análisis de repeticiones y partidas grabadas: procesar vídeos de YouTube para extraer la secuencia de cartas jugadas por cada jugador, útil para estudios de meta o análisis de mazos.
- Etiquetado asistido de nuevos datos: el clasificador con confianza alta (≥0,9, con precisión del 96,2% según el autor) puede preetiquetar pistas de vídeo para revisión humana rápida, acelerando la construcción de datasets.
- Control de calidad de datasets: usar la clase `drop` y el umbral de confianza para detectar recortes mal etiquetados o cajas del detector que no corresponden a unidades.
- Investigación en visión por computador aplicada a videojuegos: el pipeline en dos fases (detector + clasificador de recortes) sirve como caso de estudio para problemas de clases raras y desbalanceo extremo.
- Evaluación de estrategias de aumento sintético: comparar el rendimiento de detectores entrenados solo con datos reales frente a los que incorporan los 30.000 fotogramas sintéticos de arena.
- Integración en herramientas de estadísticas de mazo: contar unidades desplegadas por tipo y momento de la partida a partir de las detecciones con confianza suficiente.

## Benchmarks y rendimiento

| Modelo | Metrica | Valor |
|---|---|---|
| v8 (YOLOv8n) | mAP50 en fotogramas de movil | 0,839 |
| v9 (YOLOv8n, 187 clases) | mAP50 en fotogramas de movil | 0,825 |
| v10 (YOLOv8s, 187 clases) | mAP50 en fotogramas de movil | 0,792 |
| v10 | Recall a confianza 0,25 | 92 % |
| v10 | Reparto de errores | 43 % unidades no detectadas, 48 % falsos positivos, 9 % clase incorrecta |
| Clasificador DINOv2 (primera version, 11,4k etiquetas) | Precision global en videos no vistos | 75,2 % |
| Clasificador DINOv2 | Precision con confianza ≥ 0,7 | 93,5 % (aproximadamente la mitad de las pistas) |
| Clasificador DINOv2 | kNN con DINOv2 congelado + sonda lineal en los mismos videos | 59,3 % |
| Clasificador DINOv2 | Precision en etiquetas posteriores fuera de muestra | 82,8 % |
| Clasificador DINOv2 | Precision fuera de muestra con confianza ≥ 0,9 | 96,2 % |
| Clasificador DINOv2 | Precision cuando coincide con la etiqueta del agente | 94,0 % |
| Clasificador DINOv2 | Hechizos con la llamada del detector en el top 3 | 88,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,2 GB) y las arquitecturas (YOLOv8n/s y DINOv2 ViT-S/14), el conjunto de pesos cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con al menos unos pocos GB de VRAM es suficiente para YOLOv8n/s y ViT-S/14.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, series RTX 20/30/40); el entrenamiento del clasificador se realizó incluso en CPU (12 épocas).
- Opciones de despliegue: los detectores se distribuyen como `best.pt` de Ultralytics (YOLOv8), por lo que se ejecutan con la librería `ultralytics`; el clasificador incluye un `predict.py` que muestra el formato de entrada y un `classes.json` con el orden de etiquetas. No se mencionan exportaciones a ONNX, TensorRT ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto / entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Clash Royale arena detector (JANOWN) | YOLOv8n/s + DINOv2 ViT-S/14 | 187 (detectores), 170 + drop (clasificador) | Recorte 568x896, imgsz 800; recortes 112x112 | mAP50 0,792-0,839; precision del clasificador 75,2 % global, 96,2 % a confianza ≥ 0,9 | other |
| YOLOv8n / YOLOv8s estandar (Ultralytics) | Detector generico | Configurable (80 en COCO) | Imagen completa | No comparable directamente sin reentrenar | AGPL-3.0 / comercial |
| DINOv2 ViT-S/14 base (Meta) | Backbone de representacion visual | Sin cabeza de clasificacion | 224x224 por defecto | No aplica sin ajuste | Apache 2.0 (segun publicacion de Meta) |

No se dispone de otros detectores especificos de Clash Royale en la informacion proporcionada para una comparativa directa.

## Limitaciones y advertencias

- El proyecto es investigacion amateur sin afiliacion con Supercell; el uso comercial de activos del juego puede estar sujeto a las condiciones de Supercell, no cubiertas por la licencia "other" del repositorio.
- La licencia "other" no detalla condiciones de uso comercial; conviene revisar el repositorio antes de integrarlo en productos.
- El clasificador tiene precision global del 75,2 % en videos no vistos; por debajo de confianza 0,5 el autor advierte que suele equivocarse, por lo que es imprescindible aplicar umbrales.
- El detector v10 tiene un 48 % de sus errores como falsos positivos y un 43 % como unidades no detectadas a confianza 0,25.
- Las cartas poco frecuentes tenian muy pocas cajas reales de entrenamiento, lo que explica parte de los errores.
- El conjunto de etiquetas cambia con el tiempo (208 clases a octubre de 2026); los detectores publicados solo cubren 187 clases y el clasificador 170, por lo que las cartas mas recientes pueden no estar cubiertas en todas las etapas.
- No hay datos sobre sesgos, robustez frente a resoluciones distintas de la esperada, ni comportamiento en idiomas (no aplica, es un modelo de vision).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JANOWN/clash-royale-detector
- Dataset de entrenamiento: https://huggingface.co/datasets/SudhishNeel/clash-royale-detection
