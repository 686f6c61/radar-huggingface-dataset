# berkimren/marine-biofouling-yolo26s-seg-640-v1

## Resumen

`marine-biofouling-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren y publicado en Hugging Face. Su proposito es detectar y segmentar cuatro clases de organismos marinos asociados al biofouling: percebes (barnacles), mejillones (mussels), medusas (jellyfish) y estrellas de mar (starfish). Se entrenó a partir de pesos preentrenados en COCO, con imagenes de 640 px y hasta 100 epocas sobre una unica GPU.

El problema que aborda es la inspeccion automatica de superficies sumergidas (cascos, estructuras offshore, redes, boyas) para cuantificar la incrustacion biologica. Los modelos genéricos de segmentacion no cubren estas clases especificas ni las condiciones de luz y turbidez del medio subacuatico, por lo que una version afinada y ligera resulta util como componente de vision en pipelines de mantenimiento predictivo.

Es relevante para desarrolladores que necesitan un modelo pequeno y desplegable en tiempo real (la variante S de YOLO26 esta pensada para dispositivos con recursos limitados, incluidas GPUs de consumo o placas embebidas), aunque la licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics PyTorch) |

## Arquitectura y entrenamiento

El modelo es una red YOLO26 en su variante de segmentacion S-SEG, con deteccion de cajas y mascaras por instancia. Se partió de pesos preentrenados en COCO y se afinó sobre el dataset `berkimren/marine-biofouling-yoloseg` con entrada a 640 px, hasta 100 epocas y en una sola GPU. El dataset original contiene 564 imagenes y 5.696 poligonos; la carpeta de entrenamiento incluia 7 copias aumentadas por imagen (2.429 archivos), y el autor conservó una copia por imagen, pudiendo esta ser una version aumentada. Se respetó el split original (347 / 113 / 104) para entrenamiento, validacion y test.

No se documenta el numero de tokens (no aplica) ni el uso de RLHF/DPO. El entrenamiento se realizó en la plataforma EVREN. El objetivo es una linea base (baseline) util para la tarea, susceptible de mejora con mas datos, mayor resolucion o dataseits mas equilibrados por clase.

## Capacidades

- Segmentacion de instancias en cuatro clases: `barnacles`, `mussels`, `jellyfish` y `starfish`.
- Deteccion con caja delimitadora y mascara por objeto.
- Inferencia por imagen individual (`model.predict("image.jpg", imgsz=640)`).
- Integracion directa con la libreria `ultralytics` y carga mediante `huggingface_hub.hf_hub_download`.
- Funcionamiento en modo CPU o GPU segun disponibilidad de entorno (no se especifican requisitos).
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues.

## Casos de uso

- Inspeccion de cascos de embarcaciones: el modelo localiza percebes y mejillones sobre imagenes capturadas por ROV o buzo, permitiendo estimar el grado de incrustacion sin recorrer manualmente toda la superficie.
- Mantenimiento de estructuras offshore: analisis periodico de pilares, cadenas y plataformas para detectar crecimiento biologico y planificar limpieza.
- Vigilancia de ecosistemas costeros: conteo de medusas en imagenes subacuaticas para estudios de proliferacion o para alertas en zonas de bano.
- Seguimiento de estrellas de mar como indicador de salud de fondos marinos en campanas de monitorizacion.
- Automatizacion de limpieza en granjas de acuicultura: control de incrustacion en redes y estructuras, con deteccion previa que activa protocolos de limpieza.
- Componente de vision en robotica submarina: el modelo puede ejecutarse en placas embebidas para emitir avisos en tiempo real durante operaciones de ROV.
- Analisis post-campana: procesado por lotes de imagenes subacuaticas para construir informes cuantitativos por clase.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 86,5 % | 83,0 % |
| mAP@50-95 | 65,6 % | 57,6 % |
| Precision | 85,4 % | 85,4 % |
| Recall | 75,2 % | 75,5 % |

Por clase (AP@50 / precision / recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| starfish | 91,3 % | 97,1 % | 77,1 % |
| jellyfish | 89,3 % | 86,7 % | 78,0 % |
| barnacles | 84,6 % | 80,7 % | 73,8 % |
| mussels | 81,3 % | 77,1 % | 71,8 % |

No hay benchmark publico adicional (MMLU, HumanEval, GSM8K no aplican a una tarea de segmentacion).

## Requisitos de hardware

- VRAM estimada: no disponible; la variante S de YOLO26-SEG se disena para inferencia ligera, tipicamente compatible con GPUs de 4-8 GB en resolucion 640 px, aunque el autor no indica cifras.
- GPU recomendadas: no especificadas; el entrenamiento se realizó en una sola GPU via plataforma EVREN.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; por categoria (YOLO S-SEG a 640 px) es esperable que funcione en GPUs como RTX 3060/4060 o superiores.
- Despliegue: `ultralytics` (Python), exportable a formatos ONNX/TensorRT/OpenVINO segun la propia libreria Ultralytics (no confirmado para este modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| marine-biofouling-yolo26s-seg-640-v1 | Segmentacion de instancias | no disponible | 640 px | mAP@50 86,5 % (caja) | AGPL-3.0 | Hugging Face |
| YOLO26S-SEG (COCO preentrenado) | Segmentacion general | no disponible | 640 px | no disponible para estas clases | AGPL-3.0 | Ultralytics |
| Segment Anything (SAM) | Segmentacion generica con prompts | no disponible | variable | no disponible para estas clases | Licencia propia permisiva | Meta |

No se dispone de modelos publicos especificamente afinados en biofouling con esta taxonomia, por lo que la comparativa con alternativas de la misma tarea no esta disponible.

## Limitaciones y advertencias

- Resultados no verificados: los benchmarks son declarados por el autor (`verified: false`).
- Conjunto de datos pequeno: 564 imagenes y 5.696 poligonos, con una copia por imagen potencialmente aumentada, lo que puede inflar o sesgar la evaluacion.
- Clases desbalanceadas o con recall reducido: `mussels` y `barnacles` presentan el recall mas bajo (71,8 % y 73,8 %).
- Dominio limitado: el modelo solo conoce las cuatro clases del dataset; no detectara otras especies ni organismos.
- Condiciones subacuaticas variables (turbidez, iluminacion, distorsion) pueden degradar el rendimiento fuera de la distribucion de entrenamiento.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y obligan a citar al autor (Qadir, 2026).
- Riesgo de falsos positivos/negativos en imagenes con objetos similares a las clases (conchas, texturas).
- No se documentan cuantizaciones oficiales ni latencias medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/marine-biofouling-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/marine-biofouling-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.24546484
- Pagina del entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/denizel-biyokirlilik-bolutleme-midye-balanus-yolo26s-seg
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
