# enazif/mayaku-m-seg-street

## Resumen

`mayaku-m-seg-street` es un modelo de segmentación de instancias orientado a escenas de tráfico y calle, desarrollado por Emrah Nazif bajo el paraguas del proyecto Mayaku. Resuelve la detección y segmentación de 22 clases específicas del dominio viario (personas, vehículos, micromovilidad, señalización, matrículas y rostros) sin necesidad de entrenamiento adicional por parte del usuario. Su relevancia radica en que es un modelo "listo para usar" con pesos preentrenados y exportaciones listas para producción.

Se trata de un modelo de tamaño medio con 32,7 millones de parámetros que proporciona tanto cajas delimitadoras como máscaras de segmentación. Está diseñado explícitamente para escenarios de dashcam, drones y vistas aéreas, donde la precisión en objetos pequeños y distantes es crítica. El modelo forma parte de una familia de cuatro variantes (nano y medium, con y sin máscaras) y se distribuye con licencia Apache 2.0.

La propuesta diferencial es su enfoque de despliegue: exporta a ONNX, TensorRT, OpenVINO y Core ML (incluyendo cuantización int8) como un grafo de cinco operaciones simples, lo que permite ejecutarlo en cualquier runtime y NPU. Esto lo posiciona como una opción práctica para sistemas de visión en tiempo real en producción, desde GPUs de consumo hasta CPUs Intel y el Neural Engine de Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de detección y segmentación de instancias; grafo de cinco operaciones exportable) |
| Parámetros totales | 32,7 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | fp32, fp16, int8 |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth (PyTorch), ONNX, TensorRT, OpenVINO IR (fp16 e int8), Core ML (.mlpackage fp16) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del backbone ni del cabezal de segmentación. La model card describe el modelo como exportable a "un grafo de cinco operaciones simples que se ejecuta en cualquier runtime y NPU", lo que sugiere una arquitectura optimizada para despliegue con operaciones estándar y bien soportadas por compiladores de inferencia. El modelo produce simultáneamente cajas delimitadoras y máscaras de instancia, con decodificación de las salidas crudas de la red gestionada por el predictor de Mayaku.

El conjunto de validación empleado para medir precisión es un "street validation set" de 17.712 imágenes provenientes de Objects365, COCO, Wikimedia Commons y fuentes de dron y aéreas, con 22 clases y métrica COCO AP@[.50:.95]. No se especifican el número de tokens de entrenamiento (no aplica), la composición exacta del dataset de entrenamiento ni si se emplearon técnicas de ajuste fino específicas como RLHF (no aplicable a un modelo de visión). Tampoco se detalla si hubo destilación desde el modelo medium al nano.

## Capacidades

- Detección de objetos con cajas delimitadoras en escenas de calle, tráfico, dron y vistas aéreas.
- Segmentación de instancias con máscaras por objeto.
- 22 clases organizadas en cinco grupos: personas (person, face, helmet), micromovilidad y asistencia (bicycle, e-scooter, motorcycle, wheelchair, stroller), vehículos (car, truck, bus, emergency vehicle, train, three-wheeler, construction vehicle, trailer), objetos viales (license plate, traffic light, safety sign, stop sign, traffic cone) y otros (animal).
- Detección específica de matrículas y rostros, pensada para anonimización previa al almacenamiento o publicación de metraje.
- Detección de objetos pequeños y distantes, con métrica AP small de 34,3.
- Exportación a ONNX, TensorRT, OpenVINO y Core ML con cuantización int8.
- Ejecución en CPU Intel (OpenVINO) y en Apple Neural Engine (Core ML).
- Inferencia en tiempo real: 10,4 ms por fotograma 1920×1080 en fp16 y 7,86 ms en int8 sobre RTX 3060.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Anonimización de metraje de videovigilancia: el modelo detecta rostros y matrículas como clases propias, lo que permite difuminarlos automáticamente antes de almacenar o compartir grabaciones, cumpliendo requisitos de privacidad.
- Análisis de tráfico urbano en tiempo real: con 7,86 ms por fotograma en int8 sobre una RTX 3060, puede procesar múltiples cámaras en paralelo para contar vehículos, peatones y micromovilidad, generando estadísticas de afluencia.
- Sistemas de asistencia a la conducción (ADAS) en vehículo: la detección de peatones, ciclistas, motocicletas y señales de tráfico con máscaras permite integrar el modelo en pipelines de percepción embebidos, exportándolo a TensorRT o Core ML para hardware de bajo consumo.
- Inspección con drones: el modelo está entrenado con fuentes aéreas y reporta AP large de 73,2, lo que lo hace adecuado para monitorizar obras, aparcamientos o infraestructuras viales desde el aire.
- Gestión de flotas y logística: la distinción entre car, truck, trailer y construction vehicle permite clasificar vehículos en accesos a instalaciones, peajes o zonas de carga.
- Seguridad en obra y entorno urbano: la detección de helmet, safety sign, stop sign y traffic cone facilita el cumplimiento de normas de seguridad y la señalización automática de incidencias.
- Análisis de movilidad en transporte público: las clases train (incluye tranvías), bus y three-wheeler permiten estudiar patrones de uso y planificar rutas.
- Procesamiento en dispositivos sin GPU: la exportación OpenVINO int8 procesa un fotograma 1080p en 50,7 ms sobre un i9-10900X, habilitando despliegues en CPUs de servidor o equipos de borde.

