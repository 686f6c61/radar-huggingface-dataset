# berkimren/buried-mines-thermal-uav-yolo26s-640-v1

## Resumen

El modelo `buried-mines-thermal-uav-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, desarrollado por el usuario de Hugging Face `berkimren`. Está especializado en la detección de réplicas de minas terrestres enterradas en imágenes térmicas capturadas desde UAV (vehículos aéreos no tripulados). El problema que resuelve es la localización automática de artefactos enterrados a 0-10 cm de profundidad a partir de su huella térmica visible, una tarea relevante para la investigación en desminado humanitario.

Es un baseline entrenado desde pesos preentrenados en COCO a una resolución de 640 px durante hasta 100 épocas en una sola GPU. El modelo pertenece a la familia YOLO26 (tamaño S, versión pequeña) y se distribuye como pesos Ultralytics en formato `.pt`. Su relevancia actual radica en que demuestra un pipeline reproducible de detección térmica aérea aplicada a un caso de estudio humanitario, con resultados de validación documentados y dataset abierto derivado de un registro con DOI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `.pt`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa diseñado para inferencia en tiempo real. Se entrenó desde pesos preentrenados en COCO, a una resolución de inferencia de 640 px y durante un máximo de 100 épocas sobre una única GPU. No se dispone de más detalles sobre la arquitectura interna, la composición exacta del dataset de preentrenamiento ni el uso de técnicas de ajuste como RLHF o DPO (no aplican en este tipo de modelo).

Los datos de entrenamiento provienen del dataset `berkimren/buried-mines-thermal-uav-yolo` (CC BY 4.0): 628 imágenes térmicas de 336x256 px con 662 cajas delimitadoras que cubren la huella térmica visible de réplicas de minas enterradas a 0-10 cm; 71 imágenes no contienen minas. Las imágenes proceden de Tenorio-Tamayo et al. (Mendeley Data, DOI 10.17632/732ngnf4r3.4, CC BY 4.0), con anotaciones añadidas por el registro citado. El split (442 / 100 / 86) mantiene juntos todos los fotogramas de un mismo vuelo y zona para evitar fugas entre conjuntos. Solo hay un sitio de estudio y no se emplearon explosivos reales.

## Capacidades

- Detección de objetos en imágenes térmicas de UAV: localiza réplicas de minas enterradas mediante cajas delimitadoras sobre su huella térmica.
- Clasificación de una única clase (`mine`).
- Procesamiento de imágenes de 336x256 px reescaladas a la resolución de inferencia de 640 px.
- Inferencia rápida y ligera apta para despliegue en tiempo real (familia YOLO26S).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modo de pensamiento, visión generativa, audio ni otras modalidades.

## Casos de uso

- Investigación en desminado humanitario: el modelo permite evaluar la viabilidad de la detección automática de artefactos enterrados a partir de huellas térmicas aéreas, sirviendo como baseline reproducible para futuros estudios.
- Análisis de vuelos de UAV con cámara térmica: integrar el detector en pipelines de procesamiento de secuencias térmicas para localizar regiones candidatas en mapas de calor y priorizar la revisión humana.
- Generación de mapas de candidatos en experimentos controlados: sobre zonas con réplicas enterradas (no explosivos reales), producir mapas georreferenciados de detecciones para comparar con la verdad terreno.
- Benchmark de nuevos detectores: usar el mAP@50 del 66.3 % y mAP@50-95 del 36.3 % como referencia para comparar modelos de detección térmica en el mismo dataset.
- Evaluación de técnicas de aumento de datos o ajuste fino: el modelo puede emplearse como punto de partida (fine-tuning) en datasets similares de detección térmica aérea.
- Prototipado de sistemas de alerta en simulaciones: en entornos de simulación con réplicas, el detector puede alimentar un sistema de aviso para operadores humanos, siempre con supervisión y nunca como decisión de seguridad en campo.
- Docencia y demostraciones en visión por computador: ejemplo práctico de pipeline Ultralytics aplicado a un dominio humanitario con dataset abierto y métricas documentadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el dataset `berkimren/buried-mines-thermal-uav-yolo` (LegBreaker-AD v2, 1 clase):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0.66296 (66.3 %) |
| box mAP@50-95 | 0.36279 (36.3 %) |
| Precision (box) | 74.0 % |
| Recall (box) | 61.1 % |
| AP@50 clase `mine` | 67.1 % |
| Precision clase `mine` | 77.6 % |
| Recall clase `mine` | 61.9 % |

No se han publicado resultados de benchmarks frente a modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (YOLO26S, pesos en `.pt`), es esperable un consumo moderado, aunque el dato exacto no consta en la información proporcionada.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una sola GPU (modelo no especificado).
- Cabe en GPU de consumo: no disponible de forma confirmada; por el tamaño S de YOLO26 es plausible en GPUs de consumo, pero no hay dato oficial en la información proporcionada.
- Opciones de despliegue: Ultralytics (API Python mostrada en la model card) mediante `huggingface_hub.hf_hub_download` + `ultralytics.YOLO`; otras opciones (vLLM, llama.cpp, Ollama, TGI, TensorRT) no están documentadas para este modelo en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo se posiciona como baseline YOLO26S sobre un dataset específico de detección térmica de réplicas de minas; no se han documentado alternativas equivalentes en la información disponible.

| Modelo | Parametros | Contexto/Ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| buried-mines-thermal-uav-yolo26s-640-v1 | no disponible (YOLO26S) | no aplica (visión) | mAP@50 = 66.3 %; mAP@50-95 = 36.3 % | AGPL-3.0 (pesos) / CC BY 4.0 (datos) | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el dataset procede de un único sitio de estudio y de un número limitado de imágenes (628), por lo que el modelo puede no generalizar a otras condiciones térmicas, suelos, altitudes o cámaras.
- Riesgo de alucinación: como detector de objetos, puede producir falsos positivos y falsos negativos; el recall es del 61.1 % en el conjunto de validación, lo que implica que una proporción importante de minas podría no detectarse.
- Limitación de contexto/dominio: entrenado solo con réplicas enterradas a 0-10 cm; no se ha validado en explosivos reales ni en condiciones de campo reales. La resolución de entrada del dataset es 336x256 px, reescalada a 640 px.
- Restricción de licencia: los pesos están bajo AGPL-3.0 por haber sido producidos con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento están bajo CC BY 4.0 con obligación de cita a los autores del dataset.
- Caveat de producción: la model card advierte explícitamente que el modelo no debe usarse para decisiones de seguridad en campo; es un baseline de investigación, no un sistema operativo de desminado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el tamaño del repo se reporta como 0.0 GB, sin más datos sobre empaquetado o versiones.
- Los resultados de benchmarks provienen del autor y están marcados como no verificados.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/berkimren/buried-mines-thermal-uav-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/buried-mines-thermal-uav-yolo
- DOI del registro Zenodo: https://doi.org/10.5281/zenodo.24889964
- DOI de los datos originales (Mendeley Data): https://doi.org/10.17632/732ngnf4r3.4
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-termal-goruntulerinde-gomulu-mayin-tespit-yolo26s
