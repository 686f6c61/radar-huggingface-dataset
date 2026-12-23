# AlmostNobody/jezero-v1.5-rejected

## Resumen

Jezero v1.5-rejected es un experimento fallido de segmentacion semantica de terreno marciano, publicado de forma deliberada por su autor (AlmostNobody) para archivar un resultado negativo verificable. El modelo es una U-Net residual denominada `MarsUNet`, entrenada desde cero sobre el dataset AI4MARS (imagenes de Curiosity en el crater Gale) para clasificar pixeles en cuatro clases: Soil, Bedrock, Sand y Big Rock. Con 3.771.804 parametros, es una version mas ancha que el modelo operativo `jezero-2.4m` (2.416.356 parametros).

La relevancia de esta ficha no es su rendimiento, sino su valor como caso de estudio de reproducibilidad: el autor demuestra que ampliar los datos de 3.000 a unas 18.000 imagenes y aumentar la capacidad del modelo degrada el mIoU de 0,751 a 0,368 bajo la misma evaluacion. La causa raiz identificada es un desajuste entre el protocolo de entrenamiento (recortes nativos de 256x256, la mitad centrados en pixeles de Big Rock) y el de evaluacion (fotograma completo reescalado a 256x256), combinado con un fuerte sesgo previo hacia la clase Big Rock.

El repositorio incluye pesos, metricas, registro de entrenamiento y codigo recuperado. El propio autor advierte explicitamente que no debe usarse para inferencia y remite al modelo operativo `jezero-2.4m`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarsUNet (U-Net residual con bloques residuales, GroupNorm(8)+SiLU, conexiones skip, bloque de contexto depthwise dilatado y decodificador con upsampling nearest) |
| Parametros totales | 3.771.804 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada 256x256) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La red es una U-Net residual con anchos de canal 40/80/160/240, bloques residuales con GroupNorm de 8 grupos y activacion SiLU, conexiones skip entre encoder y decoder, un bloque de contexto depthwise dilatado y un decodificador con upsampling por vecino mas cercano. Se entrena desde cero (no hay preentrenamiento) sobre el split de entrenamiento completo de AI4MARS, aproximadamente 18.000 imagenes etiquetadas, frente al subconjunto de 3.000 imagenes usado en la version v1.

El entrenamiento usa AdamW con learning rate 6e-4, weight decay 0,01 (sin aplicar a normas ni sesgos), warmup de 100 pasos y decaimiento coseno, precision mixta fp16 con recorte de gradiente a 1,0, batch de 32 y 10 epocas (unas 447 s por epoca en una T4 de Kaggle, aproximadamente 75 minutos en total). La funcion de perdida combina CrossEntropy con `ignore_index=255` y pesos de clase inversos a la raiz cuadrada, mas 1,5 veces soft Dice. El aumento de datos consiste en volteo horizontal conjunto de imagen y mascara y color jitter solo sobre la imagen.

La innovacion metodologica, mas bien el hallazgo, es el desajuste de protocolo: el entrenamiento usa recortes nativos de 256x256 (50% centrados en pixeles de Big Rock) mientras que la validacion y el test usan el fotograma completo reescalado a 256x256, lo que presenta texturas a aproximadamente un cuarto de la escala vista en entrenamiento. Ademas, los pesos de clase se calcularon sobre la distribucion de los recortes y no sobre la del fotograma completo.

## Capacidades

- Segmentacion semantica de imagenes de terreno marciano en cuatro clases: Soil, Bedrock, Sand y Big Rock.
- Salida densa por pixel (mapa de segmentacion) a resolucion de entrada 256x256.
- Entrenamiento completamente desde cero sobre AI4MARS, sin pesos preentrenados.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas: es un modelo puramente de vision.
- No soporta tool calling, function calling ni uso como agente.
- No tiene capacidades multilingues ni modo de razonamiento.
- Capacidad especial: ninguna utilizable en produccion; el modelo esta archivado como resultado negativo y el autor prohibe su uso para inferencia.

## Casos de uso

