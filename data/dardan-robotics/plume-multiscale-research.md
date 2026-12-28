# dardan-robotics/plume-multiscale-research

## Resumen

Plume multi-scale research detector es un modelo de deteccion de objetos basado en Faster R-CNN con backbone MobileNetV3 Large y FPN, desarrollado por Dardan Robotics, Inc. para localizar posibles regiones de pluma visible en imagenes de camaras (principalmente infrarrojas) en un unico fotograma. El modelo sustituye la cabeza de prediccion COCO original de TorchVision por dos clases: fondo y candidato a pluma, y se libera como paquete de investigacion con codigo de entrenamiento, evaluacion y reproduccion.

El modelo tiene aproximadamente 18,98 millones de parametros y un tamano de repositorio de 0,1 GB en formato SafeTensors. Se entrenó sobre un subconjunto de 3.033 fotogramas del dataset `dardan-robotics/plume-temporal-masks` (derivado de `samhormozian/GasLeakPlumes`) y se compara frente a un brazo de control con la misma arquitectura pero sin las modificaciones experimentales (anclas de propuesta mas pequenas, inversion de polaridad de brillo y mosaicos de entrenamiento de 2x2, 3x3 y 4x4).

Es relevante como diagnostico de investigacion sobre deteccion de plumas en entornos robóticos, pero el propio autor advierte explicitamente que no es adecuado para alarmas de fuga ni para control de robots. La licencia es CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone MobileNetV3 Large y FPN (variante 320 de TorchVision) |
| Parametros totales | 18.979.029 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision por imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin componente linguistico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | SafeTensors |

## Arquitectura y entrenamiento

El modelo parte de la implementacion de TorchVision `fasterrcnn_mobilenet_v3_large_320_fpn`, un detector de dos etapas con Region Proposal Network y backbone MobileNetV3 Large con Feature Pyramid Network. La cabeza de prediccion COCO se reemplaza por una cabeza de dos clases (fondo y candidato a pluma). El brazo experimental incorpora tres cambios respecto al control: anclas de propuesta de menor tamano, inversion de polaridad de brillo (para manejar plumas claras sobre fondo oscuro y viceversa) y mosaicos de entrenamiento de 2x2, 3x3 y 4x4 construidos exclusivamente con teselas del split de entrenamiento.

El entrenamiento usa 3.033 fotogramas sin marcar del dataset V2 (ocho grupos de escena, 44 pistas). La validacion emplea 280 fotogramas de una escena diurna y el test 1.969 fotogramas (mas 280 de validacion), con 2.783 objetos de referencia en test. La seleccion de mejor epoca se hizo por AP50 sobre validacion, y la epoca ganadora del brazo multiescala fue la 1 de 8. La evaluacion usa puntuaciones >= 0,50, IoU >= 0,50 y emparejamiento uno a uno con cajas derivadas de mascaras; AP50 ordena hasta 12 cajas por fotograma por encima de 0,01 con 101 umbrales de recall interpolados. No se menciona RLHF/DPO ni datos de entrenamiento adicionales; los mosaicos no crean emisiones medidas nuevas, segun el autor. Se indica que el entrenamiento se realizo en una GPU AWS con PyTorch 2.16.0+cu132 y TorchVision 0.29.2+cu132.

## Capacidades

- Deteccion de objetos en un unico fotograma: devuelve una lista de puntuaciones y cajas nativas [x1, y1, x2, y2] en pixeles con una unica categoria de primer plano (pluma candidata).
- Localizacion de posibles regiones de pluma visible en imagenes de camara, orientada a escenas de investigacion con vision infrarroja o visible.
- Inferencia offline en CPU y GPU; el checkpoint carga de forma estricta en SafeTensors y se verifico en tres pruebas de humo retenidas con coincidencia dentro de 0,005 respecto a la puntuacion maxima en GPU.
- Soporte multilingue: no disponible.
- Tool calling, agentes, razonamiento multi-paso, matematicas o generacion de texto: no disponible (es un detector de vision).
- Capacidades multimodales adicionales (audio, vision generativa): no disponibles.

