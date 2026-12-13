# DigitalHolography/YOLO_EyeSide

## Resumen

YOLO_EyeSide es un modelo de clasificación de imágenes basado en Ultralytics YOLO11, publicado por DigitalHolography, que determina si un ojo es izquierdo o derecho ("left" o "right") en imágenes médicas M0 generadas por la aplicación HoloDoppler. No es un modelo de lenguaje: es un clasificador visual de un solo propósito, derivado de la familia YOLO11 de Ultralytics y distribuido en formato ONNX con licencia Apache 2.0.

El modelo resuelve un problema muy concreto dentro del pipeline de holografía digital médica de DigitalHolography: etiquetar automáticamente la lateralidad del ojo en las imágenes M0 producidas por HoloDoppler, lo que permite organizar y procesar los datos sin intervención manual. Se integra en el cuaderno `eye_side.ipynb` del proyecto Left Right Eye Classification del mismo autor.

Su relevancia es acotada y de nicho: no compite con modelos de propósito general, sino que actúa como componente especializado dentro de un flujo de trabajo de investigación en imagen médica. El repositorio ocupa 0,9 GB, no registra descargas y cuenta con un único like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (clasificación de imágenes, CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | modelo exportado a ONNX; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible (clasificación binaria de imágenes, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Ultralytics YOLO11 en su variante de clasificación de imágenes, es decir, una red convolucional que produce una salida de clasificación en lugar de detecciones con cajas delimitadoras. El autor no especifica en la model card el tamaño concreto de la variante (n, s, m, l o x), el número de parámetros ni la configuración exacta de la cabeza de clasificación.

Respecto a los datos de entrenamiento, la información disponible indica únicamente que se trata de un modelo preentrenado para clasificar la lateralidad del ojo en imágenes M0 generadas por HoloDoppler. No se detalla el volumen del dataset, la composición de las clases, si hubo aumento de datos, ni si se aplicaron técnicas de ajuste fino sobre el checkpoint original de YOLO11 o un entrenamiento desde cero. Tampoco se documentan procesos de RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Clasificación binaria de lateralidad ocular: distingue entre ojo "left" y ojo "right" en imágenes M0 de holografía digital.
- Procesamiento de imágenes médicas M0 generadas por HoloDoppler.
- Inferencia mediante ONNX Runtime, al estar exportado en formato ONNX.
- Integración en pipelines de Python a través del cuaderno `eye_side.ipynb` del proyecto Left Right Eye Classification.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No incorpora modo thinking, visión general, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Etiquetado automático de lateralidad en datasets de holografía digital: el modelo clasifica cada imagen M0 como ojo izquierdo o derecho, lo que permite anotar grandes volúmenes de capturas de HoloDoppler sin revisión manual.
- Preprocesamiento en pipelines de investigación clínica: antes de analizar una imagen M0, el clasificador asegura que la lateralidad esté correctamente registrada, evitando errores de asignación en estudios comparativos.
- Organización y archivado de capturas: el modelo permite enrutar automáticamente cada imagen al directorio o base de datos correspondiente según el ojo capturado.
- Control de calidad en la adquisición de datos: detectar imágenes mal etiquetadas o inconsistentes en un conjunto de capturas de HoloDoppler comparando la predicción del modelo con la etiqueta original.
- Integración en cuadernos de análisis reproducible: al estar disponible en ONNX, se puede cargar con ONNX Runtime dentro del flujo `eye_side.ipynb` y ejecutar en CPU sin dependencias de GPU.
- Filtrado previo en experimentos de visión artificial: usar la lateralidad predicha como variable de agrupación antes de entrenar otros modelos sobre las mismas imágenes M0.
- Despliegue ligero en entornos sin GPU: la exportación ONNX facilita la inferencia en estaciones de trabajo modestas dentro de un laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo YOLO11 de clasificación exportado a ONNX, es probable que quepa en GPUs de gama baja, pero el autor no publica cifras.
- GPU recomendadas: no disponibles; el autor no especifica requisitos.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, aunque el formato ONNX y el tamaño del repo (0,9 GB) sugieren que puede ejecutarse en GPUs de consumo e incluso en CPU.
- Opciones de despliegue: ONNX Runtime es la vía natural dado el formato de pesos; otras opciones como TensorRT, OpenVINO o ejecución en CPU no están documentadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO_EyeSide (DigitalHolography) | Clasificación de lateralidad ocular en imágenes M0 | YOLO11 clasificación, ONNX | no aplica | Apache 2.0 | Hugging Face |
| Ultralytics YOLO11 (modelo base) | Detección, segmentación y clasificación general | YOLO11 | no aplica | AGPL-3.0 / Enterprise | Ultralytics y Hugging Face |
| Clasificadores de imagen genéricos (p. ej. ResNet, EfficientNet) | Clasificación de imágenes general | CNN | no aplica | Variable (MIT, Apache, etc.) | Múltiples repositorios |

La comparación directa con alternativas es limitada porque YOLO_EyeSide es un ajuste muy específico sobre YOLO11 para un dominio concreto (imágenes M0 de holografía digital). No se dispone de datos de rendimiento que permitan compararlo cuantitativamente con otros clasificadores.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para imágenes M0 generadas por HoloDoppler; su uso con otros tipos de imagen o dominios distintos probablemente produzca predicciones poco fiables.
- No se documentan sesgos conocidos, pero al tratarse de un clasificador médico de nicho, la representatividad del dataset de entrenamiento es desconocida.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en imágenes atípicas o de baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Ultralytics YOLO11 tiene su propia licencia (AGPL-3.0 o Enterprise) que puede imponer restricciones adicionales; conviene verificar la compatibilidad antes de un uso comercial.
- No se especifican limitaciones de idioma porque el modelo no procesa texto.
- La model card es muy escueta: no hay información sobre el tamaño exacto de la variante YOLO11, el dataset de entrenamiento ni métricas de validación, lo que dificulta evaluar su calidad en producción.
- El repositorio no registra descargas y tiene un único like, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DigitalHolography/YOLO_EyeSide
- Repositorio del proyecto Left Right Eye Classification: https://github.com/DigitalHolography/LeftRightEyeClassification
- Aplicación HoloDoppler: https://github.com/DigitalHolography/HoloDoppler
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
