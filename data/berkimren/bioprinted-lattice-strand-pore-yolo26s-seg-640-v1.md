# berkimren/bioprinted-lattice-strand-pore-yolo26s-seg-640-v1

## Resumen

bioprinted-lattice-strand-pore-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, especializado en detectar y segmentar los filamentos (strands) y los poros (pores) de retículas bioimpresas. Lo publica el usuario berkimren en Hugging Face y se ha entrenado sobre el conjunto de datos propio del autor, compuesto por imágenes cenitales de retículas de Pluronic F127 y GelMA. Resuelve un problema concreto de análisis de imagen en ingeniería de tejidos: la cuantificación automática de la geometría de la retícula impresa, tarea que hasta ahora se hacía a mano o con umbrales poco robustos.

El modelo se entrena a partir de pesos preentrenados en COCO, a una resolución de 640 px y durante hasta 100 épocas en una única GPU. Su relevancia radica en ofrecer un punto de partida reproducible y bien documentado (dataset, partición y métricas declaradas) para pipelines de control de calidad en bioimpresión. La licencia AGPL-3.0 impone restricciones importantes para uso comercial.

Al tratarse de un modelo de visión por computador orientado a segmentación, no tiene ventana de contexto, parámetros de lenguaje ni capacidades multilingües; los campos correspondientes se marcan como no disponibles o no aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (segmentacion de instancias, single-stage) |
| Parametros totales | No disponible (no se declara el numero de parametros; la variante S de YOLO es de escala pequena) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | No disponible (pesos en best.pt de PyTorch; no se declaran variantes cuantizadas) |
| Idiomas soportados | No disponible / no aplica |
| Licencia | AGPL-3.0 (pesos, por haberse producido con Ultralytics YOLO); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt de Ultralytics); no disponible si existen ONNX, TensorRT o similares |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, un detector/segmentador de una sola etapa que predice cajas y máscaras de instancia por clase en una sola pasada. Se parte de pesos preentrenados en COCO y se ajusta ("fine-tuning") a la tarea de segmentación de dos clases: `strand` y `pore`. La entrada de inferencia es de 640 px y el entrenamiento se prolonga hasta 100 épocas en una única GPU, según la model card. No se reporta número de parámetros, composición detallada del dataset de preentrenamiento ni uso de técnicas como RLHF o DPO (no aplicables en este dominio).

Los datos de entrenamiento proceden del conjunto berkimren/bioprinted-lattice-strand-pore-yoloseg (CC BY 4.0, DOI 10.5281/zenodo.23689927), con 384 imágenes de 1280x1024 px y 1.443 polígonos: 923 de `strand` y 520 de `pore`. Los polígonos de LabelMe se usan directamente y las máscaras de LabelMe (asistidas por SAM 2 y corregidas a mano) se convierten por contorno; se descartaron 891 fragmentos menores de 30 px². Las imágenes TIFF se convirtieron a JPEG con calidad 95. La partición se hizo por condición de impresión sobre 64 condiciones, con 270/60/54 imágenes (semilla 42). El entrenamiento se realizó en la plataforma EVREN.

## Capacidades

- Segmentación de instancias de dos clases (`strand` y `pore`) en imágenes cenitales de retículas bioimpresas de Pluronic F127 y GelMA.
- Predicción conjunta de cajas delimitadoras y máscaras a partir de una sola imagen de 640 px.
- Inferencia directa con la librería Ultralytics mediante `YOLO(...).predict()`.
- Integración con el ecosistema Ultralytics (entrenamiento, validación, exportación) y con `huggingface_hub` para descargar los pesos.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües, audio ni modalidad textual.

## Casos de uso

