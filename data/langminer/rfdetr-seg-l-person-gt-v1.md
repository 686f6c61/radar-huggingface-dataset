# langminer/rfdetr-seg-l-person-gt-v1

## Resumen

RF-DETR-Seg Large person GT-v1 es un modelo de segmentacion de instancias de una sola clase (`person`) desarrollado por el usuario langminer sobre la arquitectura RF-DETR de Roboflow. Se trata de un ajuste fino completo del checkpoint `roboflow/rf-detr-seg-large`, que emplea un encoder DINOv2 windowed small y opera a una resolucion de 504 px. El modelo genera mascaras de instancia por persona, no etiquetas semanticas globales.

La particularidad del modelo es que se ha entrenado exclusivamente con mascaras anotadas manualmente (sin pseudo-etiquetas generadas por SAM) sobre un conjunto de 25.597 imagenes de entrenamiento y 2.000 de validacion, procedentes de LV-MHP-v2, OCHuman y COCO 2017 val2017. El resultado es un detector-segmentador especializado en personas, incluyendo escenarios de oclusion y solapamiento, con un mAP de mascara 50:95 de 0,827 en el split de validacion.

Es relevante para desarrolladores que necesitan un componente ligero y especializado de segmentacion de personas dentro de pipelines de vision por computador, con licencia Apache-2.0 y un tamano de repositorio de 0,1 GB que facilita su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (transformer detector con encoder DINOv2 windowed small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, resolucion de entrada 504 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoint PyTorch (`checkpoint_best_ema.pth`) |
| Clases | 1 (`person`) |
| Resolucion de entrada | 504 px |
| Modelo base | roboflow/rf-detr-seg-large |
| Libreria | rfdetr |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RF-DETR en su variante de segmentacion (`RFDETRSegLarge`), un detector transformer con encoder de vision DINOv2 windowed small y salida de mascaras de instancia. Se ha realizado un ajuste fino completo de la red, sin congelar el encoder y sin LoRA, partiendo de los pesos de `roboflow/rf-detr-seg-large`.

El entrenamiento empleo el dataset `langminer/rfdetr-person-seg-gt-mix`, compuesto por 25.597 imagenes de entrenamiento (65.325 mascaras) y 2.000 de validacion (4.864 mascaras). Las fuentes son LV-MHP-v2 (18.903 imagenes de entrenamiento, hasta 26 personas por foto), OCHuman (4.231 imagenes con personas ocluidas y solapadas) y COCO 2017 val2017 (2.463 imagenes con `iscrowd` excluido). La configuracion fue AdamW con learning rate 5e-5 para encoder y cabeza, 1 epoch de warm-up, weight decay 1e-4, batch efectivo de 16 (4 x 4 de acumulacion de gradiente), 6 epochs, EMA con decaimiento 0,993, jitter de escala multiescala por batch y semilla 0. Los pesos publicados corresponden a `checkpoint_best_ema.pth`, el EMA del mejor epoch (el ultimo).

## Capacidades

- Segmentacion de instancias de personas: devuelve mascaras individuales por persona (`det.mask` con forma `(n, H, W)`), no una mascara semantica agregada.
- Manejo de escenas con multiples personas: el dataset de entrenamiento incluye hasta 26 personas por imagen (LV-MHP-v2).
- Personas ocluidas y solapadas: entrenado con OCHuman para este tipo de escenarios.
- Deteccion de cajas delimitadoras asociadas a cada mascara (el modelo reporta box mAP ademas de mask mAP).
- Umbral de confianza configurable en inferencia (`threshold`, con 0,15 recomendado en la model card).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues: es un modelo puramente de vision.

## Casos de uso

- Analisis de aforo y conteo de personas: el modelo segmenta cada persona de forma individual, lo que permite contar instancias en escenas con muchas personas (hasta 26 por imagen en entrenamiento) y filtrar por area de mascara.
- Moderacion de contenido y privacidad: generar mascaras de persona para anonimizar rostros o cuerpos (desenfoque, pixelado) en imagenes antes de su publicacion o almacenamiento.
- Edicion de imagen y reencuadre automatico: usar las mascaras de instancia para recortar, recolocar o aplicar efectos selectivos sobre personas en pipelines de edicion.
- Control de calidad en vigilancia y retail: detectar y segmentar personas en camaras para analisis de trafico peatonal, zonas de ocupacion o cumplimiento de distancias.
- Preprocesado para modelos de reidentificacion o analisis de pose: las mascaras de persona sirven como region de interes para recortar individuos antes de pasarlos a un modelo de pose, reidentificacion o atributos.
- Datos sinteticos y aumentacion: extraer recortes con mascara alfa de personas para componer escenas sinteticas o aumentar datasets de entrenamiento de otros modelos.
- Verificacion de cobertura facial en pipelines de reconocimiento: la model card reporta que en PIPA test split 3 el 99,35% de los rostros recibieron una mascara de persona propia a confianza 0,15, lo que lo hace util como paso previo de asociacion rostro-persona.

## Benchmarks y rendimiento

Resultados en el split de validacion (2.000 fotos):

| Epoch | Mask mAP 50:95 | Mask mAP 50 | Box mAP 50:95 | Precision | Recall |
|---|---|---|---|---|---|
| 1 | 0,804 | 0,959 | 0,828 | 0,903 | 0,946 |
| 6 | 0,827 | 0,972 | 0,852 | 0,935 | 0,963 |

Resultado adicional en PIPA test split 3 (4.972 fotos, 8.251 rostros) a confianza 0,15: el 99,35% de los rostros recibio una mascara de persona propia, frente al 99,14% del RF-DETR-Seg L original a confianza 0,25.

No se han publicado resultados de benchmarks adicionales (COCO, LVIS, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 0,1 GB, lo que sugiere un modelo de tamano moderado apto para GPU consumer, pero no se especifica el consumo exacto.
- GPU recomendadas: no disponible. Al estar basado en RF-DETR-Seg Large con encoder DINOv2 small, es esperable que funcione en GPUs consumer de gama media-alta (RTX 3060 o superior), aunque no hay datos confirmados.
- Cabe en GPU consumer: probablemente si, sin datos oficiales.
- Opciones de despliegue: libreria `rfdetr` (Python), con carga via `RFDETRSegLarge(pretrain_weights="checkpoint_best_ema.pth", num_classes=1, trust_checkpoint=True)`. No se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Clase(s) | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| langminer/rfdetr-seg-l-person-gt-v1 | 1 (`person`) | no disponible | 504 px | Apache-2.0 | Hugging Face |
| roboflow/rf-detr-seg-large | multiple (COCO) | no disponible | 504 px (base) | Apache-2.0 | Hugging Face / Roboflow |
| SAM (Segment Anything) | generico (prompt-based) | no disponible | variable | Apache-2.0 (SAM) | Meta AI |

El modelo se distingue del RF-DETR-Seg Large original por estar especializado en una sola clase y entrenado solo con anotaciones manuales, lo que segun la model card mejora ligeramente la cobertura de mascaras de persona en PIPA (99,35% frente a 99,14%). Frente a SAM, no requiere prompts y devuelve directamente instancias de persona, a costa de no segmentar otras clases.

## Limitaciones y advertencias

- Modelo de una sola clase: solo segmenta `person`; no detecta ni segmenta otras categorias.
- Sesgos del dataset: entrenado con LV-MHP-v2, OCHuman y COCO 2017 val2017, por lo que hereda los sesgos de composicion, geografia y condiciones de captura de esas fuentes.
- Riesgo de falsos positivos y negativos en escenas no representadas (personas muy pequenas, condiciones de baja luz, dominios muy distintos a los de entrenamiento).
- Umbral de confianza: la model card recomienda 0,15, mas bajo que el 0,25 usado en el modelo base; un umbral bajo incrementa la tasa de falsos positivos.
- Licencia de los datos: los pesos son Apache-2.0, pero las imagenes de entrenamiento (LV-MHP-v2, OCHuman, COCO) mantienen sus propios terminos, lo que puede afectar a usos comerciales que requieran revisar la procedencia de los datos.
- Sin informacion sobre cuantizacion, latencia ni despliegue en entornos de produccion.
- No es un modelo multimodal ni linguistico: no admite texto ni instrucciones en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/langminer/rfdetr-seg-l-person-gt-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/langminer/rfdetr-person-seg-gt-mix
- Modelo base: https://huggingface.co/roboflow/rf-detr-seg-large
- Libreria rfdetr: no disponible en la informacion proporcionada.
