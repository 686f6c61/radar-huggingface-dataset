# berkimren/cabbagerowseg-yolo26s-seg-640-v1

## Resumen

`cabbagerowseg-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, ajustado a 640 píxeles durante 100 épocas sobre el conjunto de datos CabbageRowSeg. Lo publica el usuario berkimren en Hugging Face y su tarea es detectar y segmentar plantas de col (cabbage) en imágenes de campo tomadas en filas de cultivo, con una evaluación estricta en la que las filas de validación y test nunca aparecen en entrenamiento.

El modelo parte de pesos preentrenados en COCO y se entrena en una única GPU. El conjunto CabbageRowSeg contiene 1.281 máscaras repartidas en tres filas (R1 entrenamiento con 344 imágenes, R2 validación con 295 y R3 test con 290), lo que permite medir la generalización a filas no vistas. Los resultados declarados por el autor son muy altos: mAP@50 de 0,990 en caja y máscara, y mAP@50-95 de 0,937 en caja y 0,938 en máscara.

Es relevante para aplicaciones de agricultura de precisión, monitorización de cultivos y conteo de plantas, aunque su alcance es limitado: un solo campo, un solo cultivo y una sola temporada. La licencia AGPL-3.0 impuesta por Ultralytics condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector-segmentador de una etapa, CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión; etiquetas en inglés: `cabbage`) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con Ultralytics |

## Arquitectura y entrenamiento

Se trata de un modelo YOLO26S-SEG de la familia Ultralytics, una arquitectura de detección y segmentación de instancias de una sola etapa con backbone convolucional y cabezas de caja y máscara. Se inicializa desde pesos preentrenados en COCO y se ajusta a resolución de 640 píxeles durante 100 épocas en una sola GPU. No se especifican en la información disponible detalles sobre el optimizador, la función de pérdida, el tamaño de lote ni si hubo aumento de datos.

El entrenamiento utiliza el conjunto CabbageRowSeg (CC BY 4.0, DOI 10.5281/zenodo.23828667), con una partición disjunta por filas: R1 (344 imágenes) para entrenamiento, R2 (295) para validación y R3 (290) para test, con 1.281 máscaras en total. La fila de validación no se ve durante el entrenamiento, lo que hace que las métricas reportadas sean una medida razonable de generalización a filas nuevas del mismo campo. El autor señala que las métricas de caja y máscara son casi idénticas porque cada planta es una mancha compacta.

## Capacidades

- Segmentación de instancias de plantas de col en imágenes de campo, con salida de caja y máscara por instancia.
- Detección y conteo de plantas individuales en filas de cultivo.
- Funciona a resolución de entrada de 640 píxeles, adecuada para imágenes de campo de tamaño moderado.
- Salida compatible con el ecosistema Ultralytics (`results[0].show()`, acceso a cajas, máscaras y clases).
- Una sola clase (`cabbage`), por lo que no distingue otras especies ni estados fenológicos.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de texto o audio; es exclusivamente un modelo de visión.

## Casos de uso

- Conteo de plantas por fila en campo: el modelo segmenta cada planta de col y permite contar instancias por imagen para estimar densidad de plantación y detectar huecos o fallos de nascencia.
- Monitorización de cultivos con drones o cámaras de tractor: al funcionar a 640 px y con arquitectura YOLO de una etapa, es adecuado para inferencia en tiempo casi real sobre secuencias de vídeo de campo.
- Estimación de cobertura foliar: las máscaras por instancia permiten calcular el área ocupada por el cultivo respecto al suelo en cada imagen.
- Seguimiento de crecimiento entre observaciones repetidas: el conjunto de datos procede de observaciones repetidas del mismo campo, por lo que el modelo sirve para comparar la evolución de las plantas a lo largo de la temporada.
- Integración en pipelines de agricultura de precisión: la salida estructurada (cajas, máscaras, confianza) puede alimentar sistemas de decisión sobre riego, abonado o tratamientos localizados.
- Prototipado y validación de modelos de segmentación agrícola: sirve como línea base reproducible (partición disjunta por filas) para comparar nuevos modelos o estrategias de aumento de datos en el mismo dominio.
- Análisis retrospectivo de imágenes históricas del campo: al estar entrenado sobre observaciones repetidas, puede aplicarse a archivos de imágenes del mismo entorno para reconstruir series temporales de ocupación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 99,0 % | 99,0 % |
| mAP@50-95 | 93,7 % | 93,8 % |
| Precision | 95,7 % | 95,7 % |
| Recall | 96,9 % | 96,9 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| cabbage | 98,5 % | 94,9 % | 96,8 % |

El model-index declara `box mAP@50 = 0,99008` y `box mAP@50-95 = 0,93727` sobre el conjunto CabbageRowSeg. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (variante S de YOLO26-SEG a 640 px), es previsible que quepa en GPUs de consumo, pero no se aporta cifra concreta.
- GPU recomendadas: no especificadas. El entrenamiento se realizó en 1 GPU, sin indicar el modelo.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de la variante S, aunque no se confirma en la información disponible.
- Opciones de despliegue: Ultralytics (carga directa de `best.pt`), exportación a formatos compatibles con Ultralytics (ONNX, TensorRT, etc.) no confirmada en la información disponible; también se menciona la plataforma EVREN para preparación y entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencia de categoría, podría compararse con otras variantes de la familia YOLO (YOLOv8-SEG, YOLO11-SEG) o con modelos de segmentación de cultivos, pero no hay datos de rendimiento de esos modelos en la información disponible para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cabbagerowseg-yolo26s-seg-640-v1 | no disponible | no aplica (visión) | mAP@50 0,990; mAP@50-95 0,937 | AGPL-3.0 | Hugging Face |
| Alternativas YOLO-SEG | no disponible | no aplica | no disponible | AGPL-3.0 (Ultralytics) | no disponible |
| Modelos de segmentación agrícola | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Entrenado con un solo campo, un solo cultivo (col) y una sola temporada; el propio autor recomienda revalidar en otras explotaciones antes de usarlo en producción.
- Una sola clase (`cabbage`): no detecta otras especies, malas hierbas ni estados de la planta.
- Riesgo de sobreajuste al dominio visual del campo de origen (iluminación, suelo, ángulo de cámara, variedad de col).
- Las métricas son muy altas y no están verificadas por terceros; conviene reproducirlas antes de confiar en ellas.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO26; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del conjunto (Nguyen et al., 2026) si se usa el modelo.
- No se especifican requisitos de hardware, latencias ni opciones de cuantización, lo que dificulta planificar el despliegue.
- Al ser un modelo de visión, no tiene capacidades de texto, tool calling ni razonamiento; cualquier flujo que requiera esas funciones debe combinarse con otro modelo.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/cabbagerowseg-yolo26s-seg-640-v1
- Dataset (DOI): https://doi.org/10.5281/zenodo.23828667
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/cabbagerowseg-yolo26s-seg-640-v1