## Benchmarks y rendimiento

Resultados sobre el street validation set (17.712 imágenes, 22 clases, COCO AP@[.50:.95]):

| Modelo | Box AP | AP50 | AP small | AP large | Mask AP |
|---|---:|---:|---:|---:|---:|
| street nano | 43,9 | 60,0 | 23,7 | 62,8 | 35,2 |
| street medium (este modelo) | 56,8 | 72,1 | 34,3 | 73,2 | 45,5 |

Tiempos de inferencia end-to-end (fotograma 1920×1080, batch 1, mediana de 1.000 fotogramas, RTX 3060, TensorRT):

| Modelo | fp16 | int8 |
|---|---:|---:|
| mayaku-n-det-street | 2,61 ms | 2,11 ms |
| mayaku-n-seg-street | 5,54 ms | 5,64 ms |
| mayaku-m-det-street | 6,42 ms | 3,94 ms |
| mayaku-m-seg-street (este modelo) | 10,4 ms | 7,86 ms |

Otras mediciones reportadas:
- OpenVINO int8 sobre Intel i9-10900X: 50,7 ms por fotograma 1080p (mediana de 60 fotogramas); Box AP dentro de 0,3 de fp32 sobre 1.500 imágenes de validación.
- Core ML fp16 sobre Apple M1 Max (Neural Engine): 42,3 ms por fotograma 1080p (mediana de 60 fotogramas).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 32,7 M de parámetros, los pesos en fp16 ocupan aproximadamente 65 MB y en int8 unos 33 MB, por lo que el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: RTX 3060 (referencia de las mediciones), así como A100, H100 o RTX 4090 para mayor throughput en despliegues multi-stream.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 2 GB de VRAM; incluso en iGPU es viable con OpenVINO int8.
- Opciones de despliegue: Mayaku (librería nativa), TensorRT, ONNX Runtime, OpenVINO, Core ML, y cualquier runtime que soporte el grafo exportado.
- Latencia y throughput: 7,86 ms/fotograma en int8 y 10,4 ms en fp16 sobre RTX 3060 (unos 127 y 96 FPS respectivamente); 50,7 ms/fotograma en CPU Intel con OpenVINO int8 (unos 20 FPS); 42,3 ms/fotograma en M1 Max con Core ML fp16 (unos 24 FPS). El cuello de botella en los modelos `-seg` es el pegado de máscaras a resolución completa en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Box AP | Mask AP | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| mayaku-m-seg-street | 32,7 M | Detección + segmentación | 56,8 | 45,5 | Apache 2.0 | Hugging Face |
| mayaku-m-det-street | 32,4 M | Solo detección | 56,8 | no aplica | Apache 2.0 | Hugging Face |
| mayaku-n-seg-street | 5,3 M | Detección + segmentación | 43,9 | 35,2 | Apache 2.0 | Hugging Face |
| mayaku-n-det-street | 5,2 M | Solo detección | 43,9 | no aplica | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks frente a modelos de segmentación de propósito general (YOLO-seg, Mask R-CNN, SAM) en la información proporcionada, por lo que la comparación se limita a la propia familia Mayaku. La ventaja frente a alternativas genéricas es la especialización en clases de tráfico (matrículas, señales, micromovilidad) y las exportaciones listas para producción.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto ni lenguaje, por lo que no tiene capacidades multilingües ni de razonamiento.
- Sesgos potenciales derivados de la composición del dataset de entrenamiento (Objects365, COCO, Wikimedia Commons, fuentes de dron y aéreas); no se detalla la distribución geográfica ni demográfica.
- Riesgo de falsos negativos en objetos pequeños o muy distantes, aunque el AP small de 34,3 es superior al del modelo nano (23,7).
- Clases definidas de forma particular: car incluye furgonetas y pickups; truck solo vehículos pesados; animal agrupa especies muy distintas; safety sign excluye señales de dirección y comerciales. Esto puede generar confusiones si se espera una taxonomía COCO estándar.
- El rendimiento en segmentación depende del coste de pegado de máscaras en CPU, que domina la latencia en los modelos `-seg`; para aplicaciones donde solo se necesitan cajas, el modelo `-det` es más eficiente.
- La exportación Core ML entrega salidas crudas de la red; la decodificación a cajas y máscaras debe implementarse manualmente en Swift.
- No se especifican limitaciones de licencia para uso comercial más allá de las condiciones de Apache 2.0, que permite uso comercial con atribución.
- No hay información sobre el proceso de entrenamiento, lo que dificulta evaluar la robustez ante condiciones adversas (lluvia, noche, oclusiones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enazif/mayaku-m-seg-street
- Repositorio del proyecto Mayaku: https://github.com/emrahnazif/mayaku
- Documentación de exportación: https://emrah.fr/mayaku/deployment/export/
- Modelo nano detección: https://huggingface.co/enazif/mayaku-n-det-street
- Modelo nano segmentación: https://huggingface.co/enazif/mayaku-n-seg-street
- Modelo medium detección: https://huggingface.co/enazif/mayaku-m-det-street
