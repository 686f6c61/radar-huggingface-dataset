# Antinet/metal-surface-detector

## Resumen

Antinet/metal-surface-detector es un modelo de deteccion de objetos basado en RT-DETRv2-R18, ajustado por el usuario Antinet a partir del checkpoint PekingU/rtdetr_v2_r18vd. Su tarea es localizar y clasificar siete tipos de defectos superficiales en imagenes de camara de chapa de acero laminada en frio: inclusion, dent, oil spot, pit, punching hole, linear mark y macular spot. El problema que aborda es la inspeccion automatica de superficies metalicas en entornos industriales, donde la revision manual es lenta y propensa a errores.

El modelo se entrena sobre una version depurada del dataset CR7-DET (4.140 imagenes originales de una acero en China), reorganizada en 4.203 tiras de 400 x 128 pixeles: 2.936 de entrenamiento, 506 de validacion y 761 de test. Con aproximadamente 20,1 millones de parametros y pesos en safetensors, es un modelo ligero orientado a inferencia en produccion o en equipos de inspeccion. Su relevancia actual radica en que demuestra un flujo de trabajo completo de curacion de datos (eliminacion de duplicados espejados, separacion de cajas multiples y agrupacion de imagenes similares para evitar fuga de datos) aplicado a un caso industrial concreto, con metricas honestas y limitaciones documentadas de forma explicita.

La segunda version, publicada a finales de 2026, mejora la AP50 media de 0,891 a 0,913 sobre el mismo conjunto de test y detecta el 85% de los defectos marcados con un 88% de precision en sus marcas, aunque el propio autor advierte de que no sustituye a un inspector humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 (detector de objetos transformer-based, real-time DETR), backbone R18 (ResNet-18) segun el modelo base PekingU/rtdetr_v2_r18vd |
| Parametros totales | 20.115.984 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada 1216 x 384 pixeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un RT-DETRv2-R18: un detector de objetos de tipo DETR en tiempo real que combina un backbone convolucional ResNet-18 con un decoder transformer para predecir cajas y clases sin necesidad de anchors ni supresion no maxima. El checkpoint base es PekingU/rtdetr_v2_r18vd y el ajuste fino lo realiza Antinet para la tarea de deteccion de defectos en acero laminado en frio. La entrada se redimensiona a 1216 x 384 pixeles (frente a 800 x 256 en la primera version), y las cajas se devuelven en coordenadas de pixel (izquierda, arriba, derecha, abajo).

El entrenamiento parte del dataset CR7-DET (4.140 imagenes, licencia CC BY 4.0, de Shengquan Jiang y Xiaoyu Wang), pero con una curacion previa relevante: se eliminan copias espejadas (en aproximadamente el 92% de las imagenes solo las 128 filas centrales de 400 son reales, con el resto repetido invertido), se separan en cajas independientes los focos que antes compartian una misma marca (con umbral de 6 pixeles limpios entre focos y un maximo de 12 piezas por marca) y se agrupan imagenes de la misma pieza de acero por similitud de textura para evitar fuga entre particiones. El resultado son 4.203 tiras: 2.936 de entrenamiento, 506 de validacion y 761 de test. Se entrenaron 8 rondas y se eligio la ultima, la mejor en validacion. No se documenta uso de RLHF ni DPO, lo cual es coherente con un modelo de deteccion.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica siete clases de defectos superficiales en chapa de acero laminada en frio (inclusion, dent, oil spot, pit, punching hole, linear mark, macular spot).
- Localizacion precisa mediante cajas delimitadoras en coordenadas de pixel, con puntuacion de confianza por deteccion.
- Umbral de confianza configurable en postprocesado (el autor recomienda 0,55, elegido sobre validacion).
- Inferencia con `transformers` usando `AutoImageProcessor` y `RTDetrV2ForObjectDetection`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, capacidad de agentes ni soporte multilingue documentado.

## Casos de uso

- Inspeccion asistida de chapa en linea de produccion: el modelo analiza tiras de 400 x 128 pixeles de la camara de linea y marca las zonas sospechosas para que un operario las revise, con el umbral de 0,55 calibrado por el autor y un 85% de deteccion de defectos marcados.
- Preliminar en control de calidad: filtrar imagenes de bobina antes de la revision humana, priorizando las que contienen inclusiones, pits o marcas lineales, las clases con mayor tasa de fallo, para reducir el tiempo de inspeccion.
- Monitorizacion de defectos recurrentes por bobina: al acumular detecciones por clase y posicion en tiras consecutivas se pueden identificar patrones de desgaste de rodillos o problemas de refrigeracion, aunque el dataset no etiqueta la bobina de origen.
- Integracion en pipelines de vision industrial: el modelo se carga con `transformers` y se ejecuta en lotes de tiras, lo que permite incrustarlo en un sistema de adquisicion existente con PyTorch y procesar imagenes de 1216 x 384 en unos 0,12 s por imagen en un Apple M4.
- Prototipado rapido de sistemas de inspeccion: al ser un ajuste de RT-DETRv2-R18 con 20,1 millones de parametros y licencia Apache 2.0, sirve como linea base reproducible para comparar con otros detectores antes de invertir en datos propios.
- Investigacion en deteccion de defectos superficiales: el modelo y su documentacion de curacion de datos (eliminacion de espejados, separacion de cajas, agrupacion por textura) constituyen una referencia metodologica para evitar fuga de datos en datasets industriales.

