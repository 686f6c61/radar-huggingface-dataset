# berkimren/amlid-landmines-rgb-lwir-yolo26s-640-v1

## Resumen

amlid-landmines-rgb-lwir-yolo26s-640-v1 es un detector de objetos basado en Ultralytics YOLO26S, en su variante pequena (sufijo "s"), entrenado por el usuario de Hugging Face berkimren para la deteccion de minas terrestres en imagenes aereas capturadas por drones con sensores RGB y LWIR (infrarrojo lejano). El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante un maximo de 100 epocas en una unica GPU sobre el conjunto de datos AMLID (Adaptive Multispectral Landmine Identification Dataset), que contiene 3.181 imagenes de 640x512 px y 30.741 cajas anotadas de minas superficiales inertes repartidas en cuatro clases: at_plastic, at_metal, ap_plastic y ap_metal.

La relevancia de este modelo radica en su aplicacion a la desminado humanitario: permite detectar automaticamente restos de minas en vuelos de dron combinando informacion del espectro visible y termica, lo que reduce el riesgo para los equipos de desminado y acelera la inspeccion de terrenos extensos. Se trata de un baseline sencillo (una sola GPU, 100 epocas, sin tecnicas avanzadas declaradas) cuyo valor esta en ofrecer un punto de partida reproducible y con metricas publicadas por el autor.

