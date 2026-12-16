# kinkyrvn/nevermore

## Resumen

Nevermore 2.0 Real es un detector de objetos basado en Ultralytics YOLO26, afinado por KinkyRaven para la deteccion en tiempo real de cuerpos y partes del cuerpo (pechos, genitales, nalgas, pies, caras y personas) en fotografias reales, anime y contenido furry. Su proposito es servir como componente de moderacion NSFW de baja latencia, pensado para integrarse en pipelines de censura o filtrado en vivo durante consumo de video, juegos o uso general del escritorio.

El modelo se distribuye en cinco niveles (tiny, small, medium, big y huge) exportados a ONNX, con variantes en fp16 y fp32 y multiples resoluciones de entrada (desde 320 hasta 1024). Los modelos tiny, small y medium usan el backbone YOLO26n; big y huge usan YOLO26s. El numero de clases varia segun el nivel (10, 14 o 15), y el repo ocupa 0,8 GB.

Es relevante porque cubre una tarea de moderacion de contenido sensible donde las alternativas publicas son escasas, y lo hace con latencias medidas de 2,4 a 5,5 ms por fotograma en una RTX 4090 con DirectML, lo que permite procesamiento en tiempo real a 60 fps o mas. La contrapartida es una licencia AGPL-3.0 que obliga a liberar como AGPL cualquier aplicacion que lo distribuya o lo sirva por red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO26 (Ultralytics), exportado a ONNX |
| Parametros totales | no disponible (no se publican recuentos; el repo pesa 0,8 GB en total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 (ONNX); no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (entrada `images` float32 1x3xHxW, salida `output0` float32 1x(4+clases)xN) |

Detalle de niveles y ficheros:

| Tier | Red | Resoluciones | Clases | MB fp16 | MB fp32 |
|---|---|---|---|---|---|
| tiny | YOLO26n | 320, 320x192, 320x160, 160x320 | 10 | 4,9 | 9,7 |
| small | YOLO26n | 512, 512x288, 512x256, 256x512 | 14 | 4,9 | 9,8 |
| medium | YOLO26n | 640, 640x384 | 14 | 5,0 | 9,9 |
| big | YOLO26s | 640, 640x384 | 15 | 19,1 | 38,2 |
| huge | YOLO26s | 1024, 1024x576 | 15 | 19,3 | 38,4 |

## Arquitectura y entrenamiento

Nevermore es un fine-tuning de los pesos Ultralytics YOLO26 (AGPL-3.0), exportado con Ultralytics 8.4.183. La arquitectura es la de un detector de objetos de una etapa: backbone y cabeza de deteccion que devuelven cajas en formato centro-x, centro-y, ancho y alto mas una puntuacion por clase. La salida no incluye NMS (supresion de no maximos), que debe aplicar el consumidor. La entrada espera imagenes RGB normalizadas a [0, 1] con letterbox gris 114.

No se publican datos sobre el numero de tokens, composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO (no aplican a un detector). Si se documenta que el modelo NudeNet 640m de notAI-tech (AGPL-3.0) se uso para etiquetar fotografias reales durante el entrenamiento. Los modelos tiny, small y medium comparten backbone YOLO26n y difieren en resolucion y numero de clases; big y huge usan YOLO26s y anaden la clase `nipple_exposed`. Los ficheros de la version 1.0 permanecen en el repo bajo `det_v11_<tier>/`.

## Capacidades

- Deteccion de objetos en tiempo real con latencias de milisegundos, disenada para video en vivo y uso de escritorio.
- Deteccion de personas, caras y partes del cuerpo con clases especificas: `person`, `face`, `female_breast_exposed`, `female_breast_covered`, `male_breast_exposed`, `male_breast_covered`, `penis_exposed`, `penis_covered`, `vagina_exposed`, `vagina_covered`, `buttocks_exposed`, `buttocks_covered`, `foot_exposed`, `foot_covered` y `nipple_exposed` (solo en big y huge).
- Distincion entre partes expuestas y cubiertas, util para moderacion gradual.
- Funciona sobre fotografias reales, anime y contenido furry, con rendimiento desigual (ver benchmarks).
- Soporte de multiples resoluciones y relaciones de aspecto (16:9, 4:3 y vertical 9:16) para adaptarse a distintos formatos de video.
- No es un modelo linguistico: no tiene tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Moderacion NSFW en plataformas de video en directo: integrado en un pipeline de captura de fotogramas, el modelo medium o big a 640 detecta partes expuestas con confianza 0,15-0,20 en 3-4 ms por fotograma, lo que permite censurar o bloquear la emision antes de que el contenido llegue al espectador.
- Censura en tiempo real durante el consumo de video o juegos: el modelo tiny a 320 resuelve en 2,4 ms y se usa en la aplicacion Sub Control para difuminar fotogramas en el momento, con latencia total captura-a-censura de 2,4-5,5 ms en RTX 4090.
- Filtrado de imagenes subidas por usuarios: el nivel huge a 1024 alcanza un 85,3 % de deteccion en fotos reales, adecuado para revision por lotes en servidores con GPU.
- Generacion de miniaturas seguras: aunque el rendimiento en miniaturas es bajo (25,8 % en tiny, 54,0 % en huge), el nivel huge puede usarse como primera pasada para marcar candidatas a revision humana.
- Analisis de contenido anime y furry: el nivel huge obtiene 91,0 % en anime y 68,7 % en furry, lo que lo hace viable para comunidades de arte digital, siempre con revision humana por la tasa de fallos.
- Automatizacion de etiquetado o clasificacion de datasets: el modelo puede pre-anotar cajas de partes del cuerpo para acelerar la construccion de datasets de moderacion.
- Investigacion sobre sesgos en vision: permite medir tasas de deteccion por tono de piel y tipo de cuerpo, aunque el autor advierte de que esa evaluacion no se ha realizado.

## Benchmarks y rendimiento

Porcentaje de pechos, genitales y nalgas expuestos detectados, con la confianza a la que el 80 % de las cajas del modelo son correctas. Latencia en milisegundos de fotograma capturado a fotograma censurado, mediana en RTX 4090 con DirectML, archivo 16:9.

| Modelo | ms | conf | Total | Fotos reales | Furry | Anime | Ventana | Miniatura |
|---|---|---|---|---|---|---|---|---|
| Imagenes de evaluacion | | | 259 | 172 | 65 | 22 | 179 | 179 |
| Nevermore 2.0 tiny | 2,42 | 0,25 | 60,7 | 72,3 | 35,0 | 75,0 | 48,1 | 25,8 |
| Nevermore 2.0 small | 2,98 | 0,20 | 70,8 | 83,5 | 47,4 | 82,0 | 50,5 | 33,2 |
| Nevermore 2.0 medium | 3,20 | 0,15 | 71,8 | 77,5 | 56,8 | 80,0 | 52,7 | 34,3 |
| Nevermore 2.0 big | 3,64 | 0,15 | 78,6 | 85,9 | 63,9 | 85,0 | 64,0 | 48,7 |
| Nevermore 2.0 huge | 5,55 | 0,15 | 80,3 | 85,3 | 68,7 | 91,0 | 67,3 | 54,0 |
| Nevermore 1.0 tiny | 2,42 | 0,25 | 64,9 | 75,5 | 46,1 | 76,0 | 46,3 | 17,2 |
| Nevermore 1.0 small | 2,98 | 0,20 | 72,1 | 78,4 | 57,2 | 80,0 | 54,3 | 34,5 |
| Nevermore 1.0 medium | 3,20 | 0,20 | 74,2 | 76,5 | 54,7 | 82,0 | 53,7 | 37,0 |
| Nevermore 1.0 big | 3,64 | 0,15 | 77,1 | 79,9 | 68,4 | 89,0 | 64,7 | 50,3 |
| Nevermore 1.0 huge | 5,55 | 0,15 | 77,7 | 85,0 | 73,0 | 77,0 | 62,4 | 49,2 |
| HotScreen Real 320 | 2,57 | 0,25 | 34,6 | 53,1 | 7,4 | 50,0 | 16,8 | 0,8 |
| HotScreen Real 640 | 3,81 | 0,35 | 38,4 | 58,9 | 14,9 | 53,0 | 32,7 | 12,3 |
| HotScreen Real+Anime 320 | 2,58 | 0,25 | 35,2 | 45,1 | 11,1 | 63,0 | 16,6 | 0,0 |
| HotScreen Real+Anime 640 | 3,88 | 0,35 | 43,6 | 63,6 | 14,9 | 72,0 | 32,0 | 12,0 |
| HotScreen Real+Anime 640s | 4,23 | 0,40 | 45,4 | 62,4 | 21,7 | 67,0 | 37,1 | 19,0 |
| NudeNet 320n | 2,61 | 0,10 | 41,9 | 67,8 | 6,7 | 66,0 | 27,8 | 6,2 |
| NudeNet 640m | 13,26 | 0,05 | 48,7 | 83,2 | 10,3 | 67,0 | 38,0 | 15,0 |

Nevermore 2.0 supera a HotScreen y NudeNet en la metrica agregada y en anime, y compite con NudeNet 640m en fotos reales (85,9 % frente a 83,2 %) con una latencia casi cuatro veces menor (3,64 ms frente a 13,26 ms). Frente a Nevermore 1.0, la version 2.0 mejora en general y en miniaturas, pero empeora en furry (68,7 % frente a 73,0 % en huge).

## Requisitos de hardware

- VRAM estimada: los ficheros fp16 ocupan entre 4,9 MB (tiny, small, medium) y 19,3 MB (huge); los fp32 entre 9,7 MB y 38,4 MB. El consumo real de VRAM lo domina el runtime ONNX y las imagenes de entrada, no los pesos, por lo que cabe en cualquier GPU consumer con margen amplio.
- GPU recomendadas: el autor solo publica mediciones en RTX 4090 con DirectML. Por tamano de red (YOLO26n y YOLO26s) y resolucion de entrada, cualquier GPU con soporte CUDA o DirectML reciente (RTX 3060 en adelante) deberia manejar los niveles tiny a big en tiempo real; el nivel huge a 1024 es el mas exigente.
- Cabe en GPU consumer: si, incluidos portatiles con GPU integrada compatible con ONNX Runtime, aunque la latencia en esos casos no esta medida.
- Opciones de despliegue: ONNX Runtime, DirectML, y la libreria Ultralytics (`YOLO(..., task="detect")`). Descarga con `huggingface_hub`. No se documentan despliegues con vLLM, llama.cpp ni Ollama (no aplican a un detector).
- Latencia y throughput: 2,42 ms (tiny) a 5,55 ms (huge) por fotograma de extremo a extremo en RTX 4090 con DirectML, archivo 16:9. El NMS no esta incluido y debe anadirse en el consumidor, lo que suma tiempo no contabilizado.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Total (fotos reales) | Anime | Furry | Latencia (ms) | Licencia |
|---|---|---|---|---|---|---|---|
| Nevermore 2.0 huge | YOLO26s fine-tuned | 1024 | 80,3 (85,3) | 91,0 | 68,7 | 5,55 | AGPL-3.0 |
| Nevermore 2.0 big | YOLO26s fine-tuned | 640 | 78,6 (85,9) | 85,0 | 63,9 | 3,64 | AGPL-3.0 |
| NudeNet 640m | Detector propio | 640 | 48,7 (83,2) | 67,0 | 10,3 | 13,26 | AGPL-3.0 |
| NudeNet 320n | Detector propio | 320 | 41,9 (67,8) | 66,0 | 6,7 | 2,61 | AGPL-3.0 |
| HotScreen Real+Anime 640s | Detector propio | 640 | 45,4 (62,4) | 67,0 | 21,7 | 4,23 | no disponible |

Nevermore 2.0 domina en la metrica agregada y en anime, gana a NudeNet en fotos reales con mucha menos latencia y es claramente superior en furry frente a HotScreen y NudeNet. La comparativa con modelos de deteccion genericos (YOLO26 sin fine-tuning) no se aporta en la informacion disponible.

## Limitaciones y advertencias

- Se le escapan partes del cuerpo: en miniaturas tiny detecta el 26 % y big el 49 %; el rendimiento en furry es inferior al de fotos reales y anime (35,0-68,7 % frente a 72,3-91,0 %).
- Las cifras de velocidad proceden de una unica RTX 4090 con DirectML; otras GPU, CPU y runtimes daran resultados distintos.
- No se ha medido la precision por tono de piel ni por tipo de cuerpo, por lo que puede haber sesgos no cuantificados.
- Las cajas de la clase `person` siguen siendo imprecisas en Nevermore y no deben usarse como base de decisiones.
- La salida no incluye NMS: el consumidor debe aplicarlo o las cajas se solaparan.
- Licencia AGPL-3.0: una aplicacion que distribuya estos modelos, o que los ejecute para usuarios a traves de una red, debe publicarse tambien bajo AGPL-3.0 con su codigo fuente. El autor permite incluirlo en aplicaciones con atribucion a Kinky Raven, pero la obligacion de copyleft de la AGPL prevalece.
- El contenido tratado es sensible (NSFW); el uso debe cumplir la normativa aplicable sobre moderacion y proteccion de menores.
- Los campos `author` y `license` de los metadatos ONNX los escribe el exportador de Ultralytics, no el autor del fine-tuning.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kinkyrvn/nevermore
- Sitio del proyecto: https://kinkyraven.com/nevermore/
- Aplicacion Sub Control: https://subcontrol.kinkyraven.com/
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- NudeNet (notAI-tech): https://github.com/notAI-tech/NudeNet
- Paper referenciado en los tags (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
