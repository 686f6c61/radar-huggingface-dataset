# mjpsm/room110-adult-child-yolo11n

## Resumen

`mjpsm/room110-adult-child-yolo11n` es un detector de objetos basado en Ultralytics YOLO11n, ajustado finamente para clasificar personas como adulto o nino en una unica pasada sobre imagenes de una camara concreta (AXIS M3044-V, sala 110). Lo desarrolla el usuario mjpsm como parte del proyecto MyVillage y sustituye a una tuberia previa de "detector de personas + estimacion de edad MiVOLO", que fallaba en un 40 % de los ninos en fotogramas de validacion de esa camara.

El modelo es de tipo convolutional (familia YOLO11, variante nano), con dos clases de salida: `0 adult` y `1 child`. Se entrena a partir de YOLO11n preentrenado en COCO y se distribuye como un unico fichero de pesos `.pt` de Ultralytics. El interes practico esta en que combina deteccion y clasificacion etaria en un solo paso, con un coste computacional muy bajo, pero su alcance es extremadamente limitado: un unico conjunto de datos de una sesion de unos 25 minutos, una sola camara y una sola sala.

La relevancia es metodologica mas que de producto: documenta un flujo de aumento de datos sintetico (recombinacion de personas recortadas con mascaras de segmentacion, reconstruccion de fondo por homografia y RANSAC, y un verificador con un modelo grande) que permite pasar de 23 fotogramas etiquetados a unas 1.400 imagenes manteniendo etiquetas exactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (red convolucional de deteccion de objetos, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (heredada de Ultralytics YOLO11) |
| Formato de pesos | `.pt` (PyTorch / Ultralytics) |

## Arquitectura y entrenamiento

La arquitectura es la de YOLO11n, la variante mas pequena de la familia YOLO11 de Ultralytics: un detector convolucional de una sola etapa con cabecera de deteccion y clasificacion. El modelo parte de pesos preentrenados en COCO y se ajusta finamente para predecir dos clases (`adult`, `child`) sobre fotogramas de la camara. La entrada documentada es un fotograma de 1280x720 que el modelo procesa a 640 px.

El entrenamiento se realizo durante 40 epocas a 640 px, con aumentos de tipo mosaic, escala y volteo, sobre GPU de Apple Silicon. Los datos de partida son 23 fotogramas etiquetados manualmente de una sesion de unos 25 minutos (2026-12-12); todas las personas se localizaron con YOLO11x-seg y se etiquetaron a mano como adulto o nino, enmascarando a quienes estaban demasiado cerca de la lente o cortados en el borde. A partir de ahi se generaron escenas sinteticas: eliminacion de personas mediante alineacion de fotogramas vecinos con caracteristicas ORB y homografia RANSAC, reconstruyendo el fondo con la mediana por pixel; insercion de personas recortadas con su mascara de segmentacion, escaladas segun la perspectiva de la sala y ajustadas en color; cambios fotometricos (brillo, contraste, tono, desenfoque, ruido, JPEG); y un verificador basado en un modelo grande que descartaba composites con personas sin etiquetar. El resultado son unas 1.400 imagenes. La ultima posicion de camara de la sesion se reservo integramente para evaluacion.

## Capacidades

- Deteccion de personas en imagenes de camara fija con salida de cajas delimitadoras.
- Clasificacion binaria de cada persona detectada como `adult` o `child` en una sola pasada.
- Inferencia a 640 px sobre fotogramas de entrada de 1280x720.
- Umbral de confianza configurable en la llamada a `predict` (el ejemplo de la model card usa `conf=0.35`).
- Integracion directa con la libreria Ultralytics y con `huggingface_hub` para la descarga de pesos.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa ni capacidades multilingues: es exclusivamente un detector de objetos.

## Casos de uso

- Conteo de adultos y ninos en una sala concreta: el modelo devuelve, por fotograma, el numero de cajas de cada clase; es adecuado porque sustituye a la tuberia deteccion + MiVOLO con menor error medio de conteo de ninos por fotograma (0,25 frente a 0,62 en la evaluacion publicada).
- Monitorizacion de aforo en la sala 110: al ejecutarse a 640 px sobre YOLO11n, el coste por fotograma es bajo y permite procesar flujos de camara en tiempo real en hardware modesto.
- Prototipo de analitica de ocupacion por franjas horarias: agregando las detecciones por intervalo se obtienen series temporales de presencia de adultos y ninos, utiles para estudiar patrones de uso de la sala.
- Base para un pipeline de reentrenamiento: el codigo de aumento sintetico descrito (recorte con mascaras, homografia RANSAC, verificador con modelo grande) sirve como receta reproducible para anadir nuevas sesiones y camaras.
- Validacion de la hipotesis "deteccion + edad en un solo paso": permite comparar frente a la alternativa de dos etapas (YOLO11n + MiVOLO) en el mismo conjunto de fotogramas.
- Filtro previo en un sistema de analitica de espacios: descartar fotogramas sin personas antes de etapas mas costosas, usando las cajas devueltas por el detector.
- Docencia o experimentacion con YOLO11 y Ultralytics: el modelo y su model card ilustran un flujo completo de etiquetado, aumento sintetico, evaluacion con posicion de camara reservada y analisis de limitaciones.

## Benchmarks y rendimiento

Evaluacion sobre 8 fotogramas reales de validacion de una posicion de camara no usada en entrenamiento; cada persona etiquetada se empareja con una prediccion a IoU >= 0,5.

| Metrica | Este modelo | Baseline: YOLO11n + MiVOLO (edad < 18) |
|---|---|---|
| Personas encontradas | 18/18 (100 %) | 18/18 (100 %) |
| Clase correcta | 17/18 (94 %) | 13/18 (72 %) |
| Recall de ninos | 100 % | 60 % |
| Precision de ninos | 83 % | 86 % |
| Cajas extra | 2 | 0 |
| Error medio de conteo de ninos por fotograma | 0,25 | 0,62 |

Advertencia del autor: estas cifras corresponden al modelo entrenado sin la posicion de camara reservada; el modelo publicado se reentreno despues con la misma receta sobre todos los fotogramas etiquetados (aproximadamente un tercio mas de datos reales), por lo que no dispone de fotogramas de test intactos propios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tratarse de YOLO11n a 640 px, el consumo es bajo y cabe en GPUs de consumo, aunque no se publica una cifra concreta.
- GPU recomendadas: no disponible; el entrenamiento se realizo en GPU de Apple Silicon.
- Cabe en GPU de consumo: si, al ser la variante nano de YOLO11, aunque no se documentan modelos concretos ni cifras de VRAM.
- Opciones de despliegue: libreria Ultralytics (`YOLO(...).predict(...)`) con pesos `.pt` descargados via `huggingface_hub`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mjpsm/room110-adult-child-yolo11n` | Detector YOLO11n con 2 clases | no disponible | no aplica | 94 % clase correcta, 100 % recall de ninos (8 fotogramas) | AGPL-3.0 | Hugging Face |
| YOLO11n + MiVOLO (baseline del autor) | Deteccion + estimacion de edad en dos etapas | no disponible | no aplica | 72 % clase correcta, 60 % recall de ninos (8 fotogramas) | no disponible | no disponible |
| YOLO11n COCO (Ultralytics) | Detector generico de 80 clases | no disponible | no aplica | no disponible para la tarea adulto/nino | AGPL-3.0 | Ultralytics |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conjunto de datos muy pequeno y de una sola sesion: 23 fotogramas etiquetados de unos 25 minutos (2026-12-12), ampliados sinteticamente a unas 1.400 imagenes. Las mismas personas aparecen en entrenamiento y evaluacion, por lo que la precision real en dias, personas e iluminacion nuevos sera inferior a las cifras publicadas.
- Solo valido para la sala 110 y la camara AXIS M3044-V; no transfiere a otras salas o camaras sin reentrenamiento.
- Personas no aprendidas: quienes no pudieron etiquetarse (muy cerca de la lente o cortadas en el borde) se enmascararon en entrenamiento, por lo que el detector suele clasificarlas como `child`; el conteo de ninos tiende a sobreestimarse cuando alguien se sienta junto a la camara.
- Clasificacion basada en apariencia: "nino" significa "parece un nino al etiquetador", juzgado por altura y complexion en vista gran angular; adolescentes y adultos de baja estatura se confunden.
- No sirve para identificar personas y no debe usarse para vigilancia, disciplina ni decisiones sobre una persona.
- Privacidad: las imagenes de entrenamiento son de ninos y no se publican.
- Licencia AGPL-3.0 heredada de Ultralytics YOLO11: impone obligaciones de copyleft en uso en red y puede condicionar el uso comercial en productos cerrados.
- Riesgo de falsos positivos: en la evaluacion aparecen 2 cajas extra frente a 0 del baseline, con una precision de ninos del 83 %.
- No se publican datos de cuantizacion, latencia, throughput ni requisitos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mjpsm/room110-adult-child-yolo11n
- Ultralytics YOLO11 (documentacion y repositorio): no disponible en la informacion proporcionada
- Paper o blog del proyecto MyVillage: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
