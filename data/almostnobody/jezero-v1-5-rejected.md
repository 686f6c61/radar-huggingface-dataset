# AlmostNobody/jezero-v1.5-rejected

## Resumen

Jezero v1.5 es un modelo de segmentación semántica de imágenes de terreno marciano, desarrollado por el usuario AlmostNobody, que se publica explícitamente como experimento rechazado. Se trata de una U-Net denominada MarsUNet, entrenada desde cero sobre el dataset AI4MARS (imágenes de Curiosity en el cráter Gale), con 3.771.804 parámetros y cuatro clases de terreno: Soil, Bedrock, Sand y Big Rock. Su propósito original era mejorar la detección de rocas grandes respecto a la versión previa jezero-2.4m.

El interés de este repositorio no reside en su utilidad para inferencia, sino en su valor como resultado negativo documentado y reproducible. El autor archiva pesos, métricas, registro de entrenamiento y código recuperado para demostrar que ampliar el conjunto de datos (de un subconjunto de 3.000 imágenes a las ~18.000 etiquetadas) y aumentar la capacidad del modelo no garantizan una mejora: el mean IoU cayó de 0,751 a 0,368 bajo la misma evaluación.

La causa raíz identificada es un desajuste entre el protocolo de entrenamiento (recortes nativos de 256x256, la mitad centrados en píxeles de Big Rock) y el de evaluación (fotograma completo reescalado a 256x256), que provoca un fuerte sesgo previo hacia la clase Big Rock. El modelo no debe usarse en producción; el modelo operativo es jezero-2.4m.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarsUNet (U-Net con bloques residuales, GroupNorm(8)+SiLU, conexiones skip, bloque de contexto depthwise dilatado y decodificador con upsample nearest) |
| Parametros totales | 3.771.804 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors |
| Entrada / salida | Imagen 256x256 RGB / máscara de segmentación semántica de 4 clases (Soil, Bedrock, Sand, Big Rock) más píxel ignorado 255 |
| Tarea (pipeline) | image-segmentation |
| Dataset de entrenamiento | hassanjbara/AI4MARS |
| Anchos de capa | 40/80/160/240 |

## Arquitectura y entrenamiento

El modelo es una U-Net de 3,77 M de parámetros con anchos de canal 40/80/160/240, bloques residuales, normalización GroupNorm de 8 grupos con activación SiLU, conexiones skip, un bloque de contexto depthwise dilatado y un decodificador con interpolación nearest. Se entrenó desde cero con AdamW (lr 6e-4, weight decay 0,01 sin aplicar a normas ni sesgos), warmup de 100 pasos y decaimiento coseno, durante 10 épocas con batch size 32 sobre una única GPU T4 de Kaggle (~447 s por época, ~75 minutos totales).

La función de pérdida combina CrossEntropy (ignore_index=255, pesos de clase inversos a la raíz cuadrada) con una soft Dice ponderada por 1,5. La precisión fue AMP fp16 con recorte de gradiente a 1,0. Como aumento de datos se aplicaron volteo horizontal (imagen y máscara) y color jitter solo sobre la imagen. A diferencia de la versión v1, se usó el split de entrenamiento completo (~18.000 imágenes etiquetadas) en lugar de un subconjunto de 3.000, se cambió el protocolo de vistas (recortes nativos aleatorios de 256x256 con el 50 % centrados en Big Rock durante entrenamiento, fotograma completo reescalado a 256x256 en validación) y se calcularon los pesos de clase a partir de la distribución de los recortes en vez de la del fotograma completo.

## Capacidades

- Segmentación semántica de imágenes de terreno marciano en cuatro clases: Soil, Bedrock, Sand y Big Rock.
- Modelo puramente de visión; no dispone de generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- Salida de máscara con píxel ignorado (255) para regiones excluidas de la evaluación, como hardware del rover, horizonte y terreno más allá de 30 m.
- Entrenado específicamente para la detección de rocas grandes (Big Rock), aunque con resultados deficientes en esta versión.

## Casos de uso

- Archivo de resultados negativos para investigación: el repositorio permite reproducir y auditar por qué ampliar datos y capacidad empeoró el rendimiento, sirviendo como referencia metodológica en estudios de ablación.
- Análisis de desajuste de protocolo train/eval: útil para estudiar cómo un protocolo de recortes centrados en una clase minoritaria induce sesgo previo y cómo detectarlo mediante el análisis de predicciones sobre píxeles ignorados.
- Estudio de desequilibrio de clases en segmentación: los registros de precisión/recall de Big Rock (recall 0,44–0,58 con precisión 0,07) documentan el comportamiento de la pérdida Dice ponderada ante clases minoritarias.
- Referencia para diseño de pipelines de segmentación planetaria: la comparación con jezero-2.4m (0,751 mIoU frente a 0,368) sirve para justificar decisiones de protocolo en proyectos de traversability para rovers.
- Docencia y formación en visión por computador: ejemplo real de sobreajuste, deriva de validación y evaluación con "varita" común entre versiones.
- Benchmark de protocolo de evaluación: la métrica de fracción de píxeles predichos sobre GT ignorado (Soil 51,4 %, Bedrock 74,7 %, Sand 48,5 %, Big Rock 92,1 %) puede reutilizarse como diagnóstico en otros modelos de segmentación.

## Benchmarks y rendimiento

