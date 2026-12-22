# marconilabmak/hash24-brain-swin-tiny

## Resumen

HASH24 · brain · swin-tiny es un modelo de clasificación de imágenes por ultrasonido obstétrico, desarrollado por marconilabmak en el marco del proyecto HASH (benchmarking de IA para ecografía en punto de atención). Se trata de un fine-tuning de `microsoft/swin-tiny-patch4-window7-224` (arquitectura Swin Transformer jerárquica) especializado en clasificar subplanos cerebrales fetales en tres categorías: trans-thalamic, trans-cerebellum y trans-ventricular, a partir de fotogramas 2-D en modo B.

El modelo se entrenó sobre el split de entrenamiento del dataset `marconilabmak/hash-kisenyi-2024-ultrasound-planes`, recogido en el Kisenyi Health Centre IV (Kampala, Uganda) en julio de 2024 con equipos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2. La selección se hizo exclusivamente con el split de validación de 2024, y la evaluación final se realizó sobre el split de test interno y sobre datasets externos nunca vistos durante entrenamiento o selección.

Su relevancia radica en que es un modelo pequeño (27,5 M de parámetros, repo de 0,1 GB) orientado a investigación en salud materna con recursos limitados, con evaluación externa documentada y avisos explícitos de uso exclusivamente investigador. No es un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (swin-tiny-patch4-window7-224) |
| Parametros totales | 27.550.473 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, 224×224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin salida de texto) |
| Licencia | marconi-lab-restricted (etiqueta `other` en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es Swin Transformer tiny con patch size 4 y ventana de atención de 7, preentrenado por Microsoft y adaptado a clasificación de 3 clases. La entrada es un fotograma de ultrasonido 2-D en modo B, convertido a escala de grises y replicado en 3 canales, recortado al contenido no negro (píxel > 10), rellenado a cuadrado con negro y redimensionado a 224×224 con interpolación bilineal. La normalización usa media [0.485, 0.456, 0.406] y desviación estándar [0.229, 0.224, 0.225]. El repositorio incluye `hash_preprocessing.py` y `preprocessing.json` para reproducir exactamente el pipeline.

El entrenamiento empleó AdamW con learning rate 5e-05, weight decay 0.05, schedule coseno con warmup 0.1, batch size 32, early stopping con paciencia 8 sobre macro-F1 de validación y pérdida de entropía cruzada con pesos inversos a la frecuencia de clase. Se aplicó aumento de datos con rotación ±10 grados, random resized crop (escala 0,85–1), flip horizontal y variación de brillo/contraste ±15%. Se ejecutaron 17 épocas sobre una NVIDIA L4 con semilla 42. Los splits son a nivel de paciente y estratificados por dispositivo. El conjunto de entrenamiento contiene 113 imágenes trans-thalamic, 48 trans-cerebellum y 98 trans-ventricular; validación con 32, 17 y 36 imágenes respectivamente.

## Capacidades

- Clasificación de subplanos cerebrales fetales en tres clases: trans-thalamic, trans-cerebellum y trans-ventricular.
- Salida de probabilidades por clase (softmax sobre 3 logits), apta para umbralización o análisis de incertidumbre.
- Procesamiento de fotogramas 2-D en modo B de ecografía obstétrica, con preprocesado específico incluido en el repo.
- Inferencia directa con `transformers` mediante `AutoModelForImageClassification`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso

- Investigación en benchmark de IA para ecografía en punto de atención: el modelo sirve como referencia (baseline) reproducible dentro del proyecto HASH para comparar métodos de clasificación de planos fetales.
- Clasificación automática de fotogramas en estudios retrospectivos: permite etiquetar automáticamente conjuntos de ultrasonidos cerebrales para construir datasets anotados o auditar calidad de adquisición.
- Filtrado previo en pipelines de anonimización y curación de datos: al clasificar subplanos, puede separar fotogramas cerebrales del resto de planos obstétricos antes de entrenar otros modelos.
- Evaluación de generalización entre dispositivos y sitios: su evaluación externa en `hash_2025` y `fetal_planes_db` lo hace útil para estudiar deriva de dominio en imágenes médicas.
- Selección de fotogramas para revisión experta: con probabilidades por clase, un sistema puede priorizar fotogramas de baja confianza para que un especialista los revise, siempre con humano en el bucle.
- Prototipado de asistentes de adquisición en entornos de bajos recursos: al ser un modelo de 27,5 M de parámetros y 0,1 GB, puede desplegarse en hardware modesto para experimentos de investigación en clínicas como Kisenyi Health Centre IV.

## Benchmarks y rendimiento

Mejor validación (split de validación HASH 2024): accuracy 0,671; balanced accuracy 0,669; macro-F1 0,666.

Resultados primarios (test interno y splits externos, con intervalos de confianza al 95 % por bootstrap a nivel de paciente con 1.000 remuestreos):

| Conjunto | Ámbito | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|
| internal | interno | 105 | 0,676 (0,604–0,748) | 0,649 (0,572–0,727) | 0,659 (0,575–0,736) | 0,649 (0,572–0,727) | 0,825 (0,787–0,863) | 0,808 (0,745–0,867) | 0,483 (0,366–0,594) |
| hash_2025 | externo primario | 31 | 0,710 (0,548–0,862) | 0,699 (0,511–0,858) | 0,677 (0,467–0,825) | 0,699 (0,511–0,858) | 0,870 (0,790–0,938) | 0,859 (0,745–0,956) | 0,545 (0,305–0,751) |
| fetal_planes_db | externo primario | 595 | 0,563 (0,525–0,602) | 0,495 (0,454–0,535) | 0,495 (0,452–0,535) | 0,495 (0,454–0,535) | 0,739 (0,718–0,760) | 0,696 (0,664–0,727) | 0,239 (0,177–0,303) |

Resultados secundarios (datasets externos completos, todos los splits):

| Conjunto | Ámbito | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|
| hash_2025 | secundario | 166 | 0,651 (0,580–0,723) | 0,656 (0,585–0,729) | 0,661 (0,588–0,729) | 0,656 (0,585–0,729) | 0,823 (0,785–0,858) | 0,828 (0,778–0,875) | 0,468 (0,359–0,576) |
| fetal_planes_db | secundario | 2893 | 0,587 (0,569–0,606) | 0,519 (0,499–0,537) | 0,523 (0,502–0,542) | 0,519 (0,499–0,537) | 0,749 (0,738–0,759) | 0,716 (0,701–0,730) | 0,274 (0,242–0,303) |

El repositorio incluye en `eval/` las matrices de confusión, curvas ROC, diagramas de fiabilidad y métricas por clase con intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 27,5 M de parámetros en fp32 ocupa aproximadamente 110 MB de pesos, más activaciones de una imagen de 224×224 (del orden de unos pocos cientos de MB en total). No se han publicado mediciones de VRAM del autor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el autor entrenó en una NVIDIA L4.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (biblioteca declarada), `endpoints_compatible` según los tags del Hub; exportación a ONNX o TorchScript no está documentada por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HASH24 · brain · swin-tiny | 27,5 M | 224×224 px | Clasificación de subplanos cerebrales fetales (3 clases) | marconi-lab-restricted | Hugging Face |
| microsoft/swin-tiny-patch4-window7-224 | 28,3 M aprox. | 224×224 px | Clasificación de imagen genérica (ImageNet-1k) | MIT (según el modelo base de Microsoft) | Hugging Face |
| Modelos de clasificación de planos fetales de propósito general | no disponible | no disponible | Clasificación de planos fetales | no disponible | no disponible |

El modelo base de Microsoft es comparable en tamaño y arquitectura, pero no está especializado en ecografía fetal; el fine-tuning de marconilabmak aporta la adaptación al dominio. No se dispone de datos de otros modelos especializados en subplanos cerebrales fetales en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente investigador: el modelo no es un dispositivo médico, no ha sido validado prospectivamente y no debe usarse para decisiones clínicas.
- Rendimiento moderado: accuracy de 0,676 en test interno y 0,563 en `fetal_planes_db`; balanced accuracy cercana a 0,5 en este último indica capacidad discriminativa limitada por clase.
- Deriva de dominio: el rendimiento cae apreciablemente en datasets externos, especialmente en `fetal_planes_db` (Kappa 0,239 en el split primario).
- Sesgos por dispositivo y sitio: entrenado con tres equipos concretos en un único centro (Kisenyi, Uganda); no hay garantía de generalización a otros dispositivos, protocolos o poblaciones.
- Clases desbalanceadas en entrenamiento (48 imágenes trans-cerebellum frente a 113 trans-thalamic), mitigado con pesos de clase pero con impacto en la sensibilidad por clase.
- Licencia restrictiva `marconi-lab-restricted`: es necesario revisar los términos antes de cualquier uso, incluido el comercial; el Hub la etiqueta como `other`.
- Sin soporte multilingüe ni de texto: es un clasificador de imagen; no genera descripciones ni explicaciones.
- Requiere aplicar exactamente el preprocesado del autor; usar otro pipeline degradará los resultados.
- No se han publicado análisis de calibración detallados fuera de los diagramas de fiabilidad del repo ni estudios de subgrupos por edad gestacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-brain-swin-tiny
- Modelo base: https://huggingface.co/microsoft/swin-tiny-patch4-window7-224
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Repositorio del modelo (incluye `eval/`, `hash_preprocessing.py` y `preprocessing.json`): https://huggingface.co/marconilabmak/hash24-brain-swin-tiny/tree/main
