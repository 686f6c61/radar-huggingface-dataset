# habiba-mohamed5/egyptian-traffic-models

## Resumen

El repositorio `habiba-mohamed5/egyptian-traffic-models` agrupa tres pesos YOLO11n orientados a deteccion de objetos en escenarios de trafico, publicados por Habiba Mohamed como parte del proyecto Egyptian Traffic Monitor. Incluye un detector de vehiculos y personas (7 clases, con tuk-tuk/auto-rickshaw), un detector de vehiculos sin clase persona (6 clases) y un detector binario de accidentes (Accident / Non Accident). Todos los pesos son de la arquitectura YOLO11n de Ultralytics, un detector en tiempo real de tipo one-stage.

El problema que aborda es el analisis automatico de video de trafico urbano, con un enfoque especifico en el contexto egipcio (presencia de auto-rickshaws, grabaciones de calles de El Cairo). El tamano del repositorio es de 0,6 GB y el pipeline declarado en Hugging Face es `object-detection`.

Es relevante ahora porque ofrece pesos listos para desplegar en pipelines ligeros de vision por computador, aunque con una advertencia importante del propio autor: los modelos se entrenaron con anotaciones de COCO 2017 y un conjunto publico de auto-rickshaws de India, no con imagenes de calles egipcias, por lo que la demo de El Cairo constituye una prueba de transferencia y no una precision medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector one-stage de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision por computador) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | no aplica (vision); las etiquetas de clase estan en ingles |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`); incluye JSON de metricas y videos MP4 de demostracion |

## Arquitectura y entrenamiento

Los tres modelos emplean YOLO11n, la variante nano de la familia YOLO11, orientada a inferencia en tiempo real con bajo coste computacional. El modelo principal `vehicle_person_best.pt` detecta 7 clases: car, truck, bus, motorcycle, bicycle, autorickshaw y person. El modelo `vehicle_best.pt` cubre 6 clases (sin person) y se entreno durante 30 epocas. El modelo `accident_best.pt` es un clasificador/detector binario con clases Accident y Non Accident entrenado sobre un conjunto publico de accidentes.

Los datos de entrenamiento proceden de anotaciones de COCO 2017 (licencia CC BY 4.0) para las clases car, truck, bus, motorcycle, bicycle y person, mas un conjunto publico de deteccion de autorickshaws (tambien CC BY 4.0) cuyas imagenes son de auto-rickshaws de India. No se especifica el numero total de imagenes de entrenamiento, la composicion exacta por clase ni si hubo tecnicas como aumento de datos, RLHF o ajuste fino adicional. El autor indica explicitamente que los modelos no se entrenaron con imagenes de calles egipcias.

## Capacidades

- Deteccion de objetos en tiempo real con las clases car, truck, bus, motorcycle, bicycle, autorickshaw y person (modelo de 7 clases).
- Deteccion de vehiculos sin clase persona (modelo de 6 clases, 30 epocas).
- Deteccion binaria de accidentes de trafico (Accident / Non Accident).
- Procesamiento de video de trafico urbano, con demo de navegador y clip de El Cairo incluidos en el repositorio.
- Salida de tipo `object-detection` compatible con el pipeline de Hugging Face.
- Capacidades multilingues: no disponible (no es un modelo de lenguaje).
- Tool calling, agentes, razonamiento multi-paso: no aplica.

## Casos de uso

- Monitorizacion de trafico en directo: `vehicle_person_best.pt` puede ejecutarse sobre streams de camaras urbanas para contar vehiculos y peatones por intervalo, recibiendo como entrada fotogramas de video.
- Analisis de aforo y densidad en viarios con alta presencia de auto-rickshaws: la clase autorickshaw permite contabilizar este tipo de vehiculo, habitual en ciudades egipcias, con una cautela sobre el dominio de entrenamiento (imagenes indias).
- Deteccion de peatones para sistemas de seguridad vial: la clase person del modelo de 7 clases permite emitir alertas cuando una persona entra en zonas de calzada.
- Deteccion de accidentes para notificacion temprana: `accident_best.pt` puede integrarse en un pipeline que marque fotogramas con posible colision, aunque el propio autor advierte que los falsos positivos son el reto abierto.
- Analisis retrospectivo de grabaciones de trafico: procesamiento batch de videos largos para extraer metricas de flujo vehicular y localizar segmentos de interes.
- Demostracion web y prototipado: el repositorio incluye un demo en navegador (`sample.mp4` de 10 s de El Cairo) que permite validar rapidamente el comportamiento del modelo antes de integrarlo en una aplicacion.
- Educacion e investigacion en vision por computador aplicada al trafico en paises en desarrollo: base para comparar resultados de transferencia desde datasets de dominio distinto.

## Benchmarks y rendimiento

| Modelo | Conjunto de validacion | mAP50 | mAP50-95 | Otras metricas |
|---|---|---|---|---|
| `vehicle_person_best.pt` (7 clases) | held-out, pool de 4.300 imagenes, 15% reservado | 0,569 | 0,367 | No se produjo mAP de la clase person |
| `vehicle_best.pt` (6 clases) | held-out, 1.169 imagenes | 0,614 | 0,418 | Incluye autorickshaw con 0,95 en el run de 6 clases |
| `accident_best.pt` (binario) | split de test oficial de 997 imagenes | 0,919 | no disponible | Clase accident 0,936 (P 0,887, R 0,858); no-accident 0,902 |

No se han publicado resultados de benchmarks en la informacion disponible a parte de las metricas anteriores.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; por tratarse de YOLO11n (variante nano), es esperable que requiera pocos cientos de MB de VRAM, pero no hay cifra oficial en el repositorio.
- GPU recomendadas: no disponible. Al ser YOLO11n, puede ejecutarse en GPUs consumer y tambien en CPU.
- Cabe en GPU consumer: previsiblemente si, al ser variante nano; no hay estimacion oficial en el repositorio.
- Opciones de despliegue: Ultralytics (`.pt` con Python), exportacion a otros formatos de YOLO (no documentada en el repositorio), despliegue en navegador mediante el demo incluido. No se menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | mAP50 documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vehicle_person_best.pt` (este repo) | YOLO11n | 7 (con autorickshaw y person) | 0,569 | CC BY-SA 4.0 | Hugging Face (0 descargas) |
| `vehicle_best.pt` (este repo) | YOLO11n | 6 | 0,614 | CC BY-SA 4.0 | Hugging Face |
| `accident_best.pt` (este repo) | YOLO11n | 2 (Accident / Non Accident) | 0,919 | CC BY-SA 4.0 | Hugging Face |

