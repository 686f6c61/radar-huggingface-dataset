# berkimren/concealed-handgun-thermal-yolo26s-640-v1

## Resumen

`concealed-handgun-thermal-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado por el usuario de Hugging Face `berkimren` para localizar armas de fuego ocultas y personas en imagenes termicas. El modelo resuelve un problema de seguridad y vigilancia: la deteccion de pistolas que no son visibles en el espectro RGB pero si en el termico, una tarea con aplicaciones en control de accesos, auditoria de espacios publicos y analisis forense de grabaciones.

El entrenamiento parte de pesos preentrenados en COCO y se realiza a 640 px durante hasta 100 epocas sobre una unica GPU. El autor declara un mAP50 de 0,97819 y un mAP50-95 de 0,82849 sobre el conjunto de validacion del dataset `berkimren/concealed-handgun-thermal-yolo`, compuesto por 911 fotogramas termicos (750x1000 px) extraidos de 60 videos cortos con 1.573 cajas etiquetadas en dos clases: `person` y `handgun`.

Su relevancia es limitada pero concreta: se publica en el ecosistema `ultralytics` con pesos `best.pt` directamente descargables, un pipeline de inferencia estandar y resultados documentados por clase. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el dataset es pequeno y de un unico escenario interior, y la licencia AGPL-3.0 condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa basado en CNN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | AGPL-3.0 (pesos); el dataset de entrenamiento es CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch, libreria Ultralytics) |
| Resolucion de entrada | 640 px (imgsz=640) |
| Clases | 2: `person`, `handgun` |
| Tarea | object-detection (pipeline_tag) |
| Libreria | ultralytics |
| Tamano del repo | 0,0 GB |
| Fecha de creacion | 2026-12-29 |
| Fecha de actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa de la familia Ultralytics YOLO, en su variante YOLO26S, que predice cajas delimitadoras directamente sobre la imagen en una unica pasada. El modelo se inicializa con pesos preentrenados en COCO y se ajusta con la libreria `ultralytics` a imagenes termicas de 640 px, sin cambios de arquitectura documentados por el autor.

Los datos de entrenamiento provienen del dataset `berkimren/concealed-handgun-thermal-yolo`, publicado bajo CC BY 4.0 con DOI 10.5281/zenodo.15387432 (Munoz, Ruiz-Santaquiteria y Deniz, 2024). Contiene 911 fotogramas de 750x1000 px, tomados uno de cada ocho de 60 videos cortos, con 1.573 cajas: 787 de `handgun` y 786 de `person`. Ademas, 102 fotogramas no tienen etiquetas. El reparto es de 652 / 137 / 122 imagenes y se realiza manteniendo todos los fotogramas de un mismo video en el mismo split, para evitar fuga de informacion. El entrenamiento se ejecuto en la plataforma EVREN y no se documentan tecnicas como RLHF, DPO o decodificacion especulativa, propias de modelos de lenguaje, pero no de un detector.

## Capacidades

- Deteccion de objetos en imagenes termicas en dos clases: `person` y `handgun`.
- Localizacion con cajas delimitadoras a resolucion de entrada de 640 px.
- Inferencia mediante la API de Ultralytics: `YOLO(...).predict("image.jpg", imgsz=640)`.
- Soporte de procesamiento por lotes y de video implicito en la libreria Ultralytics (clase `YOLO`), aunque no esta documentado en la model card.
- Capacidades de tool calling, agentes, razonamiento multi-paso y generacion de texto: no disponibles; es un modelo de vision.
- Capacidades multilingues: no aplica.
- Capacidad especial: el dominio termico permite detectar armas ocultas bajo ropa que serian invisibles en una imagen RGB convencional.

## Casos de uso

- Control de accesos en edificios publicos: el modelo analiza el flujo de camaras termicas en entradas y marca fotogramas con `handgun` detectada por encima de un umbral de confianza, permitiendo revision humana antes de activar protocolos de seguridad.
- Vigilancia en eventos multitudinarios: procesar imagenes termicas de 640 px a alta tasa de fotogramas permite filtrar rapidamente miles de imagenes por la clase `handgun` y reducir la carga de revision manual de los operadores.
- Auditoria forense de grabaciones termicas: sobre un archivo de video almacenado, el detector localiza los intervalos con presencia de pistolas y genera una linea temporal de detecciones con cajas y puntuaciones.
- Investigacion en vision termica: el modelo sirve como baseline para comparar tecnicas de deteccion en infrarrojo frente al dataset UCLM y para evaluar mejoras arquitectonicas con la misma particion de datos.
- Integracion en pipelines industriales de seguridad: los pesos `best.pt` se cargan con `huggingface_hub` y `ultralytics`, por lo que pueden encajarse en un servicio de inferencia existente sin convertir el modelo.
- Pruebas de concepto de deteccion de armas ocultas: util para validar viabilidad tecnica antes de invertir en un sistema de camaras termicas, dado que el coste computacional es bajo y la licencia AGPL es adecuada para prototipos internos.
- Analisis de imagenes de sensores termicos de drone en reconocimiento de personas junto a armas: la clase `person` acompaña a `handgun`, permitiendo evaluar la co-ocurrencia en el mismo fotograma.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card (no verificados de forma independiente; el campo `verified` es `false` en el model-index):

| Metrica | Valor | Ambito |
|---|---|---|
| mAP@50 (box) | 0,97819 (97,8 %) | Global, dataset UCLM |
| mAP@50-95 (box) | 0,82849 (82,8 %) | Global, dataset UCLM |
| Precision | 97,0 % | Global, dataset UCLM |
| Recall | 96,5 % | Global, dataset UCLM |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| person | 99,5 % | 98,6 % | 100,0 % |
| handgun | 95,7 % | 93,7 % | 90,2 % |

No se han publicado comparativas con otros modelos en la informacion disponible, ni resultados en conjuntos de datos externos como COCO, ExDark o el propio benchmark del paper original del dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente en la model card. Por tamano del modelo (variante "S" de YOLO, sin confirmar parametros exactos), la inferencia a 640 px suele requerir entre 2 y 4 GB de VRAM en FP16, pero este dato es una estimacion externa al autor.
- GPU recomendadas: no disponibles en la documentacion. El entrenamiento se realizo en 1 GPU en la plataforma EVREN, sin especificar el modelo.
- Compatibilidad con GPU consumer: previsiblemente cabe en tarjetas de gama media con 6-8 GB (por ejemplo, RTX 3060, RTX 4070), aunque la model card no lo confirma.
- Opciones de despliegue: `ultralytics` (formato `best.pt`), exportacion a otros formatos (ONNX, TensorRT, OpenVINO, TFLite) mediante la utilidad `export` de Ultralytics, aunque no se ofrecen pesos ya convertidos en el repo.
- Latencia y throughput: no disponibles.
- Llama.cpp, vLLM, Ollama, TGI: no aplicables o no documentados para este modelo de vision con pesos PyTorch/Ultralytics.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para elaborar una comparativa cuantitativa con alternativas. Por categoria, podria compararse con detectores termicos de la familia YOLOv8/YOLOv11 (Ultralytics) o de la familia YOLOv5, muy usados en deteccion en infrarrojo, pero no se han encontrado resultados de referencia de esos modelos en el mismo dataset.

| Criterio | concealed-handgun-thermal-yolo26s-640-v1 | Alternativas YOLO infra-rojo (YOLOv5/v8/v11) |
|---|---|---|
| Parametros | no disponible | no disponible en esta ficha |
| Contexto / resolucion | 640 px | 640 px habitual |
| mAP@50 en dataset UCLM | 0,97819 (declarado) | no disponible |
| mAP@50-95 en dataset UCLM | 0,82849 (declarado) | no disponible |
| Licencia | AGPL-3.0 | AGPL-3.0 (Ultralytics) o GPL-3.0 (YOLOv5) |
| Disponibilidad | `berkimren/...` en Hugging Face (0 descargas) | amplia en repositorios publicos |

## Limitaciones y advertencias

- Sobreajuste al escenario: el dataset contiene pocos sujetos en una unica localizacion interior; los fondos son muy similares entre splits (el propio autor lo advierte). El alto mAP declarado puede no generalizar a otras camaras, distancias, climas o entornos.
- Tamano reducido de los datos: 911 imagenes y 1.573 cajas, con 102 imagenes sin etiqueta. Statistically, las metricas tienen alta varianza; los porcentajes por clase (en especial `handgun`, con 90,2 % de recall) deben interpretarse con cautela.
- Recall de la clase `handgun` del 90,2 %: en seguridad, un 9,8 % de pistolas ocultas no detectadas es significativo en produccion.
- Riesgo de falsos positivos: en termica, objetos calientes como moviles, cafeteras o luces pueden confundirse con armas si la distribucion de entrenamiento no las cubre.
- Sesgo de dominio: el modelo es termico y no debe usarse con imagenes RGB; la model card no aclara explicitamente que ocurre si la entrada no es termica, pero es esperable una degradacion severa.
- Licencia AGPL-3.0 en los pesos: obliga a liberar el codigo derivado si se distribuye el modelo dentro de un servicio. Uso comercial requiere licencia Enterprise de Ultralytics, tal como indica el autor.
- Licencia del dataset: CC BY 4.0, que exige atribucion a los autores (Munoz, Ruiz-Santaquiteria y Deniz, 2024) al reutilizarlo o citar el modelo.
- Uso etico y legal: la deteccion de armas en espacios publicos esta sujeta a normativa de proteccion de datos y seguridad; el modelo no debe sustituir la decision humana en entornos criticos.
- Repositorio sin traccion: 0 descargas y 0 likes; no hay comunidad ni verificacion independiente de los resultados.
- No se ofrecen pesos en formatos alternativos (ONNX, TensorRT, GGUF); el despliegue debe hacerlo el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/concealed-handgun-thermal-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/concealed-handgun-thermal-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.15387432
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/termal-kamerada-gizlenmis-tabanca-tespiti-ucl-yolo26s
- Referencia de la libreria Ultralytics: https://docs.ultralytics.com
- Citacion del dataset: Munoz, J., Ruiz-Santaquiteria, J., & Deniz, O. (2024). Thermal Image Dataset for Concealed Handgun Detection. Zenodo.