Evaluación con el mismo protocolo para ambos modelos: AI4MARS `test_min3`, 322 imágenes validadas por expertos, fotograma completo 256x256, IoU por matriz de confusión excluyendo píxeles 255.

| Metrica | v1 (jezero-2.4m, publicado) | v1.5 (este repo, rechazado) |
|---|---|---|
| mean IoU | 0,751 | 0,368 |
| Pixel accuracy | 0,928 | 0,635 |
| Soil IoU | 0,889 | 0,479 |
| Bedrock IoU | 0,881 | 0,563 |
| Sand IoU | 0,810 | 0,412 |
| Big Rock IoU | 0,422 | 0,019 |
| Parametros | 2.416.356 | 3.771.804 |
| Imagenes de entrenamiento | subconjunto de 3.000 | ~18.000 etiquetadas |
| Epocas | 20 | 10 |
| Tiempo de pared | ~25 min | ~75 min |

Registro de validación de v1.5 por época (mejor checkpoint en época 6, mIoU 0,425; Big Rock precisión/recall 0,10/0,46):

| Epoca | Loss | Val mIoU | Soil | Bedrock | Sand | Big Rock | BR P/R |
|---|---|---|---|---|---|---|---|
| 01 | 1,880 | 0,226 | 0,20 | 0,57 | 0,10 | 0,04 | 0,05/0,14 |
| 02 | 1,425 | 0,335 | 0,37 | 0,71 | 0,22 | 0,04 | 0,06/0,09 |
| 03 | 1,260 | 0,412 | 0,56 | 0,71 | 0,29 | 0,09 | 0,12/0,27 |
| 04 | 1,151 | 0,377 | 0,48 | 0,70 | 0,27 | 0,06 | 0,07/0,44 |
| 05 | 1,076 | 0,382 | 0,49 | 0,68 | 0,28 | 0,07 | 0,07/0,58 |
| 06 | 1,015 | 0,425 | 0,54 | 0,74 | 0,33 | 0,09 | 0,10/0,46 |
| 07 | 0,944 | 0,406 | 0,52 | 0,74 | 0,29 | 0,08 | 0,08/0,42 |
| 08 | 0,929 | 0,415 | 0,54 | 0,72 | 0,32 | 0,08 | 0,09/0,41 |
| 09 | 0,867 | 0,406 | 0,51 | 0,75 | 0,29 | 0,09 | 0,10/0,40 |
| 10 | 0,857 | 0,423 | 0,54 | 0,75 | 0,31 | 0,10 | 0,12/0,34 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en fp16 para 3,77 M de parámetros y entradas de 256x256. No se han publicado mediciones exactas.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; el entrenamiento se realizó en una T4 de Kaggle.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo GTX 1650, RTX 3050 y superiores).
- Opciones de despliegue: PyTorch nativo (librería declarada: pytorch); no se documentan exportaciones a ONNX, TorchScript, vLLM, llama.cpp, Ollama ni TGI, que no aplican o no están soportadas.
- Latencia y throughput: no disponibles. El coste de entrenamiento fue de ~447 s por época en T4 con 32 de batch.
- Advertencia: el propio autor indica explícitamente "DO NOT USE FOR INFERENCE".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mIoU (test_min3) | Licencia | Estado |
|---|---|---|---|---|---|
| jezero-2.4m (v1) | 2.416.356 | Imagen 256x256 | 0,751 | MIT | Publicado y operativo |
| jezero-v1.5-rejected (este) | 3.771.804 | Imagen 256x256 | 0,368 | MIT | Rechazado, no usar |
| Otras U-Net de segmentacion de AI4MARS | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada. La única comparación documentada es interna entre v1 y v1.5.

## Limitaciones y advertencias

- Modelo rechazado: no debe usarse para inferencia ni en producción; el autor lo declara explícitamente.
- Desajuste de protocolo train/eval: el entrenamiento con recortes nativos centrados en Big Rock y la evaluación con fotograma completo reescalado provocan una caída de rendimiento de 0,751 a 0,368 de mIoU.
- Sesgo previo hacia Big Rock: el 92,1 % de los píxeles predichos como Big Rock caen sobre GT ignorado; la precisión de Big Rock es de 0,07–0,12 con recall de hasta 0,58, lo que indica sobrepredicción.
- Sobreajuste: la pérdida de entrenamiento desciende hasta 0,857 mientras la validación se estanca en ~0,42 desde la época 4.
- Desplazamiento de distribución: el modelo fue entrenado con imágenes de Curiosity (cráter Gale) pero nombrado por el cráter Jezero de Perseverance; no hay garantía de generalización a otros dominios marcianos.
- Clases desequilibradas: Big Rock es una clase minoritaria con IoU de 0,019 en la evaluación final.
- Riesgo de alucinación en segmentación: el modelo rellena territorio no visto con su clase previa dominante (roca), produciendo máscaras incorrectas en regiones fuera de la distribución de entrenamiento.
- Restricciones de licencia: MIT permite uso comercial, pero el estado de experimento rechazado desaconseja cualquier uso práctico.
- Reproducibilidad: el repositorio incluye código de entrenamiento recuperado y registro verbatim, pero el tamaño del repo figura como 0,0 GB, por lo que la disponibilidad efectiva de los pesos debe verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/AlmostNobody/jezero-v1.5-rejected
- Modelo operativo jezero-2.4m: https://huggingface.co/AlmostNobody/jezero-2.4m
- Dataset AI4MARS: https://huggingface.co/datasets/hassanjbara/AI4MARS
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
