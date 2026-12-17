# LawrenceBai/vinbigdata-cxr-yolo26l

## Resumen

ChestEye es un conjunto de cuatro puntos de control del detector de objetos Ultralytics YOLO26l, entrenados y ajustados para la detección de anomalías en radiografías de tórax del conjunto de datos VinBigData Chest X-ray. Lo publica el usuario LawrenceBai como artefacto de su participación en la competición de Kaggle homónima, donde obtuvo 0,274 de mAP privado y 0,253 de mAP público con una fusión ponderada de cajas (WBF) de siete inferencias. El modelo no es un modelo de lenguaje: es un detector CNN de una sola etapa, con unos 53 MB por punto de control (212 MB en total) y entrada de 1024 px.

Su relevancia es acotada y de nicho: documenta con rigor reproducible (SHA256 por fichero, linaje de cada checkpoint, configuración exacta de inferencia) cómo se construye un ensemble heterogéneo para una tarea de detección médica con datos escasos y clases raras. No es un modelo de propósito general ni un producto clínico: el propio autor lo etiqueta como artefacto de competición e investigación, con licencia AGPL-3.0 heredada de YOLO26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26l (CNN de detección de una etapa, extremo a extremo) |
| Parametros totales | No disponible (el autor solo publica el tamaño de los ficheros de pesos: ~53 MB por checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen de 1024 px) |
| Tipos de cuantizacion | No disponible (se publican pesos `.pt` en precisión de entrenamiento, bf16) |
| Idiomas soportados | No aplica como modelo de lenguaje; la model card está en chino e inglés |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (librería `torch`) |

## Arquitectura y entrenamiento

El modelo base es Ultralytics YOLO26l, un detector CNN de una etapa con arquitectura de extremo a extremo. Se entrenó sobre el conjunto de entrenamiento de VinBigData (15.000 imágenes PNG de radiografía de tórax) con entrada de 1024 px, en Python 3.12 con PyTorch 2.11 + cu128, precisión bf16 y una única RTX 5090 (sm_120). Con `imgsz` 1024 el autor fijó batch 8, con un consumo medido de unos 29 GB de VRAM. Advierte de que reducir el batch altera el comportamiento de las estadísticas de BatchNorm y hace que las puntuaciones dejen de ser comparables.

El ensemble se construye deliberadamente heterogéneo en tres ejes ortogonales: subconjunto de entrenamiento, linaje del checkpoint (best frente a last) e vista de inferencia (end-to-end frente a NMS + TTA). Los cuatro ficheros son: `base-best` (conjunto completo, imgsz 1024), `base-last` (época de linaje distinto), `rare` (ajuste fino sobre el subconjunto de clases raras) y `specialist` (entrenado solo con las clases 0 y 2). La fusión se hace con Weighted Box Fusion a IoU 0,25, un valor de sobrescritura distinto del 0,55 por defecto del script. Las métricas se calculan como mAP PASCAL VOC 2010 all-points con un único umbral de IoU > 0,4 sobre las clases 0 a 13 (14 clases puntuables; la clase 14, «No finding», es una columna de relleno que no puntúa) sobre 3.000 imágenes de test.

## Capacidades

- Detección de objetos en radiografías de tórax: devuelve cajas delimitadoras con clase y confianza para 14 clases de hallazgos.
- Clases 0 a 13 puntuables; la clase 14 («No finding») no se puntúa.
- Inferencia a 1024 px con umbral de confianza muy bajo (0,005) en la configuración de competición.
- Soporte de dos vistas de inferencia: end-to-end y NMS con TTA.
- Fusión de detecciones mediante Weighted Box Fusion (WBF) a IoU 0,25.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye visión generativa ni descripción textual de la imagen; solo cajas y etiquetas.

## Casos de uso

