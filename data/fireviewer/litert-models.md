# fireviewer/litert-models

## Resumen

FireViewer LiteRT conversion archive es un repositorio de Hugging Face publicado por el usuario fireviewer que no contiene un modelo generativo al uso, sino un archivo de conversiones a LiteRT (el runtime de TensorFlow Lite para despliegue en dispositivos) de modelos de vision artificial orientados a la deteccion de incendios y llamas. El repositorio agrupa diez paquetes de conversion: seis variantes historicas (cinco de ellas con cabezas o adaptadores de entrenamiento) y cuatro exportaciones FP32 solo de inferencia.

Los modelos de origen son detectores y extractores de caracteristicas de vision: DINOv2 small, DINOv3, RF-DETR Medium, D-FINE M, RT-DETRv2 R50 y YOLO11 M. El objetivo es proporcionar grafos LiteRT con contratos de tensor, normalizacion y transformacion de coordenadas documentados, pensados para integracion en aplicaciones Android y en flujos de entrenamiento on-device. El repositorio ocupa 1,6 GB y esta etiquetado como tensorflow-lite, android, on-device-training y fire-detection.

Es relevante para desarrolladores que necesitan desplegar deteccion de fuego o humo en movil con un contrato de entrada/salida preciso y evidencia de cualificacion registrada, aunque el propio autor advierte que la paridad numerica de la conversion no equivale a precision semantica y que la mayoria de variantes no estan cualificadas en telefonos fisicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varios: DINOv2 small, DINOv3, RF-DETR Medium, D-FINE M, RT-DETRv2 R50, YOLO11 M (convertidos a LiteRT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de vision, no de texto) |
| Tipos de cuantizacion | Exportaciones FP32 documentadas; el resto de variantes no especifica cuantizacion en la informacion disponible |
| Idiomas soportados | no disponible (modelos de vision) |
| Licencia | other (licencia personalizada, ver seccion de derechos en la model card) |
| Formato de pesos | LiteRT / TFLite (grafos .tflite), con runtime_contract.json y manifests por variante |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio, sino que archiva conversiones a LiteRT de modelos de vision preentrenados. Las arquitecturas de origen incluyen un backbone DINOv2 small y un piloto DINOv3 para extraccion de caracteristicas y pointing, detectores RF-DETR Medium (version 1.10), D-FINE M, RT-DETRv2 con backbone ResNet-50 y YOLO11 M. Cada paquete incluye un contrato de runtime con la firma exacta de tensores, la normalizacion, el layout y la transformacion de coordenadas.

Cinco de las seis variantes historicas exponen firmas de entrenamiento genuinas (cabezas o adaptadores de salida entrenables), lo que permite adaptacion on-device o entrenamiento sintetico en host. Las cuatro exportaciones FP32 v2.5 son solo de inferencia. La model card indica que las dos conversiones RF-DETR FP32 pasan conjuntos decodificados en los umbrales operativos fijos, pero fallan explicitamente la equivalencia de las 300 consultas crudas; no se han publicado detalles sobre volumen de datos de entrenamiento, composicion del dataset ni uso de RLHF o DPO, ya que se trata de modelos de vision y no de lenguaje.

## Capacidades

- Deteccion de objetos orientada a incendios: humo asociado, llama visible y fuego probable, segun la variante.
- Extraccion de caracteristicas visuales con backbones DINOv2 small y DINOv3.
- Pointing o localizacion de puntos de interes con el piloto DINOv3.
- Inferencia en dispositivo mediante LiteRT/TFLite en Android.
- Adaptacion y entrenamiento de cabezas en cinco variantes historicas con firmas de entrenamiento.
- Contratos de tensor documentados por variante (entrada, salida, normalizacion, coordenadas).
- No se documentan capacidades de texto, tool calling, agentes, audio ni multilingues.

## Casos de uso

