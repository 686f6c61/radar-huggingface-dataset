# marconilabmak/hash24-plane-swin-base

## Resumen

HASH24 · plane · swin-base es un modelo de clasificación de imágenes por ultrasonido obstétrico maternofetal, desarrollado por marconilabmak en el marco del proyecto HASH (punto de atención en salud materna). Clasifica una ecografía 2D en modo B en nueve clases del conjunto de etiquetas HASH: abdomen, brain, femur, thorax, cervix, other, spine, placenta y heart_rate.

El modelo parte del checkpoint `microsoft/swin-base-patch4-window7-224` (arquitectura Swin Transformer, 86,8 millones de parámetros) y se ha ajustado finamente sobre el split de entrenamiento del dataset `marconilabmak/hash-kisenyi-2024-ultrasound-planes`, recogido en el Kisenyi Health Centre IV de Kampala (Uganda) en julio de 2024 con equipos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2. La selección de modelo se hizo únicamente con el split de validación de 2024, y la evaluación incluye tanto el test interno como conjuntos externos nunca vistos durante el entrenamiento o la selección.

Es relevante porque aborda una tarea de clasificación de planos ecográficos con validación externa explícita y con intervalos de confianza del 95 % obtenidos por bootstrap a nivel de paciente, lo que permite evaluar su generalización fuera del centro de origen. Se distribuye como modelo de investigación, no como dispositivo médico, y no debe usarse para decisiones clínicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (base, patch4, window7, entrada 224×224) |
| Parametros totales | 86.810.073 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 224×224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; no procesa texto) |
| Licencia | marconi-lab-restricted (campo `license: other`) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un Swin Transformer base preentrenado en ImageNet-22k/1k y ajustado finamente para clasificación de imágenes. El modelo recibe una única imagen ecográfica 2D en modo B, convertida a escala de grises y replicada en tres canales, recortada al contenido no negro (píxel > 10), rellenada a cuadrado, redimensionada a 224×224 con interpolación bilineal y normalizada con media [0,485, 0,456, 0,406] y desviación típica [0,229, 0,224, 0,225]. Los scripts `hash_preprocessing.py` y `preprocessing.json` se incluyen en el repositorio.

El ajuste fino usó AdamW con tasa de aprendizaje 5e-05, weight decay 0,05, esquema coseno con warmup del 10 %, tamaño de lote 16 × acumulación de gradiente 2, pérdida de entropía cruzada con pesos inversos a la frecuencia de clase, aumento de datos (rotación ±10°, recorte aleatorio con escala 0,85–1, volteo horizontal, brillo y contraste ±15 %), semilla 42 y hardware NVIDIA L4. Se ejecutaron 32 épocas con parada temprana (paciencia 8 sobre macro-F1 de validación) y un máximo de 50. Los splits son a nivel de paciente, estratificados por dispositivo, sin pacientes compartidos entre particiones.

Los datos de entrenamiento presentan un desequilibrio notable entre clases: desde 33 imágenes de `heart_rate` y 49 de `spine` hasta 403 de `brain` en entrenamiento (validación: 14, 16 y 125 respectivamente). El mejor resultado en validación fue accuracy 0,851, balanced accuracy 0,840 y macro-F1 0,834.

## Capacidades

- Clasificación de imágenes de ultrasonido obstétrico en modo B en 9 clases (abdomen, brain, femur, thorax, cervix, other, spine, placenta, heart_rate).
- Salida de probabilidades por clase (softmax sobre los logits), adecuada para umbralización y análisis de confianza.
- Evaluación con métricas robustas: accuracy, balanced accuracy, macro-F1, sensibilidad y especificidad macro, AUROC macro y kappa de Cohen, con intervalos de confianza del 95 % por bootstrap a nivel de paciente.
- Evaluación en vistas restringidas: `core4` (abdomen/brain/femur/thorax), `native`, `native_open` y `native_restricted`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación automática de planos en estudios de punto de atención: el modelo asigna una probabilidad a cada uno de los 9 planos sobre una ecografía 2D en modo B, lo que permite etiquetar automáticamente capturas en entornos con recursos limitados donde el operador no es especialista.
- Control de calidad de adquisición: al detectar planos `other` o clases con baja confianza, un sistema puede marcar capturas que requieran repetición antes de que un experto revise el estudio.
- Triaje y priorización de revisiones: ordenar por confianza las imágenes para que el personal experto revise primero las de mayor incertidumbre, reduciendo el tiempo de lectura.
- Investigación en benchmarking de IA para salud materna: el modelo sirve como línea base reproducible del proyecto HASH con particiones a nivel de paciente y evaluación externa documentada.
- Filtrado de datasets: clasificar automáticamente grandes volúmenes de ecografías para separar planos de interés (por ejemplo, `core4`) de otras vistas antes de entrenar otros modelos.
- Auditoría de generalización: usar los resultados en `fetal_planes_db` y `hash_2025` para medir la degradación del rendimiento fuera del centro de origen y decidir si hace falta ajuste adicional.
- Integración en pipelines de investigación con transformers: el modelo se carga con `AutoModelForImageClassification` y el preprocesado incluido, lo que facilita su incorporación a cuadernos y scripts de análisis.

## Benchmarks y rendimiento

