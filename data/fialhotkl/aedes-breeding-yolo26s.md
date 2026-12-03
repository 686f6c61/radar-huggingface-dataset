# FialhoTKL/aedes-breeding-yolo26s

## Resumen

El modelo `aedes-breeding-yolo26s` es un detector de objetos basado en YOLO26s (Ultralytics 8.4.184) desarrollado por Rafael de Campos Fialho (FialhoTKL) como proyecto final del Future Tech Leaders Brasil (Space Tech Bootcamp 2026). Su funcion resuelve un problema de salud publica concreto: identificar posibles criaderos del mosquito *Aedes aegypti*, vector del dengue, en ortomosaicos de dron a 5 cm/pixel. Concretamente detecta dos clases activas: piscinas (clase 0) y cajas de agua o tambores abiertos (clase 2), a partir de tiles de 1024x1024 px de ciudades de Brasil y Nepal.

El modelo no indica presencia de larvas ni sustituye la inspeccion de campo: solo senala criaderos potenciales visibles desde el aire. Es relevante porque combina teledeteccion con dron de bajo coste y un detector ligero (variante "s") que puede ejecutarse en hardware de consumo, ofreciendo una herramienta de priorizacion para campañas de vigilancia entomologica en zonas urbanas endemicas.

Tecnicamente es un detector de una sola etapa de la familia YOLO, con 5 salidas de clase en su cabeza (pool, tire, water_tank, tarp, trash) aunque solo dos fueron entrenadas; el resto se trato como fondo. El repositorio es de 0,0 GB y acumula 189 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de una etapa, Ultralytics 8.4.184) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 1024x1024 px) |
| Tipos de cuantizacion | no disponible (pesos `best.pt`; se infiere en FP16 en GPU) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos YOLO26s, variante "small" de la familia Ultralytics YOLO26. La cabeza tiene 5 salidas de clase (0 pool, 1 tire, 2 water_tank, 3 tarp, 4 trash), pero el entrenamiento se realizo solo con las clases pool y water_tank; tire, tarp y trash se trataron como fondo. La entrada se fija en imagenes de 1024 px a 5 cm/pixel (GSD), y el pipeline del proyecto reamuestrea ortomosaicos GeoTIFF completos, aplica ventanas con solapamiento, fusiona detecciones entre ventanas y exporta coordenadas en WGS84.

El entrenamiento consistio en 150 epocas con `classes=[0, 2]`, usando 420 tiles (183 piscinas, 681 cajas de agua, 84 negativos) y validacion con 235 tiles, divididos por bloques espaciales para evitar fuga de informacion entre train y val. Los datos de entrenamiento provienen de tiles de 1024x1024 px de ciudades brasileñas y de Nepal, con GSD original de 2 a 5,4 cm. El autor reporta que los tamanos n, s y m empataron en rendimiento y se eligio "s" por su equilibrio entre clases. El SHA-1 de los pesos es `f2dbf4d84c9d42a7d8b72ce3fcd9ba9e97efd238`.

## Capacidades

- Deteccion de objetos en imagenes aereas: piscinas y cajas de agua o tambores abiertos en ortomosaicos de dron a 5 cm/pixel.
- Procesamiento de tiles de 1024x1024 px con ventanas deslizantes y fusion entre ventanas.
- Integracion con el pipeline del proyecto para ortomosaicos GeoTIFF completos, con reamuestreo a GSD objetivo y exportacion de coordenadas WGS84.
- Generacion de mapas de ocurrencias y reportes a partir de las detecciones.
- Inferencia en GPU y CPU (RTX 4060 Ti en FP16 y CPU con 2 hilos).
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues: es exclusivamente un detector de objetos.

## Casos de uso

- Vigilancia entomologica urbana: procesar ortomosaicos de dron de barrios endemicos para priorizar visitas de campo a las viviendas con piscinas o cajas de agua detectadas, reduciendo el coste de inspeccion puerta a puerta.
- Campañas de prevencion del dengue: generar mapas de criaderos potenciales por ciudad o distrito y cruzar con datos epidemiologicos para dirigir fumigacion y educacion sanitaria.
- Planificacion de vuelos de dron: usar las detecciones sobre vuelos previos para decidir que zonas requieren recaptura a mayor resolucion o revision manual.
- Monitorizacion temporal: repetir el analisis sobre ortomosaicos de distintas fechas para detectar nuevas piscinas o depositos y evaluar el impacto de campañas de concienciacion.
- Apoyo a autoridades municipales: alimentar paneles de riesgo con coordenadas WGS84 de criaderos potenciales para equipos de salud publica.
- Investigacion en teledeteccion aplicada a salud: servir de base reproducible (dataset y pipeline publicos) para comparar detectores o estudiar la relacion entre entorno construido y presencia del vector.
- Despliegue en campo con hardware de consumo: ejecutar la inferencia en una estacion con RTX 4060 Ti o incluso en CPU para procesar areas pequenas sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Metricas reportadas solo en las clases activas, en imagenes no vistas en entrenamiento (bloques espaciales de 4096 px de las ciudades de entrenamiento sin ningun tile de train, y la ciudad de test Indiana, SP, evaluada una unica vez el 30/11/2026).

