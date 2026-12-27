# berkimren/bacterial-colonies-agar-yolo26n-320-v1

## Resumen
`berkimren/bacterial-colonies-agar-yolo26n-320-v1` es un punto de control de detección de objetos basado en la arquitectura Ultralytics YOLO26N, publicado por el usuario `berkimren`. Su objetivo declarado es la detección de colonias bacterianas en placas de agar, cubriendo ocho especies y una clase adicional de contaminante (nueve clases en total). El modelo se entrenó a partir de pesos preentrenados en COCO a una resolución de 320 px sobre el conjunto de datos `berkimren/bacterial-colonies-agar-yoloseg`.

El entrenamiento declarado es de un máximo de 1 época en 1 GPU. Los resultados oficiales son extremadamente bajos: mAP@50 de 0,461 % (0.00461) y mAP@50-95 de 0,298 % (0.00298), además de una precisión global del 0,2 % y una cobertura del 8,3 %. El propio autor advierte que la ejecución no produjo un detector utilizable y que se publica únicamente por transparencia, desaconsejando su uso para predicciones. La relevancia de este repositorio es, por tanto, documental y metodológica (registro de una línea base fallida), no operativa.

El modelo pertenece a la familia YOLO de Ultralytics y se distribuye bajo licencia AGPL-3.0, con la restricción adicional de que su uso comercial exige una licencia empresarial de Ultralytics. No se declaran idiomas ni parámetros en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26N (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos entregados en formato PyTorch (.pt) |
| Idiomas soportados | no disponible (tarea puramente visual) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 en los datos de entrenamiento |
| Formato de pesos | PyTorch `.pt` (ultralytics; archivo `best.pt`); no se mencionan GGUF, safetensors ni ONNX |
| Resolucion de entrada | 320 px |
| Tarea (pipeline) | object-detection |
| Numero de clases | 9 (Paer, Efae, Kaer, Kpne, Saur, Sepi, Spyo, Ecoli, contaminant) |
| Epochs de entrenamiento | hasta 1 |
| Hardware de entrenamiento | 1 GPU |
| Libreria | ultralytics |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura YOLO26N de Ultralytics, un detector de objetos de una etapa, inicializado desde pesos preentrenados en COCO y ajustado a 320 px de resolución durante un máximo de 1 época en 1 GPU. Los pesos resultantes se han obtenido a partir del conjunto de datos `berkimren/bacterial-colonies-agar-yoloseg`, publicado bajo CC BY 4.0 y con DOI [10.5281/zenodo.20178469](https://doi.org/10.5281/zenodo.20178469).

El conjunto de datos contiene 111 imágenes RGB de 1800x1224 px derivadas de escaneos hiperespectrales y 1128 polígonos. Las máscaras semánticas se dividieron en regiones conectadas y se convirtieron a polígonos, de modo que las colonias que se tocan forman un único polígono; las clases de agar, placa y fondo se excluyeron. Ocho imágenes corresponden a agar vacío. Se conservó la partición original (85 / 15 / 11), aunque la propia model card advierte de que la misma placa en días distintos aparece en varias particiones, por lo que los resultados pueden ser optimistas. No se reporta número de tokens ni composición adicional del dataset, ni fases de RLHF/DPO (procedimientos propios de modelos de lenguaje y no aplicables aquí).

## Capacidades
- Detección de objetos en imágenes de placas de agar con 9 clases definidas: `Paer`, `Efae`, `Kaer`, `Kpne`, `Saur`, `Sepi`, `Spyo`, `Ecoli` y `contaminant`.
- Inferencia a 320 px con la API de Ultralytics (`YOLO(...).predict(..., imgsz=320)`).
- Carga directa desde Hugging Face mediante `hf_hub_download` del archivo `best.pt`.
- Aunque las etiquetas del repositorio incluyen `instance-segmentation`, el pipeline declarado y los pesos publicados corresponden a detección de objetos (cajas), no a segmentación de instancias.
- No hay capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- Advertencia explícita del autor: el modelo no aprendió un detector utilizable y no debe emplearse para predicciones.

## Casos de uso
- Documentación de líneas base fallidas: sirve como referencia metodológica para investigar por qué un ajuste de 1 época sobre un dataset pequeño (111 imágenes) no converge y cómo se documentan esos resultados en un repositorio público.
- Pruebas de integración de la librería Ultralytics: permite validar pipelines de carga de pesos desde Hugging Face, inferencia a 320 px y visualización de resultados con `results[0].show()`, aunque las predicciones no sean útiles.
- Auditoría de reproducibilidad y trazabilidad de experimentos: el repositorio registra la partición del dataset (85 / 15 / 11), las métricas por clase y la procedencia de los datos, lo que facilita reproducir el fallo o descartar el enfoque.
- Punto de partida para un reentrenamiento futuro: al conservar los pesos preentrenados en COCO y el script de entrenamiento en la plataforma EVREN, puede usarse como base para un ajuste con más épocas, mayor resolución y rebalanceo del dataset.
- Enseñanza y evaluación de métricas de detección: ejemplifica la lectura de mAP@50, mAP@50-95, precisión y cobertura por clase, incluyendo clases con 0,0 % en todas las métricas.
- Análisis de riesgo en despliegues sanitarios: muestra cómo un modelo con mAP@50 de 0,461 % debe excluirse de cualquier uso clínico o de diagnóstico, tal como exige la propia model card ("research use only, not for diagnosis").

## Benchmarks y rendimiento

Resultados oficiales declarados por el autor (no verificados: `verified: false`), evaluados sobre el conjunto `berkimren/bacterial-colonies-agar-yoloseg` (9 clases):

| Metrica | Valor (box) |
|---|---|
| mAP@50 | 0,461 % (0.00461) |
| mAP@50-95 | 0,298 % (0.00298) |
| Precision | 0,2 % |
| Recall | 8,3 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Paer | 3,6 % | 1,4 % | 75,0 % |
| Efae | 0,0 % | 0,0 % | 0,0 % |
| Kaer | 0,0 % | 0,0 % | 0,0 % |
| Kpne | 0,0 % | 0,0 % | 0,0 % |
| Saur | 0,0 % | 0,0 % | 0,0 % |
| Sepi | 0,0 % | 0,0 % | 0,0 % |
| Spyo | 0,0 % | 0,0 % | 0,0 % |
| Ecoli | 0,0 % | 0,0 % | 0,0 % |
| contaminant | 0,0 % | 0,0 % | 0,0 % |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de referencia.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de la variante N (nano) de YOLO, el consumo esperable es bajo, pero no hay datos verificados en la model card.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 1 GPU sin especificar modelo.
- Encaje en GPU de consumo: no confirmado; no se citan modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: Ultralytics (`ultralytics` + `huggingface_hub`), con carga de `best.pt` e inferencia a `imgsz=320`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos ONNX/TensorRT.
- Latencia y throughput: no disponible.
- Plataforma de entrenamiento citada: EVREN (https://evren.ssyz.org.tr/models/u9f8927a84422/petri-kabinda-bakteri-kolonisi-bolutleme-8-tur-ve-kontaminant-9-sinif-cc-by-40-yolo26n).

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bacterial-colonies-agar-yolo26n-320-v1 | YOLO26N, 320 px | 9 | 0,461 % | AGPL-3.0 | Hugging Face |
| Alternativas de detección de colonias bacterianas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (detección o segmentación de colonias en placas de agar) para establecer una comparación cuantitativa. Tampoco se ofrecen resultados de la familia YOLO26N en otros dominios.

## Limitaciones y advertencias
- El modelo no es utilizable: mAP@50 de 0,461 % y mAP@50-95 de 0,298 % con precisión del 0,2 % y cobertura del 8,3 % indican un detector no funcional; el autor lo declara explícitamente.
- Solo 1 clase (`Paer`) presenta algo de actividad (AP@50 3,6 %, recall 75,0 %); las otras 8 clases marcan 0,0 % en todas las métricas.
- Entrenamiento de una única época sobre 111 imágenes: insuficiente para converger y con riesgo alto de ajuste deficiente.
- Fuga de datos entre particiones: la misma placa fotografiada en días distintos aparece en varios splits, por lo que los resultados pueden ser optimistas incluso dentro de su propia escala.
- Restricción de licencia: los pesos están bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Datos de entrenamiento CC BY 4.0: si se usa o deriva del modelo, debe citarse la fuente (Mikulić, M., Robek, A., Stergar, J., Modic, M., Milanič, M., & Štajduhar, I., 2026, Zenodo, DOI 10.5281/zenodo.20178469).
- Uso exclusivamente de investigación; no apto para diagnóstico clínico ni para automatización de laboratorio en producción.
- Resolución fija de 320 px frente a las imágenes originales de 1800x1224 px, lo que reduce la capacidad de separar colonias pequeñas o próximas.
- Las colonias que se tocan se fusionaron en un único polígono durante la generación del dataset, por lo que el modelo no está preparado para separar instancias solapadas.
- No se dispone de información sobre sesgos, cobertura de idiomas (no aplica) ni métricas de calibración.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/berkimren/bacterial-colonies-agar-yolo26n-320-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/bacterial-colonies-agar-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.20178469
- Plataforma EVREN (página de entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/petri-kabinda-bakteri-kolonisi-bolutleme-8-tur-ve-kontaminant-9-sinif-cc-by-40-yolo26n
- Repositorio Ultralytics: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible
- Demo: no disponible
