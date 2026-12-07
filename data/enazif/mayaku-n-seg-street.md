# enazif/mayaku-n-seg-street

## Resumen

`mayaku-n-seg-street` es un modelo de segmentación de instancias en tiempo real especializado en escenas de tráfico y calle, desarrollado por Emrah Nazif dentro del proyecto Mayaku. Resuelve la detección y segmentación de 22 clases relevantes para vídeo de carretera, desde dashcam hasta imágenes de dron y aéreas, incluyendo personas, vehículos, micromovilidad, matrículas y rostros. Su propuesta principal es que funciona tal cual, sin necesidad de datos ni entrenamiento adicional por parte del usuario.

Se trata de la variante nano del modelo de segmentación de la familia street: 5,3 millones de parámetros, con una arquitectura de grafo de cinco operaciones simples que se exporta a ONNX, TensorRT, OpenVINO y Core ML, incluyendo cuantización int8. Está pensado para CPU, dispositivos edge y despliegues con muchos flujos simultáneos por GPU.

Su relevancia actual reside en la combinación de tamaño mínimo, licencia Apache 2.0 y portabilidad de runtime, lo que lo hace adecuado para pipelines de privacidad (desenfoque de rostros y matrículas) y analítica de tráfico en producción sobre hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (grafo de cinco operaciones simples exportable; familia Mayaku) |
| Parametros totales | 5,3 M (nano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantizacion | fp32, fp16, int8 |
| Idiomas soportados | No disponible (no aplica; modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth`, ONNX, TensorRT, OpenVINO IR (fp16, int8), Core ML (`.mlpackage` fp16) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se exporta como un grafo de cinco operaciones simples que corre en cualquier runtime y NPU. El modelo entrega cajas y máscaras (box y mask), con un coste adicional de CPU dedicado a pegar las máscaras a tamaño completo del fotograma. La variante de detección equivalente (`mayaku-n-det-street`) comparte el mismo Box AP de 43,9, lo que sugiere una base común con una cabeza adicional de segmentación.

El conjunto de validación empleado son 17.712 imágenes procedentes de Objects365, COCO, Wikimedia Commons y fuentes de dron y aéreas, con 22 clases y métrica COCO AP@[.50:.95]. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset de entrenamiento ni si hubo RLHF o DPO (no aplica habitualmente en visión). Tampoco se detalla la innovación técnica concreta más allá de la exportación propia a múltiples runtimes con int8.

## Capacidades

- Segmentación de instancias con cajas y máscaras sobre 22 clases de escena de calle.
- Detección de personas, rostros y cascos.
- Detección de micromovilidad y asistencia: bicicleta, patinete eléctrico, motocicleta, silla de ruedas, carrito de bebé.
- Detección de vehículos: coche, camión, autobús, vehículo de emergencia, tren (incluye tranvía), triciclo, vehículo de construcción, remolque.
- Objetos de vía: matrícula, semáforo, señal de seguridad, señal de stop, cono de tráfico.
- Clase animal única (perros, gatos, caballos, ganado, ovejas, aves, ciervos).
- Exportación a ONNX, TensorRT, OpenVINO y Core ML, incluido int8.
- Ejecución en CPU, GPU, NPU y Apple Neural Engine.
- No dispone de tool calling, agentes ni capacidades de texto; es un modelo puramente visual.

## Casos de uso

- Anonimización de vídeo en producción: el modelo detecta rostros y matrículas para desenfocarlos antes de almacenar o compartir grabaciones, con licencia Apache 2.0 que permite uso comercial.
- Analítica de tráfico urbano: conteo y clasificación de vehículos, peatones y micromovilidad por fotograma, adecuado por sus 5,3 M de parámetros y su latencia de milisegundos en RTX 3060.
- Vigilancia de seguridad vial en edge: despliegue en dispositivos con OpenVINO int8 (26,8 ms por fotograma 1920×1080 en i9-10900X), útil para cámaras inteligentes sin GPU dedicada.
- Procesamiento de vídeo aéreo con dron: las fuentes de validación incluyen imágenes de dron y aéreas, por lo que es aplicable a inspección de infraestructuras y recuento desde aeronaves.
- Sistemas de asistencia a la conducción en prototipos: detección de peatones, señales de stop, conos y vehículos de emergencia para módulos de percepción embebidos.
- Aplicaciones móviles en iOS/macOS: el paquete Core ML fp16 corre en Apple Neural Engine (27,2 ms por fotograma en M1 Max), lo que permite integrar segmentación de calle en apps nativas.
- Análisis forense y revisión de grabaciones: la ventana de clases (matrícula, rostro, vehículo de emergencia) facilita la búsqueda y el filtrado de eventos en grandes volúmenes de vídeo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de validación street (17.712 imágenes, 22 clases, COCO AP@[.50:.95]):

| Modelo | Box AP | AP50 | AP small | AP large | Mask AP |
|---|---:|---:|---:|---:|---:|
| street nano (este modelo) | 43,9 | 60,0 | 23,7 | 62,8 | 35,2 |
| street medium | 56,8 | 72,1 | 34,3 | 73,2 | 45,5 |

Latencia end-to-end en una RTX 3060, fotograma 1920×1080, TensorRT, batch 1, mediana de 1.000 fotogramas:

| Modelo | fp16 | int8 |
|---|---:|---:|
| mayaku-n-det-street | 2,61 ms | 2,11 ms |
| mayaku-n-seg-street (este modelo) | 5,54 ms | 5,64 ms |
| mayaku-m-det-street | 6,42 ms | 3,94 ms |
| mayaku-m-seg-street | 10,4 ms | 7,86 ms |

Rendimiento en otras plataformas: OpenVINO int8 a 26,8 ms por fotograma 1920×1080 en Intel i9-10900X (mediana de 60 fotogramas), con Box AP dentro de 0,3 puntos de fp32. Core ML fp16 a 27,2 ms por fotograma en M1 Max.

## Requisitos de hardware

- VRAM estimada: muy reducida por el tamaño del modelo (5,3 M de parámetros); no se publica un valor exacto de VRAM en la información disponible.
- GPU recomendadas: RTX 3060 o superior para despliegues de tiempo real con TensorRT; H100/A100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna; también en CPU y NPU.
- Opciones de despliegue: Mayaku (librería propia), ONNX Runtime, TensorRT, OpenVINO, Core ML.
- Latencia y throughput: 5,54 ms por fotograma 1920×1080 en RTX 3060 fp16; 26,8 ms en i9-10900X int8; 27,2 ms en M1 Max fp16. El cuello de botella en la variante `-seg` es el pegado de máscaras a tamaño completo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Box AP | Mask AP | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| mayaku-n-seg-street | 5,3 M | cajas y máscaras | 43,9 | 35,2 | Apache 2.0 | Hugging Face |
| mayaku-n-det-street | 5,2 M | cajas | 43,9 | — | Apache 2.0 | Hugging Face |
| mayaku-m-seg-street | 32,7 M | cajas y máscaras | 56,8 | 45,5 | Apache 2.0 | Hugging Face |
| mayaku-m-det-street | 32,4 M | cajas | 56,8 | — | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con modelos de terceros (por ejemplo, variantes de YOLO-seg o Mask R-CNN); no disponible.

## Limitaciones y advertencias

- El modelo está especializado en escenas de calle; no es un modelo de propósito general y su rendimiento fuera de ese dominio no está documentado.
- AP small de 23,7 es notablemente inferior al AP large de 62,8, por lo que los objetos pequeños (matrículas, señales lejanas) son un punto débil.
- La clase `car` agrupa furgonetas, SUV y pickups; `truck` solo vehículos pesados. Esto puede no coincidir con las taxonomías de otros sistemas.
- No detecta señales de nombre de calle, dirección ni carteles de tienda; `safety sign` cubre solo señales reglamentarias y de advertencia.
- La variante `-seg` añade latencia por el pegado de máscaras en CPU; si no se necesitan máscaras, la variante `-det` es más rápida.
- No se publican datos sobre sesgos demográficos, geográficos ni de condiciones meteorológicas o de iluminación.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y negativos en detección, especialmente en objetos pequeños u ocluidos.
- La licencia Apache 2.0 permite uso comercial; no obstante, el uso de detección de rostros y matrículas debe cumplir la normativa de protección de datos aplicable (RGPD en la UE).
- El paquete Core ML requiere macOS 13 / iOS 16 o superior, y en Swift es necesario decodificar las salidas crudas manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/enazif/mayaku-n-seg-street
- Repositorio GitHub del proyecto: https://github.com/emrahnazif/mayaku
- Documentación de exportación: https://emrah.fr/mayaku/deployment/export/
- Modelo hermano de detección nano: https://huggingface.co/enazif/mayaku-n-det-street
- Modelo hermano de detección medium: https://huggingface.co/enazif/mayaku-m-det-street
- Modelo hermano de segmentación medium: https://huggingface.co/enazif/mayaku-m-seg-street