## Casos de uso

- Analisis retrospectivo de conjuntos de imagenes de investigacion: el modelo se usa para anotar candidatos a pluma en lotes de fotogramas y priorizar la revision manual. Es adecuado porque su salida es una lista de cajas con puntuacion no calibrada, facil de integrar en un pipeline de triaje.
- Comparacion controlada de tecnicas de entrenamiento: el repositorio incluye scripts de entrenamiento (`multiscale.py`), evaluacion (`benchmark.py`), inferencia (`infer.py`) y logs de ambas ramas, lo que permite reproducir el contraste con y sin anclas pequenas, inversion de polaridad y mosaicos.
- Evaluacion de fallos por subconjunto: los resultados del autor detallan precision y recall por entorno (dia, noche, plataforma de escalera, valvulas), util para identificar dominios donde el detector no generaliza y planificar datos adicionales.
- Prototipado de vision para robotica en laboratorio: integrable en scripts de PyTorch/TorchVision (requiere solo torchvision, Pillow, NumPy y safetensors) para revisar fotogramas de camaras montadas en plataformas antes de decidir si procede analisis humano.
- Deteccion de regiones dificiles y minúsculas: con anclas mas pequenas, el brazo multiescala recupero 300 cajas de referencia adicionales respecto al control en test (614 frente a 314 emparejamientos), por lo que es un punto de partida para analizar objetos pequenos.
- Generacion de conjuntos etiquetados para digestión de datos: las detecciones sin emparejar (1.662 en el brazo multiescala) pueden emplearse como semilla de revision humana para descartar o confirmar eventos no etiquetados.
- Verificacion de pipelines de inferencia: el script `infer.py` y las pruebas de humo sirven para validar que un entorno de despliegue carga pesos SafeTensors y reproduce puntuaciones de GPU en CPU.
- Estudio academico de deteccion de gas/plumas: como linea base reproducible en investigacion con licencia CC BY 4.0, siempre que no se use como certificacion de seguridad.

## Benchmarks y rendimiento

El autor publica estos resultados en el test V2 (1.969 fotogramas, 2.783 objetos de referencia) con puntuacion >= 0,50, IoU >= 0,50 y emparejamiento uno a uno:

| Metrica (test V2, 2.783 referencias) | Control | Multi-scale |
|---|---:|---:|
| AP50 | 0,0916 | 0,1477 |
| Precision | 26,23 % | 26,98 % |
| Recall | 11,28 % | 22,06 % |
| Referencias emparejadas | 314 | 614 |
| Detecciones adicionales | 883 | 1.662 |

Resultados del brazo multiescala por subconjunto:

