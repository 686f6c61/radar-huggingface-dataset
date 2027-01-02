# berkimren/soybean-field-small-insects-yolo11s-640-v1

## Resumen
`soybean-field-small-insects-yolo11s-640-v1` es un detector de objetos basado en Ultralytics YOLO11S, desarrollado por el usuario de Hugging Face `berkimren`, especializado en la deteccion y conteo de insectos pequenos en campos de soja. El modelo tiene una unica clase ("insect") y se ha entrenado desde pesos preentrenados en COCO a una resolucion de 640 px, lo que sirve como linea base para monitorizacion de plagas y apoyo fitosanitario en cultivos.

La propuesta resulta relevante porque la deteccion de insectos pequenos (cajas de aproximadamente 23 px tras reducir las imagenes) es un caso dificil dentro de la deteccion de objetos: los objetos ocupan muy pocos pixeles y existe gran variabilidad de fondo vegetal. YOLO11S es un modelo compacto de la familia YOLO11, adecuado para despliegues con recursos limitados, aunque los resultados reportados son modestos y el modelo se presenta como baseline, no como solucion final.

El modelo procede de un repositorio recien publicado (creado el 2027-01-02) con 0 descargas y 1 like, y la propia model card lo describe como un baseline entrenado en una GPU durante hasta 100 epocas sobre una unica particion del dataset. La arquitectura concreta (capas y configuracion exacta del bloque de deteccion) no se detalla en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics), detector de objetos tipo CNN de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin etiquetas lingueisticas) |
| Licencia | AGPL-3.0 (pesos, por haber sido producidos con Ultralytics YOLO); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (checkpoint de Ultralytics) |

## Arquitectura y entrenamiento
El modelo corresponde a la variante "S" de YOLO11 de Ultralytics, un detector de objetos en una etapa con cabeza de deteccion de cajas y una unica clase. Se ha inicializado desde pesos preentrenados en COCO y se ha ajustado a 640 px de entrada durante hasta 100 epocas en una unica GPU. La tarjeta del modelo no describe en detalle las capas, el numero de parametros ni el bloque de atencion concreto de la variante YOLO11S, por lo que esos datos se consideran no disponibles.

Los datos de entrenamiento provienen del dataset `berkimren/soybean-field-small-insects-yolo` (INSECT-SOYBEAN-DET-1C), con DOI 10.5281/zenodo.22698238. Contiene 987 fotografias de smartphone tomadas a aproximadamente un metro de las plantas en Dourados (Brasil), con 6.444 cajas anotadas a mano. Las imagenes proceden de la coleccion INSECT10K7C y se redujeron de 4032x2268 a 2048x1152 px; despues se convirtieron de COCO a formato YOLO. La particion utilizada es el fold 1 del protocolo de cinco folds (671 entrenamiento / 118 validacion / 198 test). No hay etiquetas de especie. La model card advierte que la mayoria de las cajas miden ~23 px tras el escalado, por lo que se recomienda entrenamiento a mayor resolucion. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades
- Deteccion de objetos de una unica clase ("insect") en imagenes de campos de soja.
- Conteo de detecciones a partir de las cajas predichas.
- Inferencia sobre imagenes de 640 px con `imgsz=640` en el pipeline de Ultralytics.
- Integracion directa con la libreria `ultralytics` mediante `YOLO.predict`.
- No dispone de etiquetas de especie, por lo que no clasifica insectos entre especies.
- No soporta tool calling, agentes, generacion de texto, vision descriptiva ni capacidades multilingues: es exclusivamente un detector de objetos.

