# Lucasgitguy-co/midair-touch

## Resumen

Midair Touch es una red neuronal convolucional de tamano muy reducido (105.777 parametros, aproximadamente 428 KB) desarrollada por Lucasgitguy-co que clasifica si el pulgar y el indice de una mano se estan tocando (gesto de pinza o "pinch") a partir de recortes de imagen de webcam. El modelo no trabaja sobre la imagen completa: recibe tres recortes en gris de 64x64 pixeles centrados en las puntas de los dedos, correspondientes al instante actual y a dos instantes anteriores (aproximadamente 60 ms y 120 ms antes), lo que le aporta informacion temporal implicita sobre el movimiento.

Su proposito es complementar el seguimiento de manos de MediaPipe dentro de Midair, una aplicacion que ejecuta el pipeline en el navegador mediante ONNX Runtime Web (WASM). En ese contexto el modelo actua como un refinador que distingue contactos reales de falsos positivos, reduciendo los falsos pinchazos por minuto de 6,3 a 0 en una grabacion de prueba en Mac y de 5,3 a 0,5 en iPhone. Es relevante por su eficiencia extrema: unos 0,65 ms por mano en un Apple M4 con un solo hilo en WASM, lo que permite ejecucion en tiempo real en cliente sin GPU.

La informacion disponible no indica que sea un modelo de lenguaje: se trata de un clasificador visual binario de dominio muy acotado, con arquitectura de red convolucional no detallada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (detalles de capas no disponibles) |
| Parametros totales | 105.777 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 3 x 64 x 64 pixeles en escala de grises) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX; no se documenta cuantizacion) |
| Idiomas soportados | no disponible (modelo visual, no linguistico) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX (aproximadamente 428 KB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de indicar que es una red pequena de 105.777 numeros. La entrada es un tensor `cuts` de tipo float32 con forma [n, 3, 64, 64] en escala de grises normalizada entre 0 y 1. Las tres imagenes corresponden a recortes alrededor de las puntas de los dedos tomados en el instante actual, hace unos 60 ms y hace unos 120 ms, rotados para que la mano apunte hacia arriba; la funcion `cutOf` de fast.js construye esos recortes. La salida es un unico valor `touch` con la probabilidad de que pulgar e indice se toquen.

El entrenamiento combina tres fuentes: una muestra de HaGRID (licencia variante de CC BY-SA 4.0) para ejemplos positivos de gesto OK y negativos de otras senales; IPN Hand (CC BY 4.0) para manos en movimiento que no se tocan; y cuatro videos privados del autor para pinzas reales, no publicados. Los scripts de preparacion, etiquetado, entrenamiento y exportacion estan publicados en el repositorio del proyecto. No se documenta el numero de iteraciones, el optimizador, la funcion de perdida ni si hubo tecnicas como data augmentation o regularizacion.

## Capacidades

- Clasificacion binaria de contacto entre pulgar e indice (pinch) a partir de recortes de webcam en escala de grises.
- Integracion de informacion temporal implicita mediante tres fotogramas separados unos 60 ms.
- Inferencia en navegador con ONNX Runtime Web (WASM) y un solo hilo.
- Latencia aproximada de 0,65 ms por mano en Apple M4.
- Pensado para combinarse con MediaPipe para localizar las puntas de los dedos antes de recortar.
- No soporta generacion de texto, codigo, matematicas, vision general, tool calling ni agentes.
- No dispone de modo de razonamiento ni de capacidades multilingues.

## Casos de uso

- Control gestual en navegador: el modelo puede integrarse junto a MediaPipe para detectar cuando el usuario hace el gesto de pinza frente a la webcam y activar acciones de interfaz (clic, arrastrar, seleccionar) sin instalar software, gracias a su ejecucion en WASM y a su latencia sub-milisegundo.
- Reduccion de falsos positivos en sistemas de seguimiento de manos: los pipelines basados solo en heuristica de distancias entre puntos clave generan falsos pinchazos frecuentes (6,3 por minuto en la grabacion de prueba en Mac); el modelo actua como filtro final entrenado supervisadamente para validar el contacto.
- Aplicaciones de realidad aumentada en cliente: al ejecutarse en el navegador sin GPU dedicada, permite experiencias AR ligeras donde el gesto de pinza sirve para manipular objetos virtuales en movil o escritorio.
- Interfaces de accesibilidad sin periferico: personas que no pueden usar raton o pantalla tactil podrian emplear el gesto de pinza para seleccionar elementos, siempre que el sistema cuente con una webcam y calibrado previo del gesto.
- Prototipado de videojuegos controlados por camara: el bajo coste computacional permite incorporar deteccion de pinza en bucles de juego a 60 fps sin degradar el rendimiento del resto de la escena.
- Investigacion en reconocimiento de gestos con modelos ultraligeros: el codigo de preprocesado, etiquetado y entrenamiento publicado en el repositorio sirve como referencia reproducible para clasificadores de gestos de decenas de miles de parametros entrenados con HaGRID e IPN Hand.
- Automatizacion de laboratorio o escritorio con camaras: en escenarios de escritorio donde el usuario realiza pinzas repetidas, el modelo puede registrar eventos de contacto con un coste de falsos positivos bajo (0,5 por minuto en iPhone en la prueba del autor).

## Benchmarks y rendimiento

Resultados en imagenes excluidas del entrenamiento, medidos como proporcion de contactos detectados cuando solo el 1 % de los negativos se clasifica como contacto:

| Conjunto | AUC | Detectados |
|---|---|---|
| Fotos de HaGRID | 0,999 | 98 % |
| Mitades no vistas de los videos del autor | 0,999 | 99 % |

Resultados dentro de Midair (con las reglas de pointer.js) sobre grabaciones con 62 pinzas marcadas y 2,1 minutos de otros movimientos. "Sin entrenar con ella" repite el entrenamiento excluyendo esa grabacion; "Nunca vio a esta persona" repite el entrenamiento excluyendo todos los videos del autor:

| Metrica | Antes (sin esta red) | Esta red | Sin entrenar con ella (dos ejecuciones) | Nunca vio a esta persona |
|---|---|---|---|---|
| Mac: pinzas detectadas | 62 | 62 | 62 y 62 | 61 |
| Mac: falsas pinzas por minuto | 6,3 | 0 | 0,5 y 1,0 | 1,0 |
| iPhone: pinzas detectadas | 62 | 61 | 61 y 62 | 61 |
| iPhone: falsas pinzas por minuto | 5,3 | 0,5 | 0,5 y 0,5 | 1,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: minima. El modelo pesa aproximadamente 428 KB en ONNX y se ejecuta en CPU mediante ONNX Runtime Web (WASM); no requiere GPU.
- GPU recomendadas: no aplica; el diseno apunta a ejecucion en CPU, tanto en escritorio como en movil.
- Cabe en cualquier equipo con navegador moderno que soporte WASM, incluidos portatiles economicos, moviles y dispositivos sin GPU dedicada.
- Latencia medida: aproximadamente 0,65 ms por mano en Apple M4 con un hilo en ONNX Runtime WASM.
- Throughput: no se documenta de forma agregada, pero la latencia por inferencia permite procesar decenas de fotogramas por segundo con margen amplio.
- Opciones de despliegue: ONNX Runtime Web (WASM); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador visual.
- Necesita un pipeline previo (MediaPipe u otro estimador de puntos clave) que genere los recortes de 3 x 64 x 64 en gris y los rote para que la mano apunte hacia arriba.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible comparativas con alternativas de la misma categoria y tamano (clasificadores ultraligeros de pinch en navegador). Como referencias del ecosistema citadas por el propio autor:

| Modelo / componente | Funcion | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Midair Touch | Clasificador binario de pinch | 105.777 | 3 x 64 x 64 en gris | CC BY-SA 4.0 | Hugging Face (ONNX) |
| MediaPipe Hand Landmarker | Estimacion de puntos clave de la mano | no disponible | Imagen RGB | Apache 2.0 (segun documentacion habitual; no confirmada en la fuente) | Google (no enlazado en la informacion) |
| HaGRID | Conjunto de datos de gestos (base de entrenamiento, no modelo) | no aplica | Imagenes RGB | Variante de CC BY-SA 4.0 | GitHub |
| IPN Hand | Conjunto de datos de gestos | no aplica | Video | CC BY 4.0 | Sitio del proyecto |

Las cifras de MediaPipe no aparecen en la model card; se incluye solo como referencia del componente con el que se combina.

## Limitaciones y advertencias

- Sesgo de entrenamiento: todos los videos de test reales son de una sola persona; no hay evaluacion con pinzas reales de otras personas en video, por lo que la generalizacion a usuarios distintos no esta verificada.
- Rendimiento desconocido en imagenes de otras personas con gestos reales: la estimacion "nunca vio a esta persona" solo se ha medido en las grabaciones del autor excluyendo sus videos del entrenamiento.
- Falsos negativos conocidos: el modelo falla en algunos pinchazos con la mano vista de lado o delante de la cara.
- Dependencia del preprocesado: la calidad de los recortes (centrado en puntas de dedos, rotacion para que la mano apunte hacia arriba y alineacion temporal de los tres fotogramas) afecta directamente al resultado; errores en `cutOf` o en MediaPipe degradan la precision.
- Calibracion de las reglas: las reglas de pointer.js se eligieron sobre las mismas grabaciones usadas para reportar los resultados, lo que introduce un posible sesgo optimista en las cifras de falsos positivos.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribucion y compartir las obras derivadas bajo la misma licencia; el uso en productos propietarios sin liberar derivados puede ser problematico.
- Dependencia de datos con licencias distintas: el modelo se entrena con HaGRID (variante de CC BY-SA 4.0) e IPN Hand (CC BY 4.0), ademas de videos privados no publicados, lo que condiciona su redistribucion y reproducibilidad.
- No es un modelo general: no entiende texto, no genera codigo ni responde preguntas; cualquier uso fuera de la clasificacion de pinch requiere otro componente.
- Sin versionado ni mantenimiento documentado: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia, sin pipeline declarado en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/midair-touch
- Repositorio Midair: https://github.com/Gitguy268/midair
- Script de recortes (fast.js): https://github.com/Gitguy268/midair/blob/main/fast.js
- Scripts de entrenamiento y exportacion: https://github.com/Gitguy268/midair/tree/main/scripts
- HaGRID: https://github.com/hukenovs/hagrid
- IPN Hand: https://gibranbenitez.github.io/IPN_Hand/