- Control de calidad en bioimpresión: tras imprimir una retícula, una cámara cenital toma una imagen y el modelo segmenta filamentos y poros para medir área, uniformidad y tamaño de poro de forma automática.
- Cuantificación de porosidad en línea: las máscaras de la clase `pore` permiten calcular la fracción de área porosa por muestra, un indicador clave de la fidelidad de impresión.
- Análisis de fidelidad geométrica de los filamentos: las máscaras de `strand` permiten medir el grosor y la continuidad de los filamentos frente al diseño CAD.
- Monitorización de estabilidad de tintas (Pluronic F127, GelMA): comparar lotes y condiciones de impresión detectando cambios en la geometría de la retícula.
- Pipeline de micrografía de alto rendimiento: procesar lotes de imágenes 1280x1024 con inferencia a 640 px para anotar automáticamente nuevos conjuntos y reducir el etiquetado manual.
- Generación de datos etiquetados para modelos aguas abajo: usar las máscaras generadas como preetiquetado (pre-anotación) antes de la corrección manual en LabelMe.
- Investigación en ingeniería de tejidos: obtención de métricas morfológicas reproducibles en estudios de caracterización de andamiajes impresos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el usuario que publica esta ficha):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 96,9 % | 97,3 % |
| mAP@50-95 | 83,2 % | 82,4 % |
| Precision | 96,1 % | 94,2 % |
| Recall | 91,6 % | 92,7 % |

Detalle por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| strand | 97,8 % | 94,8 % | 95,8 % |
| pore | 95,7 % | 95,0 % | 89,7 % |

En el model-index oficial del autor solo se publican `box mAP@50` (0,96937) y `box mAP@50-95` (0,83182), ambos marcados como `verified: false`. No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para una variante S de YOLO26-SEG a 640 px se espera del orden de 1-2 GB en FP32/FP16 y menos con cuantización, pero es una estimación y no un dato declarado.
- GPU recomendadas: el autor indica entrenamiento en una única GPU (modelo concreto no disponible); para inferencia bastan GPUs de gama media o incluso CPU.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) con alta probabilidad según la escala S, aunque no se aportan mediciones concretas.
- Opciones de despliegue: Ultralytics (PyTorch) como vía principal; exportaciones a ONNX, TensorRT o similares mediante las utilidades de Ultralytics (no declaradas específicamente, no disponibles como artefactos publicados). Existen inferencias en llama.cpp/Ollama no aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles; no se declaran cifras.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | Resolucion | mAP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| bioprinted-lattice-strand-pore-yolo26s-seg-640-v1 | Segmentacion de instancias | 2 (strand, pore) | 640 px | mAP@50 box 96,9 % / mask 97,3 % | AGPL-3.0 | Hugging Face |
| Otras variantes YOLO26-SEG (n/s/m/l/x) | Segmentacion de instancias | General / configurable | Configurable | No disponible para este dataset | AGPL-3.0 | Ultralytics / Hugging Face |
| Segment Anything (SAM 2) | Segmentacion guiada por prompts | Sin clases fijas | Configurable | No comparable en este dataset | Permisiva (según variante) | Meta / Hugging Face |

La comparativa cuantitativa con alternativas queda limitada porque no hay resultados públicos de otros modelos sobre el dataset `berkimren/bioprinted-lattice-strand-pore-yoloseg` en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos por haberse generado con Ultralytics YOLO: el uso comercial requiere licencia enterprise de Ultralytics. Los datos subyacentes son CC BY 4.0 y exigen citar al autor (Mo, H., 2026, Zenodo 10.5281/zenodo.23689927).
- Las métricas son declaradas por el autor y marcadas como no verificadas; no hay validación independiente.
- El conjunto de entrenamiento es pequeño (384 imágenes) y muy específico: retículas de Pluronic F127 y GelMA, dos clases, condiciones de impresión concretas. La generalización a otros biomateriales, escalas de imagen o condiciones de iluminación no está garantizada.
- No se reportan datos sobre sesgos; al tratarse de un modelo de visión, los sesgos se refieren a posibles desviaciones hacia las condiciones de captura dominantes del dataset.
- Riesgo de falsos negativos en poros según el recall de la clase `pore` (89,7 %), inferior al de `strand` (95,8 %).
- No se dispone de información sobre calibración de probabilidades, manejo de imágenes fuera de rango de resolución ni robustez ante oclusión.
- No se declaran versiones cuantizadas ni soporte multilingüe (no aplica).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/bioprinted-lattice-strand-pore-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/bioprinted-lattice-strand-pore-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.23689927
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/biyobaski-izgaralarinda-iplik-ve-gozenek-bolu-yolo26s-seg
- Ultralytics YOLO: https://docs.ultralytics.com/
