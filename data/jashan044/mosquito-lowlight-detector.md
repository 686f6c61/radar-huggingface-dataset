# jashan044/mosquito-lowlight-detector

## Resumen

`mosquito-lowlight-detector` es un modelo de deteccion de objetos publicado en Hugging Face por el usuario jashan044, orientado a la deteccion y clasificacion de seis especies de mosquito en imagenes de baja luminosidad procedentes de ciencia ciudadana. No se trata de un modelo de lenguaje, sino de un detector basado en la familia YOLO (Ultralytics), concretamente un ensemble de dos variantes de gran tamano: YOLO11l y YOLOv8l, ambas ajustadas al dominio de mosquitos.

El modelo resuelve un problema muy especifico: identificar y clasificar especies de mosquito (`aegypti`, `albopictus`, `anopheles`, `culex`, `culiseta`, `japonicus/koreicus`) en fotografias tomadas con poca luz, un escenario habitual en aplicaciones de vigilancia entomologica y salud publica. Para ello combina tecnicas de aumento de contraste adaptativo segun umbral de luminancia, Test-Time Augmentation (TTA) y fusion de cajas mediante Weighted Boxes Fusion (WBF).

Es relevante por su enfoque de dominio acotado y por el pipeline de fusion de predicciones, pero conviene senalar que el repositorio es de muy reciente creacion, con cero descargas y cero likes, un tamano de 0,1 GB y sin model card detallada sobre datos de entrenamiento, licencia o procedencia de los pesos. La validacion reportada por el autor arroja un mAP@50 de 0,5380 con WBF y TTA calibrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion de objetos YOLO (ensemble de YOLO11l y YOLOv8l, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch / Ultralytics): `yolo11l_mosquito.pt`, `yolov8l_mosquito.pt` |

## Arquitectura y entrenamiento

El modelo es un ensemble de dos detectores YOLO de escala "large": YOLO11l (Ultralytics YOLO11, variante grande) y YOLOv8l (Ultralytics YOLOv8, variante grande). Ambos son detectores de una etapa (single-stage) basados en una red troncal convolucional con cuello de agregacion multi-escala y cabecera de prediccion densa, tipicos de la familia YOLO. La inferencia combina las predicciones de ambos modelos mediante Weighted Boxes Fusion (WBF), que fusiona cajas solapadas ponderando por confianza, y aplica Test-Time Augmentation (TTA) para aumentar la robustez.

El pipeline incorpora un umbral de luminancia adaptativo para el preprocesado de imagenes de baja luz, segun se describe en el `config.json` del repositorio. El autor no detalla el numero de imagenes de entrenamiento, la composicion del dataset, si hubo aumento de datos especifico para baja luminosidad ni el proceso de ajuste fino (learning rate, epocas, resolucion de entrada). Tampoco se especifica si los pesos base parten de checkpoints preentrenados en COCO o de otra fuente. Toda esta informacion figura como no disponible.

## Capacidades

- Deteccion de objetos de mosquitos en imagenes, con cajas delimitadoras y puntuaciones de confianza.
- Clasificacion en seis clases de especie: `aegypti`, `albopictus`, `anopheles`, `culex`, `culiseta`, `japonicus/koreicus`.
- Funcionamiento en condiciones de baja luminosidad mediante umbral de luminancia adaptativo.
- Ensemble de dos modelos (YOLO11l + YOLOv8l) con fusion WBF para mayor estabilidad de las detecciones.
- Test-Time Augmentation (TTA) configurable.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es exclusivamente un modelo de vision por computador.
- No se documentan capacidades multilingues ni modos especiales (thinking, vision adicional, audio).

## Casos de uso

