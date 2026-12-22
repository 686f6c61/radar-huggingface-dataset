# marconilabmak/hash24-brain-swin-base

## Resumen

HASH24 · brain · swin-base es un clasificador de imágenes de ultrasonido obstétrico desarrollado por el laboratorio Marconi (marconilabmak) dentro del proyecto HASH. Su tarea concreta es clasificar planos subcerebrales fetales en tres categorías: trans-talámico, trans-cerebeloso y trans-ventricular, trabajando únicamente sobre imágenes de cerebro fetal. El modelo parte del checkpoint preentrenado `microsoft/swin-base-patch4-window7-224` y se ha ajustado (fine-tuning) sobre el split de entrenamiento del dataset HASH Kisenyi 2024, recogido en el Kisenyi Health Centre IV de Kampala (Uganda) en julio de 2024 con ecógrafos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2.

Se trata de un modelo de visión por computador de tipo Swin Transformer con 86,8 millones de parámetros, pensado para investigación en IA aplicada a ecografía point-of-care en entornos de recursos limitados. Su relevancia radica en que evalúa explícitamente la generalización a datasets externos nunca vistos durante entrenamiento o selección, algo poco habitual en modelos médicos de nicho, y publica intervalos de confianza del 95 % obtenidos mediante bootstrap a nivel de paciente. No es un dispositivo médico ni está validado prospectivamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Swin Transformer (base, patch 4, ventana 7, resolución 224) |
| Parámetros totales | 86.803.923 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imagen, entrada 224×224) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | marconi-lab-restricted (etiqueta `other` en el Hub) |
| Formato de pesos | safetensors (librería transformers) |
| Pipeline | image-classification |
| Modelo base | microsoft/swin-base-patch4-window7-224 |
| Dataset de entrenamiento | marconilabmak/hash-kisenyi-2024-ultrasound-planes |
| Tamaño del repositorio | 0,3 GB |
| Clases de salida | trans-thalamic, trans-cerebellum, trans-ventricular |

## Arquitectura y entrenamiento

El modelo es un Swin Transformer base con patch de 4×4 y ventana de atención de 7×7 a resolución 224×224, inicializado desde el checkpoint de Microsoft preentrenado en ImageNet. La cabeza de clasificación se sustituye por una de tres clases correspondientes a los planos subcerebrales fetales. El ajuste se realizó con AdamW (lr 5e-05, weight decay 0,05, schedule coseno, warmup 0,1), batch efectivo de 32 (16 × acumulación de gradiente 2), pérdida de entropía cruzada con pesos inversos a la frecuencia de clase, y augmentation consistente en rotación ±10°, random resized crop (escala 0,85–1), flip horizontal y variación de brillo/contraste ±15 %. Se entrenó durante 30 épocas con parada temprana (paciencia 8 sobre macro-F1 de validación) y semilla 42, sobre una NVIDIA L4.

Los datos de entrenamiento provienen del split de entrenamiento del dataset HASH Kisenyi 2024, con 259 imágenes de entrenamiento y 85 de validación repartidas en tres clases (trans-thalamic: 113/32; trans-cerebellum: 48/17; trans-ventricular: 98/36). Los splits son a nivel de paciente y están estratificados por dispositivo, evitando fuga de datos entre particiones. La selección del modelo se hizo exclusivamente con el split de validación de 2024. El preprocesado es parte integral del pipeline: recorte al contenido no negro (píxel > 10), conversión a escala de grises replicada en tres canales, padding cuadrado, redimensionado bilineal a 224×224 y normalización con media [0,485, 0,456, 0,406] y desviación [0,229, 0,224, 0,225]. El repositorio incluye `hash_preprocessing.py` y `preprocessing.json` para reproducir exactamente este pipeline en inferencia.

## Capacidades

- Clasificación de imágenes de ultrasonido obstétrico en tres planos subcerebrales fetales (trans-talámico, trans-cerebeloso, trans-ventricular).
- Salida de probabilidades por clase mediante softmax sobre los logits del modelo.
- Procesamiento de fotogramas 2-D en modo B de ecografía obstétrica.
- Inferencia reproducible gracias a los scripts de preprocesado incluidos en el repositorio.
- Evaluación con intervalos de confianza del 95 % (bootstrap a nivel de paciente, 1.000 remuestreos) en el conjunto interno y en dos conjuntos externos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso

- Investigación en IA para ecografía point-of-care: el modelo sirve como línea base reproducible para comparar clasificadores de planos fetales en el benchmark HASH, con métricas y particiones públicas.
- Selección automática de fotogramas en estudios de ecografía obstétrica: al clasificar cada fotograma en uno de los tres planos, permite filtrar y organizar automáticamente capturas de un estudio para revisión posterior por un especialista.
- Control de calidad de adquisición en formación de ecografistas: el modelo puede señalar si un fotograma corresponde al plano esperado, ayudando a documentar la calidad de la adquisición en entornos de recursos limitados.
- Evaluación de generalización entre dispositivos y centros: al haberse entrenado con datos de tres ecógrafos concretos y evaluado en datasets externos, es útil para estudiar la degradación del rendimiento al cambiar de dispositivo o de población.
- Análisis retrospectivo de cohortes: integrado en pipelines de procesado por lotes, permite etiquetar grandes volúmenes de fotogramas almacenados y construir series temporales o estudios epidemiológicos.
- Docencia e investigación en procesamiento de imagen médica: el repositorio incluye scripts de preprocesado, matrices de confusión, curvas ROC y diagramas de fiabilidad, lo que lo convierte en un caso de estudio completo para cursos de ML aplicado a salud.
- Prototipado de asistentes de triaje en investigación: siempre con un experto humano en el bucle, puede priorizar fotogramas para revisión en estudios de investigación sobre flujos de trabajo en salud materna.

