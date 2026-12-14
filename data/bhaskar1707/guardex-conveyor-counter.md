# bhaskar1707/guardex-conveyor-counter

## Resumen

Guardex Conveyor Counter es un proyecto de visión artificial publicado en Hugging Face por el usuario bhaskar1707 (bajo la marca Guardex) que implementa un contador de paquetes en tiempo real sobre una cinta transportadora. No se trata de un modelo de lenguaje, sino de un pipeline de detección y seguimiento de objetos que combina un detector YOLO26n (fine-tuned sobre un dataset de cajas de cartón) y un detector de vocabulario abierto YOLOE-26n, junto con el tracker ByteTrack para asignar identidades persistentes a cada paquete.

El sistema estima tres magnitudes a partir del vídeo: el número de paquetes que cruzan una línea de conteo, la velocidad de cada paquete y la velocidad de la cinta (mediante flujo óptico sobre una franja vacía). Para convertir píxeles a centímetros se aplica una transformación de perspectiva calibrada con cuatro puntos marcados manualmente sobre la cinta, asumiendo un tamaño de 120 × 60 cm.

El interés del proyecto es fundamentalmente práctico y educativo: demuestra cómo montar un contador industrial de bajo coste con modelos nano sobre hardware de gama media (se reportan 13,9 FPS en una GPU T4 de Colab). Es relevante como referencia para prototipos de edge AI en logística, aunque sus propias limitaciones declaradas (calibración asumida, conteo imperfecto, falta de pruebas con cinta parada o luz cambiante) lo sitúan lejos de un despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de detección de objetos: YOLO26n (fine-tuned) y YOLOE-26n (vocabulario abierto) + ByteTrack para tracking + flujo óptico para velocidad de cinta |
| Parametros totales | no disponible (variantes nano de la familia YOLO; el autor no publica el recuento) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo usa prompts de texto en inglés, p. ej. "parcel") |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (PyTorch, formato Ultralytics) |

## Arquitectura y entrenamiento

El componente entrenado es un YOLO26n ajustado por el autor sobre el dataset público "Box detection" de Ana Baltaretu (Roboflow, CC BY 4.0), compuesto por imágenes de cajas de cartón. El entrenamiento se realizó en Google Colab. El detector se emplea junto a ByteTrack, que asigna un ID a cada paquete y permite seguirlo entre fotogramas; el conteo se dispara cuando el centro del objeto cruza una línea definida. La velocidad por paquete se deriva del desplazamiento en píxeles convertido a centímetros por la homografía de calibración, y la velocidad de la cinta se estima con flujo óptico sobre una franja vacía de la propia cinta.

El autor reporta que el modelo fine-tuned funcionó mal sobre el vídeo de demostración (cajas grandes y erróneas por domain shift entre el dataset de entrenamiento y el metraje real), por lo que la demo utiliza YOLOE-26n, un modelo preentrenado de vocabulario abierto que localiza objetos a partir de prompts de texto como "parcel". No se documentan detalles de hiperparámetros, número de épocas, aumentos de datos ni composición exacta del dataset más allá de su origen.

## Capacidades

- Detección de objetos en vídeo en tiempo real (paquetes/cajas sobre cinta transportadora).
- Seguimiento multiobjeto con identidad persistente mediante ByteTrack.
- Conteo por cruce de línea de conteo.
- Estimación de velocidad por paquete a partir de desplazamiento temporal y calibración de perspectiva.
- Estimación de velocidad de la cinta mediante flujo óptico.
- Detección de estado de la cinta (en marcha o parada) según la model card, aunque el autor reconoce no haberla probado adecuadamente con cinta detenida.
- Detección de vocabulario abierto con YOLOE-26n mediante prompts de texto.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de los LLM.

## Casos de uso

- Prototipo de conteo de paquetes en logística: el pipeline detecta cada paquete, le asigna un ID con ByteTrack y lo cuenta al cruzar una línea, lo que permite validar la idea de un contador automático de bajo coste antes de invertir en soluciones industriales.
- Monitorización de velocidad de cinta en una línea de clasificación: el flujo óptico sobre una franja vacía proporciona una estimación continua de la velocidad, útil para detectar paradas o ralentizaciones no planificadas.
- Estimación de throughput por paquete: combinando el conteo y la velocidad por paquete se puede calcular el ritmo de circulación y detectar cuellos de botella en la línea.
- Base para un sistema de alertas de cinta parada: el estado de la cinta (en marcha/parada) puede alimentar reglas de negocio o notificaciones, aunque requiere validación previa con metraje real.
- Proyecto educativo o de investigación en edge AI: sirve como ejemplo reproducible de integración de detector nano, tracker y calibración por homografía en un único pipeline ejecutable en una GPU T4.
- Punto de partida para reentrenamiento con datos de fábrica: el autor propone etiquetar fotogramas de la cámara real y reentrenar el YOLO26n para eliminar el domain shift observado en la demo.
- Demostración de detección de vocabulario abierto en entornos industriales: YOLOE-26n permite localizar objetos descritos por texto sin entrenamiento específico, útil para prototipado rápido en nuevas líneas.