## Benchmarks y rendimiento

Resultados sobre 761 tiras de test no usadas en entrenamiento ni en seleccion. Un defecto cuenta como detectado si la clase es correcta, las cajas se solapan al menos al 50% y la puntuacion es al menos 0,55.

| Defecto | En test | Detectados | Perdidos | Erroneos | AP50 | AP50 v1 |
|---|---:|---:|---:|---:|---:|---:|
| inclusion | 172 | 123 | 49 | 27 | 0,770 | 0,715 |
| dent | 108 | 103 | 5 | 3 | 0,970 | 0,972 |
| oil spot | 203 | 179 | 24 | 29 | 0,942 | 0,869 |
| pit | 128 | 103 | 25 | 26 | 0,848 | 0,823 |
| punching hole | 109 | 109 | 0 | 2 | 1,000 | 1,000 |
| linear mark | 188 | 147 | 41 | 24 | 0,897 | 0,891 |
| macular spot | 139 | 128 | 11 | 6 | 0,966 | 0,970 |
| **Total** | **1.047** | **892** | **155** | **117** | **0,913** | **0,891** |

Metricas agregadas: 85% de defectos detectados (intervalo de confianza del 95%: 81% a 89%), 88% de marcas correctas, AP50 media de 0,913 (IC 95%: 0,885 a 0,937). La mejora de AP50 media frente a la primera version tiene un IC 95% de 0,006 a 0,037. La primera version, evaluada con las marcas originales de CR7-DET, obtuvo 0,907, cifra no comparable con la actual porque las anotaciones cambiaron. En validacion: 0,856 para la v1, 0,875 solo con la resolucion mayor y 0,895 con resolucion mayor y cajas nuevas. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros benchmarks generales, al no ser aplicables a un modelo de deteccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 20,1 millones de parametros en fp32 (unos 80 MB de pesos) mas activaciones a 1216 x 384, cabe holgadamente en GPUs de consumo de 8 GB o menos.
- GPU recomendadas: no disponibles en la documentacion; por tamano, cualquier GPU con al menos 8 GB de VRAM es suficiente (RTX 3060, RTX 4070, RTX 4090), y tambien A100 o H100 para despliegues por lotes a gran escala.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 8 GB o mas, aunque el autor no publica mediciones de VRAM.
- Opciones de despliegue: `transformers` con PyTorch (documentado en la model card); endpoints de Hugging Face (`endpoints_compatible`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector de objetos de este tipo.
- Latencia: aproximadamente 0,12 s por imagen en el procesador de un Apple M4 (frente a 0,06 s de la primera version a 800 x 256). No se publica throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP50 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Antinet/metal-surface-detector (v2) | 20,1 M | 1216 x 384 | 0,913 (CR7-DET depurado) | Apache 2.0 | Hugging Face |
| Antinet/metal-surface-detector v1 (revision 7146c5d8) | no disponible | 800 x 256 | 0,907 (CR7-DET original); 0,856 en validacion v2 | Apache 2.0 | Hugging Face |
| PekingU/rtdetr_v2_r18vd (modelo base) | no disponible | no disponible | no disponible para esta tarea (COCO) | no disponible | Hugging Face |

No se dispone de resultados publicados de otros detectores de defectos de acero comparables en la informacion proporcionada; las cifras de AP50 del modelo y de su version anterior no son directamente comparables con trabajos que usen las anotaciones originales de CR7-DET.

## Limitaciones y advertencias

- Inclusion y pit son las clases mas debiles (AP50 de 0,770 y 0,848 respectivamente); ambos defectos suelen medir solo entre 15 y 20 pixeles de ancho.
- El dataset no indica de que bobina de acero proviene cada imagen, por lo que imagenes de una misma bobina pueden aparecer en entrenamiento y test; se esperan puntuaciones inferiores en bobinas nuevas.
- Todas las imagenes provienen de una unica empresa; no se han probado otras acerias, camaras, iluminaciones ni metales. Es imprescindible validar el modelo con imagenes propias antes de usarlo.
- Cada tira contiene al menos un defecto marcado, de modo que las tasas de falsos positivos sobre acero limpio no se han medido.
- El modelo se pierde aproximadamente 15 de cada 100 defectos marcados y el 12% de sus marcas son erroneas; el autor indica que puede apoyar a un inspector, no sustituirlo.
- Algunas imagenes muestran un segundo tipo de defecto sin marcar, por lo que parte de los falsos positivos registrados podrian ser defectos reales.
- Las cajas deben generarse sobre tiras de 400 x 128 pixeles a una escala similar, dado que el modelo redimensiona toda entrada a 1216 x 384.
- Los resultados no son comparables con papers que usen las imagenes originales de CR7-DET sin la curacion aplicada.
- La licencia Apache 2.0 permite uso comercial, pero el dataset CR7-DET se distribuye bajo CC BY 4.0, que exige atribucion; no se incluyen imagenes del dataset en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Antinet/metal-surface-detector
- Dataset CR7-DET (DOI): https://doi.org/10.5281/zenodo.14264153
- Licencia del dataset CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Revision de la primera version: `7146c5d83b7bd724b8b9e047f9a372173e8a747d` (disponible en el mismo repositorio mediante `revision=` en `from_pretrained`)
