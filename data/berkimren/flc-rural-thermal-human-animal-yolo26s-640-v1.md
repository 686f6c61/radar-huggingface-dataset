# berkimren/flc-rural-thermal-human-animal-yolo26s-640-v1

## Resumen

`flc-rural-thermal-human-animal-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado para identificar personas y animales en imagen termica de onda larga (LWIR) en entornos rurales. Lo publica el usuario de Hugging Face `berkimren` como linea base reproducible sobre el conjunto de datos FLC-Rural, con dos clases: `human` y `animal`.

El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante un maximo de 100 epocas en una unica GPU. Es relevante porque aborda un escenario poco cubierto por los detectores genericos (vista termica, niebla, noche, vegetacion y oclusion) y porque publica tanto los pesos como el dataset y las metricas de validacion, lo que facilita su evaluacion y reproduccion.

Se trata de un modelo pequeno de la familia YOLO26 (variante "s"), pensado para inferencia en tiempo real sobre hardware modesto en tareas de vigilancia, defensa y monitorizacion rural. El rendimiento es desigual: detecta razonablemente personas (AP@50 del 68,1 %) pero practicamente no detecta animales (AP@50 del 5,2 %), por lo que debe considerarse una linea base mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), variante "s", detector de un solo estadio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de 640 px) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`; se puede exportar a formatos Ultralytics) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos YOLO26 en su variante "s", ajustado a partir de pesos preentrenados en COCO y entrenado a una resolucion de 640 px durante hasta 100 epocas en una sola GPU. No se dispone de informacion detallada sobre la composicion interna de la arquitectura (profundidad, anchura, mecanismo de atencion) mas alla de la familia YOLO26 de Ultralytics.

Los datos de entrenamiento provienen del conjunto `berkimren/flc-rural-thermal-human-animal-yolo` (CC BY 4.0, DOI 10.5281/zenodo.22744783): 3.445 imagenes termicas LWIR de 680x480 px capturadas en niebla, de noche, al atardecer y a traves de vegetacion, con 8.299 cajas anotadas (5.435 de `human` y 2.864 de `animal`). Solo se empleo el canal termico de las 13.755 parejas RGB-LWIR originales, tomando cada cuarta imagen; las imagenes de 16 bits se escalaron por fotograma a 8 bits, por lo que no se conserva la temperatura absoluta. La particion es por lugar (1.906 / 377 / 1.162 imagenes de entrenamiento, validacion y prueba), sin que ningun lugar aparezca en dos particiones, y se reasigno al conjunto de prueba un sitio de entrenamiento que coincidia con un sitio de prueba. La mayoria de animales anotados son ganado vacuno y perros. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagen termica LWIR en dos clases: `human` y `animal`.
- Deteccion de personas en condiciones de baja visibilidad (niebla, noche, atardecer, vegetacion).
- Inferencia con Ultralytics: carga via `YOLO(...)` y prediccion con `model.predict(..., imgsz=640)`.
- Salida de cajas delimitadoras con clase y puntuacion de confianza.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje.
- No dispone de modo "thinking", vision adicional ni audio.
- Capacidades multilingues: no aplica.

## Casos de uso

- Vigilancia perimetral rural: el modelo detecta personas en imagen termica incluso de noche o con niebla, lo que permite activar alertas en zonas sin iluminacion.
- Busqueda y rescate en exteriores: la deteccion de `human` sobre LWIR ayuda a localizar personas en vegetacion o con visibilidad reducida, aunque con la limitacion del recall del 56,1 %.
- Monitorizacion de infraestructuras criticas: integrado en camaras termicas fijas puede detectar intrusiones en perimetros de instalaciones energeticas o industriales.
- Aplicaciones de defensa y seguridad: el modelo esta etiquetado en la model card con `surveillance` y `defense`, orientado a escenarios de reconocimiento en campo.
- Control de presencia de ganado: a partir de la clase `animal`, podria usarse para monitorizar la presencia de ganado en pastos, siempre teniendo en cuenta que la deteccion de animales esta practicamente sin entrenar (AP@50 del 5,2 %).
- Linea base para investigacion: al publicar pesos, dataset y metricas, sirve como referencia para comparar mejoras en deteccion termica y en el tratamiento de imagenes de 16 bits.
- Prototipado rapido con Ultralytics: el codigo de carga y prediccion permite integrar el modelo en scripts Python con pocas lineas para evaluar su rendimiento en nuevos conjuntos termicos.

## Benchmarks y rendimiento

Los datos provienen del model-index declarado por el autor (no verificados por un tercero) sobre el conjunto FLC-Rural (2 clases).

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,43019 |
| box mAP@50-95 | 0,23344 |
| Precision | 74,3 % |
| Recall | 31,0 % |

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| human | 68,1 % | 80,8 % | 56,1 % |
| animal | 5,2 % | 100,0 % | 0,0 % |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita, pero por tratarse de una variante "s" de YOLO26 a 640 px, es esperable que quepa en GPUs de consumo; no se proporcionan cifras exactas.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en 1 GPU de la plataforma EVREN sin especificar modelo.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 4-8 GB de VRAM, aunque no se indica de forma explicita.
- Opciones de despliegue: Ultralytics (carga directa de `best.pt`), exportable a los formatos soportados por Ultralytics (ONNX, TorchScript, TensorRT, etc.) aunque estos no se listan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se ha incluido informacion sobre modelos comparables en la documentacion proporcionada.

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flc-rural-thermal-human-animal-yolo26s-640-v1 | no disponible | 640 px | mAP@50 0,4302 | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Deteccion de animales practicamente nula: AP@50 del 5,2 % y recall del 0,0 %, por lo que la clase `animal` no es utilizable en produccion.
- Recall global bajo (31,0 %), lo que implica un numero elevado de falsos negativos en deteccion de personas.
- Las imagenes se escalaron a 8 bits por fotograma, por lo que el modelo no puede aprovechar informacion de temperatura absoluta.
- La particion de datos se realizo por lugar, pero el conjunto es limitado (3.445 imagenes) y puede no generalizar a dominios termicos distintos.
- Riesgo de sesgo hacia los tipos de animal predominantes (ganado vacuno y perro) y hacia las condiciones de captura del dataset (niebla, noche, atardecer, vegetacion).
- Licencia AGPL-3.0 para los pesos: el uso comercial requiere una licencia empresarial de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0, lo que obliga a citar a los autores del dataset.
- No hay verificacion independiente de las metricas declaradas (marcadas como `verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/flc-rural-thermal-human-animal-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/flc-rural-thermal-human-animal-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.22744783
- Pagina del modelo en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/kirsal-alanda-termal-kamerayla-insan-ve-hayva-yolo26s
