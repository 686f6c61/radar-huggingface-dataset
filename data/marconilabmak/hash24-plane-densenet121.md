# marconilabmak/hash24-plane-densenet121

## Resumen

HASH24 · plane · densenet121 es un modelo de clasificación de imágenes por ultrasonido obstétrico materno-fetal, desarrollado por marconilabmak en el contexto del proyecto HASH (benchmark de IA para ecografía point-of-care). Se trata de un DenseNet-121 preentrenado en ImageNet-1K (`timm/densenet121.tv_in1k`) y afinado sobre el split de entrenamiento de HASH Kisenyi 2024, un conjunto de ecografías 2D en modo B recogidas en el Kisenyi Health Centre IV de Kampala (Uganda) en julio de 2024 con equipos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2.

El modelo resuelve una tarea de clasificación de 9 clases del etiquetado HASH: abdomen, brain, femur, thorax, cervix, other, spine, placenta y heart_rate. Con 7.046.729 parámetros y entrada de 224×224 píxeles en escala de grises replicada a 3 canales, es un modelo ligero pensado para investigación y benchmarking, no para uso clínico. Su relevancia radica en que publica evaluación externa con intervalos de confianza al 95% obtenidos por bootstrap a nivel de paciente, algo poco habitual en modelos de este tamaño y dominio.

La licencia es `marconi-lab-restricted` (etiquetada como `other` en el Hub) y el modelo se distribuye explícitamente como "research use only, not a medical device".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN con conexiones densas), envuelta como `timm_wrapper` para `transformers` |
| Parametros totales | 7.046.729 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224×224 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; sin entrada de texto) |
| Licencia | marconi-lab-restricted (`license: other` en el Hub) |
| Formato de pesos | safetensors |
| Tarea | image-classification (9 clases) |
| Modelo base | `timm/densenet121.tv_in1k` |
| Dataset de entrenamiento | `marconilabmak/hash-kisenyi-2024-ultrasound-planes` |
| Resolucion de entrada | 224×224, 3 canales (gris replicado) |
| Normalizacion | mean [0.485, 0.456, 0.406], std [0.229, 0.224, 0.225] |
| Clases | abdomen, brain, femur, thorax, cervix, other, spine, placenta, heart_rate |

## Arquitectura y entrenamiento

DenseNet-121 es una red convolucional con bloques densos donde cada capa recibe las salidas de todas las capas anteriores del mismo bloque, lo que reduce el número de parámetros respecto a ResNet de profundidad comparable. El checkpoint base es `timm/densenet121.tv_in1k`, preentrenado en ImageNet-1K, y se ha afinado como clasificador de 9 clases sobre el split de entrenamiento de HASH Kisenyi 2024. Los splits son a nivel de paciente (ningún paciente aparece en más de un split) y están estratificados por dispositivo.

El entrenamiento usó AdamW con learning rate 0.0003, weight decay 0.05, schedule coseno y warmup 0.1; batch size 32 sin acumulación de gradiente; hasta 50 épocas con early stopping (paciencia 8) sobre macro-F1 de validación; pérdida de entropía cruzada con pesos inversos a la frecuencia de clase; y aumentación con rotación ±10°, random resized crop (escala 0.85–1), flip horizontal y variación de brillo/contraste ±15%. Semilla 42, 44 épocas ejecutadas, hardware NVIDIA L4. La selección de modelo usó únicamente el split de validación de 2024.

El preprocesado es parte integral del pipeline: recorte del contenido no negro (píxel > 10), conversión a escala de grises replicada en 3 canales, padding a cuadrado, resize bilineal a 224×224 y normalización por canal. El repositorio incluye `hash_preprocessing.py` (`base_preprocess`, `to_tensor`) y `preprocessing.json` para reproducirlo.

## Capacidades

- Clasificación de fotogramas 2D de ecografía obstétrica en modo B en 9 clases del conjunto de etiquetas HASH.
- Salida de probabilidades por clase (logits + softmax), apta para umbralización y análisis de confianza.
- Evaluación con vistas restringidas: `core4` (abdomen, brain, femur, thorax), `native`, `native_open` y `native_restricted`.
- Inferencia sobre imágenes individuales con `AutoModelForImageClassification` de `transformers`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No es multimodal en el sentido de texto+imagen: solo acepta imagen.
- Capacidades multilingües: no aplica.

## Casos de uso

- Benchmarking de investigación en ecografía point-of-care: el modelo sirve como referencia reproducible (semilla, hiperparámetros y preprocesado publicados) para comparar métodos de clasificación de planos en el proyecto HASH.
- Clasificación de planos en conjuntos externos: con 0.976 de accuracy en `core4` sobre `fetal_planes_db` (n=1313), es adecuado para evaluar transferencia entre dominios y dispositivos.
- Filtrado previo en pipelines de anotación: descartar o etiquetar automáticamente fotogramas `other` antes de la revisión de un experto, reduciendo el volumen de imágenes a revisar manualmente.
- Estudio de sesgo por dispositivo: al estar estratificado por dispositivo (Mindray DC-N3, DP-10, Philips Lumify C5-2), permite analizar degradación entre equipos y centros.
- Docencia y formación en clasificación de planos obstétricos: como herramienta de apoyo para mostrar la distribución de probabilidades del modelo sobre casos de ejemplo, siempre con supervisión humana.
- Investigación sobre desbalanceo de clases: el conjunto tiene clases muy minoritarias (heart_rate con 33 imágenes de entrenamiento frente a brain con 403), lo que lo convierte en un caso de estudio útil para técnicas de reponderación y aumentación.
- Validación de pipelines de preprocesado: el repositorio incluye el código exacto de preprocesado, útil para comprobar la sensibilidad de los resultados a recorte, resize y normalización.

