# berkimren/bonn-roof-drainage-yolo11s-640-v1

## Resumen

Bonn Roof Drainage YOLO11s 640 v1 es un detector de objetos de una sola clase entrenado con la librería Ultralytics sobre la arquitectura YOLO11 en su variante "small" (s), a una resolución de entrada de 640 px. Lo publica el usuario berkimren en Hugging Face y está especializado en la detección de desagües de cubierta y elementos de ventilación en cubiertas planas a partir de ortofotos de Bonn (Alemania) con resolución de 7,5 cm por píxel.

El modelo resuelve un problema de teledetección urbana de objetos muy pequeños: la mayoría de las cajas anotadas miden alrededor de 7x7 píxeles en la imagen original, lo que exige entrenar e inferir a alta resolución. Se entrenó durante hasta 100 épocas a partir de pesos preentrenados en COCO sobre un conjunto de 740 recortes de cubierta con 7.150 cajas anotadas, con partición aleatoria de 592/74/74.

Su relevancia ahora es acotada pero clara: es un baseline reproducible y de código abierto para tareas de mantenimiento e inspección de cubiertas, con métricas declaradas mediocres (mAP@50 de 54,9 % y mAP@50-95 de 18,0 %), lo que lo sitúa como punto de partida más que como modelo listo para producción. La licencia AGPL-3.0 derivada de Ultralytics condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 variante "s" (small), librería Ultralytics, detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de detección de imágenes) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en formato PyTorch; la librería Ultralytics permite exportar a ONNX, TensorRT y otros formatos) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (Ultralytics PyTorch); tamaño del repo 0,0 GB |

## Arquitectura y entrenamiento

Modelo YOLO11 en variante "s" (small), un detector de objetos de una etapa implementado en la librería Ultralytics. Se inicializó desde pesos preentrenados en COCO y se ajustó con entrada de 640 px durante hasta 100 épocas en una única GPU sobre la plataforma EVREN.

Datos de entrenamiento: el conjunto `berkimren/bonn-roof-drainage-yolo` contiene 740 recortes de cubierta de tamaño variable obtenidos de ortofotos de Bonn con resolución de 7,5 cm, con 7.150 cajas en total. La fuente original no distingue entre desagües y ventilaciones (su nombre de clase es 'obj'), por lo que el modelo se entrenó con una sola clase fusionada: "drainage outlet or ventilation". Los datos, originalmente en COCO, se convirtieron a formato YOLO y se dividieron aleatoriamente en 592/74/74 (entrenamiento/validación/prueba). No se indica si hubo técnicas de aumento, RLHF, DPO ni refinamiento posterior; se trata de un ajuste supervisado convencional.

## Capacidades

- Detección de objetos en imágenes aéreas y ortofotos, limitada a una única clase: desagües de cubierta o ventilaciones.
- Localización de objetos muy pequeños (aproximadamente 7x7 píxeles en la imagen original), por lo que se recomienda inferir a alta resolución.
- Salida en formato estándar de Ultralytics: cajas delimitadoras con puntuación de confianza y clase.
- Integración directa con el ecosistema Ultralytics (carga con `YOLO(...)`, inferencia con `model.predict(...)`, visualización con `results[0].show()`).
- Exportación a otros formatos de despliegue soportados por Ultralytics (no verificada en la información disponible).
- No soporta tool calling, agentes, multilingüismo, visión general, audio ni razonamiento multi-paso: es un detector de objetos puro.

## Casos de uso

- Inventario automatizado de desagües y ventilaciones en cubiertas planas: procesar ortofotos urbanas a 7,5 cm para generar mapas de ubicación de estos elementos, útil en planificación de mantenimiento preventivo.
- Inspección de edificios a partir de imágenes de dron: aplicar el modelo a capturas aéreas de cubiertas de un edificio concreto para localizar puntos de drenaje y ventilación antes de una revisión física.
- Planificación de revisiones de cubiertas: usar las detecciones como lista priorizada de elementos que requieren inspección presencial, reduciendo el trabajo de campo.
- Análisis de riesgo por obstrucción de desagües: combinar las detecciones con datos meteorológicos o mapas de pendientes para identificar zonas con mayor probabilidad de acumulación de agua.
- Estimación de cantidad de elementos por cubierta: contar desagües y ventilaciones detectados para dimensionar tareas de limpieza o sustitución de equipos.
- Punto de partida para fine-tuning con más clases o más regiones: el modelo sirve como baseline sobre el que añadir clases separadas (desagüe y ventilación distintas) o datos de otras ciudades, al estar publicado con pesos abiertos y un dataset documentado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, campo `verified: false`). Conjunto de evaluación: drainage outlet and ventilation detection on flat roofs (Bonn orthophotos, 1 class), dataset `berkimren/bonn-roof-drainage-yolo`.