| Subconjunto | Imagenes | Cajas fuente | Emparejadas | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| all | 1.969 | 2.783 | 614 | 26,98 % | 22,06 % |
| day | 1.816 | 2.630 | 612 | 28,37 % | 23,27 % |
| night | 153 | 153 | 2 | 1,68 % | 1,31 % |
| stair platform | 1.629 | 1.696 | 614 | 30,65 % | 36,20 % |
| valve assembly | 138 | 350 | 0 | no disponible | 0,00 % |
| valves close | 202 | 737 | 0 | 0,00 % | 0,00 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El propio autor indica que el modelo fallo en las 683 cajas pequenas del test (area < 1.024 px², todas procedentes de una misma vista) y que solo 2 de 153 referencias nocturnas se emparejaron; ademas, la validacion fue solo diurna.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con ~18,98 millones de parametros y un repositorio de 0,1 GB, el peso en fp32 ronda los 76 MB, por lo que cabe ampliamente en memoria de cualquier GPU consumer.
- GPU recomendadas: el autor menciona entrenamiento en una GPU AWS (modelo no especificado) con CUDA; el checkpoint se verifico tambien en CPU.
- GPU consumer: previsiblemente cabe en RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con >1 GB de VRAM, dado el tamano de los pesos; no hay cifras publicadas de consumo.
- Opciones de despliegue: torchvision como libreria principal; el repositorio incluye `infer.py`, `multiscale.py` y `benchmark.py` para ejecucion local. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector TorchVision).
- Latencia y throughput: no disponibles. El autor solo indica que las tres pruebas de humo retenidas en CPU coincidieron dentro de 0,005 con la puntuacion maxima en GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| dardan-robotics/plume-multiscale-research | Faster R-CNN MobileNetV3-L 320 FPN (2 clases) | 18,98 M | No aplica | AP50 0,1477; precision 26,98 %; recall 22,06 % (test V2) | CC BY 4.0 | Hugging Face |
| dardan-robotics/plume-multiscale-research (brazo control) | Faster R-CNN MobileNetV3-L 320 FPN (2 clases) | 18,98 M | No aplica | AP50 0,0916; precision 26,23 %; recall 11,28 % (test V2) | CC BY 4.0 | Incluido en el mismo repo |
| TorchVision Faster R-CNN MobileNetV3-Large 320 FPN (base COCO) | Faster R-CNN MobileNetV3-L 320 FPN (91 clases COCO) | No disponible en la informacion | No aplica | No evaluado en este benchmark | Licencia de TorchVision | PyTorch Vision |
| Otros detectores de plumas o gas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no es adecuado para alarmas de fuga ni para control de robots; una deteccion ausente nunca debe autorizar un movimiento ni certificar seguridad.
- El modelo no puede determinar especie de gas, cantidad liberada ni direccion segura de desplazamiento.
- Riesgo elevado de falsos positivos y falsos negativos: en test se generaron 1.662 detecciones no emparejadas y se perdieron 2.169 regiones etiquetadas; la precision global se queda en 26,98 % y el recall en 22,06 %.
- No se puede inferir tasa de falsas alarmas por hora: los conjuntos contienen exclusivamente metraje con eventos positivos o parcialmente marcados.
- Las regiones no emparejadas pueden corresponder a eventos sin etiquetar, por lo que no equivalen necesariamente a falsos positivos.
- Sesgo de dominio: fallo total en valvulas (0 emparejamientos en `valve assembly` y `valves close`), muy bajo en noche (2 de 153 referencias) y nulo en cajas pequenas (0 de 683).
- La validacion se realizo solo con escenas diurnas; las categorias dia y noche provienen de una clasificacion aguas arriba.
- Los recuentos de fotogramas sobreestiman la evidencia independiente porque fotogramas adyacentes estan correlacionados.
- Ninguno de los dos detectores se probo con encuestas de no-emision verificadas de forma independiente.
- Las escenas de evaluacion se habian examinado previamente para analisis de fallos, lo que introduce posible sesgo de seleccion.
- No existe comparacion directa valida con la puntuacion principal de la version V1 porque cambiaron los splits.
- La licencia CC BY 4.0 exige atribucion a Dardan Robotics, Inc. y a la anotacion original de `samhormozian/GasLeakPlumes`; los pesos y terminos de TorchVision conservan sus propias condiciones.
- La puntuacion de salida es una confianza de candidato no calibrada; no debe interpretarse como probabilidad calibrada de presencia de fuga.
- Los mosaicos de entrenamiento no generan evidencias medidas nuevas; su efecto principal es de aumento de datos.
- Reproduccion sensible al hardware y a las versiones de librerias; los resultados pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dardan-robotics/plume-multiscale-research
- Dataset V2: https://huggingface.co/datasets/dardan-robotics/plume-temporal-masks
- Dataset original: https://huggingface.co/datasets/samhormozian/GasLeakPlumes
- Arquitectura base TorchVision: https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.detection.fasterrcnn_mobilenet_v3_large_320_fpn.html
- Licencia TorchVision: https://github.com/pytorch/vision/blob/main/LICENSE
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Archivos del repositorio citados en la model card: `infer.py`, `multiscale.py`, `benchmark.py`, `comparison.json`, `eval.json`, `control/eval.json`, `test.jsonl`, `control/test.jsonl`, `SHA256SUMS`, `UPSTREAM-LICENSE.txt` (disponibles en el repo de Hugging Face; no se han encontrado URL directas fuera del propio repositorio).
