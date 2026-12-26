# berkimren/whitefly-sticky-traps-yolo11s-1280-v1

## Resumen

whitefly-sticky-traps-yolo11s-1280-v1 es un modelo de deteccion de objetos basado en Ultralytics YOLO11 en su variante "s" (small), desarrollado por el usuario berkimren y publicado en Hugging Face. Su proposito es detectar tres clases de insectos sobre trampas cromotropicas amarillas en entornos de invernadero: mosca blanca (whitefly) y dos depredadores beneficiosos, Macrolophus y Nesidiocoris. El modelo se entrena desde pesos preentrenados en COCO a una resolucion de entrada de 1280 px durante un maximo de 200 epocas sobre una unica GPU.

El modelo resuelve un problema concreto de agricultura de precision: automatizar el conteo y la clasificacion de plagas y fauna auxiliar en trampas adhesivas, evitando el recuento manual que consume tiempo y es propenso a errores. Es relevante porque las trampas amarillas se fotografian a alta resolucion (5184x3456 px en el dataset original) y los insectos ocupan muy pocos pixeles, por lo que la resolucion de inferencia de 1280 px es un compromiso practico entre deteccion de objetos pequenos y coste computacional.

El modelo forma parte de un ecosistema mas amplio que incluye el dataset asociado `berkimren/whitefly-sticky-traps-yolo` (CC BY 4.0) y una ficha de despliegue en la plataforma EVREN. La licencia de los pesos es AGPL-3.0 como consecuencia del uso de Ultralytics YOLO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), variante small (s), red de deteccion de objetos de una etapa |
| Parametros totales | no disponible (la variante YOLO11s de Ultralytics tiene del orden de 9,4 M de parametros segun la documentacion oficial, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no secuencial) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`; no se documentan variantes exportadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); dataset CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), libreria Ultralytics |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa perteneciente a la familia YOLO11 de Ultralytics, en variante small. La arquitectura combina un backbone convolucional con cuellos de agregacion de caracteristicas y cabezas de deteccion anchor-free, aunque la model card no detalla las capas concretas ni las innovaciones internas de YOLO11 (como modulos C3k2 o attention-aware). La resolucion de entrenamiento e inferencia es de 1280 px, superior a la resolucion estandar de 640 px, lo que resulta adecuado para objetos pequenos como los insectos sobre trampas adhesivas.

El entrenamiento parte de pesos preentrenados en COCO y se ejecuta durante hasta 200 epocas en una sola GPU mediante Ultralytics. La model card no especifica el numero de tokens (no aplica), el esquema de aumentos de datos ni si se empleo ajuste fino por etapas. Los datos de entrenamiento provienen del dataset `berkimren/whitefly-sticky-traps-yolo`, con un split de 227 imagenes de entrenamiento y 57 de validacion a 5184x3456 px, derivado del trabajo de Nieuwenhuizen et al. (2019) con anotaciones revisadas (CC BY 4.0) y un DOI en Zenodo. No se menciona el uso de tecnicas de refuerzo o alineacion (RLHF/DPO), logicas para un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes con 3 clases: Nesidiocoris, Whitefly y Macrolophus.
- Localizacion con cajas delimitadoras (bounding boxes) sobre imagenes de trampas cromotropicas amarillas.
- Inferencia a 1280 px, adecuada para objetos pequenos de alta densidad.
- Capacidad de conteo de insectos por imagen derivada de las detecciones.
- Integracion con la libreria Ultralytics (`YOLO.predict`) y carga via `huggingface_hub`.
- No soporta tool calling, agentes, capacidades multimodales ni generacion de texto.

## Casos de uso

- Monitorizacion automatizada de invernaderos: captura periodica de fotografias de trampas amarillas y conteo automatico de mosca blanca y depredadores para estimar la presion de plaga y la poblacion de fauna auxiliar.
- Agricultura de precision y control biologico: uso de las detecciones de Macrolophus y Nesidiocoris para evaluar si la poblacion de depredadores es suficiente y decidir si se necesita liberar mas individuos.
- Sistemas de alerta temprana en produccion horticola: integracion del modelo en una tuberia que procese imagenes de campo y dispare alertas cuando el recuento de mosca blanca supere un umbral configurado.
- Investigacion agronomica: automatizacion de conteos en experimentos de eficacia de tratamientos, reduciendo el tiempo de anotacion manual en estudios con muchas imagenes.
- Servicio de inspeccion para asesorias tecnicas: procesamiento por lotes de fotografias enviadas por productores para generar informes de estado fitosanitario.
- Integracion en drones o sistemas de vision embebida: al ser un modelo "s" y poder ejecutarse con herramientas de exportacion de Ultralytics, puede desplegarse en dispositivos de borde cercanos al invernadero para inferencia local sin subir imagenes a la nube.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (no verificados) sobre el conjunto de validacion del dataset `berkimren/whitefly-sticky-traps-yolo` son:

| Metrica | Valor (caja) |
|---|---|
| mAP@50 | 83,2 % (0,83155) |
| mAP@50-95 | 36,0 % (0,35963) |
| Precision | 76,6 % |
| Recall | 84,2 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Nesidiocoris | 88,3 % | 66,2 % | 95,1 % |
| Whitefly | 84,4 % | 81,6 % | 85,1 % |
| Macrolophus | 71,2 % | 73,7 % | 66,1 % |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para la variante YOLO11s a 1280 px se puede estimar del orden de 2-4 GB en precision FP16 o FP32, segun el tama\u00f1o de lote, aunque este dato no esta confirmado en la model card.
- GPU recomendadas: no se especifican; por tamano del modelo es razonable usar GPU consumer como RTX 3060/4070/4090, o GPU de datacenter (A100, H100) para procesamiento por lotes.
- Compatibilidad con GPU consumer: probable a 1280 px con lotes pequenos, aunque no hay datos oficiales de memoria.
- Opciones de despliegue: Ultralytics (PyTorch) es la opcion documentada; exportaciones a ONNX, TensorRT o formato EdgeTPU son posibles via Ultralytics pero no se han publicado en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia general de la misma familia, la variante YOLO11n (nano) seria mas ligera pero con menor capacidad de deteccion de objetos pequenos, y YOLO11m o YOLO11l mas precisas pero con mayor coste computacional; no obstante, no hay datos de rendimiento del autor para esos modelos ni comparativas publicadas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whitefly-sticky-traps-yolo11s-1280-v1 | no disponible (variante s) | no aplica | mAP@50 83,2 % | AGPL-3.0 | Hugging Face |
| YOLO11n (variante generica, sin entrenar en este dataset) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| Modelos similares en deteccion de plagas | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La metricas son declaradas por el autor y aparecen como no verificadas en el model-index.
- El dataset de validacion es pequeno (57 imagenes), por lo que el rendimiento puede variar en condiciones reales de campo distintas a las de las imagenes de entrenamiento.
- La clase Macrolophus tiene el AP@50 mas bajo (71,2 %) y un recall de 66,1 %, lo que sugiere mayor dificultad de deteccion frente a Whitefly y Nesidiocoris.
- Riesgo de confusion entre clases morfologicamente similares (depredadores y plaga) y de falsos positivos por texturas o manchas en la trampa adhesiva; no se han publicado estudios de sensibilidad especificos.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics, segun indica la propia model card.
- El uso del modelo tambien obliga a respetar la licencia CC BY 4.0 del dataset y citar a los autores de las anotaciones revisadas (Nunes, 2026).
- No esta validado para otras especies ni para otros soportes distintos de trampas amarillas.
- No se documentan pruebas sobre sesgo adicionales, robustez a cambios de iluminacion o dominios distintos al del invernadero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/whitefly-sticky-traps-yolo11s-1280-v1
- Dataset: https://huggingface.co/datasets/berkimren/whitefly-sticky-traps-yolo
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.23891420
- Plataforma EVREN (ficha de entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/sari-yapiskan-tuzaklarda-beyaz-sinek-ve-yarar-yolo11s
- Sitio de Ultralytics (documentacion de YOLO): https://docs.ultralytics.com/
