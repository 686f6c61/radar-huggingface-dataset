# berkimren/fish-ras-yolo26s-640-v1

## Resumen

`fish-ras-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para detectar peces en tanques de sistemas de acuicultura de recirculacion (RAS). El modelo parte de pesos preentrenados en COCO y se ha ajustado a 640 px durante hasta 100 epocas en una unica GPU sobre el dataset `berkimren/fish-ras-yolo`.

Se trata de un baseline experimental, no de un detector listo para produccion: el propio autor advierte que las metricas son bajas. El rendimiento global es de 26,8 % de mAP@50 y 13,6 % de mAP@50-95, aunque la clase `fish` alcanza un 80,3 % de AP@50. Las clases `sinif_1` y `sinif_2` no obtienen detecciones validas (0,0 %), lo que sugiere un dataset desbalanceado o clases sin anotaciones utiles en el split de validacion.

Su relevancia es limitada fuera del ambito de la acuicultura, pero resulta util como punto de partida reproducible para experimentos de vision por computador en entornos RAS y como ejemplo de flujo de entrenamiento con Ultralytics y pesos publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con Ultralytics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa disenado para inferencia rapida en imagen. Se inicializo desde pesos preentrenados en COCO y se ajusto a una resolucion de entrada de 640 px durante un maximo de 100 epocas, todo ello en una sola GPU.

El entrenamiento se realizo en la plataforma EVREN sobre el dataset `berkimren/fish-ras-yolo`, publicado originalmente en Zenodo con DOI 10.5281/zenodo.21844451 bajo licencia CC BY 4.0. La model card no detalla el numero de tokens (no aplica), la composicion exacta del dataset ni el split empleado, y tampoco menciona tecnicas de aumento de datos, regularizacion o ajuste fino adicional. No se indica el uso de RLHF, DPO ni innovaciones tecnicas especificas mas alla del propio pipeline estandar de Ultralytics.

## Capacidades

- Deteccion de objetos en imagenes a 640 px, con salida de cajas delimitadoras y clases.
- Deteccion especifica de peces en tanques RAS: la clase `fish` alcanza 80,3 % de AP@50, 76,4 % de precision y 72,1 % de recall.
- Clases adicionales `sinif_1` y `sinif_2` presentes en el dataset, aunque sin detecciones validas en validacion (0,0 %).
- Inferencia mediante la libreria Ultralytics (`YOLO(...).predict(...)`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision multimodal, audio ni modo de pensamiento.

## Casos de uso

- Monitorizacion de biomasa en tanques RAS: el modelo puede procesar fotogramas o imagenes fijas de camaras instaladas en tanques para estimar la presencia y posicion de peces, aprovechando el 80,3 % de AP@50 de la clase `fish`.
- Conteo aproximado de peces en imagenes controladas: en escenas con densidad moderada y buena iluminacion, la deteccion de la clase `fish` permite contar individuos como paso previo a estimaciones de densidad.
- Base para ajuste fino adicional: al estar entrenado sobre COCO y disponible en formato Ultralytics, sirve como punto de partida para reentrenar con mas datos o epocas en el mismo dominio acuicola.
- Prototipado de pipelines de vision en acuicultura: integrable en scripts de Python con `ultralytics` para validar rapidamente si la deteccion de peces es viable antes de invertir en un detector mas robusto.
- Analisis de comportamiento en tanques experimentales: combinando las cajas detectadas con seguimiento (tracking) posterior, puede alimentar estudios de movimiento o distribucion espacial en condiciones controladas.
- Benchmark interno de referencia: util como baseline documentado (mAP@50 = 26,8 %) frente al que comparar futuras versiones del mismo detector en el dataset `fish-ras-yolo`.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,26767 (26,8 %) |
| mAP@50-95 (box) | 0,13649 (13,6 %) |
| Precision | 25,5 % |
| Recall | 24,1 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| fish | 80,3 % | 76,4 % | 72,1 % |
| sinif_1 | 0,0 % | 0,0 % | 0,0 % |
| sinif_2 | 0,0 % | 0,0 % | 0,0 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano del modelo (variante S de YOLO26) y la resolucion de 640 px, es esperable que quepa en GPUs consumer, aunque no se aportan cifras oficiales.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una unica GPU sin especificar el modelo.
- Compatibilidad con GPU consumer: no confirmada explicitamente, pero el formato Ultralytics y el tamano reducido del checkpoint (`best.pt`) sugieren viabilidad en GPUs de gama media.
- Opciones de despliegue: Ultralytics (Python), con posibilidad de exportar a otros formatos soportados por la libreria (no documentado en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el modelo pertenece a la familia YOLO26 de Ultralytics, pero no se aportan datos de rendimiento de otras variantes (n, m, l, x) ni de detectores alternativos en el mismo dataset.

## Limitaciones y advertencias

- Rendimiento global bajo: mAP@50 de 26,8 % y mAP@50-95 de 13,6 %; el autor lo califica explicitamente como baseline, no como detector terminado.
- Clases `sinif_1` y `sinif_2` sin detecciones validas (0,0 %), lo que indica posible desbalanceo o ausencia de ejemplos utiles en validacion.
- Precision y recall globales (25,5 % y 24,1 %) son insuficientes para aplicaciones de produccion sin ajuste adicional.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Fred, Krogh y Pastell, 2026).
- No se documentan sesgos, dominios de aplicacion fuera de RAS, ni comportamiento en condiciones de iluminacion o densidad distintas a las del dataset.
- No hay informacion sobre cuantizacion, latencia ni requisitos de hardware, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/fish-ras-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/fish-ras-yolo
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.21844451
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/kapali-devre-akuakulturde-balik-tespiti-yolo26s