## Casos de uso
- Monitorizacion de plagas en campo de soja: el modelo puede procesar fotos periodicas tomadas a ~1 m de las plantas y contar detecciones de insectos para seguir su evolucion temporal, gracias a su sensibilidad a objetos pequenos (~23 px).
- Apoyo a la decision de tratamientos fitosanitarios: la salida de cajas permite estimar densidad de insectos por imagen y actuar solo cuando se superan umbrales definidos por un agronomo.
- Automatizacion de conteos en estudios agronomicos: en lugar de contar manualmente las 987 imagenes del dataset o ampliaciones, el modelo ofrece una primera pasada para priorizar imagenes y reducir el trabajo de anotacion.
- Prototipo de sistema embebido en agricultura de precision: YOLO11S es una variante compacta y puede ejecutarse en dispositivos con GPU modesta o CPU para despliegues de campo, siempre que se asuma la licencia AGPL-3.0.
- Filtro previo en pipelines de analisis de imagen: combinar el detector con un clasificador posterior de especies, usando las cajas del YOLO como propuesta de region de interes.
- Linea base para investigacion: el modelo y el dataset asociados sirven para comparar tecnicas de deteccion de objetos pequenos (superresolucion, tiling, aumentos) frente a un referente reproducible con particiones de validacion documentadas.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el dataset de validacion (INSECT-SOYBEAN-DET-1C, 1 clase):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,57867 (57,9 %) |
| box mAP@50-95 | 0,23446 (23,4 %) |

Datos adicionales de la model card (extraidos de la misma fuente que los mAP):

| Metrica | Box |
|---|---|
| Precision | 59,1 % |
| Recall | 57,1 % |
| AP@50 clase "insect" | 58,0 % |
| Precision clase "insect" | 59,4 % |
| Recall clase "insect" | 57,3 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible; los valores anteriores son los unicos reportados y tienen `verified: false`.

## Requisitos de hardware
- VRAM estimada para inferencia: con `imgsz=640` y la variante YOLO11S, el modelo cabe en GPUs de gama media; no se proporciona una cifra exacta de VRAM en la informacion disponible.
- GPU recomendadas: no hay recomendaciones explicitas del autor; la variante YOLO11S puede ejecutarse en GPUs de consumo (RTX 4090, RTX 30/20) y en GPUs de datacenter (A100, H100) sin requisitos especiales.
- Cabe en consumer GPU: si; la variante "S" de YOLO11 es un modelo compacto orientado a inferencia en tiempo real, aunque el autor no detalla memorias concretas.
- Opciones de despliegue: Ultralytics (`YOLO.predict`), y por formato de checkpoint (`best.pt`) tambien es exportable a otros backends de Ultralytics; no se documentan integraciones con vLLM, Ollama, llama.cpp o TGI (no son aplicables a un detector de objetos).
- Latencia y throughput: no disponible; no se reportan mediciones.

## Comparativa con modelos similares
No se dispone de modelos comparables con resultados publicados en la informacion proporcionada. Alternativas conceptuales en deteccion de objetos pequenos (otras variantes de YOLO11, YOLOv8, detectores de dos etapas tipo Faster R-CNN) no cuentan con datos en esta fuente, por lo que la comparativa se considera no disponible.

| Modelo | Parametros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| soybean-field-small-insects-yolo11s-640-v1 | no disponible | no aplica | 0,57867 | AGPL-3.0 | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Resultados modestos: mAP@50 de ~57,9 % y mAP@50-95 de ~23,4 % indican que la localizacion precisa de insectos pequenos sigue siendo debil. El propio autor lo posiciona como baseline, no como modelo listo para produccion.
- Una unica clase "insect": no identifica especies, lo que limita la accion fitosanitaria sin revision humana.
- Objetos muy pequenos (~23 px tras el reducido a 2048x1152): el entrenamiento a 640 px puede perder mucho detalle; se recomienda entrenar o inferir a mayor resolucion.
- Dataset pequeno y localizado: 987 imagenes de un unico lugar (Dourados, Brasil) y camaras de smartphone; probable sesgo de dominio y falta de generalizacion a otras regiones, cultivos o condiciones de iluminacion.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia enterprise de Ultralytics. Uso academico y no comercial requiere cumplir AGPL-3.0.
- Obligacion de atribucion de datos: los datos de entrenamiento son CC BY 4.0 y la model card exige citar a los autores del dataset al usar el modelo.
- Repositorio recien creado con 0 descargas y sin verificacion de metricas (`verified: false`); los resultados no han sido auditados de forma independiente.
- Posible riesgo de alucinacion en el sentido de falsos positivos/negativos en deteccion, agravado por la baja precision/recall observados (~59 % y ~57 %).
- No se documentan requisitos de hardware, latencia, cuantizaciones ni exportaciones concretas, lo que dificulta planificar despliegues.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/soybean-field-small-insects-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/soybean-field-small-insects-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.22698238
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/soya-tarlasinda-kucuk-bocek-tespiti-ve-sayimi-yolo11s
