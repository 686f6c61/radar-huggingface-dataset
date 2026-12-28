# berkimren/soybean-field-small-insects-yolo26s-640-v1

## Resumen

El modelo `soybean-field-small-insects-yolo26s-640-v1`, publicado por el usuario de Hugging Face `berkimren`, es un detector de objetos basado en la arquitectura Ultralytics YOLO26S orientado a la deteccion y el conteo de insectos pequenos en fotografias de campo de soja. Se ha entrenado como baseline a partir de pesos preentrenados en COCO, con un tamano de entrada de 640 px y hasta 100 epocas sobre una unica GPU, segun indica su model card.

El problema que aborda es concreto: la monitorizacion automatizada de plagas en cultivos de soja, donde los insectos aparecen como objetos muy pequenos en imagenes de campo. El modelo se ha entrenado sobre el conjunto INSECT-SOYBEAN-DET-1C, compuesto por 987 fotografias de movil tomadas en Dourados (Brasil) y 6.444 cajas anotadas manualmente, con una unica clase generica (`insect`). Su relevancia es la de un punto de partida reproducible para pipelines de vision agricola, no un sistema listo para produccion: sus metricas de validacion son modestas y la licencia AGPL-3.0 impone condiciones relevantes para uso comercial.

No se dispone de informacion sobre parametros, longitud de contexto ni idiomas, ya que no son magnitudes aplicables a un detector de objetos de este tipo y no aparecen en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de 640 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser pesos Ultralytics `.pt` pueden convertirse a FP16/INT8 o a formatos como ONNX/TensorRT con herramientas de Ultralytics, pero no esta declarado |
| Idiomas soportados | no disponible (la tarea es vision; no aplica un uso linguistico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch Ultralytics (`best.pt`) |
| Tarea (pipeline) | object-detection |
| Libreria | ultralytics |
| Tamano del repositorio | 0.0 GB |
| Dataset de entrenamiento | berkimren/soybean-field-small-insects-yolo (CC BY 4.0) |
| Numero de clases | 1 (`insect`) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO de la familia Ultra lytics (variante "s" de YOLO26), entrenado con la libreria `ultralytics`. El autor indica que parte de pesos preentrenados en COCO y entrena a 640 px durante hasta 100 epocas en una unica GPU. No se detallan en la model card hiperparametros adicionales, esquema de augmentacion o funcion de perdida; no se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a esta familia.

Los datos de entrenamiento provienen del dataset INSECT-SOYBEAN-DET-1C: 987 fotografias tomadas con movil a aproximadamente un metro de las plantas en Dourados (Brasil), con 6.444 cajas anotadas a mano y una unica clase generica. Las imagenes se reescalaron de 4032x2268 a 2048x1152 px y el split corresponde al pliegue 1 del protocolo original de cinco pliegues (671 de entrenamiento / 118 de validacion / 198 de test). La model card advierte de que la mayoria de las cajas miden unos 23 px de ancho tras el reescalado, por lo que recomienda entrenar a mayor resolucion si se pretende mejorar la deteccion. No existen etiquetas de especie.

## Capacidades

- Deteccion de objetos de una sola clase (`insect`) en imagenes de campo de soja.
- Conteo de insectos a partir de las detecciones generadas.
- Inferencia sobre imagenes individuales mediante la API de Ultralytics (`model.predict`), compatible con entrenamiento y evaluacion adicionales con la misma libreria.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un detector de vision, no un modelo de lenguaje.
- No dispone de capacidades multilingues, de audio ni de generacion de texto.
- No se documenta un modo "thinking" ni etiquetas think.

## Casos de uso

- Monitorizacion de plagas en parcela: el modelo permite contar insectos en fotografias tomadas a un metro del cultivo y generar series temporales de presion de plaga por parcela, lo que ayuda a decidir el momento de intervencion.
- Filtrado previo en inspeccion con dron o movil: al ser un detector ligero de la variante "s", puede ejecutarse en el borde o en un servidor modesto para descartar imagenes sin presencia de insectos antes de un analisis mas costoso.
- Etiquetado asistido: las detecciones se usan como propuestas preliminares para acelerar la anotacion manual en nuevos conjuntos de datos agricolas de la misma clase.
- Investigacion agronomica comparativa: sirve como baseline sobre el que medir mejoras en resolucion de entrada, cambios de backbone o tecnicas de deteccion de objetos pequenos.
- Integracion en cuadernos de campo digitales: las cajas y conteos pueden exportarse junto a metadatos (fecha, geolocalizacion) para construir histogramas de abundancia por localidad.
- Prototipos de alerta temprana en invernadero o parcela experimental: al ser amenable a despliegue con Ultralytics y formatos exportables, permite construir un pipeline de captura periodica y notificacion cuando el conteo supera un umbral.
- Validacion cruzada con datasets publicos: el modelo puede servir de referencia para comparar criterios de anotacion y preprocesado en estudios de vision agricola.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks adicionales a los declarados por el autor en la model card. Los datos oficiales de `model-index` y de la tarjeta son los siguientes:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0.56436 (56,4 %) |
| box mAP@50-95 | 0.23759 (23,8 %) |
| Precision (box) | 58,5 % |
| Recall (box) | 55,9 % |

Resultados por clase (declarados por el autor):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| insect | 56,4 % | 60,0 % | 56,0 % |

No hay comparativas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al tratarse de un YOLO de variante "s", la inferencia a 640 px es ligera y suele caber en GPU de consumo, pero no se aporta una cifra exacta en la documentacion.
- GPU recomendadas: el autor indica que el entrenamiento se realizo en una unica GPU sin especificar modelo; la inferencia no requiere hardware de datacenter.
- Encaje en GPU de consumo: previsiblemente si en tarjetas con 6-8 GB o mas de VRAM; no declarado por el autor.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict`), y exportacion a formatos compatibles con el ecosistema de Ultralytics (ONNX, TensorRT, OpenVINO, TFLite) mediante sus utilidades.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponibles: la informacion proporcionada no incluye comparativas con otros detectores ni modelos de la misma categoría.

## Limitaciones y advertencias

- Detector de una sola clase generica (`insect`): no identifica especie ni taxon; solo responde a la clase `insect`.
- Metricas modestas: mAP@50-95 de 0,238 y recall de 55,9 %, insuficientes para sistemas de decision agronomica sin validacion local adicional.
- Objetos pequenos: la mayoria de cajas miden unos 23 px tras el reescalado; la model card recomienda entrenar a mayor resolucion para mejorar el rendimiento.
- Dominio limitado: entrenado con 987 fotos tomadas con movil a aproximadamente un metro en Dourados (Brasil); puede degradarse con otras camaras, iluminacion, cultivos o especies.
- Conjunto pequeno: 671 imagenes de entrenamiento; riesgo notable de sobreajuste y de baja generalizacion a nuevas parcelas.
- Licencia AGPL-3.0 en los pesos (por proceder de Ultralytics YOLO): el uso comercial requiere licencia Enterprise de Ultralytics segun la propia tarjeta.
- Datos de entrenamiento bajo CC BY 4.0: obliga a citar a los autores del dataset (Pereira de Freitas Neto et al., 2026), aunque la tarjeta no menciona un requisito de atribucion adicional sobre los pesos.
- Riesgo de falsos positivos y negativos en condiciones de campo reales (fondo vegetal denso, oclusion, insectos en movimiento) no cuantificado.
- No contiene informacion sobre sesgos demograficos ni linguisticos; no aplica al ser vision especifica de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/soybean-field-small-insects-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/soybean-field-small-insects-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.22698238
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/soya-tarlasinda-kucuk-bocek-tespiti-ve-sayimi-yolo26s
- Repositorio de Ultralytics (libreria): https://github.com/ultralytics/ultralytics
