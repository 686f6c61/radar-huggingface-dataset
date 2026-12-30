# berkimren/birch-logs-low-light-yolo11s-seg-640-v1

## Resumen
birch-logs-low-light-yolo11s-seg-640-v1 es un modelo de segmentacion de instancias basado en YOLO11S-SEG desarrollado por el usuario berkimren, orientado a la deteccion y delineado de troncos de abedul en condiciones de baja luminosidad (crepusculo). Se entrenó a partir de pesos preentrenados en COCO durante hasta 100 epocas a una resolucion de 640 px sobre una unica GPU.

El modelo resuelve un problema acotado y especifico: la segmentacion de una sola clase ("log") en imagenes capturadas en entornos forestales con poca luz, un escenario relevante para robotica forestal, automatizacion de aprovechamientos madereros y vision por computador en campo. Su relevancia radica en el rendimiento declarado sobre el conjunto de validacion del autor (mAP@50 de 0.99364 en cajas y 0.87335 en mAP@50-95), asi como en el caracter abierto de los datos de entrenamiento, publicados en Zenodo bajo CC BY 4.0.

Al tratarse de un modelo pequeno de la familia YOLO11 (variante S, con backbone Ultralytics y cabecera de segmentacion), esta disenado para inferencia en tiempo real en dispositivos con recursos limitados, aunque su licencia AGPL-3.0 impone restricciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics, single-stage detector con cabecera de segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no apto para texto) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de Ultralytics; no se listan variantes GGUF/INT8 en la informacion) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (Ultralytics / PyTorch) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura YOLO11S-SEG de Ultralytics: un backbone CNN con bloques C3k2 y atencion ligera, FPN/PAN para fusion multiescala y una cabecera de segmentacion que predice mascaras por instancia ademas de cajas. Se trata de la variante "S" (small), pensada para un equilibrio entre precision y coste computacional en inferencia en tiempo real.

Se inicializo desde pesos YOLO11S-SEG preentrenados en COCO y se ajusto durante hasta 100 epocas a 640 px sobre una unica GPU. Los datos de entrenamiento provienen del conjunto `berkimren/birch-logs-low-light-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.23889493), usando unicamente el escenario de validacion (Validation_workarea) con particion por fecha de captura: 320 imagenes de entrenamiento (2025-11-03 y 11-07) y 240 de validacion (2025-10-30), todas de un mismo emplazamiento. No se documentan fases de RLHF, DPO ni tecnicas adicionales especificas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades
- Segmentacion de instancias de una unica clase ("log") en imagenes con baja luminosidad.
- Deteccion de cajas delimitadoras junto con mascaras por instancia.
- Inferencia a 640 px con la libreria Ultralytics, apta para pipelines en tiempo real.
- Ejecucion sobre imagenes estaticas o flujos de video (no documentado explicitamente, pero habitual en YOLO11-SEG).
- Sin capacidades de texto, razonamiento linguistico, tool calling ni agentes.
- Sin soporte multilingue (modelo puramente visual).
- No se documentan modos especiales (thinking, vision multimodal, audio).

## Casos de uso
- Robotica forestal: integracion en drones o robots de campo para localizar y segmentar troncos de abedul en condiciones de crepusculo, aprovechando la ventana de 640 px y el backbone ligero de YOLO11S.
- Automatizacion de aprovechamientos madereros: conteo y contorno automatico de troncos en imagenes de patio o pila, usando las mascaras para estimar volumen y disposicion.
- Vision en tiempo real embebida: ejecucion en Jetson o GPUs de consumo para procesar flujos de camara a bordo, gracias al tamano reducido de la variante S.
- Validacion de calidad en silvicultura: revision de imagenes capturadas en campo para verificar la presencia y contorno de troncos en lotes nocturnos o con poca luz.
- Investigacion en vision de baja luminosidad: linea base reproducible para comparar contra otros detectores o tecnicas de aumento de imagen (el dataset y la DOI Zenodo estan publicados).
- Sistemas de inventario y trazabilidad: integracion via API Python de Ultralytics en pipelines de conteo y clasificacion de existencias forestales, siempre que se cumpla la licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), en el dataset `berkimren/birch-logs-low-light-yoloseg`:

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 99.4 % (0.99364) | 94.8 % |
| mAP@50-95 | 87.3 % (0.87335) | 70.4 % |
| Precision | 98.4 % | 92.9 % |
| Recall | 98.3 % | 92.1 % |

Por clase (unica clase "log"): AP@50 99.4 %, precision 98.7 %, recall 98.5 %.

En la model-index solo se registran `box mAP@50 = 0.99364` y `box mAP@50-95 = 0.87335`; los valores de mascara proceden de la tabla narrativa de la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano de la variante S de YOLO11, cabe previsiblemente en GPU de consumo (orden de pocos GB), pero no se confirma.
- GPU recomendadas: no especificadas. El entrenamiento se realizo en 1 GPU (sin detallar modelo).
- Cabe en GPU de consumo: probablemente si (RTX 3060/4060 o superiores), aunque no disponible como dato del autor.
- Opciones de despliegue: libreria `ultralytics` (via `huggingface_hub.hf_hub_download` + `YOLO(...).predict`); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (son incompatibles con este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa cualitativa con otras lineas de Ultralytics y alternativas de segmentacion de instancias; no hay datos comparativos publicados en la informacion.

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| birch-logs-low-light-yolo11s-seg-640-v1 | Segmentacion de instancias (1 clase, baja luz) | no disponible (variante S) | no aplica | AGPL-3.0 | Hugging Face |
| YOLO11S-SEG (COCO) | Segmentacion de instancias (80 clases) | no disponible | no aplica | AGPL-3.0 | Ultralytics |
| YOLOv8S-SEG (COCO) | Segmentacion de instancias (80 clases) | no disponible | no aplica | AGPL-3.0 | Ultralytics |
| Mask R-CNN (COCO) | Segmentacion de instancias | no disponible | no aplica | MIT (detectron2) | Meta AI |

## Limitaciones y advertencias
- Sesgo de dominio: entrenado con imagenes de un unico emplazamiento y un unico tipo de objeto (troncos de abedul en crepusculo); la generalizacion a otras especies, condiciones de iluminacion o localizaciones no esta validada.
- Riesgo de sobreajuste al conjunto de validacion: el mAP@50 de 0.99364 sugiere un conjunto pequeno y homogeneo (240 imagenes de validacion, misma fecha y sitio).
- Sin verificacion independiente de los resultados por parte de la plataforma (`verified: false` en model-index).
- Licencia AGPL-3.0: cualquier uso comercial requiere licencia Enterprise de Ultralytics. Es un caveat critico para entornos de produccion.
- Los datos de entrenamiento estan bajo CC BY 4.0 y exigen citar a los autores del dataset (Paakkoela et al., 2026).
- No es util para tareas de texto, razonamiento ni clasificacion de multiples clases.
- No se documentan metricas de latencia, throughput ni curvas de calibracion; los numeros de rendimiento dependen del conjunto de validacion del propio autor y no son reproducibles sin acceso a ese dataset.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/birch-logs-low-light-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/birch-logs-low-light-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.23889493
- Paper asociado: https://doi.org/10.1080/14942119.2026.2770255
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/dusuk-isikta-hus-kutugu-bolutleme-otonom-orma-yolo11s-seg
