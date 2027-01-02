# berkimren/pacaba-cars-satellite-yolo-obb-yolo26s-obb-640-v1

## Resumen

El modelo `pacaba-cars-satellite-yolo-obb-yolo26s-obb-640-v1`, publicado por el usuario berkimren en Hugging Face, es un detector de objetos basado en Ultralytics YOLO26S-OBB especializado en la deteccion de vehiculos en imagenes de satelite mediante cajas delimitadoras orientadas (oriented bounding boxes, OBB). Resuelve un problema concreto: localizar vehiculos aparcados y en movimiento en parches de WorldView-3 con orientacion arbitraria, algo que las cajas alineadas a los ejes no capturan bien en escenas aereas. Es relevante como linea base reproducible y ligera (variante S, entrenada a 640 px) para tareas de teledeteccion urbana.

El entrenamiento parte de pesos preentrenados en COCO y se realiza sobre el conjunto PaCaBa (Parking Cars Barcelona), con 620 parches de 540x540 px y 24.336 cajas orientadas anotadas en una sola clase (`vehicle`). El modelo se distribuye en formato `.pt` de Ultralytics bajo licencia AGPL-3.0, con un repositorio de tamano practicamente nulo y sin descargas ni likes en el momento de la consulta.

La ficha documenta las metricas declaradas por el autor (mAP@50 de 92,8 % y mAP@50-95 de 58,2 % en validacion) y las limitaciones derivadas de su licencia y de su ambito de aplicacion muy restringido (una unica clase, imagenes aereas de una ciudad concreta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-OBB (detector de objetos con cajas delimitadoras orientadas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no de lenguaje) |
| Licencia | AGPL-3.0 (uso comercial requiere licencia Enterprise de Ultralytics) |
| Formato de pesos | `.pt` (Ultralytics), archivo `best.pt` |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional de la familia YOLO26 en su variante Small con cabeza OBB (oriented bounding box), entrenada desde pesos preentrenados en COCO. La variante OBB predice cuatro esquinas por objeto en lugar de un rectangulo alineado a los ejes, lo que permite ajustar la orientacion de cada vehiculo. La resolucion de entrada es de 640 px y el entrenamiento se ejecuto durante hasta 100 epocas en una sola GPU en la plataforma EVREN.

Los datos de entrenamiento proceden del conjunto PaCaBa (Parking Cars Barcelona, DOI 10.5281/zenodo.3701453, licencia CC BY 4.0): 620 parches de WorldView-3 de 540x540 px capturados el 20 de julio de 2018, con 24.336 cajas orientadas etiquetadas en una unica clase `vehicle`. El conjunto cubre 310 areas anotadas en dos vistas estereo (view1, view2), con vehiculos aparcados y en movimiento. La particion original (372 / 124 / 124) se mantiene, garantizando que ambas vistas de una misma area queden en el mismo split. Las zonas alejadas de las calles estan enmascaradas en negro en la fuente. No se documenta el uso de tecnicas de alineacion adicional como RLHF o DPO, algo ajeno a este tipo de modelo.

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas (OBB) sobre imagenes de satelite.
- Deteccion de una unica clase: `vehicle` (vehiculos aparcados y en movimiento).
- Inferencia a resolucion de 640 px mediante la API de Ultralytics (`YOLO(...).predict(...)`).
- Carga directa desde Hugging Face con `hf_hub_download` y `ultralytics.YOLO`.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento, vision general fuera del dominio aereo, ni audio.

## Casos de uso

- Inventario de plazas de aparcamiento en areas urbanas: el modelo detecta vehiculos con orientacion arbitraria en imagenes WorldView-3, lo que permite estimar ocupacion de aparcamientos en superficie a partir de un vuelo satelital de una fecha concreta.
- Monitorizacion de trafico y congestion: al detectar vehiculos individuales (incluidos los que estan en movimiento, segun la descripcion del dataset), se pueden construir conteos por calle y comparar series temporales entre pasadas del satelite.
- Linea base para experimentos de teledeteccion: sirve como referencia reproducible (con hiperparametros y particiones documentados) para evaluar mejoras como cambios de resolucion, aumento de epocas o arquitecturas mayores dentro de la familia YOLO-OBB.
- Auditoria de ocupacion en zonas industriales o logistica: la deteccion orientada permite contabilizar flotas aparcadas en explanadas y almacenes, donde las cajas alineadas a los ejes generarian solapamientos.
- Preprocesado para pipelines de analisis geoespacial: las cajas orientadas pueden exportarse a GeoJSON o formatos GIS para cruzarlas con cartografia de calles y calcular densidad por manzana.
- Validacion de datasets de anotacion: las predicciones pueden compararse frente a anotaciones manuales en nuevas areas para localizar errores de etiquetado o clases ausentes.
- Prototipado rapido en entornos con pocos recursos: al ser la variante S y carga en `.pt`, permite desplegar un detector aereo funcional en una sola GPU consumer antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en la validacion del conjunto PaCaBa (metricas no verificadas, `verified: false`):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,92832 (92,8 %) |
| box mAP@50-95 | 0,58215 (58,2 %) |
| Precision | 88,9 % |
| Recall | 85,3 % |

Desglose por clase declarado en la model card:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| vehicle | 92,8 % | 88,9 % | 85,3 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por el tamano de la variante S y la entrada de 640 px, cabe holgadamente en GPUs consumer, aunque no se confirma con cifras oficiales.
- GPU recomendadas: no disponible. El autor indica entrenamiento en 1 GPU en la plataforma EVREN sin especificar el modelo.
- Compatibilidad con GPU consumer: previsiblemente si (variante S, 640 px), aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict(...)`), con exportacion a formatos adicionales via las utilidades de Ultralytics; no se documentan vLLM ni llama.cpp (no aplican a un detector de vision).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Por la tarea (deteccion OBB en imagenes aereas) las alternativas naturales serian otras variantes de Ultralytics YOLO-OBB (n, m, l, x) o detectores orientados especificos de teledeteccion, pero no hay cifras de rendimiento comparables en la informacion disponible.

| Modelo | Parametros | Contexto / entrada | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pacaba-cars-satellite-yolo-obb-yolo26s-obb-640-v1 | no disponible (variante S) | 640 px | 0,92832 | AGPL-3.0 | Hugging Face (`best.pt`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Unica clase (`vehicle`): no detecta peatones, ciclistas, edificios ni otras categorias; reutilizarlo fuera de ese dominio exige reentrenamiento.
- Dominio muy restringido: entrenado exclusivamente con imagenes WorldView-3 de Barcelona (20 de julio de 2018). El rendimiento puede degradarse en otras ciudades, sensores, resoluciones, estaciones o condiciones de iluminacion.
- Metricas no verificadas: los resultados de mAP, precision y recall provienen del autor y figuran con `verified: false`; conviene reproducirlos en un pipeline propio antes de usarlos en produccion.
- Riesgo de alucinacion en deteccion: como cualquier detector, puede producir falsos positivos (objetos confundidos con vehiculos) y falsos negativos en zonas con sombra, aglomeracion o enmascarado negro.
- Licencia AGPL-3.0 sobre los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a Zambanini et al. (2020) y el DOI 10.5281/zenodo.3701453.
- Tamano de muestra limitado: 620 parches y 24.336 cajas; particiones de 372 / 124 / 124 pueden dejar areas vecinas en splits distintos, lo que puede inflar ligeramente los resultados de validacion.
- No dispone de capacidades de lenguaje, razonamiento ni tool calling; cualquier uso en agentes requiere un componente externo que interpreta las salidas.
- No se documentan cuantizaciones, latencias ni requisitos de VRAM; las estimaciones de despliegue deben medirse en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/pacaba-cars-satellite-yolo-obb-yolo26s-obb-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/pacaba-cars-satellite-yolo-obb
- DOI del dataset PaCaBa: https://doi.org/10.5281/zenodo.3701453
- Pagina del entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/uydu-goruntusunde-arac-tespiti-dondurulmus-ku-yolo26s-obb
- Referencia del dataset: Zambanini, S., Loghin, A., Pfeifer, N., Soley, E. M., & Sablatnig, R. (2020). PaCaBa - Parking Cars Barcelona Dataset. Zenodo. https://doi.org/10.5281/zenodo.3701453 (CC BY 4.0)
- No se encontraron papers, blogs ni demos adicionales en la informacion disponible.
