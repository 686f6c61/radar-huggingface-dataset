# fireviewer/litert-models

## Resumen

FireViewer LiteRT conversion archive es un repositorio de Hugging Face publicado por el usuario fireviewer que reúne diez paquetes LiteRT (el formato de inferencia en dispositivo de Google, sucesor de TensorFlow Lite) orientados a la detección de incendios y humo en dispositivos móviles Android. El repositorio no contiene un único modelo generativo, sino un catálogo de variantes de visión por computador convertidas desde arquitecturas de detección de objetos y segmentación: DINOv2 Small, DINOv3, RF-DETR Medium, D-FINE M, RT-DETRv2 R50 y YOLO11 M, en versiones de solo inferencia o con mecanismos de adaptación en dispositivo (on-device learning).

El interés del repositorio es doble. Por un lado, documenta de forma inusualmente rigurosa el proceso de conversión a LiteRT, con contratos de tensores de entrada y salida por variante, manifiestos de artefactos y evidencias de paridad numérica. Por otro, separa explícitamente lo que está cualificado (aprendizaje sintético en host, un pase de emulador) de lo que no lo está (compatibilidad con teléfono físico, precisión real de detección), una distinción poco frecuente en repositorios de modelos móviles.

El tamaño total del repositorio es de 1,6 GB y acumula 580 descargas. La licencia se declara como "other", con obligaciones heredadas de los modelos y datasets de origen que el propio autor advierte que deben revisarse variante por variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varias: DINOv2 Small, DINOv3, RF-DETR Medium, D-FINE M, RT-DETRv2 R50, YOLO11 M (todas convertidas a LiteRT) |
| Parametros totales | No disponible (depende de la variante; el repo completo ocupa 1,6 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 en las cuatro exportaciones retenidas; el resto de variantes no especifica cuantización en la información disponible |
| Idiomas soportados | No disponible (modelos de visión; el repositorio documenta en inglés y francés) |
| Licencia | other (con obligaciones heredadas de YOLO upstream y de la política de release de DINOv3) |
| Formato de pesos | LiteRT / TensorFlow Lite (.tflite), con contratos JSON asociados |

## Arquitectura y entrenamiento

El repositorio agrupa conversiones de seis familias de arquitecturas de visión. Las variantes de detección incluyen D-FINE M (detector basado en DETR con refinamiento de distribución), RT-DETRv2 R50 (detector transformer en tiempo real con backbone ResNet-50), RF-DETR Medium 1.10 (detector transformer de Roboflow) y YOLO11 M en configuración estricta. Las variantes de representación incluyen DINOv2 Small y un piloto de DINOv3 con capacidad de pointing. Cuatro exportaciones FP32 v2.5 son de solo inferencia; el resto incorpora mecanismos de adaptación en dispositivo mediante un SDK Kotlin que expone las operaciones `infer`, `train`, `save` y `restore`.

El SDK preserva en los checkpoints los parámetros, el momento SGD y los contadores de paso, y verifica la identidad de modelo y etiquetas junto con la integridad de ficheros mediante recibos. La cualificación registrada es limitada: varias variantes superan pruebas de aprendizaje sintético en host, y solo YOLO11 M strict v1 learning pasa un pase de emulador con el SDK Android independiente. Ninguna variante está cualificada en Vision Dataset Studio ni en teléfono físico. Las dos conversiones RF-DETR FP32 pasan conjuntos decodificados en los umbrales operativos fijos, pero fallan explícitamente la equivalencia de las 300 consultas crudas; los umbrales más bajos no están cualificados. El SDK histórico usa TensorFlow Lite con Select TF Ops 2.16.1.

## Capacidades

- Detección de objetos orientada a incendio y llama visible sobre imágenes, según la variante seleccionada.
- Inferencia en dispositivo Android mediante LiteRT, sin dependencia de servidor.
- Adaptación en dispositivo (on-device learning) en las variantes marcadas como "learning", con actualización de parámetros y persistencia de checkpoints.
- Punto de llama visible (monopoint) en la variante DINOv2 Small visible flame monopoint.
- Detección de fuego probable y de llama visible en las variantes RF-DETR Medium.
- Soporte de dimensiones de imagen múltiplo de 32 en las variantes YOLO; el resto redimensiona a su rejilla interna.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un catálogo de modelos de visión.

## Casos de uso

- Vigilancia forestal en móvil sin conectividad: las variantes de detección pueden ejecutarse en un Android de campo para marcar posibles focos de incendio en capturas periódicas, útil en zonas sin cobertura donde no es viable enviar vídeo a la nube.
- Validación de alertas en el borde: el modelo actúa como primer filtro antes de escalar una alerta a un centro de control, reduciendo el volumen de imágenes transmitidas.
- Adaptación a cámaras concretas: las variantes "learning" permiten ajustar el detector a la óptica y las condiciones de una instalación específica mediante el SDK Kotlin, con checkpoints versionados y verificación de integridad.
- Investigación en aprendizaje en dispositivo: el repositorio sirve como banco de pruebas reproducible para medir si el ajuste en dispositivo mejora la detección respecto al modelo base, con contratos de tensores y recibos de conversión documentados.
- Integración en pipelines de visión con LiteRT: los contratos JSON de entrada y salida permiten integrar las variantes en aplicaciones Android existentes que ya usen el runtime de Google.
- Evaluación de arquitecturas de detección en móvil: comparar D-FINE, RT-DETRv2, RF-DETR y YOLO11 bajo el mismo formato de despliegue y las mismas condiciones de cualificación.
- Prototipado de sistemas de pointing sobre llama: el piloto DINOv3 pointing permite localizar la llama visible en una imagen, como paso previo a un sistema de medición o seguimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio documenta evidencias de conversión (paridad de tensores, puntos operativos congelados, un pase de emulador), pero el propio autor advierte que la paridad numérica no equivale a precisión semántica y que las pruebas en grafo convertido y emulador no establecen compatibilidad con dispositivo físico ni precisión de detección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible por variante; el repositorio completo ocupa 1,6 GB en disco, pero cada paquete LiteRT es sustancialmente menor.
- GPU recomendadas: no aplica en el caso principal, ya que el destino es Android con LiteRT; para la conversión y las pruebas en host se asume CPU o GPU genérica, sin datos concretos en la información disponible.
- Cabe en GPU consumer: no disponible; el despliegue objetivo es móvil, no GPU de escritorio.
- Opciones de despliegue: LiteRT / TensorFlow Lite con Select TF Ops 2.16.1 en Android, mediante el SDK Kotlin del autor; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos de visión en formato LiteRT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FireViewer LiteRT archive | No disponible (6 familias de visión) | No aplica | Sin benchmarks publicados; solo cualificación de conversión y un pase de emulador | other, con obligaciones heredadas | Hugging Face, 580 descargas |
| YOLO11 M (Ultralytics, original) | No disponible en la información | No aplica | Benchmarks públicos de Ultralytics no incluidos aquí | AGPL-3.0 o licencia comercial Ultralytics | Repositorio Ultralytics |
| RF-DETR Medium (Roboflow, original) | No disponible en la información | No aplica | Benchmarks públicos de Roboflow no incluidos aquí | No disponible en la información | Repositorio Roboflow |
| D-FINE M (original) | No disponible en la información | No aplica | Benchmarks del paper D-FINE no incluidos aquí | No disponible en la información | Repositorio D-FINE |

La comparativa es estructural más que de rendimiento: el valor diferencial de este repositorio no es la precisión de los detectores, sino el empaquetado en LiteRT con contratos de tensores, SDK de adaptación en dispositivo y trazabilidad de la conversión. Los modelos originales ofrecen benchmarks públicos que este repositorio no replica.

## Limitaciones y advertencias

- Los modelos no deben usarse solos para confirmar un incendio ni para disparar una alerta de emergencia; el propio autor lo advierte de forma explícita.
- Las pruebas sintéticas establecen actualización de parámetros y persistencia, no precisión de campo ni alertas fiables.
- Ninguna variante está cualificada en teléfono físico ni en Vision Dataset Studio; solo YOLO11 M strict v1 learning pasa un pase de emulador.
- Las dos conversiones RF-DETR FP32 fallan la equivalencia de las 300 consultas crudas; los umbrales inferiores a los operativos fijos no están cualificados.
- La licencia "other" implica que el acceso de descarga no concede permiso de uso comercial ni de redistribución; aplican las obligaciones de YOLO upstream y la política de release retenida del piloto DINOv3.
- El SDK histórico depende de TensorFlow Lite con Select TF Ops 2.16.1; el arreglo Flex de 16 KB de Vision Dataset Studio no cualifica retroactivamente este SDK.
- No hay información sobre sesgos, idiomas ni alucinación porque no es un modelo de lenguaje; el riesgo relevante es el de falsos positivos y falsos negativos en detección.
- La documentación está en inglés y francés; no se declara soporte de otros idiomas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fireviewer/litert-models
- Guía de elección de variantes: docs/CHOOSING_VARIANTS.md (dentro del repositorio)
- Ejemplos de uso: docs/USAGE.en.md (dentro del repositorio)
- Evidencia técnica: docs/BENCHMARKS.en.md (dentro del repositorio)
- Fuentes de conversión: conversion/README.md (dentro del repositorio)
- Matriz de cualificación histórica: docs/figures/qualification-matrix.png (dentro del repositorio)
- Fuentes de la figura y revisión fijada: assets/presentation-source.json (dentro del repositorio)
- Logo del proyecto: https://huggingface.co/spaces/fireviewer/README/resolve/main/docs/media/logo-fireviewer.png
