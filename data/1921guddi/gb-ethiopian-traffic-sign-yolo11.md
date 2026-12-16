# 1921guddi/GB-ethiopian-traffic-sign-yolo11

## Resumen

GB-ethiopian-traffic-sign-yolo11 es un modelo de deteccion de objetos basado en YOLO11, desarrollado por el usuario 1921guddi, especializado en la identificacion de 56 clases de senales de trafico etiopes. El repositorio incluye los pesos en PyTorch (`weights/best.pt`) y una exportacion a ONNX, junto con recursos auxiliares como una taxonomia multilingue (ingles, amharico y afaan oromo), clips de audio generados con Meta MMS-TTS y un conjunto de evaluaciones por clase.

El modelo resuelve un problema de vision por computador aplicado a un dominio concreto y poco cubierto: la senaletica vial de Etiopia, con nombres y reglas traducidos a los idiomas locales. Aunque la model card lo etiqueta como `text-to-speech` en el pipeline de Hugging Face, se trata en realidad de un detector de objetos YOLO11 con capacidad de sintetizar voz para describir cada senal.

Es relevante por su enfoque practico para sistemas de asistencia a la conduccion o navegacion en Etiopia, y por combinar deteccion visual con salida de audio multilingue, algo poco comun en modelos de este tamano (repo de 1,3 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics, deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (exportacion ONNX incluida) |
| Idiomas soportados | Ingles, amharico y afaan oromo (taxonomia y voz) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 de Ultralytics, una familia de detectores de objetos de una sola etapa basada en redes convolucionales y mecanismos de atencion, disenada para inferencia en tiempo real. La model card no detalla el numero de parametros, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de aumento de datos o ajuste fino especifico.

Los recursos auxiliares incluyen una taxonomia (`taxonomy.json`) con nombres y significados de las 56 clases en tres idiomas, clips de voz por senal generados con Meta MMS-TTS (`voice/<lang>/`) y un manifiesto (`voice/manifest.csv`). El directorio `evaluation/` contiene metricas por clase, pares de confusion, pruebas de robustez y precision a nivel de imagen, mientras que `checks/` incluye una verificacion del dataset.

## Capacidades

- Deteccion de objetos en imagenes con 56 clases de senales de trafico etiopes.
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- Clasificacion con nombres y significados en ingles, amharico y afaan oromo.
- Generacion de voz (text-to-speech) por senal mediante clips pregenerados con Meta MMS-TTS.
- Evaluacion detallada por clase con metricas de precision, recall y mAP.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni vision generativa.

## Casos de uso

- Asistencia a la conduccion en Etiopia: el detector identifica senales viales en tiempo real (422,8 ms/imagen en inferencia) y puede activar el clip de voz correspondiente en amharico o afaan oromo para alertar al conductor.
- Sistemas de navegacion accesible: integracion del modelo ONNX en aplicaciones moviles que describan verbalmente las senales encontradas a usuarios con discapacidad visual.
- Inventario y auditoria de senaletica: procesamiento por lotes de imagenes de carretera para catalogar senales existentes, usando las metricas por clase del directorio `evaluation/` para priorizar revisiones.
- Educacion vial multilingue: uso de la taxonomia y los clips de voz para generar material didactico sobre normas de trafico en los tres idiomas soportados.
- Vehiculos autonomos en entornos simulados: componente de percepcion para prototipos de conduccion autonoma en carreteras etiopes, aprovechando la exportacion ONNX para integracion en pipelines de inferencia.
- Analisis de infraestructura vial: deteccion de senales ausentes o danadas en imagenes de campo para planificacion de mantenimiento por parte de autoridades locales.
- Investigacion en vision por computador de bajo recurso: base para estudios sobre deteccion de senales en dominios con pocos datos publicos, con evaluacion reproducible incluida.

## Benchmarks y rendimiento

| Split | Cajas | Precision | Recall | mAP50 | mAP75 | mAP50-95 | Mejor F1 (conf) | ms/imagen |
|---|---|---|---|---|---|---|---|---|
| val_all | 4615 | 0.8814 | 0.9431 | 0.9466 | 0.9056 | 0.8760 | 0.292 | 422.8 |
| test_all | 3170 | 0.8807 | 0.9348 | 0.9369 | 0.8870 | 0.8584 | 0.415 | 436.9 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 1,3 GB, lo que sugiere pesos manejables en GPU de gama media, pero no se confirma.
- GPU recomendadas: no especificadas; por el tiempo de inferencia reportado (422,8-436,9 ms/imagen) el modelo es adecuado para GPU consumer, aunque la latencia exacta depende del hardware.
- Compatibilidad con GPU consumer: probable (YOLO11 es una arquitectura ligera), sin datos concretos de VRAM.
- Opciones de despliegue: PyTorch (Ultralytics), ONNX Runtime; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un detector de objetos).
- Latencia y throughput: 422,8 ms/imagen en validacion y 436,9 ms/imagen en test, segun la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GB-ethiopian-traffic-sign-yolo11 | YOLO11 (deteccion) | 56 senales etiopes | Imagen | AGPL-3.0 | Hugging Face |
| YOLOv8 (Ultralytics) | Deteccion generica | 80 clases COCO | Imagen | AGPL-3.0 | Amplia |
| YOLO11 (Ultralytics base) | Deteccion generica | 80 clases COCO | Imagen | AGPL-3.0 | Amplia |

La comparativa con alternativas especificas de senales de trafico etiopes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni analisis de errores por region o condiciones de iluminacion.
- Riesgo de alucinacion en deteccion: los pares de confusion del directorio `evaluation/` indican clases que se confunden entre si, aunque no se detallan en la informacion disponible.
- El pipeline declarado en Hugging Face (`text-to-speech`) no coincide con la naturaleza real del modelo (deteccion de objetos), lo que puede causar confusion en la integracion automatica.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso comercial y distribucion de derivados; revisar antes de integrar en productos propietarios.
- El modelo esta entrenado especificamente para senales etiopes; su rendimiento fuera de ese dominio no esta validado.
- La latencia reportada (422,8-436,9 ms/imagen) puede ser elevada para aplicaciones en tiempo real estricto sin optimizacion adicional.
- No se documentan requisitos minimos de hardware ni cuantizaciones disponibles mas alla de la exportacion ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/1921guddi/GB-ethiopian-traffic-sign-yolo11
- Repositorio Ultralytics (YOLO11): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
