# berkimren/organic-wheat-heads-yolo26n-320-v1

## Resumen

`organic-wheat-heads-yolo26n-320-v1` es un modelo de deteccion de objetos de la familia Ultralytics YOLO26, en su variante nano ("n") y a resolucion de entrada de 320 px, publicado por el usuario berkimren. Su proposito es localizar y contar espigas de trigo en imagenes cenitales (nadir) de cultivo ecologico de trigo en la region de Brandeburgo (Alemania), con una unica clase de deteccion ("wheat head").

El modelo parte de pesos preentrenados en COCO y se ha entrenado sobre el conjunto de datos `berkimren/organic-wheat-heads-yolo` (104 imagenes de 1000x1000 px en floracion plena, fase BBCH 65, con 7.722 cajas anotadas) durante como maximo 1 epoca en una sola GPU. Es relevante ahora porque documenta un experimento de deteccion y conteo agricola con YOLO26, pero tambien porque el propio autor advierte de forma explicita de que el entrenamiento no ha aprendido un detector utilizable: todas las metricas de validacion son 0,0 %. Se publica unicamente por transparencia y no debe emplearse para hacer predicciones.

El modelo no esta pensado como una alternativa operativa a otros detectores, sino como registro reproducible de un baseline fallido, con la receta de entrenamiento, el dataset y la configuracion documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), variante nano, deteccion de objetos en una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (arquitectura densa, no MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuye `best.pt`, pesos PyTorch de Ultralytics) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 para los pesos; uso comercial requiere licencia Ultralytics Enterprise |
| Formato de pesos | PyTorch (`best.pt`), cargable con Ultralytics |

## Arquitectura y entrenamiento

Se trata de un detector de objetos YOLO26 en su variante "n" (nano), una red convolucional de una sola etapa optimizada para inferencia en configuraciones de baja capacidad de computo. Se ha entrenado como ajuste fino de pesos preentrenados en COCO sobre una unica clase ("wheat head") y con imagenes redimensionadas a 320 px durante el entrenamiento y la validacion.

El entrenamiento se ejecuto durante un maximo de 1 epoca en una sola GPU, en la plataforma EVREN. El dataset utilizado contiene 104 imagenes nadir de 1000x1000 px tomadas en floracion plena (BBCH 65), con 7.722 cajas anotadas, cada imagen cubriendo 0,25 m². Las etiquetas proceden de software de deteccion con anotacion manual adicional. Al no existir una particion original en el dataset, se realizo una particion aleatoria por punto de muestreo (73/16/15 imagenes), de modo que las fotos de un mismo punto permanecen juntas; ambos campos pueden aparecer en todas las particiones. No se indica informacion sobre augmentation, hiperparametros, funcion de perdida ni tecnicas de RLHF/DPO (no aplicables a un detector). El resultado documentado es que el modelo no llego a aprender un detector utilizable en tan solo 1 epoca.

## Capacidades

- Deteccion de un unico objeto: espigas de trigo ("wheat head") en imagenes cenitales.
- Conteo derivado: al ser un detector de caja unica, permite contar instancias detectadas en el campo.
- Inferencia sobre imagenes de entrada a 320 px (train y val a esa resolucion).
- Carga via libreria Ultralytics (`YOLO(...)`); no requiere pipeline de texto.
- No dispone de capacidades de vision-lenguaje, generacion de texto, tool calling ni agentes.
- No dispone de modo de razonamiento ni de etiquetas think.
- Capacidades multilingues no aplicables (modelo puramente visual).
- Nota critica: por los propios resultados publicados (mAP@50 = 0,0 %), las capacidades de deteccion no son operativas.

## Casos de uso

- Documentacion de baselines fallidos: el caso de uso principal es servir como registro reproducible de un experimento de entrenamiento a 1 epoca para auditarlo, reproducir la receta o estudiar por que no convergio. Es adecuado para ello porque la receta esta documentada (dataset, split, epocas, plataforma) y el aviso del autor es explicito.
- Estudio de particiones por punto de muestreo: permite evaluar hasta que punto el esquema de particion "por punto de muestreo" (73/16/15) condiciona la evaluacion en deteccion agricola, ya que las fotos de un mismo punto permanecen juntas.
- Analisis de requisitos de dataset minimo: 104 imagenes con 7.722 cajas y 1 epoca no han producido un detector utilizable, lo que lo convierte en una referencia negativa util para dimensionar futuros entrenamientos de deteccion de espigas.
- Conteo de espigas en agricultura de precision (objetivo previsto, no alcanzado): en un caso real, este tipo de modelo permitiria estimar densidad de espigas a partir de imagenes nadir de 0,25 m²; con este checkpoint concreto, no debe usarse por las metricas nulas.
- Investigacion agroforestal en Brandenburgo: el modelo encapsula la configuracion especifica del cultivo ecologico de trigo de esa region, util como referencia en comparativas de experimentos similares.
- Integracion en pipelines Ultralytics: la carga con `hf_hub_download` y `YOLO(...)` permite reutilizar el flujo de inferencia como plantilla en scripts de investigacion, aunque las predicciones no son validas.
- No se recomienda su uso en produccion, en autonoma agricola ni en sistemas de recuento en campo, dado que el propio autor indica "do not use it for predictions".

