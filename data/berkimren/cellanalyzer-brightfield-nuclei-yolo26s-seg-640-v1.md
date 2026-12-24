# berkimren/cellanalyzer-brightfield-nuclei-yolo26s-seg-640-v1

## Resumen

`cellanalyzer-brightfield-nuclei-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, publicado por el usuario berkimren, que detecta y segmenta nucleos celulares en imagenes de microscopia de campo claro sin tincion (brightfield). El modelo resuelve un problema concreto de bioimagen: identificar nucleos en muestras no teñidas, donde el contraste es bajo y no se dispone de fluorescencia de referencia en inferencia. Se ha entrenado partiendo de pesos preentrenados en COCO a 640 px durante hasta 100 epocas en una sola GPU.

La relevancia actual del modelo reside en su caracter de linea base reproducible dentro del proyecto CellAnalyzer: el autor publica conjuntamente el modelo, el dataset de entrenamiento (57 imagenes, 20.753 poligonos) y la plataforma de entrenamiento empleada, lo que facilita inicializar refinamientos posteriores con mayor resolucion, mas datos o ajustes de hiperparametros.

El rendimiento es limitado: mAP@50 de caja de 46,3 % y mAP@50-95 de caja de 18,2 %, con recall de 29,8 %, lo que lo sitúa como punto de partida experimental mas que como modelo listo para produccion. El repo ocupa 0,0 GB y su licencia AGPL-3.0 condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (red de segmentacion de instancias basada en YOLO, variante S) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision, sin componente de texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch, libreria Ultralytics) |

## Arquitectura y entrenamiento

Se trata de una red YOLO26S-SEG de Ultralytics orientada a segmentacion de instancias, con deteccion de cajas y generacion de mascaras por instancia. El entrenamiento parte de pesos preentrenados en COCO, con entrada fija a 640 px, hasta 100 epocas y en una unica GPU. No se documenta el numero de tokens ni, logicamente, el esquema de alineamiento por preferencias (RLHF/DPO), al no ser un modelo de lenguaje. Tampoco se detalla la fase de postprocesado ni si se aplico decodificacion especulativa o tecnicas de attention lineal, que no aplican a este tipo de red.

Los datos de entrenamiento provienen del dataset `berkimren/cellanalyzer-brightfield-nuclei-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.24634230), compuesto por 57 imagenes de cuatro lineas celulares y 20.753 poligonos etiquetados, con particion original respetada de 46/3/8 (entrenamiento/validacion/test). Un dato critico para interpretar el modelo: las mascaras de nucleo no fueron dibujadas manualmente, sino generadas con Cellpose-SAM a partir de la imagen de fluorescencia de Hoechst correspondiente. Las imagenes TIFF de 16 bits se escalaron a PNG de 8 bits mediante percentiles 0,5-99,5. Las mascaras de confluencia no se incluyeron en el dataset de segmentacion de nucleos. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Segmentacion de instancias de nucleos celulares en imagenes de microscopia de campo claro sin tincion (clase unica: `nucleus`).
- Deteccion simultanea via cajas delimitadoras y mascaras por instancia.
- Inferencia a resolucion de 640 px, lo que la restringe a imagenes de ese orden de magnitud o reescaladas antes de la prediccion.
- API de inferencia de Ultralytics (`YOLO.predict`), con salida visualizable (`results[0].show()`) y acceso programatico a cajas y mascaras.
- No dispone de generacion de texto, razonamiento, codigo, matemáticas, vision generalista, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (etiquetas think) ni de entrada de audio.

## Casos de uso

- Conteo automatico de nucleos en placas sin tincion: el modelo devuelve cajas y mascaras por instancia que pueden contarse directamente, siendo adecuado para cribados donde no se quiere añadir marcador fluorescente.
- Estimacion de densidad celular en cultivo: agregando el numero de nucleos segmentados por campo y la escala de imagen se obtiene una densidad por area, util como indicador previo a la estimacion de confluencia.
- Generacion de pseudo-etiquetas para etiquetado semisupervisado: con recall de 29,8 % conviene usar las detecciones de alta confianza como semillas de etiquetado o filtrado previo en lugar de usarlas ciegamente.
- Control de calidad de imagenes de microscopia: las detecciones con segmentaciones fragmentadas o excesivamente grandes pueden señalar campos borrosos, mal focos o artefactos.
- Linea base reproducible para investigacion: el autor publica junto al modelo el dataset, la plataforma y la configuracion, lo que permite tan solo reentrenar con mas datos o mayor resolucion y medir la mejora frente a estos resultados.
- Preprocesado de analisis de citometria de imagen: las mascaras de nucleo pueden servir como regiones de interest para medir intensidades o texturas por nucleo en pipelines posteriores.
- Prototipado en cuadernos de investigacion: la integracion directa con `huggingface_hub` y Ultralytics permite cargar `best.pt` y probar predicciones en una GPU de consumo en minutos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, sobre el dataset `berkimren/cellanalyzer-brightfield-nuclei-yoloseg` (no verificados, `verified: false`):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 46,3 % | 28,7 % |
| mAP@50-95 | 18,2 % | 8,7 % |
| Precision | 61,1 % | 41,8 % |
| Recall | 29,8 % | 20,3 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| nucleus | 39,3 % | 54,4 % | 24,3 % |