- Deteccion de humo y llama en aplicaciones Android: se integra el grafo LiteRT de la variante DINOv2 small o RF-DETR y se aplica el contrato de normalizacion y transformacion de coordenadas para obtener cajas o puntuaciones en tiempo real en el dispositivo.
- Vigilancia forestal con camaras de bajo consumo: al ejecutarse en LiteRT sobre hardware movil o embebido, permite inferencia local sin enviar video a la nube, reduciendo latencia y ancho de banda.
- Prototipado de sistemas de alerta temprana: las variantes de deteccion de fuego probable y llama visible permiten construir un pipeline de alertas con umbrales operativos fijos documentados.
- Adaptacion on-device de cabezas de deteccion: las cinco variantes con firmas de entrenamiento permiten ajustar adaptadores con datos locales revisados, util en escenarios con dominios visuales especificos.
- Investigacion en conversion de modelos: el repositorio sirve como referencia de contratos de runtime, manifests y recibos de cualificacion para estudiar el proceso de exportacion a LiteRT.
- Validacion de paridad numerica en pipelines de CI: los contratos y recibos permiten comprobar que una conversion reproduce las salidas esperadas antes de desplegar en produccion.
- Integracion en Vision Dataset Studio: aunque las seis variantes historicas no estan cualificadas en esa herramienta, el material sirve como base para evaluar su integracion futura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (mAP, recall, F1) en la informacion disponible. La model card solo documenta evidencia de cualificacion: las variantes D-FINE M strict v1, RT-DETRv2 R50, YOLO11 M strict v1 learning, RF-DETR Medium 1.10 learning y DINOv3 pointing pilot v1 pasan el aprendizaje sintetico en host; solo YOLO11 M strict v1 learning pasa el SDK de Android en emulador. Ninguna variante esta cualificada en telefono fisico ARM ni en Vision Dataset Studio.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser grafos LiteRT para movil, el consumo depende del dispositivo y de la variante; los backbones DINOv2 small y los detectores medianos son los candidatos mas ligeros.
- GPU recomendadas: no disponible para inferencia en servidor; el destino principal es CPU/NPU/GPU integrada en Android.
- Cabe en GPU consumer: no se especifica; el diseno apunta a dispositivos moviles, no a GPU de escritorio.
- Opciones de despliegue: runtime LiteRT/TFLite en Android; el repositorio incluye un SDK de Android independiente y referencias a Vision Dataset Studio.
- Latencia y throughput: no disponibles; solo se registra un pase en emulador para YOLO11 M strict v1 learning, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FireViewer LiteRT archive | no disponible | no aplica (vision) | Sin benchmarks publicados; cualificacion parcial en emulador | other | Hugging Face, 389 descargas |
| YOLO11 M (Ultralytics) | no disponible en la informacion | no aplica | No disponible | licencia Ultralytics (AGPL/Enterprise) | Amplia, con pesos oficiales |
| RF-DETR Medium | no disponible en la informacion | no aplica | No disponible | no disponible | Roboflow, pesos publicos |
| DINOv2 small | no disponible en la informacion | no aplica | No disponible | Apache 2.0 (Meta) | Amplia, Hugging Face |

La comparativa es limitada porque el repositorio no publica metricas de precision ni de latencia de sus conversiones, por lo que no es posible comparar rendimiento de forma cuantitativa con los modelos de origen.

## Limitaciones y advertencias

- La paridad numerica de la conversion no equivale a precision semantica: las dos conversiones RF-DETR FP32 fallan la equivalencia de las 300 consultas crudas y los umbrales inferiores no estan cualificados.
- Las seis variantes historicas no estan cualificadas en Vision Dataset Studio; el pase del SDK de YOLO learning no cualifica a los demas modelos ni la integracion en aplicaciones.
- Ninguna variante esta cualificada en un telefono fisico ARM; solo hay evidencia en emulador para una variante.
- Para las seis variantes historicas, la precision de tarea, la generalizacion y el olvido catastrofico no estan medidos.
- Los adaptadores de deteccion no pueden crear propuestas ausentes del detector congelado.
- No se entrega ningun grafo SegFormer porque la fuente opcional no estaba disponible.
- La licencia es "other" con derechos y uso responsable documentados en la model card; es necesario revisar las condiciones antes de uso comercial.
- Riesgo de sesgo y alucinacion no evaluado en la informacion disponible; al ser deteccion visual, el riesgo principal es de falsos positivos y negativos en condiciones de iluminacion o dominio no cubiertas.
- El repositorio esta en formato LiteRT para movil; no es adecuado para inferencia en servidor con frameworks como vLLM o TGI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fireviewer/litert-models
- Guia de conversion: docs/CHOOSING_VARIANTS.md (dentro del repositorio)
- Guia de uso: docs/USAGE.en.md (dentro del repositorio)
- Evidencia de conversion: docs/BENCHMARKS.en.md (dentro del repositorio)
- Registro de cambios: CHANGELOG.md (dentro del repositorio)
- Recibo de entrega: reports/fireviewer-completion.json (dentro del repositorio)
- Fuentes de figuras y revision fijada: assets/presentation-source.json (dentro del repositorio)