## Benchmarks y rendimiento

Los datos provienen del model-index declarado por el autor en la model card (resultados no verificados, `verified: false`). El dataset de evaluacion es "Wheat head detection and counting in organic wheat (Brandenburg, Germany, 1 class)", sobre `berkimren/organic-wheat-heads-yolo`.

| Metrica (box) | Valor publicado | Estado |
|---|---|---|
| mAP@50 | 0,0 % | No verificado |
| mAP@50-95 | 0,0 % | No verificado |
| Precision | 0,0 % | Model card |
| Recall | 0,0 % | Model card |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| wheat head | - (no disponible) | 0,0 % | 0,0 % |

El resultado refleja que el entrenamiento de 1 epoca no produjo un detector funcional. No se han publicado otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia: al ser una variante nano de YOLO26 a 320 px, la VRAM y el coste de computo serian muy bajos (adecuados para GPUs de consumo e incluso CPU), aunque no se han publicado mediciones concretas para este checkpoint.
- VRAM estimada para inferencia: no disponible en la documentacion; por el tamano "n" y la resolucion 320 se espera una huella modesta, pero no hay cifra oficial.
- GPU recomendadas: no disponibles especificamente para este modelo; las variantes nano de YOLO suelen ejecutarse en cualquier GPU moderna e incluso en CPU, pero sin datos oficiales no se puede confirmar.
- Cabe en GPU de consumo: previsiblemente si por la variante nano y 320 px, aunque no se documenta.
- Opciones de despliegue: libreria Ultralytics (PyTorch), con la carga `YOLO(hf_hub_download(...))` y `model.predict(imgsz=320)`; exportacion a otros formatos soportados por Ultralytics (ONNX, TensorRT, OpenVINO, etc.) no documentada en la model card.
- Latencia y throughput: no disponibles.
- Advertencia de uso: independientemente del hardware, el autor desaconseja usar el modelo para predicciones por sus metricas 0,0 %.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye ninguna comparativa con otros detectores YOLO ni con otras variantes (n, s, m, l, x) ni con modelos de conteo de espigas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| organic-wheat-heads-yolo26n-320-v1 | no disponible | no aplica (vision) | mAP@50 = 0,0 %; mAP@50-95 = 0,0 % | AGPL-3.0 (pesos) | Hugging Face |
| Comparables (otros YOLO26 / detectores de espigas) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen alternativas documentadas en la informacion disponible para esta tarea concreta (deteccion de espigas en trigo ecologico de Brandenburgo).

## Limitaciones y advertencias

- Metricas nulas: mAP@50, mAP@50-95, precision y recall son 0,0 %. El autor declara que el modelo "no aprendio un detector utilizable" y que se publica solo por transparencia.
- Uso prohibido para predicciones: la model card indica explicitamente "do not use it for predictions".
- Sesgos conocidos: no se documentan sesgos especificos, pero el dataset procede de una unica region (Brandenburgo, Alemania), un unico cultivo (trigo ecologico), una unica fase fenologica (BBCH 65), adquisicion nadir a 0,25 m² por imagen y una unica clase, lo que limita fuertemente su generalizacion incluso si el modelo hubiera aprendido.
- Riesgo de alucinacion: no aplica en sentido linguistico; en deteccion equivaldria a falsos positivos combinados con una sensibilidad nula en la validacion publicada.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); no soporta texto ni otros idiomas. Resolucion de entrenamiento y validacion fija en 320 px.
- Restricciones de licencia: pesos bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; cualquier uso comercial requiere licencia Ultralytics Enterprise. El dataset de entrenamiento es CC BY 4.0 y exige citar a los autores (Donat, M., 2026, Zenodo, DOI 10.5281/zenodo.23503648).
- Caveat de particion: el split se hizo aleatoriamente por punto de muestreo (73/16/15), por lo que las imagenes de un mismo punto quedan agrupadas en la misma particion; ambos campos pueden aparecer en todas ellas, lo que puede condicionar la evaluacion de modelos reentrenados sobre este dataset.
- Repo sin contenido visible: el tamano del repo figura como 0.0 GB en los metadatos, aunque la model card referencia el archivo `best.pt`; conviene verificar la descarga real antes de usar el enlace.
- Sin verificacion: las metricas estan marcadas como no verificadas (`verified: false`) en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/organic-wheat-heads-yolo26n-320-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/organic-wheat-heads-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.23503648
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/organik-bugdayda-basak-tespiti-ve-sayimi-brandenburg-almanya-1-sinif-cc-by-40-yolo26n
- Referencia a citar (dataset, CC BY 4.0): Donat, M. (2026). Wheat head dataset. Zenodo. https://doi.org/10.5281/zenodo.23503648