El modelo se publica bajo licencia AGPL-3.0 por haber sido producido con Ultralytics YOLO, lo que condiciona su uso comercial, y el autor advierte explicitamente que no debe emplearse para decisiones de seguridad en campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa, familia YOLO), pesos preentrenados en COCO y ajustados a 640 px |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de imagen de 640 px (imagenes de dataset de 640x512 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (PyTorch, libreria ultralytics); otros formatos de exportacion no disponibles en la informacion |

## Arquitectura y entrenamiento

Se trata de un detector de objetos YOLO26 en tamano "s" (small) de la libreria Ultralytics. El entrenamiento parte de pesos preentrenados en COCO y se ejecuta a una resolucion de 640 px durante hasta 100 epocas sobre una sola GPU en la plataforma EVREN. No se declaran innovaciones tecnicas adicionales (decodificacion especulativa, attention lineal, etc.) ni detalles de aumento de datos o funciones de perdida mas alla del flujo estandar de Ultralytics.

El conjunto de datos AMLID incluye 3.181 imagenes de 640x512 px con 30.741 cajas de minas superficiales inertes: ap_metal (3.279), ap_plastic (4.411), at_metal (3.532) y at_plastic (19.519). Se emplean tres de los once niveles de fusion RGB-LWIR disponibles: solo RGB, fusion al 50 por ciento y solo LWIR. Se eliminaron 110 duplicados exactos. El autor no proporciona un split oficial; todas las versiones de una misma escena y fotogramas vecinos de un mismo vuelo se mantienen juntos, con una division resultante de 2.241 / 463 / 477 imagenes. El mismo terreno aparece en todos los splits, lo que limita la independencia de la evaluacion.

## Capacidades

- Deteccion de objetos en imagenes aereas (pipeline object-detection) en cuatro clases: at_plastic, at_metal, ap_plastic y ap_metal.
- Procesamiento de imagenes RGB y termicas LWIR, asi como de fusiones al 50 por ciento de ambas modalidades.
- Inferencia en imagen unica mediante la API de Ultralytics: `model.predict("image.jpg", imgsz=640)`.
- Salida de cajas delimitadoras con clase y puntuacion de confianza (formato estandar de Ultralytics).
- Entrada preparada para flujos de dron (imagenes de 640x512 px).
- No dispone de capacidades linguisticas, de generacion de texto, tool calling, agentes, vision general, audio ni modo de razonamiento.

## Casos de uso

- Inspeccion previa de terrenos en desminado humanitario: el modelo puede procesar fotogramas de vuelos de dron para priorizar zonas con posibles minas superficiales antes del despliegue de equipos, reduciendo el area a revisar manualmente.
- Deteccion en vuelo con sensores termicos: al admitir imagenes LWIR y fusiones RGB-LWIR al 50 por ciento, es util en misiones nocturnas o con baja visibilidad donde el contraste termico revela objetos enterrados o superficiales.
- Analisis de series de imagenes aereas: con un modelo YOLO ligero y 640 px de entrada, puede desplegarse en hardware embarcado o en una estacion en tierra para procesar lotes de fotogramas de forma rapida.
- Investigacion y reproduccion de baselines: el autor publica metricas de validacion, la configuracion de entrenamiento (100 epocas, 1 GPU, 640 px) y el dataset asociado, lo que permite reproducir y comparar experimentos en deteccion de minas.
- Evaluacion comparativa de modalidades: al cubrir RGB, LWIR y fusion, el modelo sirve como referencia para estudiar que modalidad aporta mejor rendimiento en cada clase (por ejemplo, at_plastic con AP@50 del 95,4 por ciento frente a ap_metal con el 53,1 por ciento).
- Prototipos academicos de vision multispectral: util para investigaciones sobre fusion de sensores y deteccion de objetos en entornos de defensa, con la advertencia de no usarlo para decisiones operativas en campo.
- Sistemas de alerta temprana en demostraciones: aunque no validado para seguridad, puede integrarse en demostraciones y pruebas de concepto de pipelines de deteccion automatica en drones.

## Benchmarks y rendimiento

Resultados de validacion declarados por el autor (no verificados de forma independiente) sobre el dataset AMLID (4 clases):

| Metrica | Valor global |
|---|---|
| box mAP@50 | 75,9 % (0,75887) |
| box mAP@50-95 | 41,5 % (0,41525) |
| Precision | 81,5 % |
| Recall | 72,3 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| at_plastic | 95,4 % | 93,3 % | 93,2 % |
| at_metal | 89,5 % | 88,8 % | 86,9 % |
| ap_plastic | 63,7 % | 75,0 % | 60,3 % |
| ap_metal | 53,1 % | 61,2 % | 51,9 % |

No hay resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; por el tamano de la variante "s" de YOLO y la entrada de 640 px, cabe previsiblemente en GPUs de consumo, pero no se confirma cifra.
- GPU de entrenamiento: 1 GPU (el autor no indica el modelo exacto).
- GPU recomendadas: no disponibles; la documentacion no especifica modelos como A100, H100 o RTX 4090.
- Opciones de despliegue: ultralytics (PyTorch, best.pt) en Python mediante `hf_hub_download`; otros backends (vLLM, llama.cpp, Ollama, TGI) no disponibles ni aplicables a un detector YOLO.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El modelo se puede contrastar con otros detectores de la familia YOLO26 (variantes n, m, l, x) y con baselines publicados sobre el mismo dataset AMLID, pero no hay resultados de esos modelos en la informacion.

| Modelo | Parametros | Contexto/entrada | Rendimiento (mAP@50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amlid-landmines-rgb-lwir-yolo26s-640-v1 | no disponible | 640 px | 75,9 % | AGPL-3.0 | Hugging Face (0 descargas, 0 likes) |
| Otras variantes YOLO26 sobre AMLID | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros detectores sobre AMLID | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo no debe emplearse para decisiones de seguridad en campo.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO; el uso comercial requiere licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Gallagher, J., 2025) si se usa el modelo.
- El mismo terreno aparece en los splits de entrenamiento, validacion y prueba, y no hay split oficial; las metricas publicadas pueden estar optimistas.
- El modelo se ha entrenado solo con minas superficiales inertes; no hay garantia de generalizacion a minas reales enterradas, otras condiciones de terreno o sensores distintos.
- Las clases ap_plastic y ap_metal tienen un rendimiento notablemente inferior (AP@50 del 63,7 % y del 53,1 por ciento), por lo que su fiabilidad es limitada.
- El mAP@50-95 global del 41,5 por ciento indica que la localizacion precisa de las cajas es moderada.
- No se han verificado los resultados de forma independiente (aparece "verified": false en el model-index).
- El repositorio tiene un tamano de 0,0 GB y no se especifica el resto de formatos de exportacion.
- Sesgos y riesgos de alucinacion propios de un modelo de vision: no se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/amlid-landmines-rgb-lwir-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/amlid-landmines-rgb-lwir-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.18001447
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/iha-ile-rgb-ve-termal-mayin-tespiti-amlid-yolo26s