## Benchmarks y rendimiento

Resultados publicados en la model card. Los valores son estimaciones puntuales con intervalos de confianza al 95% obtenidos por bootstrap a nivel de paciente (1.000 remuestreos).

| Eval set | Ámbito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| internal | internal | native | 435 | 0.844 (0.810–0.877) | 0.823 (0.774–0.867) | 0.798 (0.754–0.839) | 0.823 (0.774–0.867) | 0.980 (0.976–0.985) | 0.968 (0.956–0.979) | 0.814 (0.776–0.854) |
| internal | internal | core4 | 278 | 0.982 (0.967–0.996) | 0.975 (0.956–0.994) | 0.976 (0.956–0.995) | 0.975 (0.956–0.994) | 0.994 (0.990–0.999) | 0.999 (0.996–1.000) | 0.974 (0.953–0.994) |
| hash_2025 | primary | native | 127 | 0.827 (0.765–0.886) | 0.843 (0.774–0.903) | 0.808 (0.729–0.871) | 0.843 (0.774–0.903) | 0.979 (0.971–0.986) | 0.964 (0.933–0.986) | 0.794 (0.722–0.862) |
| hash_2025 | primary | core4 | 72 | 0.889 (0.816–0.957) | 0.882 (0.806–0.952) | 0.847 (0.745–0.933) | 0.882 (0.806–0.952) | 0.965 (0.943–0.987) | 0.989 (0.972–0.999) | 0.831 (0.725–0.930) |
| fetal_planes_db | primary | native | 2395 | 0.758 (0.728–0.787) | 0.756 (0.736–0.777) | 0.698 (0.669–0.728) | 0.756 (0.736–0.777) | 0.947 (0.941–0.954) | 0.958 (0.950–0.965) | 0.687 (0.650–0.724) |
| fetal_planes_db | primary | core4 | 1313 | 0.976 (0.967–0.984) | 0.972 (0.961–0.982) | 0.965 (0.953–0.977) | 0.972 (0.961–0.982) | 0.993 (0.990–0.995) | 0.999 (0.998–0.999) | 0.96 |

Mejor validación (HASH 2024 validation): accuracy 0.828, balanced accuracy 0.824, macro-F1 0.811.

Distribución de clases del split de entrenamiento y validación:

| Clase | Imágenes de entrenamiento | Imágenes de validación |
|---|---|---|
| abdomen | 195 | 77 |
| brain | 403 | 125 |
| femur | 146 | 47 |
| thorax | 144 | 43 |
| cervix | 83 | 27 |
| other | 121 | 57 |
| spine | 49 | 16 |
| placenta | 115 | 36 |
| heart_rate | 33 | 14 |

No se han publicado comparaciones frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 (7,05 M de parámetros ≈ 28 MB de pesos) más el overhead de activaciones para lotes pequeños a 224×224; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA L4, pero la inferencia funciona en RTX 3060, RTX 4090, T4, A100, H100, etc.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (incluso integradas con soporte CUDA/ROCm); también es viable en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (`AutoModelForImageClassification`) es la vía documentada; al ser un `timm_wrapper`, también puede cargarse con `timm`. No se documentan integraciones con vLLM, TGI, llama.cpp u Ollama, que no aplican a un clasificador de imagen de este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño del repositorio en el Hub: 0.0 GB (metadato del Hub), coherente con pesos de ~28 MB.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia estructural, el propio modelo parte de `timm/densenet121.tv_in1k`, que es el checkpoint base de la misma familia; cualquier comparación con otros clasificadores de planos ecográficos requeriría datos que no constan en la ficha.

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HASH24 · plane · densenet121 | 7.046.729 | 224×224 px | Clasificación de 9 planos ecográficos | marconi-lab-restricted | Hugging Face |
| `timm/densenet121.tv_in1k` | ~8 M (DenseNet-121 estándar) | 224×224 px | Clasificación ImageNet-1K (1000 clases) | según timm | Hugging Face / timm |
| Otros clasificadores de planos fetales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica explícitamente "Research use only, not a medical device" y que no debe usarse para decisiones clínicas.
- No validado prospectivamente; no hay validación clínica ni estudio regulatorio asociado.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza: el modelo siempre devuelve una distribución sobre las 9 clases, incluso ante entradas fuera de dominio.
- Sesgo de dominio: entrenado con datos de un único centro (Kisenyi Health Centre IV, Kampala) y tres dispositivos concretos; el rendimiento cae de forma notable en `fetal_planes_db` con la vista `native` (accuracy 0.758) frente a `core4` (0.976).
- Desbalanceo severo de clases: `heart_rate` tiene 33 imágenes de entrenamiento y `spine` 49, frente a 403 de `brain`; las métricas macro pueden ser inestables en clases minoritarias.
- Restricciones de licencia: `marconi-lab-restricted` (`license: other`); no se detallan los términos exactos de uso comercial en la información disponible, por lo que debe consultarse la licencia antes de cualquier uso fuera de investigación.
- El preprocesado es obligatorio y específico (recorte de píxel > 10, gris replicado, padding a cuadrado, resize bilineal, normalización ImageNet); usar otro pipeline degrada los resultados.
- No hay información sobre cuantización, latencia ni throughput en producción.
- No dispone de capacidades de texto, tool calling ni razonamiento multi-paso; no debe plantearse como un asistente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-plane-densenet121
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Modelo base: https://huggingface.co/timm/densenet121.tv_in1k
- Ficheros incluidos en el repo: `hash_preprocessing.py`, `preprocessing.json` (disponibles en la raíz del repositorio de Hugging Face)
