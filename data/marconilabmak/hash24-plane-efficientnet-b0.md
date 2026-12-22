# marconilabmak/hash24-plane-efficientnet-b0

## Resumen

HASH24 · plane · efficientnet-b0 es un clasificador de imagenes de ecografia obstetrica desarrollado por marconilabmak (proyecto HASH) que distingue entre 9 planos anatomicos materno-fetales: abdomen, brain, femur, thorax, cervix, other, spine, placenta y heart_rate. Se trata de un ajuste fino de `google/efficientnet-b0`, una CNN convolucional ligera de 4.061.093 parametros, entrenada sobre el split de entrenamiento del dataset HASH Kisenyi 2024 recogido en el Kisenyi Health Centre IV de Kampala (Uganda) con equipos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2.

El modelo resuelve la tarea de triaje automatico de fotogramas 2-D en modo B de ecografia obstetrica, un paso previo habitual en pipelines de ecografia point-of-care (POCUS) donde es necesario filtrar y etiquetar planos antes de cualquier analisis posterior. Su relevancia actual radica en que es un modelo pequeno (4 M de parametros) evaluado no solo en el split interno de 2024 sino tambien en conjuntos externos nunca vistos durante el entrenamiento o la seleccion (hash_2025 y fetal_planes_db), con intervalos de confianza al 95 % obtenidos por bootstrap a nivel de paciente.

La ficha se limita a lo publicado en la model card y en los metadatos del Hub. El autor declara explicitamente que es un modelo de uso exclusivamente investigador y que no es un dispositivo medico ni ha sido validado de forma prospectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN convolucional con compound scaling) |
| Parametros totales | 4.061.093 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX/INT8) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | marconi-lab-restricted (`license: other`) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La base es `google/efficientnet-b0`, una red neuronal convolucional que emplea compound scaling para equilibrar profundidad, anchura y resolucion de entrada, con bloques MBConv y conexiones residuales. El modelo recibe imagenes en escala de grises replicadas en 3 canales, recortadas al contenido no negro (pixel > 10), rellenadas a cuadrado y redimensionadas a 224x224 con interpolacion bilineal, normalizadas con media [0.485, 0.456, 0.406] y desviacion [0.4785, 0.4733, 0.4743]. La cabeza de clasificacion produce 9 logits, uno por clase del conjunto de etiquetas HASH.

El ajuste fino se realizo con AdamW (lr 0.0003, weight decay 0.05, scheduler coseno, warmup 0.1), batch size 32, entropia cruzada con pesos inversos a la frecuencia de clase, aumento de datos (rotacion +-10 grados, random resized crop con escala 0.85-1, flip horizontal, brillo/contraste +-15 %), semilla 42 y early stopping con paciencia 8 sobre macro-F1 de validacion. Se ejecutaron 15 epocas en una NVIDIA L4. Los splits son a nivel de paciente (ningun paciente aparece en mas de un split) y estan estratificados por dispositivo. El dataset de entrenamiento contiene 195 imagenes de abdomen, 403 de brain, 146 de femur, 144 de thorax, 83 de cervix, 121 de other, 49 de spine, 115 de placenta y 33 de heart_rate; el split de validacion contiene 77, 125, 47, 43, 27, 57, 16, 36 y 14 imagenes respectivamente. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de imagenes de ecografia obstetrica 2-D en modo B sobre 9 clases del conjunto de etiquetas HASH.
- Salida de probabilidades por clase mediante softmax sobre los logits del modelo.
- Robustez a fotogramas enmascarados y bordes negros gracias al recorte previo al contenido (pixel > 10).
- Evaluacion con vistas restringidas: `core4` (abdomen, brain, femur, thorax) y vistas `native`, `native_open` y `native_restricted`.
- Inferencia mediante `AutoModelForImageClassification` de `transformers`, con utilidades de preprocesado incluidas en el repositorio (`hash_preprocessing.py`, `preprocessing.json`).
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo ni capacidades multilingues.

## Casos de uso

- Triaje de fotogramas en pipelines de ecografia point-of-care: el modelo puede etiquetar cada fotograma 2-D entrante con una de las 9 clases antes de pasarlo a modulos especializados (por ejemplo, biometria de femur o abdomen), reduciendo el volumen de imagenes que requieren revision manual.
- Control de calidad de adquisicion: detectar fotogramas etiquetados como `other` o con baja confianza para marcarlos como no aptos y solicitar una nueva captura al operador.
- Filtrado previo en estudios retrospectivos: clasificar grandes archivos de ecografias recogidas en centros de salud para construir subconjuntos por plano anatomico sin anotacion manual exhaustiva.
- Investigacion en equidad y generalizacion: el modelo sirve como referencia para medir la degradacion de rendimiento entre el dominio interno (Kisenyi 2024) y dominios externos (hash_2025, fetal_planes_db), util en estudios de sesgo por dispositivo o sitio.
- Seleccion de fotogramas para entrenamiento de modelos aguas abajo: usar las probabilidades por clase para priorizar imagenes de clases raras (`heart_rate`, `spine`, `cervix`) en la construccion de nuevos datasets.
- Prototipado de asistencia a la formacion de matronas y tecnicos: mostrar la prediccion del plano junto al fotograma en entornos simulados, siempre con un experto humano en el bucle y sin uso clinico.
- Benchmarking de modelos de vision medica ligeros: al tener 4 M de parametros y evaluacion con IC al 95 % por bootstrap a nivel de paciente, es un punto de comparacion reproducible para modelos mas grandes en la misma tarea.