| Métrica | Valor |
|---|---|
| box mAP@50 | 0,54896 (54,9 %) |
| box mAP@50-95 | 0,18013 (18,0 %) |
| Precisión (global) | 58,3 % |
| Recall (global) | 52,2 % |

Desglose por clase:

| Clase | AP@50 | Precisión | Recall |
|---|---|---|---|
| drainage outlet or ventilation | 51,2 % | 55,2 % | 50,7 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por ser YOLO11s, un modelo pequeño de detección, el consumo en inferencia con `imgsz=640` suele ser reducido, pero no hay cifras confirmadas en la información proporcionada.
- GPU recomendadas: no disponibles en la información; el entrenamiento se realizó en 1 GPU sobre la plataforma EVREN sin especificar modelo.
- Cabe en GPU de consumo: previsiblemente sí, aunque no se indica un modelo concreto en la información.
- Opciones de despliegue: librería Ultralytics (PyTorch), con exportación a otros formatos soportados por Ultralytics; no se documentan despliegues vía vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay comparaciones publicadas en la información disponible con otras variantes de YOLO11 (n, l, x) ni con modelos equivalentes de detección de objetos pequeños en ortofotos. Se puede señalar únicamente que este modelo es la variante "s" (small) de YOLO11 de Ultralytics, y que la misma familia ofrece versiones mayores (m, l, x) y menores (n) con el mismo marco de licencia AGPL-3.0, pero se carece de datos de rendimiento comparatives en la información proporcionada.

| Modelo | Arquitectura | Clase(s) | mAP@50 | Licencia |
|---|---|---|---|---|
| bonn-roof-drainage-yolo11s-640-v1 | YOLO11s | 1 (desagüe o ventilación) | 54,9 % | AGPL-3.0 |
| Otras variantes YOLO11 (n, m, l, x) | YOLO11 | no disponible | no disponible | AGPL-3.0 (Ultralytics) |
| Otros detectores de objetos pequeños en ortofotos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- El dataset de entrenamiento es CC BY 4.0; cualquier uso del modelo debe citar a los autores del dataset (Arzoumanidis et al., 2025, DOI 10.5281/zenodo.14040571).
- Una sola clase: no distingue entre desagüe y ventilación, pese a que ambos se mencionan en el nombre. La fuente original tampoco los separa.
- Rendimiento limitado: mAP@50-95 de 18,0 % indica localización imprecisa; no recomendado para producción sin validación adicional.
- Objetos muy pequeños (alrededor de 7x7 píxeles en la imagen original): se recomienda entrenar e inferir a alta resolución; a 640 px se pueden perder objetos.
- Sesgos de dominio: entrenado únicamente con ortofotos de Bonn (Alemania) a 7,5 cm; puede degradarse en otras ciudades, resoluciones, condiciones de iluminación o tipos de cubierta.
- Riesgo de falsos positivos y negativos derivado de la precisión y el recall moderados (58,3 % y 52,2 %).
- No es un modelo de lenguaje ni tiene capacidades de texto, visión general, tool calling o razonamiento.
- No se han publicado métricas verificadas; todos los resultados declarados están marcados como no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/bonn-roof-drainage-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/bonn-roof-drainage-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.14040571
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/duz-catilarda-su-gideri-ve-havalandirma-tespi-yolo11s
- Cita del dataset: Arzoumanidis, L., Knechtel, J., Sen, G., Li, W., & Dehbi, Y. (2025). Rooftop Drainage Outlets and Ventilations Dataset. Zenodo. https://doi.org/10.5281/zenodo.14040571