- Reproducción de resultados de competición: cargar los cuatro `.pt`, ejecutar las siete inferencias con `--conf 0.005` y `--imgsz 1024` y fusionar con WBF a IoU 0,25 para verificar el pipeline descrito en el repositorio de código.
- Investigación en detección médica con clases raras: el checkpoint `rare` sirve como punto de partida para estudiar el efecto de ajustar sobre subconjuntos de clases poco representadas.
- Estudio de ensembles heterogéneos: los tres ejes de heterogeneidad (subconjunto, linaje, vista de inferencia) permiten analizar qué aporta cada eje al mAP final.
- Especialización en hallazgos concretos: el checkpoint `specialist` (solo clases 0 y 2) es útil para experimentos de detección binaria o de dos clases en radiografía.
- Docencia y formación en visión por computador médica: el repositorio incluye manifiesto de SHA256 y documentación de resultados negativos, lo que lo hace apto como ejemplo de trazabilidad experimental.
- Línea base para comparativas: sirve como referencia reproducible (mAP 0,274 privado / 0,253 público) frente a otros detectores entrenados sobre VinBigData.
- No es adecuado para uso clínico, triaje ni ninguna decisión médica, según advierte expresamente el autor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP privado (PASCAL VOC all-points, IoU > 0,4, 14 clases) | 0,274 |
| mAP público (mismo criterio) | 0,253 |
| Referencia de envío en Kaggle | 54278920 |
| Conjunto de test | 3.000 imágenes |
| Configuración | 7 inferencias, WBF a IoU 0,25, conf 0,005, imgsz 1024 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros detectores) en la información disponible. El autor advierte de que cargar los pesos por separado solo reproduce detecciones, no la puntuación de 0,274: la cadena final depende de una puerta Stage-1 `recall95` cuyos ficheros de características no forman parte de esta publicación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento con batch 8 a 1024 px consumió unos 29 GB en una RTX 5090. La inferencia con batch 1 debería ser muy inferior, pero el autor no publica la cifra.
- GPU recomendadas: el autor entrenó en una RTX 5090 (sm_120); no se indican otras GPU validadas.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con suficiente VRAM para un modelo de ~53 MB y entrada de 1024 px, aunque no hay mediciones publicadas.
- Opciones de despliegue: PyTorch (`torch`) con los scripts del repositorio de código; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector CNN).
- Latencia y throughput: no disponibles.
- Nota del autor: reducir el batch durante el entrenamiento altera las estadísticas de BatchNorm y hace que las puntuaciones dejen de ser comparables.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores en la información disponible. Como referencia estructural, el modelo base es Ultralytics YOLO26l (misma arquitectura, licencia AGPL-3.0), del que estos checkpoints son un ajuste fino sobre VinBigData. No hay datos de parámetros, contexto ni rendimiento de alternativas en la información proporcionada, por lo que no se puede construir una tabla comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos demográficos ni de equipo; el autor indica que el modelo no se ha validado para ningún hospital, equipo, posicionamiento o población concretos.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos y falsos negativos en la detección; el umbral de confianza de 0,005 es muy bajo y produce muchas detecciones de baja confianza que dependen de la fusión WBF.
- Limitaciones de contexto o idioma: no aplica como modelo de lenguaje; el modelo solo procesa imágenes de radiografía de tórax a 1024 px.
- Restricciones de licencia: AGPL-3.0, heredada de YOLO26. Cualquier uso derivado debe cumplir las obligaciones de la AGPL. Los datos originales de la competición (228 GB) no se redistribuyen y siguen sujetos a las reglas de Kaggle; el usuario debe obtener los DICOM por los canales oficiales.
- Uso clínico prohibido: el autor lo declara expresamente artefacto de competición e investigación, no un dispositivo médico, y prohíbe su uso para diagnóstico clínico, triaje o cualquier decisión médica.
- Reproducibilidad incompleta: los pesos por sí solos no reproducen el 0,274; falta la puerta Stage-1 `recall95` y sus ficheros de características.
- Checkpoints excluidos: `raddino_fuse`, `imgsz1280_b1` y `seed123` se omiten deliberadamente por considerarse ramas refutadas.
- El repositorio no incluye imágenes, DICOM ni cachés derivadas.

## Enlaces

- Hugging Face: https://huggingface.co/LawrenceBai/vinbigdata-cxr-yolo26l
- Repositorio de código: https://github.com/NextBai/chesteye
- Panel de resultados (Space): https://huggingface.co/spaces/LawrenceBai/chesteye-results
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Competición de Kaggle: VinBigData Chest X-ray Abnormalities Detection (referencia de envío 54278920)