## Benchmarks y rendimiento

Resultados principales (estimaciones puntuales con IC del 95 % por bootstrap a nivel de paciente):

| Conjunto | Ámbito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| internal | interno | native | 105 | 0,695 (0,600–0,785) | 0,688 (0,588–0,790) | 0,687 (0,584–0,786) | 0,688 (0,588–0,790) | 0,839 (0,789–0,887) | 0,805 (0,741–0,875) | 0,521 (0,369–0,664) |
| hash_2025 | primario | native | 31 | 0,645 (0,452–0,800) | 0,696 (0,556–0,829) | 0,642 (0,415–0,793) | 0,696 (0,556–0,829) | 0,843 (0,763–0,910) | 0,815 (0,660–0,942) | 0,472 (0,236–0,678) |
| fetal_planes_db | primario | native | 595 | 0,531 (0,490–0,571) | 0,503 (0,457–0,548) | 0,483 (0,435–0,527) | 0,503 (0,457–0,548) | 0,733 (0,709–0,756) | 0,680 (0,648–0,711) | 0,222 (0,154–0,288) |

Resultados secundarios (datasets externos completos, todos los splits):

| Conjunto | Ámbito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| hash_2025 | secundario | native | 166 | 0,602 (0,531–0,677) | 0,609 (0,537–0,681) | 0,604 (0,525–0,678) | 0,609 (0,537–0,681) | 0,802 (0,768–0,838) | 0,802 (0,746–0,857) | 0,400 (0,294–0,510) |
| fetal_planes_db | secundario | native | 2893 | 0,573 (0,554–0,590) | 0,527 (0,506–0,545) | 0,516 (0,494–0,536) | 0,527 (0,506–0,545) | 0,750 (0,739–0,761) | 0,712 (0,696–0,727) | 0,274 (0,241–0,302) |

Mejor resultado en validación (HASH 2024): accuracy 0,718, balanced accuracy 0,727, macro-F1 0,713. Las métricas por clase, matrices de confusión, curvas ROC y diagramas de fiabilidad están en el directorio `eval/` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 solo para pesos (86,8 M de parámetros), más overhead de activaciones y batch; en la práctica, menos de 1 GB para inferencia con batch pequeño en GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA L4. Para inferencia, RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas pero válidas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, incluidas GTX 1650 o superiores, y también en CPU.
- Opciones de despliegue: transformers (`AutoModelForImageClassification`), TorchServe, ONNX Runtime, Triton Inference Server; al ser un modelo de visión de 86 M de parámetros, también es viable exportarlo a ONNX o TensorRT.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HASH24 brain swin-base | 86,8 M | 224×224 | Clasificación de 3 planos subcerebrales fetales | marconi-lab-restricted | Hugging Face |
| microsoft/swin-base-patch4-window7-224 | ~88 M | 224×224 | Clasificación ImageNet genérica | MIT (según el checkpoint original) | Hugging Face |
| Modelos de clasificación de planos fetales en literatura (p. ej. enfoques CNN tipo ResNet o VGG) | no disponible | 224×224 o similar | Clasificación de planos fetales (a menudo más clases) | variable | no disponible |

No se dispone de una comparativa directa publicada con otros modelos de la misma tarea en la información proporcionada; el modelo base Swin se incluye como referencia arquitectónica.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el modelo no es un dispositivo médico, no ha sido validado prospectivamente y no debe usarse para decisiones clínicas.
- Rendimiento limitado en datos externos: la accuracy cae del 0,695 en el test interno al 0,531 en fetal_planes_db (n=595) y el kappa baja a 0,222, lo que indica una generalización pobre fuera de la distribución de entrenamiento.
- Sesgo por dispositivo y centro: el entrenamiento se hizo con tres ecógrafos concretos en un único centro (Kisenyi Health Centre IV, Kampala), por lo que el rendimiento puede degradarse con otros dispositivos, operadores o poblaciones.
- Clases desbalanceadas: trans-cerebellum tiene solo 48 imágenes de entrenamiento frente a 113 de trans-thalamic, lo que puede afectar la sensibilidad por clase.
- Sin validación fuera de ámbitos similares: el modelo está fuera de alcance para diagnóstico, para uso sin experto humano en el bucle y para tipos de imagen o sitios distintos a los datos de entrenamiento.
- Licencia restrictiva: `marconi-lab-restricted` (etiqueta `other` en el Hub); no se especifican en la información disponible los términos exactos de uso comercial, por lo que debe consultarse la licencia antes de cualquier uso en producción.
- Riesgo de alucinación/clasificación errónea: como todo clasificador, puede asignar planos incorrectos con alta confianza; los diagramas de fiabilidad del repositorio deben revisarse antes de confiar en las probabilidades.
- Idiomas: no aplica, es un modelo de imagen sin componente textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-brain-swin-base
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Modelo base: https://huggingface.co/microsoft/swin-base-patch4-window7-224
- Repositorio del modelo (scripts de preprocesado y evaluación): https://huggingface.co/marconilabmak/hash24-brain-swin-base/tree/main
