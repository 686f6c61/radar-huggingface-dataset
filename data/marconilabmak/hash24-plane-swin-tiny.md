# marconilabmak/hash24-plane-swin-tiny

## Resumen

HASH24-plane-swin-tiny es un modelo de clasificación de imágenes por ultrasonido obstétrico, desarrollado por marconilabmak en el marco del proyecto HASH (benchmarking de IA para ecografía point-of-care). Se trata de un fine-tuning de `microsoft/swin-tiny-patch4-window7-224`, un transformer jerárquico de visión (Swin Transformer) con 27,5 millones de parámetros, adaptado para clasificar fotogramas 2D de ecografía B-mode en 9 clases del conjunto de etiquetas HASH: abdomen, brain, femur, thorax, cervix, other, spine, placenta y heart_rate.

El modelo se entrenó sobre el split de entrenamiento del dataset `marconilabmak/hash-kisenyi-2024-ultrasound-planes`, recogido en el Kisenyi Health Centre IV (Kampala, Uganda) en julio de 2024 con dispositivos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2. La selección se hizo únicamente con el split de validación de 2024 y se evaluó en el split de test interno y en conjuntos externos nunca vistos. Su relevancia radica en que aborda una tarea de triaje y control de calidad en ecografía materno-fetal en entornos de recursos limitados, con evaluación externa publicada y métricas con intervalos de confianza.

El modelo es de uso exclusivamente investigador y no está validado como dispositivo médico. La licencia es `marconi-lab-restricted` (etiqueta `license: other`), lo que restringe su uso comercial y clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (jerárquica, patch 4, ventana 7, imagen 224x224) |
| Parametros totales | 27.555.087 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | marconi-lab-restricted (license: other) |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `microsoft/swin-tiny-patch4-window7-224`, un Swin Transformer tiny con parches de 4x4 y ventanas de atención de 7x7, que procesa imágenes de 224x224 píxeles. Sobre esa base se añadió una cabeza de clasificación para 9 clases. El entrenamiento usó AdamW con learning rate 5e-05, weight decay 0,05, schedule coseno y warmup del 10 %, batch size 32 sin acumulación de gradientes, pérdida de entropía cruzada con pesos inversos a la frecuencia de clase, y un máximo de 50 épocas con early stopping (paciencia 8) sobre macro-F1 de validación. Se ejecutaron 14 épocas en una NVIDIA L4 con semilla 42.

La aumentación de datos incluyó rotación de ±10 grados, random resized crop con escala 0,85-1, flip horizontal y variación de brillo/contraste de ±15 %. El preprocesado en inferencia es específico y debe replicarse: recorte al contenido no negro (píxel > 10), conversión a escala de grises replicada en 3 canales, padding a cuadrado y redimensionado bilineal a 224x224, y normalización por canal con media [0,485, 0,456, 0,406] y desviación [0,229, 0,224, 0,225]. El repositorio incluye `hash_preprocessing.py` y `preprocessing.json` para aplicar exactamente esta pipeline.

El dataset de entrenamiento tiene un desbalance notable entre clases: heart_rate cuenta con 33 imágenes de entrenamiento y 14 de validación, frente a brain con 403 y 125. Los splits son a nivel de paciente y están estratificados por dispositivo, lo que evita fuga de datos entre particiones.

## Capacidades

- Clasificación de fotogramas 2D de ecografía obstétrico B-mode en 9 clases del conjunto HASH.
- Salida de probabilidades por clase (softmax sobre los logits), apta para umbralización y triaje.
- Evaluación con vistas restringidas: core4 (abdomen, brain, femur, thorax), native, native_open y native_restricted.
- Preprocesado reproducible incluido en el repositorio (recorte, gris, padding, resize, normalización).
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.
- Sin modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Control de calidad de adquisición en ecografía point-of-care: el modelo clasifica cada fotograma y permite filtrar planos no estándar (clase `other`) antes de que un experto revise el estudio, reduciendo el volumen de imágenes a inspeccionar.
- Triaje automatizado de planos obstétricos: con una precisión del 95,0 % en la vista core4 sobre el test interno, puede priorizar estudios que contengan planos de riesgo (cervix, placenta) para revisión humana temprana.
- Investigación en benchmarking de IA para salud materna: sirve como línea base reproducible del proyecto HASH, con métricas e intervalos de confianza publicados para comparar futuros modelos.
- Selección de planos para entrenamiento de modelos mayores: el clasificador puede etiquetar automáticamente grandes volúmenes de ecografías no etiquetadas y construir datasets curados para otras tareas (segmentación, detección).
- Monitorización de sesiones de ecografía en entornos de recursos limitados: al ejecutarse en hardware modesto (modelo de 27,5 M de parámetros), puede desplegarse junto al dispositivo para dar retroalimentación al operador sobre qué planos ha capturado.
- Auditoría retrospectiva de estudios: clasificación masiva de archivos históricos para analizar la distribución de planos por dispositivo o centro, útil en estudios epidemiológicos.
- Filtrado previo en pipelines de telemedicina: descartar fotogramas sin contenido útil (bordes negros, planos no diagnósticos) antes de enviarlos a un especialista remoto.

