# berkimren/staphylococcus-aureus-sim-cells-yolo11s-seg-640-v1

## Resumen

El modelo `staphylococcus-aureus-sim-cells-yolo11s-seg-640-v1` es un detector-segmentador de instancias basado en YOLO11S-SEG de Ultralytics, afinado para segmentar celulas de *Staphylococcus aureus* en imagenes de microscopia de fluorescencia SIM. Lo publica el usuario berkimren en Hugging Face y esta pensado como linea base de segmentacion celular en un unico clase (celula de *S. aureus*).

Se entrena a partir de pesos preentrenados en COCO, a una resolucion de entrada de 640 px, durante hasta 100 epocas en una sola GPU, sobre un conjunto derivado del dataset publico ReScale4DL de segmentacion de *S. aureus* (DOI 10.5281/zenodo.15169018). El resultado declarado por el autor es muy alto en ese dominio concreto: mAP@50 de 0,99481 en cajas y mAP@50-95 de 0,8438 en cajas, con mAP@50-95 de mascara de 72,9 %.

Su relevancia practica reside en que ofrece un pipeline de segmentacion de instancias listo para usar via Ultralytics en un dominio de bioimagen donde los modelos genericos de segmentacion rinden peor. La licencia de los pesos es AGPL-3.0 (derivada de Ultralytics YOLO), lo que condiciona su uso comercial, y el propio autor indica que es para uso de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics YOLO11, variante "small" de segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt` de Ultralytics) |
| Idiomas soportados | no aplica / no disponible (no es modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con la libreria `ultralytics` |

## Arquitectura y entrenamiento

La arquitectura es YOLO11S-SEG de Ultralytics, un detector de un solo paso con rama de segmentacion de instancias (prototipos de mascara + coeficientes por instancia). Se inicializa desde pesos preentrenados en COCO y se afina a 640 px de resolucion de entrada, durante un maximo de 100 epocas, sobre 1 GPU. El framework de entrenamiento es Ultralytics y el entrenamiento se realizo en la plataforma EVREN (evren.ssyz.org.tr).

Los datos proceden del dataset `berkimren/staphylococcus-aureus-sim-cells-yoloseg` (CC BY 4.0), derivado de ReScale4DL: 198 teselas de 810x810 px con 7.378 poligonos, recortadas de 22 imagenes de 2430x2430 px que incluyen celulas wild type y celulas tratadas con PC190723. Los valores de 16 bits se escalaron a 8 bits y las mascaras de instancia se convirtieron a poligonos. El autor conserva el test set original y aparta una imagen completa de entrenamiento por condicion para validacion, con un reparto resultante de 72/18/108. No se reporta uso de RLHF ni DPO (no aplica a un modelo de vision supervisado).

## Capacidades

- Segmentacion de instancias de celulas de *Staphylococcus aureus* en imagenes de fluorescencia SIM, con una unica clase ("Staphylococcus aureus cell").
- Deteccion con cajas delimitadoras asociadas a cada instancia segmentada (salida box + mask de Ultralytics).
- Inferencia sobre imagenes a 640 px con `model.predict(..., imgsz=640)`.
- Integracion directa en Python via `ultralytics` y `huggingface_hub` (`hf_hub_download`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de vision, no de lenguaje.
- No dispone de modo "thinking", vision generativa, audio ni generacion de texto.

## Casos de uso

- Cuantificacion celular en microscopia SIM: contar y medir area/forma de cada instancia de *S. aureus* segmentada, aprovechando la alta precision y recall declarados (99,3 % y 98,9 % en cajas) en imagenes de ese dominio.
- Analisis comparativo de tratamientos: procesar por lotes las imagenes wild type y tratadas con PC190723 para comparar morfologia y numero de celulas, que es precisamente la condicion cubierta en el dataset de entrenamiento.
- Automatizacion de pipelines de bioimagen: sustituir umbralizacion manual o segmentacion clasica en scripts de analisis por lotes con `model.predict`, reduciendo trabajo manual en cada experimento.
- Control de calidad de adquisicion: detectar imagenes donde el numero de instancias segmentadas se desvia del esperado, como senal de problemas de foco, exposicion o densidad celular.
- Etiquetado asistido (pre-anotacion): generar mascaras poligonales preliminares para revisar y corregir en herramientas de anotacion antes de entrenar modelos propios, gracias a la salida de mascaras por instancia.
- Linea base de investigacion: usar este modelo como referencia reproducible (mAP@50 0,99481 en cajas) al comparar arquitecturas o estrategias de entrenamiento en segmentacion bacteriana.
- Prototipos academicos y docencia: demostrar un flujo completo de descarga, inferencia y visualizacion con `results[0].show()` en entornos de investigacion sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros) sobre el dataset de validacion de `berkimren/staphylococcus-aureus-sim-cells-yoloseg` (1 clase):

| Metrica | Cajas (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 99,5 % (0,99481) | 99,5 % |
| mAP@50-95 | 84,4 % (0,8438) | 72,9 % |
| Precision | 99,3 % | 98,9 % |
| Recall | 98,9 % | 98,5 % |

Resultado por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Staphylococcus aureus cell | 99,5 % | 99,3 % | 98,9 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a otros modelos o en conjuntos externos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Por la variante YOLO11S-SEG a 640 px y su formato PyTorch `.pt`, es esperable que quepa holgadamente en GPU de consumo, pero el autor no publica cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor solo indica que el entrenamiento se realizo en 1 GPU durante hasta 100 epocas.
- Compatibilidad con GPU de consumo: probable por tratarse de la variante "small" de YOLO11-SEG a 640 px, aunque no se aportan mediciones concretas.
- Opciones de despliegue: la documentada es la libreria `ultralytics` en Python, cargando `best.pt` via `hf_hub_download`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos de segmentacion de *S. aureus* ni con otras variantes de YOLO11-SEG. Como referencia generica de la familia, el propio modelo se define frente a los pesos COCO-pretrained de Ultralytics, de los que parte:

| Modelo | Parametros | Contexto/entrada | Rendimiento en este dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staphylococcus-aureus-sim-cells-yolo11s-seg-640-v1 | no disponible | 640 px | mAP@50 0,99481 (box), mAP@50-95 0,8438 (box) | AGPL-3.0 | Hugging Face |
| YOLO11S-SEG preentrenado en COCO (Ultralytics) | no disponible | 640 px | no disponible en este dominio | AGPL-3.0 | Ultralytics |
| Alternativas de segmentacion celular | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere una licencia Enterprise de Ultralytics. El autor indica ademas que el modelo es solo para investigacion.
- El dataset de entrenamiento es pequeno y especifico (198 teselas, 22 imagenes originales, una unica clase); el rendimiento fuera de ese dominio, con otras especies, otros modos de microscopia, otras escalas o distinta relacion senal-ruido, no esta validado y puede degradarse notablemente.
- Clase unica: no distingue estados celulares, morfologias ni condiciones de tratamiento; toda instancia se etiqueta como "Staphylococcus aureus cell".
- Los valores declarados (mAP@50 de 0,99481, mAP@50-95 de 0,8438) son del autor y aparecen marcados como `verified: false`; no hay evaluacion independiente.
- Riesgo de falsos positivos y negativos en imagenes con solapamiento celular, desenfoque o baja intensidad, no cuantificado en la informacion disponible.
- El preprocesado del entrenamiento implica reescalado de 16 a 8 bits y conversion de mascaras a poligonos; imagenes con otra profundidad de bits o formato pueden requerir el mismo tratamiento para mantener el rendimiento.
- No es un modelo de lenguaje: no admite prompts, tool calling, agentes ni capacidades multilingues; cualquier uso de ese tipo exige combinarlo con otro modelo.
- El tamano del repositorio aparece como 0.0 GB y no se detalla el numero de parametros ni el hardware exacto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/staphylococcus-aureus-sim-cells-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/staphylococcus-aureus-sim-cells-yoloseg
- DOI del dataset original (ReScale4DL): https://doi.org/10.5281/zenodo.15169018
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/staphylococcus-aureus-hucre-bolutleme-yapilan-yolo11s-seg

Cita solicitada por el autor del dataset:

> Ferreira, M. G., Saraiva, B. M., Brito, A. D., Pinho, M. G., Henriques, R., & Gomez-de-Mariscal, E. (2025). ReScale4DL - Staphylococcus aureus segmentation dataset - WT cells with and without PC190723. Zenodo. https://doi.org/10.5281/zenodo.15169018 (CC BY 4.0).