## Benchmarks y rendimiento

Los resultados publicados son estimaciones puntuales con intervalos de confianza al 95 % obtenidos por bootstrap a nivel de paciente (1.000 remuestreos). Las vistas se definen como: `native` (espacio de etiquetas propio del dataset), `core4` (solo abdomen, brain, femur y thorax, con prediccion restringida a esas 4 clases), `native_open` (predicciones de clases ausentes cuentan como error) y `native_restricted` (prediccion restringida a las clases presentes).

| Conjunto | Ambito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| internal | internal | native | 435 | 0.763 (0.733-0.797) | 0.741 (0.696-0.786) | 0.725 (0.689-0.757) | 0.741 (0.696-0.786) | 0.971 (0.966-0.975) | 0.939 (0.917-0.959) | 0.719 (0.685-0.759) |
| internal | internal | core4 | 278 | 0.960 (0.938-0.981) | 0.942 (0.911-0.973) | 0.942 (0.909-0.973) | 0.942 (0.911-0.973) | 0.988 (0.981-0.994) | 0.998 (0.995-1.000) | 0.943 (0.911-0.973) |
| hash_2025 | primary | native | 127 | 0.740 (0.672-0.813) | 0.746 (0.661-0.821) | 0.732 (0.644-0.803) | 0.746 (0.661-0.821) | 0.968 (0.959-0.977) | 0.954 (0.925-0.976) | 0.691 (0.611-0.775) |
| hash_2025 | primary | core4 | 72 | 0.875 (0.800-0.944) | 0.882 (0.827-0.939) | 0.821 (0.717-0.917) | 0.882 (0.827-0.939) | 0.965 (0.944-0.984) | 0.989 (0.973-0.998) | 0.812 (0.712-0.912) |
| fetal_planes_db | primary | native | 2395 | 0.700 (0.665-0.732) | 0.627 (0.604-0.648) | 0.619 (0.595-0.642) | 0.627 (0.604-0.648) | 0.928 (0.923-0.934) | 0.895 (0.882-0.907) | 0.592 (0.555-0.627) |
| fetal_planes_db | primary | core4 | 1313 | 0.905 (0.885-0.923) | 0.922 (0.903-0.937) | 0.881 (0.857-0.902) | 0.922 (0.903-0.937) | 0.972 (0.966-0.977) | 0.990 (0.985-0.994) | no disponible en el fragmento |

Mejor validacion en HASH 2024 (split de validacion): accuracy 0.769, balanced accuracy 0.753, macro-F1 0.745. No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 4,06 M de parametros (aproximadamente 16 MB de pesos) mas activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor entreno en una NVIDIA L4; para inferencia son suficientes GPUs de gama baja (GTX 1650, RTX 3050, RTX 4090) o incluso CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `AutoModelForImageClassification`; el pipeline `image-classification` es compatible con `endpoints_compatible`; no se documentan conversiones a ONNX, TensorRT, llama.cpp ni Ollama (son formatos para LLM, no aplicables directamente).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y la entrada 224x224 se espera latencia de milisegundos por imagen en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas frente a otros modelos de clasificacion de planos de ecografia fetal en la informacion proporcionada. A modo de referencia estructural:

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HASH24 plane efficientnet-b0 | 4.061.093 | 224x224, 3 canales | 9 (HASH) | marconi-lab-restricted | Hugging Face |
| google/efficientnet-b0 (base) | ~5,3 M (referencia) | 224x224, 3 canales | 1.000 (ImageNet-1k) | Apache 2.0 (referencia) | Hugging Face |
| Otros clasificadores de planos fetales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card advierte que no es un dispositivo medico, no ha sido validada prospectivamente y no debe usarse para decisiones clinicas.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se manifiesta como falsos positivos de plano; por ejemplo, un fotograma de `other` puede clasificarse como `brain` con confianza alta.
- Desbalance de clases severo en entrenamiento (`heart_rate` con 33 imagenes, `spine` con 49 frente a `brain` con 403), lo que limita el rendimiento en clases raras.
- Degradacion en dominios externos: el accuracy nativo cae de 0.763 (internal) a 0.740 (hash_2025) y 0.700 (fetal_planes_db), y el Kappa baja de 0.719 a 0.592, con balanced accuracy de 0.627 en fetal_planes_db.
- Sesgo por dispositivo y sitio: el entrenamiento proviene de un unico centro (Kisenyi Health Centre IV, Kampala) y tres modelos de equipo concretos; no hay garantia de generalizacion a otros fabricantes, ajustes de ganancia o poblaciones.
- Restricciones de licencia: `marconi-lab-restricted` (`license: other`); no se detallan los terminos exactos, por lo que el uso comercial no esta autorizado de forma explicita y requiere consulta al autor.
- Dependencia del preprocesado: es obligatorio aplicar el mismo pipeline (recorte a pixel > 10, gris replicado a 3 canales, pad cuadrado, resize 224x224, normalizacion con media y desviacion especificas); saltarse un paso degrada las predicciones.
- Sin soporte multilingue ni textual: no es un modelo de lenguaje y no tiene capacidades de generacion, razonamiento o tool calling.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-plane-efficientnet-b0
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Modelo base: https://huggingface.co/google/efficientnet-b0
- Archivos de preprocesado incluidos en el repo: `hash_preprocessing.py`, `preprocessing.json` (accesibles via `huggingface_hub.hf_hub_download`)
- Otros enlaces (paper, blog, demo, repositorio de codigo): no disponibles en la informacion proporcionada.