## Benchmarks y rendimiento

Resultados publicados en la model card, con intervalos de confianza del 95 % obtenidos por bootstrap a nivel de paciente (1.000 remuestreos):

| Eval set | Scope | View | n | Accuracy | Balanced acc. | Macro F1 | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|
| internal | internal | native | 435 | 0,802 (0,764-0,841) | 0,792 (0,744-0,836) | 0,752 (0,706-0,797) | 0,964 (0,953-0,975) | 0,766 (0,723-0,810) |
| internal | internal | core4 | 278 | 0,950 (0,923-0,974) | 0,935 (0,900-0,968) | 0,935 (0,898-0,966) | 0,990 (0,978-0,998) | 0,927 (0,889-0,961) |
| hash_2025 | primary | native | 127 | 0,795 (0,730-0,862) | 0,768 (0,681-0,844) | 0,754 (0,656-0,823) | 0,965 (0,946-0,981) | 0,754 (0,676-0,828) |
| hash_2025 | primary | core4 | 72 | 0,903 (0,833-0,962) | 0,875 (0,779-0,962) | 0,863 (0,761-0,947) | 0,981 (0,952-0,998) | 0,851 (0,743-0,941) |
| fetal_planes_db | primary | native | 2395 | 0,741 (0,712-0,771) | 0,741 (0,721-0,764) | 0,699 (0,668-0,729) | 0,939 (0,930-0,947) | 0,664 (0,628-0,701) |
| fetal_planes_db | primary | core4 | 1313 | 0,911 (0,894-0,928) | 0,929 (0,914-0,944) | 0,889 (0,870-0,909) | no disponible | no disponible |

Mejor validación en HASH 2024 (split de validación): accuracy 0,837, balanced accuracy 0,847, macro-F1 0,817. No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de clasificación; no hay comparación directa con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 110 MB solo para pesos (27,5 M de parámetros x 4 bytes), más activaciones; en la práctica cabe holgadamente en cualquier GPU con 1-2 GB.
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), cualquier GPU consumer moderna (RTX 3060, RTX 4090) y también CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer sin problema: el repo pesa 0,1 GB y el modelo es un Swin tiny.
- Opciones de despliegue: `transformers` con `AutoModelForImageClassification` (código de ejemplo en la model card), exportación a ONNX o TorchScript no documentada pero viable; no hay pesos GGUF ni soporte Ollama/llama.cpp por ser un modelo de visión.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento se ejecutó en NVIDIA L4, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la información disponible. Como referencia estructural, el modelo base `microsoft/swin-tiny-patch4-window7-224` tiene 28,3 M de parámetros y está disponible bajo licencia MIT en Hugging Face; este fine-tuning añade una cabeza de 9 clases y restringe la licencia a `marconi-lab-restricted`. No hay datos en la model card sobre otros clasificadores de planos de ecografía fetal (como los asociados a Fetal Planes DB) que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card indica explícitamente "Research use only, not a medical device" y que no debe usarse para decisiones clínicas.
- No validado prospectivamente; requiere un experto humano en el bucle.
- Licencia `marconi-lab-restricted` (license: other): restringe el uso comercial y clínico; consultar los términos del autor antes de cualquier despliegue.
- Sesgo geográfico y de dispositivo: entrenado solo con datos de un centro en Kampala (Uganda) y tres dispositivos concretos; el rendimiento cae en el conjunto externo fetal_planes_db (accuracy 0,741 en vista native frente a 0,802 en el test interno).
- Desbalance de clases severo: heart_rate tiene 33 imágenes de entrenamiento; las métricas por clase de las clases minoritarias no se detallan en la model card.
- Riesgo de alucinación en clasificación: el modelo puede asignar una clase con alta confianza a planos atípicos o de dispositivos no vistos; la especificidad alta (0,943-0,984) no elimina este riesgo.
- El preprocesado es obligatorio y específico; usar otra pipeline degrada el rendimiento.
- Sin información sobre cuantización, latencia ni idiomas; no apto para tareas fuera de la clasificación de planos de ecografía obstétrica.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-plane-swin-tiny
- Modelo base: https://huggingface.co/microsoft/swin-tiny-patch4-window7-224
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Repositorio del modelo (incluye `hash_preprocessing.py` y `preprocessing.json`): https://huggingface.co/marconilabmak/hash24-plane-swin-tiny/tree/main