## Benchmarks y rendimiento

Resultados de validación reportados por el autor sobre el dataset de cajas de cartón (no sobre el vídeo de demo):

| Metrica | Valor |
|---|---|
| Precision | 0,960 |
| Recall | 0,978 |
| mAP50 | 0,996 |
| mAP50-95 | 0,855 |

Rendimiento de la demo:

| Metrica | Valor |
|---|---|
| FPS en Colab T4 | 13,9 |
| Conteo del sistema | 9 paquetes |
| Conteo manual | no medido |
| Velocidad mediana de cinta | 24,3 cm/s (estimación) |

El autor advierte explícitamente que las métricas de validación describen solo el dataset y no el vídeo de demostración, donde el modelo fine-tuned falló y se sustituyó por YOLOE-26n. No se han publicado comparaciones con otros sistemas de conteo en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño del repositorio (0,1 GB) y el uso de variantes nano de YOLO, la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor valida en una NVIDIA T4 (Colab); cualquier GPU consumer reciente (RTX 3060 en adelante) debería ser suficiente para las variantes nano.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM para las variantes nano en FP16.
- Opciones de despliegue: Ultralytics (Python), exportación a TensorRT/ONNX para edge, y ejecución en CPU para prototipos de baja tasa de fotogramas.
- Latencia y throughput: 13,9 FPS en T4 según el autor; no se reportan latencias por fotograma ni throughput en otros hardwares.
- Hardware edge: el autor menciona como trabajo futuro ejecutarlo en un dispositivo edge real, por lo que no hay mediciones publicadas en ese escenario.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Guardex Conveyor Counter (bhaskar1707) | Pipeline YOLO26n/YOLOE-26n + ByteTrack | no disponible (nano) | no aplica | mAP50-95 0,855 en dataset de cajas; 13,9 FPS en T4 | AGPL-3.0 | Hugging Face |
| YOLOv8n / YOLO11n (Ultralytics) | Detector de objetos nano | no disponible | no aplica | Métricas COCO públicas de Ultralytics | AGPL-3.0 | Hugging Face / GitHub |
| YOLOE (Ultralytics) | Detector de vocabulario abierto | no disponible | no aplica | Métricas públicas de Ultralytics | AGPL-3.0 | Hugging Face / GitHub |
| ByteTrack (referencia de tracking) | Tracker multiobjeto | no aplica | no aplica | Métricas MOT públicas | MIT (repositorio original) | GitHub |

La comparativa es aproximada: el proyecto de Guardex no es un modelo único sino una integración, y no se han publicado benchmarks frente a estos sistemas en la información disponible.

## Limitaciones y advertencias

- El tamaño real de la cinta no se conoce: se asumió 120 × 60 cm, por lo que todas las velocidades son estimaciones no validadas.
- El conteo puede ser incorrecto: se pierden paquetes cuando la detección es débil.
- El modelo fine-tuned mostró un domain shift severo sobre el vídeo de demo (cajas grandes y erróneas), lo que obligó a usar YOLOE-26n en su lugar.
- No se probaron escenarios de cinta parada, cinta lenta, paquetes en contacto ni cambios de iluminación.
- Los puntos de calibración son específicos de la vista de cámara de la demo; cualquier cambio de encuadre invalida la homografía.
- La demo usa metraje de stock (Pexels) y no una cinta real propia.
- Licencia AGPL-3.0: el uso comercial en productos cerrados requiere una licencia alternativa de Ultralytics.
- El autor reconoce el uso de herramientas de IA en la construcción del proyecto.
- No hay información sobre sesgos, alucinación (no aplica a un detector) ni rendimiento multilingüe; el prompt de texto está en inglés.
- El repositorio es un proyecto personal con 0 likes y 103 descargas; no hay garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhaskar1707/guardex-conveyor-counter
- Vídeo de demo: https://huggingface.co/bhaskar1707/guardex-conveyor-counter/resolve/main/demo/annotated.mp4
- Metraje de demo (Pexels, Erkan Avanoglu): https://www.pexels.com/video/packages-moving-on-a-conveyor-belt-5903898/
- Dataset de entrenamiento (Roboflow, Ana Baltaretu): https://universe.roboflow.com/ana-baltaretu/box-detection-xciah
- Ultralytics (YOLO, YOLOE, ByteTrack): https://github.com/ultralytics/ultralytics
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