Resultados publicados en la model card (estimaciones puntuales con IC del 95 % por bootstrap de 1.000 remuestreos a nivel de paciente):

| Conjunto | Ámbito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| internal | internal | native | 435 | 0,816 (0,786–0,851) | 0,786 (0,741–0,832) | 0,775 (0,731–0,816) | 0,786 (0,741–0,832) | 0,977 (0,973–0,981) | 0,948 (0,928–0,964) | 0,781 (0,746–0,823) |
| internal | internal | core4 | 278 | 0,960 (0,938–0,982) | 0,938 (0,901–0,972) | 0,946 (0,912–0,977) | 0,938 (0,901–0,972) | 0,987 (0,980–0,994) | 0,994 (0,981–1,000) | 0,942 (0,908–0,974) |
| hash_2025 | primary | native | 127 | 0,787 (0,712–0,858) | 0,794 (0,717–0,866) | 0,781 (0,700–0,848) | 0,794 (0,717–0,866) | 0,973 (0,964–0,982) | 0,949 (0,914–0,976) | 0,747 (0,661–0,830) |
| hash_2025 | primary | core4 | 72 | 0,889 (0,814–0,955) | 0,868 (0,774–0,946) | 0,846 (0,737–0,931) | 0,868 (0,774–0,946) | 0,966 (0,944–0,986) | 0,980 (0,953–0,999) | 0,830 (0,722–0,929) |
| fetal_planes_db | primary | native | 2395 | 0,780 (0,754–0,806) | 0,798 (0,778–0,816) | 0,746 (0,721–0,770) | 0,798 (0,778–0,816) | 0,955 (0,949–0,960) | 0,955 (0,947–0,963) | 0,721 (0,686–0,752) |
| fetal_planes_db | primary | core4 | 1313 | 0,938 (0,923–0,953) | 0,942 (0,927–0,955) | 0,909 (0,889–0,928) | 0,942 (0,927–0,955) | no disponible | no disponible | no disponible |

Mejor validación (HASH 2024): accuracy 0,851, balanced accuracy 0,840, macro-F1 0,834.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7–1 GB en fp32 (86,8 M de parámetros × 4 bytes ≈ 347 MB de pesos más activaciones), y menos de 0,5 GB en fp16/bf16. No hay datos oficiales de cuantización en la model card.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. El autor entrenó con NVIDIA L4; para inferencia son válidas RTX 4090, A100, H100, L4, T4 o incluso GPU integradas con soporte CUDA.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) y en CPU para lotes pequeños.
- Opciones de despliegue: transformers (`AutoModelForImageClassification`), exportación a ONNX o TorchScript, y servidores de inferencia compatibles con transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo (86,8 M de parámetros, entrada 224×224), la inferencia por imagen es del orden de milisegundos en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HASH24 · plane · swin-base | Swin Transformer base | 86,8 M | Imagen 224×224 | marconi-lab-restricted | Hugging Face (repo público) |
| microsoft/swin-base-patch4-window7-224 | Swin Transformer base | ≈88 M | Imagen 224×224 | MIT (según el checkpoint base) | Hugging Face |
| Otros clasificadores de planos fetales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de clasificación de planos ecográficos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el modelo no es un dispositivo médico, no ha sido validado prospectivamente y no debe emplearse para decisiones clínicas.
- Requiere un experto humano en el bucle; está fuera de alcance cualquier uso diagnóstico o sin supervisión.
- Rendimiento degradado fuera del centro de origen: la accuracy en `fetal_planes_db` (native) es 0,780 frente a 0,816 en el test interno, y el kappa baja a 0,721.
- Desequilibrio de clases en entrenamiento: clases como `heart_rate` (33 imágenes) y `spine` (49 imágenes) tienen muy pocos ejemplos, lo que puede reducir su sensibilidad y aumentar la varianza de las métricas por clase.
- Dependencia de la distribución de dispositivos y sitios de adquisición: entrenado con tres equipos concretos (Mindray DC-N3, Mindray DP-10, Philips Lumify C5-2) en un único centro (Kisenyi Health Centre IV, Kampala). Imágenes de otros equipos o sitios pueden degradar el rendimiento.
- El preprocesado es parte del contrato de inferencia: si no se aplica exactamente el recorte a contenido no negro, la conversión a gris, el relleno cuadrado, el redimensionado a 224×224 y la normalización indicada, los resultados no son válidos.
- Restricciones de licencia: `marconi-lab-restricted` con `license: other`; no se detallan en la información disponible los términos exactos para uso comercial, por lo que debe consultarse el repositorio antes de cualquier uso productivo.
- Riesgo de alucinación en el sentido de falsos positivos de clase: el modelo siempre devuelve una distribución sobre las 9 clases, incluso ante imágenes que no corresponden a ninguna de ellas; en la vista `native_open` las predicciones de clases ausentes cuentan como errores.
- Sin soporte multilingüe ni de texto: no procesa instrucciones ni texto, solo imágenes.
- Sin datos publicados de cuantización ni de latencia, lo que limita la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-plane-swin-base
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Checkpoint base: https://huggingface.co/microsoft/swin-base-patch4-window7-224
- Repositorio del modelo (scripts de preprocesado incluidos): https://huggingface.co/marconilabmak/hash24-plane-swin-base/tree/main
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