- Estudio de reproducibilidad y resultados negativos: el repositorio permite verificar que ampliar datos y capacidad no garantiza mejora en segmentacion de terreno, con registro de entrenamiento, metricas y codigo incluidos.
- Analisis de desajuste de protocolo train/eval: sirve como ejemplo documentado de como cambiar la vista de entrenamiento (recortes) respecto a la de evaluacion (fotograma completo) degrada el mIoU de 0,751 a 0,368.
- Diagnostico de colapso de clases minoritarias: el modelo ilustra un caso extremo de sobreprediccion de Big Rock (92,1% de sus pixeles caen sobre GT ignorado; recall 0,58 con precision 0,07 en la epoca 5).
- Diseno de funciones de perdida con clases desbalanceadas: el experimento documenta el efecto de subir el peso de Dice de 1,0 a 1,5 y de recalcular pesos de clase sobre la distribucion de recortes.
- Referencia academica para planificacion de misiones rover: los numeros de IoU por clase (Soil 0,479, Bedrock 0,563, Sand 0,412, Big Rock 0,019) sirven como linea base negativa frente a la que comparar futuros modelos.
- Auditoria de practicas de publicacion en Hugging Face: el repositorio es un ejemplo de etiquetado honesto (`negative-result`, `rejected-experiment`) y de trazabilidad de experimentos fallidos.

## Benchmarks y rendimiento

Evaluacion bajo el protocolo AI4MARS `test_min3` (322 imagenes validadas por expertos, fotograma completo 256x256, IoU por matriz de confusion excluyendo pixeles 255):

| Metrica | v1 (jezero-2.4m, operativo) | v1.5 (este repo, rechazado) |
|---|---|---|
| mean IoU | 0,751 | 0,368 |
| Pixel accuracy | 0,928 | 0,635 |
| Soil IoU | 0,889 | 0,479 |
| Bedrock IoU | 0,881 | 0,563 |
| Sand IoU | 0,810 | 0,412 |
| Big Rock IoU | 0,422 | 0,019 |
| Parametros | 2.416.356 | 3.771.804 |
| Imagenes de entrenamiento | subconjunto de 3.000 | split completo, ~18.000 |
| Epocas | 20 | 10 |
| Tiempo total | ~25 min | ~75 min |

Trazado de validacion de v1.5 (mejor checkpoint en epoca 6, mIoU 0,425):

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

Distribucion de predicciones sobre GT ignorado (rover, horizonte, terreno mas alla de 30 m; 65,4% de los pixeles de test son ignorados):

| Clase predicha | Fraccion de sus pixeles sobre GT ignorado |
|---|---|
| Soil | 51,4% |
| Bedrock | 74,7% |
| Sand | 48,5% |
| Big Rock | 92,1% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (3.771.804 parametros, ~15 MB de pesos) mas activaciones para entrada 256x256; no se publican mediciones exactas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una T4 de Kaggle.
- Cabe sin problema en GPU de consumo (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con la clase `MarsUNet` incluida en el repositorio; no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Advertencia: el autor prohibe explicitamente su uso para inferencia; los requisitos anteriores son estimaciones derivadas del tamano del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Datos de entrenamiento | mIoU (test_min3) | Licencia | Estado |
|---|---|---|---|---|---|
| jezero-2.4m (v1) | 2.416.356 | subconjunto de 3.000 imagenes | 0,751 | MIT | Operativo, recomendado |
| jezero-v1.5-rejected (este) | 3.771.804 | split completo ~18.000 | 0,368 | MIT | Rechazado, no usar |
| Otros modelos de segmentacion de terreno marciano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Prohibido su uso para inferencia: el autor indica explicitamente "DO NOT USE FOR INFERENCE"; el modelo operativo es `jezero-2.4m`.
- Rendimiento muy degradado: mIoU de 0,368 frente a 0,751 de la version anterior, con Big Rock IoU de 0,019 (practicamente nula).
- Sobreajuste severo al sesgo previo de clase: el modelo sobrepredice Big Rock; el 92,1% de sus pixeles de Big Rock caen sobre regiones de GT ignorado, y en la epoca 5 alcanza recall 0,58 con precision 0,07.
- Desajuste de protocolo train/eval: entrenamiento con recortes nativos de 256x256 y evaluacion con fotograma completo reescalado; las texturas se presentan a ~1/4 de escala respecto a entrenamiento.
- Colapso de clases minoritarias: Soil, Sand y Big Rock caen a menos de la mitad de su IoU respecto a v1.
- Dependencia del dataset AI4MARS: imagenes de Curiosity en el crater Gale, pese al nombre "Jezero" (crater de Perseverance); no hay garantia de transferencia a otros dominios marcianos.
- Sin validacion en terreno real de rover: no se documentan pruebas de despliegue en hardware.
- Licencia MIT: permite uso comercial segun los terminos, pero el estado de experimento rechazado desaconseja cualquier uso en produccion.
- Sin datos de sesgo demografico (no aplica), pero si sesgo de dominio por composicion del dataset y por la distribucion de recortes usada para los pesos de clase.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlmostNobody/jezero-v1.5-rejected
- Modelo operativo recomendado: https://huggingface.co/AlmostNobody/jezero-2.4m
- Dataset AI4MARS: https://huggingface.co/datasets/hassanjbara/AI4MARS
