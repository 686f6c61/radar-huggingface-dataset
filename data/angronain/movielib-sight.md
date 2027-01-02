# angronain/movielib-sight

## Resumen

Movielib Sight es un conjunto de dos redes neuronales muy pequenas (161.258 parametros cada una) desarrolladas por angronain para detectar mediante segmentacion de imagen los lomos y portadas de cajas de DVD y Blu-ray, asi como los discos y el agujero central de estos, en fotografias. El modelo esta pensado para Movielib, una aplicacion Android de gestion de colecciones de peliculas, donde se ejecuta directamente en el telefono mediante Kotlin sin necesidad de backend.

Ambas redes comparten la misma arquitectura U-Net minima y se diferencian por la tarea: una detecta portadas (frontales y traseras) y otra detecta lomos, discos y el agujero de los discos. La salida es un mapa de probabilidad por pixel que indica donde esta el objeto buscado y, en el caso de los discos, donde termina la impresion alrededor del centro. El modelo no identifica la pelicula ni el contenido de la foto, solo localiza la region de interes.

Su relevancia radica en el despliegue en dispositivos moviles con un coste computacional minimo: 161.258 parametros permiten inferencia en tiempo real en un telefono, y la exportacion a ONNX facilita su integracion en pipelines nativos. La licencia Apache 2.0 permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net pequena (dos redes independientes) |
| Parametros totales | 161.258 por red |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen de lado largo 256 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Cada red es una U-Net de 161.258 parametros que recibe una imagen con seis canales: tres canales RGB normalizados en el rango -0.5 a 0.5 y tres planos de codificacion de tarea (uno activo a 1 segun se busque side, spine o disc, y los otros dos a 0). La entrada se redimensiona para que el lado largo mida 256 pixeles y ambos lados sean multiplos de 16. La salida son dos planos de la mitad de resolucion: uno para el objeto buscado y otro para el agujero del disco (solo activo en la tarea de discos). Los mapas se interpretan como logits: valores por encima de 0 indican mayor probabilidad de pertenencia.

El entrenamiento se realizo exclusivamente con escenas dibujadas (no fotografias reales): cajas en manos, sobre mesas y telas, y discos en sus bandejas. Los fondos y las ilustraciones de las caratulas provienen de 3.500 fotos del conjunto de validacion de Open Images (CC BY 2.0). No se usaron caratulas de peliculas reales. Algunas fotos reales sirvieron para seleccionar entre distintos entrenamientos, pero no se incluyeron en el conjunto de datos. Los scripts y pasos de entrenamiento estan en `training.zip`.

## Capacidades

- Segmentacion de portadas (frontales y traseras) de cajas de DVD y Blu-ray.
- Segmentacion de lomos de cajas de DVD y Blu-ray.
- Segmentacion de discos y del agujero central (donde termina la impresion alrededor del centro).
- Generacion de mapas de probabilidad por pixel (0 a 1) para localizar la region de interes.
- Inferencia en dispositivo movil mediante Kotlin (integracion en la app Movielib).
- Exportacion a ONNX para ejecucion en otros entornos.
- Entrada multi-tarea mediante condicionamiento por planos de codificacion (side, spine o disc).
- No realiza identificacion de peliculas ni reconocimiento de contenido.
- No soporta tool calling, agentes ni capacidades multilingues (es un modelo de vision).

## Casos de uso

- Digitalizacion de colecciones de peliculas en Android: la app Movielib usa los mapas de probabilidad para localizar la caja o el disco en la foto y luego refinar los bordes exactos sobre la imagen completa, automatizando el catalogado.
- Escaneo de portadas para catalogos personales: el modelo detecta la portada frontal o trasera en una foto tomada con el movil y permite recortarla para asociarla a una ficha de pelicula.
- Deteccion de lomos en fotos de cajas apiladas o en estanterias cercanas: el modelo localiza el lomo para extraer el titulo o el codigo de barras en un paso posterior de OCR.
- Localizacion de discos en bandejas o fundas: el modelo segmenta el disco y su agujero central, lo que permite recortar el disco o medir su posicion para tareas de catalogacion.
- Preprocesado en pipelines de vision documental: los mapas de baja resolucion sirven como region proposal para un segundo modelo de segmentacion o de reconocimiento de texto, reduciendo el coste computacional.
- Aplicaciones de inventario fisico en tiendas o bibliotecas: con una foto por unidad, el modelo indica donde esta la caja o el disco para contar y clasificar articulos en un flujo movil.
- Prototipado de funciones de camara en tiempo real: al tener 161.258 parametros y salida a media resolucion, es viable ejecutar la inferencia continua en un telefono para guiar al usuario a encuadrar el objeto.

## Benchmarks y rendimiento

Resultados medidos sobre escenas dibujadas no vistas durante el entrenamiento, evaluando cada escena dos veces (una de ellas espejada). La metrica es el solapamiento (intersection over union, IoU).

| Tarea | Escenas | Solapamiento medio | Por encima del 93 % |
|---|---|---|---|
| Portadas (sides) | 732 | 0.925 | 83 % |
| Discos | 369 | 0.951 | 83 % |
| Agujeros de discos | 369 | 0.852 | 38 % |
| Agujeros, desde cerca | 300 | 0.910 | 64 % |
| Lomos (spines) | 399 | 0.793 | 32 % |
| Lomos, desde cerca | 300 | 0.878 | 53 % |

El autor advierte que estas cifras corresponden a escenas dibujadas, por lo que en fotografias reales cabe esperar valores distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB por red, dado que cada modelo tiene 161.258 parametros y la entrada es de lado largo 256 px. No se proporcionan cifras oficiales.
- GPU recomendadas: no disponible. El modelo esta disenado para ejecucion en CPU de telefono movil mediante Kotlin.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) con margen amplio; tambien en CPU.
- Opciones de despliegue: PyTorch con safetensors (`model.py`), ONNX Runtime, e integracion nativa en Android con Kotlin.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. Movielib Sight es un modelo muy especifico (segmentacion de cajas y discos de DVD/Blu-ray en movil) y no hay alternativas de la misma categoria documentadas en la ficha.

## Limitaciones y advertencias

- Los lomos finos son los mas dificiles de segmentar, especialmente a distancia; el autor recomienda llenar la foto con ellos.
- El modelo espera un unico objeto por foto, situado cerca del centro; no esta disenado para una estanteria completa.
- Los mapas de salida son de baja resolucion (mitad de la entrada); la aplicacion usa los mapas para saber donde mirar y luego calcula los bordes exactos sobre la foto completa, paso que no forma parte de este modelo.
- Entrenado solo con escenas dibujadas, por lo que el rendimiento en fotografias reales puede diferir de las cifras publicadas.
- No identifica peliculas ni contenido de la imagen.
- El agujero del disco se define como la zona donde termina la impresion alrededor del centro, que suele ser mas ancha que el agujero fisico.
- No se han documentado sesgos especificos ni riesgos de alucinacion (es un modelo de segmentacion, no generativo).
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion.
- No se dispone de informacion sobre cuantizacion ni sobre soporte de idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/angronain/movielib-sight
- Open Images (origen de los fondos y caratulas sinteticas): https://storage.googleapis.com/openimages/web/index.html