- Vigilancia entomologica en salud publica: procesar lotes de fotografias de trampas o capturas ciudadanas para estimar la presencia y abundancia relativa de especies vectoras como `aegypti` o `albopictus`, con el fin de priorizar intervenciones de control.
- Aplicaciones moviles de ciencia ciudadana: integrar el detector en una app donde el usuario fotografie un mosquito y el modelo devuelva la especie probable, aprovechando el soporte de baja luminosidad para capturas nocturnas.
- Monitorizacion de trampas con camaras: analizar imagenes periodicas de trampas de luz y contar ejemplares por especie a lo largo del tiempo, generando series temporales de actividad.
- Alertas tempranas de especies invasoras: detectar la aparicion de `japonicus/koreicus` o `albopictus` en nuevas zonas a partir de imagenes subidas por voluntarios, apoyando sistemas de alerta.
- Investigacion ecologica: preetiquetar grandes volumenes de imagenes de campo para acelerar el trabajo de anotacion manual por entomologos, usando las detecciones del ensemble como propuesta inicial.
- Analisis retrospectivo de archivos fotograficos: reprocesar colecciones historicas de imagenes nocturnas para extraer estadisticas de presencia de especies y comparar con datos actuales.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado por el autor es el siguiente:

| Metrica | Valor |
|---|---|
| mAP@50 (validacion, WBF + TTA calibrados) | 0,5380 |

No se han publicado resultados desglosados por clase, mAP@50-95, precision/recall ni comparaciones con otros detectores en la informacion disponible. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al tratarse de dos detectores YOLO de escala "large" en formato PyTorch, se estima un consumo moderado (del orden de pocos GB) durante la inferencia, aunque el autor no lo especifica.
- GPU recomendadas: no disponibles; por el tipo de modelo, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente en la mayoria de casos, pero es una estimacion no confirmada por el autor.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio (0,1 GB) y la naturaleza de los detectores YOLO large, aunque no hay confirmacion oficial.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT o TorchScript mediante las utilidades de Ultralytics; no se documenta soporte nativo para vLLM, llama.cpp ni Ollama (no aplicables a vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables especificos para deteccion de mosquitos en baja luminosidad en la informacion proporcionada. Como referencia generica de la misma familia, cabria comparar con los checkpoints estandar de Ultralytics (YOLOv8l y YOLO11l preentrenados en COCO), pero no se han publicado metricas comparativas en este repositorio.

| Modelo | Parametros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mosquito-lowlight-detector | no disponible | no aplica | 0,5380 | no disponible | Hugging Face |
| YOLOv8l (COCO, referencia) | no disponible en esta ficha | no aplica | no disponible | AGPL-3.0 (Ultralytics) | Ultralytics |
| YOLO11l (COCO, referencia) | no disponible en esta ficha | no aplica | no disponible | AGPL-3.0 (Ultralytics) | Ultralytics |

## Limitaciones y advertencias

- Licencia no especificada: no se indica licencia en el repositorio, lo que impide conocer las restricciones de uso comercial. Ademas, los modelos YOLO de Ultralytics suelen estar bajo AGPL-3.0, lo que puede condicionar el despliegue en productos propietarios.
- Sin documentacion de entrenamiento: no se detalla el dataset, el numero de imagenes ni la procedencia, lo que dificulta evaluar sesgos y generalizacion.
- Riesgo de falsos positivos y negativos: un mAP@50 de 0,5380 indica un rendimiento moderado; en produccion conviene validar por clase y calibrar umbrales de confianza.
- Dominio muy acotado: el modelo esta entrenado para seis especies concretas y para imagenes de baja luminosidad de ciencia ciudadana; su rendimiento fuera de ese dominio (otras especies, otras condiciones de iluminacion, microscopia) es desconocido.
- Sin garantias de robustez ante oclusiones, mosquitos parcialmente visibles o imagenes de muy baja resolucion.
- Repositorio sin actividad: cero descargas y cero likes en el momento de la consulta, sin senales de mantenimiento o soporte por parte del autor.
- No apto para diagnostico clinico ni para decisiones sanitarias sin validacion humana experta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jashan044/mosquito-lowlight-detector
- Ultralytics YOLO (framework base): https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com/
