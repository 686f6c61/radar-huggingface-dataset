# berkimren/wheat-powdery-mildew-field-yolo11s-640-v1

## Resumen

wheat-powdery-mildew-field-yolo11s-640-v1 es un detector de objetos basado en YOLO11S de Ultralytics, entrenado para localizar un unico tipo de lesion: el oidio (powdery mildew) en hojas de trigo fotografiadas en condiciones de campo. Lo publica el usuario berkimren dentro del ecosistema de Hugging Face y la plataforma EVREN, como linea base reproducible de un pipeline de vision agricola.

El modelo resuelve la deteccion localizada de focos de enfermedad (cajas delimitadoras sobre hoja, no clasificacion de imagen completa), lo que permite cuantificar severidad y distribucion de sintomas en una parcela. Su interes practico esta en que sirve como referencia minima: parte de pesos preentrenados en COCO, se ajusta a 640 px durante un maximo de 100 epocas en una sola GPU y declara metricas abiertas (mAP@50 de 0,526), de modo que cualquier mejora posterior puede medirse contra el.

Se trata de un modelo pequeno y de proposito muy especifico, orientado a prototipado y validacion de campo, no a despliegue clinico ni a produccion sin reentrenamiento. No hay informacion sobre arquitectura interna detallada, idiomas ni formato de pesos distinto de los pesos de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, deteccion de objetos en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea puramente visual) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento bajo CC BY 4.0 |
| Formato de pesos | best.pt (pesos Ultralytics/PyTorch, cargables con `ultralytics.YOLO`) |

## Arquitectura y entrenamiento

El modelo es un YOLO11S, la variante "small" de la familia YOLO11 de Ultralytics, una arquitectura de deteccion de objetos en una etapa con cabezal de prediccion de cajas y clases. No se especifica en la informacion disponible el desglose de capas, el numero de parametros ni detalles de la columna vertebral o el cuello del detector.

El ajuste parte de pesos preentrenados en COCO y se ejecuta en la plataforma EVREN sobre una unica GPU, con resolucion de entrada de 640 px y un maximo de 100 epocas. El conjunto de datos de entrenamiento corresponde al dataset `berkimren/wheat-powdery-mildew-field-yolo` (CC BY 4.0, DOI 10.5281/zenodo.13137587), con una unica clase (`powdery_mildew`). Segun la model card, se seleccionaron 149 fotos originales de telefono con 742 cajas y se descartaron 296 de las 445 imagenes de origen por ser aumentadas y estar repartidas en particiones distintas a sus originales (fuga de datos). La particion final se hizo por bloques de cinco fotos consecutivas en 109/20/20 (entrenamiento/validacion/prueba) y las imagenes mayores de 2.048 px se redimensionaron. No se indica uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el unico ajuste mencionado es el entrenamiento supervisado estandar de Ultralytics.

## Capacidades

- Deteccion de objetos en una unica clase: localiza cajas delimitadoras de oidio (powdery mildew) en hojas de trigo en campo.
- Devuelve puntuaciones de confianza y cajas para cada deteccion, utilizable para inferencia sobre imagen suelta o por lotes.
- Pipeline integrado en Ultralytics: `predict`, `show` y exportacion a distintos formatos via la propia libreria.
- Inferencia a 640 px (resolucion de entrenamiento); no hay datos sobre el comportamiento a otras resoluciones.
- No dispone de capacidades multilingues, de texto, de tool calling ni de agentes: es exclusivamente un modelo de vision.
- No se documentan capacidades de conteo, segmentacion ni clasificacion de severidad.

## Casos de uso

- Monitorizacion de parcelas con trampas automaticas o drones: el modelo detecta focos de oidio en fotografias de campo (resolucion 640 px) y permite al agronomo priorizar inspecciones manuales.
- Prototipado de un servicio movil de diagnostico: el peso de YOLO11S es manejable en dispositivos de borde y puede ejecutarse offline desde una aplicacion de campo con `ultralytics`.
- Linea base para comparativas internas de modelos: sus metricas declaradas (mAP@50 de 0,526) permiten valorar si una arquitectura nueva (YOLOv8, YOLO11m, detectores tipo transformer) justifica el coste adicional.
- Generacion de datos etiquetados asistida: las detecciones del modelo pueden servir como pre-etiquetado para revisar manualmente y ampliar el dataset en nuevas parcelas.
- Analisis epidemiologico retrospectivo: aplicar el modelo sobre colecciones historicas de fotos para estimar la constitucion de focos con una etiqueta fiable de base.
- Investigacion de vision agricola: banco de pruebas de tecnicas de aumento, particionado y ajuste fino sobre un dataset pequeno y de acceso abierto con DOI citable.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model-index y la model card, medidos sobre el dataset `berkimren/wheat-powdery-mildew-field-yolo` (validacion):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,52616 (52,6 %) |
| box mAP@50-95 | 0,26173 (26,2 %) |
| Precision | 70,2 % |
| Recall | 43,8 % |
| AP@50 clase `powdery_mildew` | 43,2 % |
| Precision por clase | 57,7 % |
| Recall por clase | 42,9 % |

No se han publicado datos adicionales de benchmarks ni comparativas con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del modelo (YOLO11S, 640 px) cabe holgadamente en GPUs de gama media-consumidora en inferencia.
- GPU recomendadas: no indicadas por el autor; por dimension del modelo son razonables GPUs de consumo como RTX 3060/4070/4090 y, en servidor, A100/H100 o L4.
- Cabe en GPU de consumo: si, con los tamanos de YOLO11S; no se confirma oficialmente.
- Entrenamiento: segun la model card, se realizo en una unica GPU, por lo que el coste de reentrenamiento es reducido.
- Opciones de despliegue: Ultralytics (`ultralytics.YOLO`), exportacion a ONNX/TensorRT u otros formatos via la libreria; llama.cpp, vLLM, Ollama o TGI no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (por ejemplo, otras variantes YOLO o detectores para enfermedades del trigo) que permitan una tabla cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wheat-powdery-mildew-field-yolo11s-640-v1 | no disponible | no aplica | mAP@50 0,526; mAP@50-95 0,262 | AGPL-3.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Recall bajo por clase (42,9 %) y precision limitada (57,7 %), lo que implica falsos negativos apreciables en presencia sutil de oidio.
- Conjunto de datos pequeno (149 fotos originales, 742 cajas) y proveniente de una fuente de telefono; probable sesgo a condiciones de iluminacion, fondo y entorno de las fotos.
- Riesgo de sobreajuste y de generalizacion pobre a otras zonas, variedades de trigo, camaras o estados fenologicos no representados.
- La licencia AGPL-3.0 de los pesos (producidos con Ultralytics) exige licencia empresarial de Ultralytics para uso comercial cerrado; comprobar la compatibilidad antes de integrarlo en producto.
- Los datos de entrenamiento son CC BY 4.0; si se reutiliza o se publica resultados derivados, debe citarse a Onler y Koycu (2024), DOI 10.5281/zenodo.13137587.
- Solo detecta una clase (`powdery_mildew`); no distingue severidad, estadios ni otras enfermedades.
- No hay informacion sobre cuantizacion ni formatos alternativos de pesos; antes de desplegar en borde hay que exportar y volver a evaluar.
- No se dispone de validacion externa (solo metricas del autor, marcadas como `verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/wheat-powdery-mildew-field-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/wheat-powdery-mildew-field-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.13137587
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/bugday-yapraginda-kulleme-tespiti-tarla-kosul-yolo11s
- Repositorio Ultralytics (libreria): https://github.com/ultralytics/ultralytics
