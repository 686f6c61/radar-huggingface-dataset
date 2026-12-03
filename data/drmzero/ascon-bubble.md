# drmzero/ascon-bubble

## Resumen

Ascon bubble detector es un modelo de deteccion de objetos especializado en localizar globos de dialogo y rotulacion en paginas de comic. Lo desarrolla el usuario drmzero como componente del sistema de traduccion on-device de Ascon, y se publica bajo licencia Apache-2.0. Resuelve un problema muy concreto dentro de un pipeline de traduccion de comics: separar el texto que va dentro de un globo del que aparece fuera (cartelas, onomatopeyas, rotulos), de modo que las etapas posteriores de OCR, traduccion y re-composicion puedan operar sobre regiones correctamente delimitadas.

Tecnicamente es un YOLOX-tiny afinado desde los pesos de COCO, exportado como ONNX estatico en int8 con un peso de 5,6 MB. La entrada es una imagen de 448x448 en formato BGR con valores 0-255, y la salida es un tensor de 4116 filas por 8 columnas (una por ancla) con las coordenadas de caja, la objectness y tres puntuaciones de clase. Es, por tanto, un modelo de vision puro y de muy baja huella, pensado para ejecutarse en movil, no un modelo de lenguaje.

Su relevancia practica esta en el rendimiento: unos 55 ms por fragmento en un MediaTek MT6877 con dos hilos de CPU, frente a los 375 ms del modelo profesor en int8. Esa reduccion de latencia, junto con el tamano reducido, lo hace viable para traduccion de comics en tiempo casi interactivo en dispositivos de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX-tiny (detector de objetos de una etapa, sin anclas predefinidas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | int8 estatico en ONNX; el paso final de decodificacion se mantiene en float |
| Idiomas soportados | no disponible (no procesa lenguaje; detecta regiones de texto con independencia del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (5,6 MB) |
| Entrada | float32 [1, 3, 448, 448], BGR, valores 0-255, redimensionado con relleno a derecha e inferior |
| Salida | [1, 4116, 8]: centro x, centro y, ancho, alto, objectness y tres puntuaciones de clase |
| Clases | 0 bubble, 1 text_bubble (rotulacion dentro de globo), 2 text_free (rotulacion fuera de globo) |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo parte de YOLOX-tiny con pesos preentrenados en COCO y se afina para la deteccion de globos y rotulacion. YOLOX es un detector de una etapa que prescinde de las anclas tradicionales y usa una cabeza desacoplada, lo que simplifica la decodificacion y reduce el coste computacional; la variante tiny es la mas ligera de la familia. El resultado se exporta a ONNX con cuantizacion estatica int8, salvo la etapa final de decodificacion, que se conserva en float para no degradar la precision de las cajas.

El entrenamiento es una destilacion: las etiquetas provienen del modelo ogkalu/comic-text-and-bubble-detector (Apache-2.0), usado como profesor, ejecutado sobre unas 3200 paginas cortadas en aproximadamente 8400 fragmentos. Se entrenaron 60 epocas a 448 px en una unica GPU T4. No se detalla en la informacion disponible la composicion exacta del dataset mas alla de esa procedencia, ni si hubo aumentos de datos, funciones de perdida especificas o ajuste fino adicional.

## Capacidades

- Deteccion de globos de dialogo en paginas de comic.
- Deteccion y clasificacion de rotulacion en dos categorias: dentro de globo (text_bubble) y fuera de globo (text_free).
- Localizacion con coordenadas de caja en pixeles de entrada, mas objectness y puntuaciones por clase.
- Inferencia en dispositivo de bajos recursos gracias a la cuantizacion int8 y al tamano reducido.
- No realiza OCR, traduccion, generacion de texto ni razonamiento; es exclusivamente un detector de regiones.
- No soporta tool calling, agentes ni capacidades multilingues en sentido linguistico.

## Casos de uso

- Traduccion de comics en movil: el detector identifica globos y rotulacion en cada fragmento de pagina para que el OCR y el motor de traduccion actuen solo sobre las regiones correctas, con latencia de unos 55 ms por pieza en hardware de gama media.
- Preprocesado de pipelines de escaneo y limpieza: separar texto de ilustracion permite aplicar inpainting o borrado selectivo del texto original antes de re-componer la version traducida.
- Segmentacion de paginas para catalogacion: clasificar que rotulacion esta dentro o fuera de globo ayuda a etiquetar automaticamente paginas de archivo y a construir indices de contenido.
- Herramientas de asistencia a traductores de comic: resaltar sobre la pagina las regiones detectadas para que el traductor humano revise y corrija, reduciendo el trabajo manual de localizacion.
- Filtrado previo en sistemas de OCR masivos: descartar fragmentos sin texto o aislar solo las regiones con rotulacion antes de invocar un OCR mas costoso, ahorrando computo.
- Deteccion en tiempo real sobre capturas de pantalla o camara: al ser un modelo de 5,6 MB, puede integrarse en apps de lectura que detecten globos al vuelo y ofrezcan traduccion bajo demanda.
- Control de calidad de digitalizaciones: verificar que una pagina escaneada conserva globos y rotulacion detectables, como senal de que la digitalizacion no ha perdido informacion.

## Benchmarks y rendimiento

Resultados sobre 33 paginas reservadas, evaluadas a nivel de pagina completa tras la fusion de fragmentos de Ascon, comparando con las cajas del profesor puntuadas a 0,5 o mas y con una puntuacion minima de 0,4:

| Metrica | Encontrado | Precision |
|---|---|---|
| Cualquier rotulacion | 95,4% | 88,7% |
| Globos | 93,2% | 81,2% |

Rendimiento de inferencia: aproximadamente 55 ms por fragmento en un MediaTek MT6877 con 2 hilos de CPU, frente a unos 375 ms del archivo int8 del modelo profesor.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo pesa 5,6 MB en int8 y cabe holgadamente en cualquier GPU moderna, pero esta disenado para CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier modelo consumer sirve, aunque no aporta ventaja frente al despliegue en CPU para este tamano.
- Cabe en GPU consumer: si, en todas; tambien en moviles y dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y por extension cualquier runtime compatible con ONNX. No se indica soporte especifico de vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector de vision.
- Latencia y throughput: unos 55 ms por fragmento de 448x448 en MediaTek MT6877 con 2 hilos; el throughput depende del numero de hilos y del hardware, no disponible para otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Clases | Licencia | Notas |
|---|---|---|---|---|---|
| drmzero/ascon-bubble | YOLOX-tiny int8 ONNX | 5,6 MB | 3 (bubble, text_bubble, text_free) | Apache-2.0 | Destilado del profesor; 55 ms por pieza en movil |
| ogkalu/comic-text-and-bubble-detector | Detector de comic (profesor) | no disponible | globos y texto | Apache-2.0 | Mayor latencia (unos 375 ms en int8); usado como fuente de etiquetas |
| YOLOX-tiny (COCO) | YOLOX-tiny | no disponible | 80 clases COCO | Apache-2.0 | Base de partida; no especializado en comics |

## Limitaciones y advertencias

- El modelo solo detecta regiones; no reconoce ni traduce el contenido del texto. Cualquier funcionalidad de traduccion requiere etapas adicionales de OCR y traduccion.
- La evaluacion se hizo sobre 33 paginas reservadas y comparando contra las cajas del profesor, no contra anotacion humana independiente; la precision real frente a ground truth humano puede diferir.
- La precision en globos (81,2%) es inferior a la de rotulacion en general (88,7%), por lo que pueden aparecer falsos positivos en paginas con ilustraciones complejas.
- Depende de la calidad de la digitalizacion: paginas con bajo contraste, ruido o rotulacion muy estilizada pueden degradar la deteccion.
- No hay informacion sobre sesgos por estilo artistico, idioma del texto ni tipo de comic (manga, europeo, webtoon); el rendimiento puede variar entre ellos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo profesor y de los datos de origen si se redistribuye.
- El repo figura con 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion externa.
- El modelo se publico con fecha de creacion 2026-11-28, dato que conviene contrastar con la fuente original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drmzero/ascon-bubble
- Modelo profesor: https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- Repositorio de YOLOX (referencia de arquitectura): no disponible en la informacion proporcionada
- Paper de YOLOX: no disponible en la informacion proporcionada
- Demo o blog de Ascon: no disponible en la informacion proporcionada
