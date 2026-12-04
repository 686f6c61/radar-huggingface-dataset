# LawrenceBai/vinbigdata-cxr-yolo26l

## Resumen

VinBigData CXR — YOLO26l es un conjunto de cuatro checkpoints de deteccion de objetos basados en Ultralytics YOLO26l, publicados por LawrenceBai como artefacto reproducible de su participacion en la competicion de Kaggle *VinBigData Chest X-ray Abnormalities Detection*. El modelo detecta 14 categorias de hallazgos radiologicos (clases 0 a 13) en radiografias de torax, con una clase 14 adicional ("No finding") que actua como columna de relleno y no puntua. Los pesos suman 212.278.852 bytes (unos 212 MB en base decimal) repartidos en cuatro ficheros `.pt` de aproximadamente 53 MB cada uno.

El sistema completo obtuvo 0,274 de mAP en la clasificacion privada y 0,253 en la publica, medidas con la metrica PASCAL VOC 2010 all-points mAP con un unico umbral de IoU > 0,4 sobre las 14 clases puntuables y un conjunto de test de 3.000 imagenes. Es relevante ahora porque documenta una estrategia de ensamblado heterogeneo (Weighted Box Fusion sobre siete vistas de inferencia) y porque publica los pesos con verificacion criptografica, algo poco habitual en artefactos de competicion.

