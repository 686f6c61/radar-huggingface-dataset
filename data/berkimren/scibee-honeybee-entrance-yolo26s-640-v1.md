# berkimren/scibee-honeybee-entrance-yolo26s-640-v1

## Resumen

`scibee-honeybee-entrance-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, en su variante de 640 px, entrenado por el usuario berkimren para detectar abejas melíferas en el corredor de entrada de una colmena. El modelo parte de pesos preentrenados en COCO y se ha ajustado durante hasta 100 épocas en una única GPU sobre el conjunto de datos SCIBee, formado por 1.879 imágenes de 640x480 capturadas con una cámara ESP32-S3-EYE a través de cristal en Eslovenia, con 3.027 cajas anotadas de una sola clase (`bee`).

Su relevancia radica en que resuelve una tarea de visión embebida muy concreta para apicultura de precisión: monitorizar el tráfico de abejas en la pizarra de vuelo de la colmena con hardware de bajo coste. Al ser un modelo de una sola clase y 640 px, prioriza precisión y velocidad de inferencia sobre flexibilidad generalista, lo que lo hace adecuado para despliegue en dispositivos con recursos limitados. Los resultados declarados por el autor son mAP@50 de 99,2 % y mAP@50-95 de 91,7 % en validación, con precisión del 95,5 % y recall del 97,5 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa, CNN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de 640 px) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` de Ultralytics; exportación a otros formatos vía Ultralytics) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa con backbone convolucional y cabeza de detección de cajas, en la variante "s" (small) de la familia YOLO26. Se inicializó desde pesos preentrenados en COCO y se ajustó específicamente para detección de una única clase en imágenes de 640 px durante hasta 100 épocas en una sola GPU. El entrenamiento se realizó en la plataforma EVREN.

Los datos de entrenamiento provienen del conjunto SCIBee (`berkimren/scibee-honeybee-entrance-yolo`, licencia CC BY 4.0, DOI 10.5281/zenodo.24749728): 1.879 imágenes de 640x480 tomadas a través de cristal con una cámara ESP32-S3-EYE en Eslovenia (abeja melífera carniola), con 3.027 cajas que incluyen abejas parcialmente visibles. Como el conjunto original no tiene partición, el autor aplicó una división por bloques según el orden de archivo para limitar la fuga entre fotogramas consecutivos: 70 % entrenamiento (1.315 imágenes), 15 % validación (282) y 15 % test (282). No se documenta el uso de técnicas de aumento de datos, RLHF/DPO ni otras innovaciones técnicas más allá del ajuste estándar de YOLO.

## Capacidades

- Detección de objetos de una sola clase: `bee` (abeja melífera) en imágenes de 640 px.
- Localización de abejas parcialmente visibles, según la composición del conjunto de anotación.
- Inferencia sobre imágenes capturadas a través de cristal con cámara ESP32-S3-EYE.
- Integración con el ecosistema Ultralytics (`ultralytics.YOLO`, `predict`, `show`).
- Exportación potencial a formatos de despliegue compatibles con Ultralytics (no documentada en la model card).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generalista, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Monitorización del tráfico de entrada en colmenas: el modelo detecta y cuenta abejas en el corredor de entrada a partir de imágenes de una cámara embebida, permitiendo estimar la actividad de la colmena en apicultura de precisión.
- Sistemas de conteo automático con ESP32-S3-EYE: al estar entrenado con imágenes de esa cámara concreta, es adecuado para desplegarse en el mismo tipo de dispositivo de bajo coste y alimentar contadores de flujo de abejas.
- Detección de abejas parcialmente visibles en el marco de la pizarra de vuelo: la inclusión de cajas de abejas parcialmente visibles en el entrenamiento permite detectar individuos cortados por el borde o solapados.
- Investigación en comportamiento de colonias: el modelo puede procesar secuencias de imágenes para estudiar patrones de actividad, con la cautela de la división por bloques para evitar fuga entre fotogramas.
- Integración en pipelines de visión embebida: al ser un YOLO26S de 640 px, puede exportarse a formatos optimizados y ejecutarse en placas con aceleración (no se documentan formatos concretos).
- Prototipado de sistemas de alerta temprana en colmenas: la detección de actividad en la entrada puede usarse como señal indirecta de salud o anomalías de la colonia, siempre con validación adicional.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 99,171 % (0,99171) |
| mAP@50-95 (box) | 91,691 % (0,91691) |
| Precision (clase `bee`) | 95,5 % |
| Recall (clase `bee`) | 97,5 % |
| AP@50 (clase `bee`) | 99,2 % |

Conjunto de evaluación: "Honeybee detection in a hive entrance corridor (SCIBee, 1 class)", dataset `berkimren/scibee-honeybee-entrance-yolo`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al ser un YOLO26S a 640 px, es un modelo pequeño y ligero, pero no se publican cifras concretas.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una sola GPU sin especificar el modelo.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño "s" y la resolución de 640 px, pero no se confirma en la información disponible.
- Opciones de despliegue: Ultralytics (`YOLO`), con exportación potencial a formatos compatibles (no documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, el propio autor lo describe como "baseline" YOLO26S; no se aportan resultados de YOLOv8, YOLO11 u otros detectores para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scibee-honeybee-entrance-yolo26s-640-v1 | no disponible | no disponible (entrada 640 px) | mAP@50 99,2 %, mAP@50-95 91,7 % (declarado) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó exclusivamente con abejas melíferas carniolas de Eslovenia capturadas a través de cristal con una cámara ESP32-S3-EYE; el rendimiento puede degradarse con otras subespecies, condiciones de iluminación, cámaras o escenarios distintos.
- Riesgo de alucinación: como detector de objetos, puede producir falsos positivos y falsos negativos; las métricas declaradas no están verificadas (`verified: false`).
- Limitaciones de contexto o idioma: no aplica componente lingüístico; la entrada está fijada a imágenes de 640 px y una única clase (`bee`).
- Restricciones de licencia: los pesos son AGPL-3.0 porque se produjeron con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Caveats para producción: el conjunto original no tenía partición y se dividió por bloques según el orden de archivo, lo que puede introducir fuga residual entre fotogramas consecutivos; los resultados de validación deben interpretarse con cautela. No se documentan formatos de exportación, latencias ni requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/scibee-honeybee-entrance-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/scibee-honeybee-entrance-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.24749728
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/kovan-girisi-koridorunda-bal-arisi-tespiti-sc-yolo26s