No se dispone de datos sobre modelos comparables externos en la informacion proporcionada. No disponible.

## Limitaciones y advertencias

- Los modelos no se entrenaron con imagenes de calles egipcias: la demo de El Cairo es una prueba de transferencia y no una precision medida.
- El detector de accidentes obtiene 0,919 mAP50 en un split del mismo dataset, pero en el clip de accidente de Heliopolis, recortado y con confianza 0,6, la alerta aparece en 56 de 200 fotogramas con valores de hasta 0,83 y luego se interrumpe.
- Sobre 10 s de trafico ordinario en El Cairo sin accidente, el mismo detector activo la alerta en 50 de 250 fotogramas; los falsos positivos son el problema abierto del autor.
- El resultado de 0,95 para autorickshaw en el run de 6 clases es una cifra in-domain, ya que las imagenes de entrenamiento son de auto-rickshaws de India.
- La validacion de `vehicle_person_best.pt` no produjo mAP para la clase person, por lo que no hay metrica publicada de deteccion de personas.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribucion y a compartir obras derivadas bajo la misma licencia; conviene revisarlo antes de integrarlo en productos propietarios.
- Riesgo de alucinacion: al ser un detector, el riesgo se traduce en falsos positivos y falsos negativos del detector; no aplica el concepto de alucinacion de modelos generativos.
- El repositorio tiene 0 descargas y 0 likes, sin validacion independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/habiba-mohamed5/egyptian-traffic-models
- Repositorio GitHub del proyecto: https://github.com/Habiba-Mohamed5/egyptian-traffic-monitor
- Demo en navegador: https://habiba-mohamed5-egyptian-traffic-demo.static.hf.space