En el `model-index` de la model card solo se declaran `box mAP@50` = 0,46321 y `box mAP@50-95` = 0,18173 para la tarea `image-segmentation`. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se proporcionan estimaciones de VRAM ni de parametros; el repo ocupa 0,0 GB, lo que indica un peso de fichero muy pequeño, tipico de una red YOLO pequena, pero no se puede cuantificar sin inspeccionar `best.pt`.
- Entrada de 640 px y variante S de la familia Ultralytics son compatibles en principio con GPU de consumo (por ejemplo RTX con al menos 8 GB), aunque no se documentan cifras de VRAM recomendadas.
- Para GPU de centro de datos, cualquier A100/H100 u alternativa con 16 GB o mas es sobrada respecto al tamaño presumible del modelo; no se indica una recomendacion oficial.
- Despliegue: la model card usa Ultralytics `YOLO` sobre `best.pt`; no se citan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de red de vision. Tampoco se documenta una exportacion a ONNX, TensorRT o OpenVINO.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos comparativos publicados para otros modelos de segmentacion de nucleos en campo claro en la informacion disponible. Como referencia indirecta, la model card menciona Cellpose-SAM, empleado para generar las mascaras de entrenamiento, pero no se aportan sus metricas en este dataset.

| Modelo | Tipo | Contexto / resolucion | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cellanalyzer-brightfield-nuclei-yolo26s-seg-640-v1 | YOLO26S-SEG (segmentacion de instancias) | 640 px | box mAP@50 46,3 %, box mAP@50-95 18,2 % | AGPL-3.0 | Hugging Face |
| Cellpose-SAM | Segmentacion celular generica | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Referenciado en la model card como generador de mascaras |
| Ultralytics YOLO26S-SEG preentrenado en COCO | Segmentacion de instancias COCO | 640 px | no disponible | AGPL-3.0 / Ultralytics Enterprise | Ultralytics |
| Otros modelos de segmentacion de nucleos en campo claro | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo en las metricas reportadas: recall de 20,3 % en mascara y precision de 41,8 % implican tanto falsos negativos como falsos positivos numerosos. No es adecuado para decisiones criticas sin revision humana.
- Etiquetado automatico de origen: las mascaras del dataset se generaron con Cellpose-SAM, no de forma manual. El modelo hereda los sesgos y errores del generador de etiquetas, y su "ground truth" no es un etiquetado humano.
- Dataset muy pequeno (57 imagenes, 4 lineas celulares): riesgo de sobreajuste y escasa generalizacion a otras lineas celulares, condiciones de iluminacion, magnificaciones o formatos de microcopio.
- Resolucion fija de 640 px: imagenes de mayor resolucion reescaladas pierden detalle y nucleos pequenos o muy juntos pueden no separarse correctamente.
- Licencia AGPL-3.0 en los pesos por haber sido producidos con Ultralytics: cualquier uso comercial, incluso via SaaS, requiere licencia enterprise de Ultralytics. Los datos tienen licencia CC BY 4.0 y obligan a citar a los autores.
- El codigo de inferencia recomendado depende de `ultralytics`, por lo que la licencia AGPL se extiende a consideraciones de distribución del software que lo integre.
- No se ha incluido la tarea de confluencia en el dataset: el modelo no estima confluencia, solo nucleos.
- No hay informes publicados de sesgos, tasas de alucinacion ni evaluaciones en dominios distintos; todas las cifras provienen del propio autor y estan marcadas como `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/cellanalyzer-brightfield-nuclei-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/cellanalyzer-brightfield-nuclei-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24634230
- Pagina de entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/boyasiz-parlak-alan-mikroskopisinde-hucre-cek-yolo26s-seg
- Repositorio Ultralytics (framework): https://github.com/ultralytics/ultralytics
- Referencia de citacion: Balyasin, M. V., Demchenko, A. G., Salabay, Y. A., Krasheninnikov, M. E., Vasilenko, I. A., & Lyundup, A. V. (2026). CellAnalyzer: annotated brightfield images for nucleus counting and confluence estimation. Zenodo (CC BY 4.0).
