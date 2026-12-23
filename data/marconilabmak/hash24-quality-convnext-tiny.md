# marconilabmak/hash24-quality-convnext-tiny

## Resumen

HASH24-quality-convnext-tiny es un clasificador de imágenes de ultrasonido obstétrico desarrollado por marconilabmak (proyecto HASH) que asigna a cada fotograma 2D en modo B una de tres categorías de calidad: `good`, `moderate` o `bad`, excluyendo la clase `not_applicable`. Se obtiene mediante ajuste fino de `facebook/convnext-tiny-224` sobre el split de entrenamiento del dataset HASH Kisenyi 2024, recogido en el Kisenyi Health Centre IV de Kampala (Uganda) en julio de 2024 con ecógrafos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2.

El modelo resuelve un problema de control de calidad previo al análisis: filtrar fotogramas de ultrasonido mal adquiridos antes de tareas posteriores de detección de planos fetales o triaje asistido por IA. Es relevante porque la evaluación incluye validación externa (HASH 2025, con escáneres GE Voluson, Aloka, Siemens y EDAN nunca vistos en entrenamiento), lo que permite medir de forma explícita la degradación por cambio de dominio en un contexto de salud materna en entornos de bajos recursos.

Con 27,8 millones de parámetros y un repositorio de 0,1 GB, el modelo es ligero y desplegable en hardware modesto, pero su licencia restringida y su carácter de herramienta de investigación (no dispositivo médico) limitan su uso a evaluación y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-tiny (red convolucional pura, 224×224 de entrada), ajustada desde `facebook/convnext-tiny-224` |
| Parametros totales | 27.822.435 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 224×224) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas; pesos en safetensors) |
| Idiomas soportados | no disponible (modelo de imagen; las etiquetas de salida son `good`, `moderate`, `bad`) |
| Licencia | `other` / `marconi-lab-restricted` |
| Formato de pesos | safetensors (librería `transformers`, pipeline `image-classification`) |
| Tarea | Clasificación de calidad de imagen de ultrasonido obstétrico (3 clases) |
| Entrada | Fotograma 2D en modo B, reescalado a 224×224, 3 canales en escala de grises replicada |
| Salida | Probabilidades sobre `['good', 'moderate', 'bad']` |
| Dataset de entrenamiento | `marconilabmak/hash-kisenyi-2024-ultrasound-planes` |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt-tiny, una red convolucional moderna con bloques residuales invertidos y normalización LayerNorm, preentrenada en ImageNet y adaptada aquí a clasificación de 3 clases. La entrada se preprocesa de forma específica: recorte al contenido no negro (píxel > 10), conversión a escala de grises replicada en 3 canales, relleno a cuadrado con negro, redimensionado bilineal a 224×224 y normalización por canal con media [0,485, 0,456, 0,406] y desviación [0,229, 0,224, 0,225]. El repositorio incluye `hash_preprocessing.py` y `preprocessing.json` para replicar exactamente ese pipeline en inferencia.

El ajuste fino usa AdamW con lr 0,0001, weight decay 0,05, schedule coseno con warmup 0,1, batch de 32, pérdida de entropía cruzada con pesos inversos a la frecuencia de clase, aumento de datos (rotación ±10°, random resized crop con escala 0,85–1, flip horizontal, brillo/contraste ±15%), semilla 42 y entrenamiento en una NVIDIA L4 durante 13 épocas (máximo 50, early stopping con paciencia 8 sobre macro-F1 de validación). Los splits son a nivel de paciente y estratificados por dispositivo. El conjunto de entrenamiento tiene 905 imágenes `good`, 211 `moderate` y 156 `bad`; el de validación, 308, 78 y 52 respectivamente. La mejor validación alcanzó accuracy 0,648, balanced accuracy 0,484 y macro-F1 0,483.

## Capacidades

- Clasificación de calidad de fotogramas de ultrasonido obstétrico en modo B en tres grados ordinales (`good`, `moderate`, `bad`).
- Descarte implícito de la clase `not_applicable` (excluida del espacio de etiquetas).
- Inferencia sobre imágenes individuales con salida de probabilidades por clase, apta para umbralización y filtrado previo a pipelines de análisis.
- Preprocesado reproducible incluido en el repositorio (`base_preprocess`, `to_tensor`, `preprocessing.json`).
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni capacidades multilingües: es un clasificador de imagen puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Filtrado previo en pipelines de detección de planos fetales: el modelo descarta fotogramas `bad` antes de pasarlos a un detector de planos, reduciendo falsos positivos aguas abajo; su salida probabilística permite fijar un umbral de aceptación.
- Control de calidad en estudios de campo con ecografía point-of-care: en entornos con operadores no expertos, permite marcar adquisiciones deficientes para repetición inmediata durante la sesión.
- Auditoría retrospectiva de datasets: clasificar automáticamente grandes volúmenes de fotogramas almacenados y separar los de calidad suficiente para entrenamiento o anotación.
- Selección de datos para entrenamiento: usar las probabilidades `good` como criterio de inclusión al construir conjuntos de entrenamiento de modelos obstétricos.
- Investigación en cambio de dominio: el modelo sirve como referencia para estudiar la degradación entre escáneres (Mindray/Philips en entrenamiento frente a GE Voluson, Aloka, Siemens y EDAN en evaluación externa).
- Monitorización de deriva en producción: ejecutar el clasificador sobre lotes periódicos de imágenes nuevas para detectar caídas de calidad de adquisición o cambios de dispositivo.
- Docencia y formación de operadores: generar informes agregados de calidad por sesión o por operador a partir de las etiquetas predichas.