No obstante, conviene subrayar que cargar estos `.pt` de forma aislada solo reproduce las detecciones, no la puntuacion final: la cadena completa depende de una compuerta Stage-1 `recall95` cuyos ficheros de caracteristicas no se distribuyen en este repositorio. La licencia es AGPL-3.0, heredada de YOLO26, y el autor restringe explicitamente el uso a investigacion, prohibiendo cualquier aplicacion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26l (CNN, deteccion end-to-end) |
| Parametros totales | no disponible (cuatro checkpoints de ~53 MB cada uno) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 1024 px) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en `.pt` a precision completa) |
| Idiomas soportados | zh, en (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (checkpoints Ultralytics) |
| Tamano del repositorio | 0,2 GB |
| Entrada de imagen | 1024 px (`imgsz 1024`) |
| Clases detectadas | 14 puntuables (0-13) + clase 14 "No finding" no puntuada |
| Metrica de evaluacion | PASCAL VOC 2010 all-points mAP, IoU > 0,4 |
| Modelo base | Ultralytics/YOLO26 |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional YOLO26l de Ultralytics en configuracion end-to-end, afinada sobre el conjunto de entrenamiento de VinBigData, compuesto por 15.000 imagenes PNG de radiografia de torax (no incluidas en el repositorio por restricciones de licencia). El entrenamiento se realizo con Python 3.12, PyTorch 2.11 con CUDA 12.8, precision bf16 y una unica GPU RTX 5090 (sm_120). Con `imgsz 1024` el batch queda fijado en 8, con un consumo medido de aproximadamente 29 GB de VRAM. El autor advierte que reducir el batch altera el comportamiento de las estadisticas de BatchNorm y hace que las puntuaciones dejen de ser comparables.

Los cuatro checkpoints no son semillas distintas, sino variantes deliberadamente heterogeneas a lo largo de tres ejes ortogonales: subconjunto de entrenamiento (conjunto completo, subconjunto de clases raras y especialista en clases 0 y 2), linaje del checkpoint (best frente a last) y vista de inferencia (end-to-end frente a NMS con TTA). El ensamblado se realiza con Weighted Box Fusion a IoU 0,25 (valor de sobrescritura; el 0,55 por defecto del script corresponde a la fusion de anotaciones multirradiólogo en el lado de ground truth y no aplica aqui). Las siete pasadas de inferencia usan `--conf 0.005`. Los checkpoints `raddino_fuse`, `imgsz1280_b1` y `seed123` se excluyen expresamente por haber sido refutados en la documentacion de resultados negativos del repositorio de codigo.

## Capacidades

- Deteccion de objetos en radiografias de torax sobre 14 categorias de hallazgos (clases 0 a 13), con salida de cajas delimitadoras y puntuaciones de confianza.
- Deteccion end-to-end sin paso NMS obligatorio en la variante end-to-end del modelo base.
- Soporte de TTA (test-time augmentation) en las vistas de inferencia que lo requieren.
- Fusion de predicciones multi-modelo mediante Weighted Box Fusion.
- Modelo especialista dedicado a las clases 0 y 2, y modelo afinado sobre el subconjunto de clases raras.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector de imagenes.
- Capacidades multilingues limitadas a la documentacion (zh, en); el modelo no procesa lenguaje natural.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Reproduccion de resultados de competicion: cargar los cuatro checkpoints con los scripts del repositorio de codigo y ejecutar las siete pasadas de inferencia con `--conf 0.005` e `--imgsz 1024` para replicar las detecciones del envio final, util como linea base en investigacion de deteccion medica.
- Investigacion en ensamblado de detectores: el artefacto sirve para estudiar como la heterogeneidad en subconjunto de entrenamiento, linaje de checkpoint y vista de inferencia afecta a la mAP agregada mediante WBF, con un caso documentado de resultados negativos.
- Experimentos de deteccion de clases raras: el checkpoint `rare_finetune` permite analizar el efecto del desbalanceo de clases en radiografias de torax y comparar con el modelo entrenado sobre el conjunto completo.
- Estudio de especializacion por clase: el checkpoint `aortic_specialist`, entrenado solo con las clases 0 y 2, sirve para evaluar si la especializacion mejora la deteccion de hallazgos concretos frente al modelo generalista.
- Docencia y formacion en vision por computador medica: el conjunto, con hashes verificables y documentacion de decisiones, es un ejemplo completo de pipeline de deteccion con validacion criptografica para cursos avanzados.
- Desarrollo de sistemas de triaje de investigacion (no clinicos): con la debida advertencia de que no es un dispositivo medico, las detecciones pueden usarse en estudios retrospectivos de prevalencia de hallazgos en cohorts anonimizadas.
- Evaluacion de infraestructura de inferencia: los requisitos de VRAM medidos (unos 29 GB con batch 8 a 1024 px) permiten caracterizar el rendimiento de GPUs consumer de gama alta en cargas de deteccion medica.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP (PASCAL VOC 2010 all-points, IoU > 0,4, 14 clases) — clasificacion privada | 0,274 |
| mAP (misma metrica) — clasificacion publica | 0,253 |
| Conjunto de test | 3.000 imagenes |
| Referencia de envio en Kaggle | 54278920 |
| Fichero de envio | `sub_wbf7_raretta_iou025.csv` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje. Las cifras anteriores corresponden al sistema completo de siete vistas con WBF; el autor no desglosa la contribucion individual de cada checkpoint en la model card.

## Requisitos de hardware

- VRAM de entrenamiento: aproximadamente 29 GB con batch 8 a 1024 px, medido en una RTX 5090 (sm_120).
- VRAM de inferencia: no disponible de forma explicita; el autor solo documenta el consumo de entrenamiento.
- GPU utilizada por el autor: una unica RTX 5090 con CUDA 12.8 y PyTorch 2.11.
- GPU recomendadas: no disponibles en la informacion; por el consumo de entrenamiento, se requiere al menos una GPU de gama alta con 24-32 GB de VRAM para reproducir el pipeline completo, aunque el autor no lo especifica.
- Compatibilidad con GPU consumer: el autor entrena en una RTX 5090, lo que confirma que cabe en consumer de gama alta; no se documenta el comportamiento en GPUs de menor VRAM.
- Opciones de despliegue: scripts propios del repositorio de codigo (`src/detect/yolo_infer.py`, `src/detect/wbf_ensemble.py`) sobre Ultralytics y PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de imagenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros detectores de radiografias de torax ni con variantes de YOLO de distinto tamano, por lo que no es posible construir una tabla comparativa fiable sin inventar datos.

## Limitaciones y advertencias

- No es un dispositivo medico: el autor prohibe explicitamente su uso para diagnostico clinico, triaje o cualquier decision medica. Es un artefacto de competicion de ciencia de datos.
- El modelo no ha sido validado para equipos, protocolos de posicionamiento ni poblaciones de ningun centro hospitalario concreto.
- Cargar los cuatro `.pt` de forma aislada solo reproduce detecciones, no la puntuacion de 0,274: la cadena final depende de la compuerta Stage-1 `recall95`, cuyos ficheros de caracteristicas no se distribuyen ni en este repositorio ni en el de codigo.
- Licencia AGPL-3.0: cualquier uso en red o distribucion de derivados obliga a liberar el codigo bajo la misma licencia, lo que puede ser incompatible con productos comerciales cerrados.
- La licencia de las imagenes originales de la competicion no se transfiere con los pesos: el usuario debe aceptar las reglas de Kaggle y obtener los DICOM por los canales oficiales.
- El repositorio no incluye imagenes, DICOM ni caches derivadas, por lo que la reproducibilidad completa exige descargar 228 GB de datos de competicion.
- Reducir el batch de entrenamiento altera las estadisticas de BatchNorm y hace que las puntuaciones dejen de ser comparables con las publicadas.
- Riesgo de alucinacion en sentido figurado: como detector, puede producir falsos positivos y falsos negativos; el umbral de confianza bajo (0,005) empleado en el ensamblado implica muchas detecciones de baja confianza que dependen de la fusion posterior.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar sesgos derivados de la distribucion del conjunto VinBigData, no caracterizada en la model card.
- Limitaciones de idioma: el modelo no procesa texto; las etiquetas zh/en solo afectan a la documentacion.
- Los checkpoints descartados (`raddino_fuse`, `imgsz1280_b1`, `seed123`) no deben reutilizarse, ya que fueron refutados segun la documentacion de resultados negativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LawrenceBai/vinbigdata-cxr-yolo26l
- Repositorio de codigo y documentacion de decisiones: https://github.com/NextBai/vinbigdata-cxr-detection
- Tablero de resultados sin instalacion (zh/en): https://huggingface.co/spaces/LawrenceBai/vinbigdata-results
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Competicion Kaggle VinBigData Chest X-ray Abnormalities Detection: no disponible en la informacion proporcionada.