| Conjunto | Clase | Objetos | Precision | Recall | F1 | mAP@50 | mAP@50-95 |
|---|---|---|---|---|---|---|---|
| Fuera del train (bloques sin tiles de train) | Piscina | 58 | 0,87 | 0,86 | 0,87 | 0,91 | 0,76 |
| Fuera del train (bloques sin tiles de train) | Caja de agua o tambor | 226 | 0,74 | 0,77 | 0,76 | 0,78 | 0,53 |
| Fuera del train (bloques sin tiles de train) | Media | 284 | 0,81 | 0,82 | 0,81 | 0,84 | 0,65 |
| Test en Indiana (SP) | Piscina | 39 | 0,86 | 0,72 | 0,78 | 0,79 | 0,60 |
| Test en Indiana (SP) | Caja de agua o tambor | 76 | 0,71 | 0,79 | 0,75 | 0,82 | 0,49 |
| Test en Indiana (SP) | Media | 115 | 0,79 | 0,75 | 0,77 | 0,80 | 0,55 |

Rendimiento por GSD original: las ortofotos de entrenamiento tienen de 2 a 5,4 cm; ninguna de 7-10 cm. Velocidad medida: aproximadamente 24 s/km² en RTX 4060 Ti en FP16 sin SAHI, y aproximadamente 151 s/km² en CPU con 2 hilos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tratarse de una variante "s" de YOLO con entrada de 1024 px, es esperable un consumo moderado, pero no se confirma cifra.
- GPU recomendadas: RTX 4060 Ti (medida por el autor en FP16); cualquier GPU consumer moderna con soporte CUDA deberia ser suficiente.
- Cabe en GPU consumer: si, segun la medicion del autor en RTX 4060 Ti.
- Opciones de despliegue: Ultralytics (`from ultralytics import YOLO`), pipeline propio `python -m aedes.inference` y `python -m aedes.report`, demo local con `python app/app.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: aproximadamente 24 s/km² en RTX 4060 Ti FP16 sin SAHI; aproximadamente 151 s/km² en CPU con 2 hilos.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El autor solo reporta que los tamanos n, s y m de YOLO26 empataron en rendimiento y que se eligio "s" por equilibrio entre clases.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aedes-breeding-yolo26s | no disponible (variante s) | 1024x1024 px a 5 cm/pixel | mAP@50 medio 0,84 fuera del train; 0,80 en Indiana | AGPL-3.0 | Hugging Face |
| YOLO26n | no disponible | 1024x1024 px | Empatado con s y m segun el autor | AGPL-3.0 (Ultralytics) | Ultralytics |
| YOLO26m | no disponible | 1024x1024 px | Empatado con n y s segun el autor | AGPL-3.0 (Ultralytics) | Ultralytics |

## Limitaciones y advertencias

- Solo detecta objetos visibles desde arriba: cajas bajo techo y recipientes pequenos (neumaticos, basura) no se detectan.
- Las cajas de agua se detectan con o sin tapa: a 5 cm/pixel no siempre se distingue la tapa, por lo que una deteccion no implica que la caja este abierta.
- El modelo senala criaderos potenciales, no presencia de larvas, y no sustituye la inspeccion de campo.
- Rendimiento medido en pocas ciudades; otras regiones, epocas y camaras pueden dar resultados distintos.
- Imagenes con GSD muy distinto de 5 cm deben reamuestrearse (el pipeline lo hace).
- Licencia AGPL-3.0 en los pesos (derivados de Ultralytics YOLO); parte de los datos de entrenamiento (Jardim Leonor) es CC BY-NC 4.0, por lo que para uso comercial hay que reentrenar sin esa ortofoto.
- Riesgo de sesgo geografico y de dominio: el entrenamiento se limita a tiles de Brasil y Nepal, con GSD de 2 a 5,4 cm.
- No se han publicado cifras de calibracion, falsos positivos por tipo de cubierta ni evaluacion en otras epocas del ano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FialhoTKL/aedes-breeding-yolo26s
- Dataset: https://huggingface.co/datasets/FialhoTKL/aedes-breeding-tiles
- Codigo, pipeline y demo: https://github.com/FialhoTKL/aedes-breeding-detection