## Benchmarks y rendimiento

Resultados publicados en la model card (estimaciones puntuales con IC del 95 % por bootstrap a nivel de paciente, 1.000 remuestreos):

| Conjunto de evaluación | Ámbito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| internal (test 2024) | interno | native | 425 | 0,645 (0,582–0,706) | 0,470 (0,404–0,540) | 0,456 (0,390–0,513) | 0,470 (0,404–0,540) | 0,739 (0,700–0,778) | 0,651 (0,588–0,713) | 0,224 (0,115–0,328) |
| hash_2025 | primario | native | 134 | 0,515 (0,430–0,597) | 0,402 (0,353–0,464) | 0,353 (0,268–0,436) | 0,402 (0,353–0,464) | 0,704 (0,678–0,735) | 0,667 (0,597–0,724) | 0,157 (0,054–0,272) |
| hash_2025 | secundario | native | 657 | 0,475 (0,435–0,513) | 0,370 (0,349–0,395) | 0,310 (0,275–0,346) | 0,370 (0,349–0,395) | 0,688 (0,677–0,700) | 0,621 (0,589–0,656) | 0,093 (0,053–0,138) |

Mejor validación durante el entrenamiento (HASH 2024 validation): accuracy 0,648, balanced accuracy 0,484, macro-F1 0,483. Los informes por clase, matrices de confusión, curvas ROC y diagramas de fiabilidad están en `eval/` del repositorio; el resumen completo, en `summary.csv`, y los detalles de la ejecución, en `run_info.json`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,11 GB de pesos (27,8 M de parámetros) más activaciones de una imagen de 224×224; cabe holgadamente en cualquier GPU con 1 GB o más.
- GPU recomendadas: cualquiera de gama media o superior; se entrenó en NVIDIA L4, y para inferencia bastan RTX 3060, RTX 4090, A100 o H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU con latencia de milisegundos por imagen.
- Opciones de despliegue: `transformers` (`AutoModelForImageClassification`), exportación a ONNX o TorchScript para servicios de inferencia; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (27,8 M de parámetros) se espera inferencia por debajo de decenas de milisegundos por imagen en GPU, pero no hay medición publicada.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros clasificadores de calidad de ultrasonido en la información disponible. Como referencia estructural, el modelo base y alternativas de la misma familia serían:

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HASH24-quality-convnext-tiny | 27,8 M | Imagen 224×224 | Calidad de ultrasonido (3 clases) | marconi-lab-restricted | Hugging Face, 0 descargas, 0 likes |
| facebook/convnext-tiny-224 | 28,6 M | Imagen 224×224 | Clasificación ImageNet (1.000 clases) | CC BY-NC 4.0 (según el modelo base) | Hugging Face, ampliamente usado |
| Otros clasificadores de calidad de ultrasonido | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la misma tarea, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Uso exclusivo en investigación: no es un dispositivo médico, no ha sido validado prospectivamente y no debe emplearse para decisiones clínicas.
- Todos los datos de entrenamiento provienen de un único centro (Kisenyi HC IV) y de una única semana (julio de 2024); la generalización a otros sitios no está garantizada.
- El dispositivo está confundido con la apariencia de la imagen: los conjuntos externos usan escáneres distintos (GE Voluson, Aloka, Siemens, EDAN) y el rendimiento cae de forma apreciable (accuracy de 0,645 interno a 0,515 en el conjunto externo primario).
- Las etiquetas no son homogéneas entre datasets: `other` en FETAL_PLANES_DB incluye vistas que este modelo etiqueta como spine, placenta o heart_rate; la gradación de calidad en HASH 2025 está revisada por expertos.
- Riesgo de alucinación de clase en imágenes fuera de distribución: al ser un clasificador cerrado de 3 clases, siempre devuelve una de ellas aunque la imagen no corresponda a un fotograma obstétrico válido.
- Desbalance de clases en entrenamiento (905 `good` frente a 156 `bad`), mitigado con pesos inversos a la frecuencia, pero reflejado en un balanced accuracy bajo (0,470 interno, 0,402 externo) y un kappa lineal de solo 0,224 interno y 0,093 en el conjunto externo completo.
- Licencia `marconi-lab-restricted`: restringe el uso comercial y requiere revisar los términos del autor antes de cualquier despliegue; no es una licencia open source estándar.
- El modelo no procesa texto ni audio y no ofrece explicabilidad más allá de las probabilidades por clase.
- Cualquier uso en producción debe mantener un experto humano en el bucle y validación local sobre los dispositivos y poblaciones objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-quality-convnext-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Artefactos de evaluación en el repositorio: `eval/`, `summary.csv`, `run_info.json`
- Script de preprocesado en el repositorio: `hash_preprocessing.py`, `preprocessing.json`
