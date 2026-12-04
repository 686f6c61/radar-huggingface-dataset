# GonzaloPlaaza/OCULAR-Net

## Resumen

OCULAR-Net es un modelo de segmentación semántica de imágenes de fondo de ojo en color (retinografía) desarrollado por GonzaloPlaaza dentro del proyecto OCULAR (*Open-source Collection of Unified Large-scale Artery-vein Retinae*). Su tarea es segmentar de forma simultánea arterias retinianas, venas y cruces arteriovenosos, produciendo una salida de cuatro clases (fondo, arteria, vena, cruce). Se trata del modelo de referencia de una colección armonizada de conjuntos de datos públicos de arterias y venas retinianas.

El modelo emplea una arquitectura U-Net con codificador RepVGG-B3, cuenta con 104,9 millones de parámetros y trabaja sobre imágenes RGB recortadas al campo de visión retiniano y redimensionadas a 1024×1024 píxeles. Su relevancia radica en que está entrenado para preservar estructuras vasculares críticas donde se calculan biomarcadores clínicos (bifurcaciones, cruces y arcadas vasculares principales), yendo más allá de las métricas basadas únicamente en solapamiento o en línea central.

La ficha se basa exclusivamente en la model card y los metadatos publicados en Hugging Face. No hay información sobre resultados de benchmarks, idiomas ni paper publicado en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con decodificador y codificador RepVGG-B3 (`base_unet_repvgg_b3`) |
| Parametros totales | 104,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 1024×1024 px) |
| Tipos de cuantizacion | no disponible (pesos en fp32; el entrenamiento usó fp16) |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` plano (`OCULAR-Net.pth`, 420 MB) |

## Arquitectura y entrenamiento

OCULAR-Net es una red convolucional de segmentación con estructura U-Net y codificador RepVGG-B3. La entrada es una imagen RGB de fondo de ojo recortada al campo de visión, redimensionada a 1024×1024, escalada a [0, 1] y normalizada con media y desviación típica de ImageNet. La salida son logits de cuatro clases: fondo, arteria, vena y cruce.

El entrenamiento utilizó los 14 conjuntos de datos en distribución de OCULAR, con un total de 1.097 imágenes: AVRDB, DRIVE, ENRICH, FIVES-AV, Fundus-AVSeg, GAVE, GRAPE, HRF, INSPIRE, LES-AV, Leuven-Haifa, MAGREBHIA, MESSIDOR-AV y PAPILA. Se trata de un único modelo entrenado sobre todos ellos; los conjuntos de test en distribución (DualModal, UNAF) y fuera de distribución (AV-WIDE, IOSTAR-AV, MBRSET, RAVIR, TREND-AV) no se usaron en entrenamiento. La función de pérdida combina entropía cruzada y Dice, más una pérdida de conectividad (CF) y pérdidas auxiliares sobre regiones de unión (bifurcaciones y cruces, peso 1,0) y sobre las arcadas vasculares principales (peso 1,25). La optimización usó NAdam con tasa de aprendizaje 1e-4, reinicios cosenos cada 5 épocas, tamaño de lote 4, 30 épocas y precisión mixta fp16.

## Capacidades

- Segmentación semántica de cuatro clases en retinografía en color: fondo, arteria, vena y cruce arteriovenoso.
- Diferenciación explícita entre arterias y venas, no solo segmentación binaria de vasos.
- Detección de cruces arteriovenosos como clase propia, con pérdidas auxiliares dedicadas a uniones y arcadas vasculares.
- Aumento de test (test-time augmentation) mediante promedio sobre 4 copias volteadas de cada imagen en el script de inferencia.
- Salida de probabilidades por clase en formato `.npy` mediante la opción `--save_probs`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Cálculo de biomarcadores de calibre vascular: el modelo permite medir el grosor de arterias y venas por separado, base para índices como el cociente arteriovenoso (AVR) empleado en investigación cardiovascular y de retinopatía.
- Análisis de tortuosidad vascular: la separación arterial y venosa permite calcular métricas de tortuosidad por tipo de vaso, útiles en estudios de retinopatía diabética e hipertensiva.
- Geometría de bifurcaciones y cruces: la clase de cruce y las pérdidas auxiliares sobre uniones facilitan el análisis de cruces arteriovenosos, estructuras asociadas a signos clínicos como el signo de cruce.
- Investigación en arcadas vasculares: el modelo preserva las arcadas principales, lo que permite estudios de la arquitectura vascular macular y periférica.
- Construcción de pipelines de investigación reproducibles: al ser un `state_dict` estándar de PyTorch con licencia MIT, se integra en flujos de experimentación con normalización ImageNet y entrada 1024×1024.
- Comparación entre conjuntos de datos: al ser el modelo de referencia de OCULAR, sirve para evaluar la transferibilidad entre dominios (en distribución frente a fuera de distribución) en estudios de segmentación retiniana.
- Docencia y prototipado: la variante OCULAR-Net-nano (7,3 M de parámetros, ensemble de 5 pliegues) permite experimentar con menos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona resultados fuera de distribución en el paper, pero el paper aún no está enlazado (marcado como TODO) y no se incluyen cifras de Dice, sensibilidad ni especificidad para arterias, venas o cruces.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 420 MB en fp32; con activaciones para entrada 1024×1024 y lotes pequeños, se estima un uso de varios GB, aunque no se dispone de cifra oficial.
- GPU recomendadas: no disponible de forma oficial; por el tamaño (104,9 M de parámetros) y la resolución de entrada, una GPU con al menos 8-12 GB de VRAM es un punto de partida razonable para inferencia en lote pequeño.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no hay confirmación del autor.
- Opciones de despliegue: el repositorio OCULAR proporciona `inference.py` con soporte para `--device cuda`; también es posible cargar el modelo desde Python con `get_model` del repositorio y `hf_hub_download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCULAR-Net | 104,9 M | Segmentación arteria/vena/cruce en fondo de ojo | 1024×1024 px | MIT | Hugging Face + GitHub |
| OCULAR-Net-nano | 7,3 M por modelo (ensemble de 5 pliegues) | Igual que OCULAR-Net | 1024×1024 px (presumible) | MIT (presumible) | Hugging Face |
| Otros modelos de segmentación vascular retiniana | no disponible | Segmentación de vasos (a menudo binaria) | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento (Dice, etc.) entre OCULAR-Net y alternativas, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación: no es un dispositivo médico y no ha sido validado para diagnóstico clínico.
- Las imágenes deben recortarse al campo de visión retiniano antes de la inferencia; el modelo se desarrolló con retinografías en color de 30-50°.
- El rendimiento cae en imágenes distintas a las de entrenamiento, como retinografías de campo ultra-amplio u otras cámaras (resultados fuera de distribución en el paper, aún no enlazado).
- Los cruces son una clase pequeña y difícil; su Dice es notablemente inferior al de arterias y venas.
- No se documentan sesgos demográficos ni de otro tipo, pero al entrenarse con 1.097 imágenes de 14 conjuntos públicos, la representatividad poblacional es limitada.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de falsos positivos o negativos en la segmentación vascular, especialmente en cruces y vasos finos.
- Licencia MIT: permite uso comercial, pero la advertencia de "no dispositivo médico" debe respetarse en cualquier despliegue clínico.
- El paper y la cita BibTeX están pendientes de publicación (marcados como TODO en la model card).

## Enlaces

- Hugging Face: https://huggingface.co/GonzaloPlaaza/OCULAR-Net
- Variante nano: https://huggingface.co/GonzaloPlaaza/OCULAR-Net-nano
- Código: https://github.com/GonzaloPlaaza/OCULAR
- Paper: no disponible (TODO en la model card)
- Demo: no disponible
