# foliokestrel/folio-newspaper-line-detector

## Resumen

Folio Newspaper Line Detector es un modelo de deteccion de objetos especializado en localizar lineas de texto horizontales en paginas de periodicos historicos escaneados. Lo desarrolla el autor independiente foliokestrel y resuelve un problema concreto del pipeline de digitalizacion: separar el contenido textual de ilustraciones, publicidad y elementos decorativos antes de pasar la pagina a un motor OCR. A diferencia de los enfoques de segmentacion de pagina genericos, el modelo devuelve rectangulos en las coordenadas originales de la imagen y puede generar PAGE XML listo para correccion ortotipografica.

Tecnicamente es un detector ONNX muy ligero: 507.875 parametros y 2,03 MB de pesos, pensado para ejecutarse en CPU sin GPU. Trabaja sobre TIFF, PNG o JPEG y ofrece dos anchos de trabajo (1.536 y 3.072 pixeles) mas un modo automatico que estima el tamano de impresion de cada pagina. Su relevancia actual esta en que cubre un nicho poco atendido —prensa historica en fraktur y otras escrituras europeas— con un coste computacional minimo y una licencia permisiva (CC BY 4.0).

El modelo se publica con un lector OCR complementario del mismo autor (folio-newspaper-fraktur) y con evaluaciones detalladas sobre paneles de Austria, Francia y Finlandia, lo que permite estimar su comportamiento antes de desplegarlo en una coleccion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos tipo CNN (no se especifica el backbone en la model card) |
| Parametros totales | 507.875 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos ONNX de 2,03 MB en el repositorio |
| Idiomas soportados | no disponible como lista; evaluado sobre prensa en aleman (fraktur), frances, finlandes y sueco |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (model.onnx); el repositorio tambien incluye safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de clasificarlo como detector de objetos para analisis de layout documental. Por el numero de parametros (medio millon) y el tamano de los pesos ONNX (2,03 MB) se trata de una red convolucional compacta, optimizada para inferencia en CPU. El modelo opera a una anchura de trabajo configurable: 1.536 pixeles por defecto, 3.072 para letra pequena, o `auto` para estimar la altura tipica de los componentes de tinta y elegir entre ambas.

Los datos de entrenamiento no se describen en detalle. La evaluacion indica que las paginas austriacas de validacion estan separadas del entrenamiento por checksum de la imagen fuente, aunque doce de las trece pertenecen a numeros de periodico representados en el conjunto de entrenamiento. Los paneles de Francia y Finlandia proceden de bibliotecas nacionales distintas dentro de los proyectos NewsEye / READ. No se documentan el numero de tokens, la composicion del dataset ni si hubo etapas de refinamiento tipo RLHF, algo esperable en un modelo de vision.

## Capacidades

- Deteccion de lineas de texto horizontales en paginas de periodico escaneadas, devolviendo rectangulos `[left, top, right, bottom]` en coordenadas de la imagen original.
- Generacion de PAGE XML con identificadores de linea y poligonos dentro de una unica region de pagina, apto para correccion y para alimentar un OCR.
- Seleccion automatica de anchura de trabajo segun el tamano de impresion estimado a partir de los componentes de tinta.
- Ejecucion offline en CPU una vez descargados los pesos, sin dependencia de GPU.
- Integracion con el lector OCR folio-newspaper-fraktur para producir transcripciones por linea.
- No resuelve fronteras de articulo ni orden de lectura en columnas adyacentes.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Digitalizacion masiva de hemeroteca: procesar lotes de escaneos TIFF en CPU y obtener cajas de linea en coordenadas originales para alimentar un OCR por linea, con un coste de infraestructura minimo.
- Correccion ortotipografica con PAGE XML: generar el XML de deteccion y abrirlo en herramientas de transcripcion para que revisores humanos validen linea a linea.
- Pipeline OCR especializado en fraktur: combinar el detector con el lector folio-newspaper-fraktur para transcribir prensa alemana historica, donde Tesseract en modo automatico rinde peor (F1 71,40% frente a 83,78% del detector en el panel austriaco).
- Colecciones heterogeneas con `--width auto`: cuando el tamano de impresion varia entre escaneos, el modo automatico elige 1.536 o 3.072 pixeles por pagina; en 118 escaneos franceses alcanzo 74,48% de F1 frente a 58,90% y 70,35% de las anchuras fijas.
- Recuperacion de letra pequena: usar `--width 3072` en paginas con tipografia densa; en ocho paginas francesas detecto 5.298 de 5.481 lineas de referencia frente a 3.557 con la anchura por defecto.
- Mejora de la transcripcion en regiones multilinea: en 156 regiones de periodicos suecos, el ancho mayor redujo el error de caracter del 20,65% al 6,72% con el mismo reconocedor sueco.
- Indexacion y busqueda sobre prensa historica: obtener recuentos de linea y coordenadas para segmentar paginas antes de un pipeline de extraccion de texto y metadatos.

## Benchmarks y rendimiento

Resultados de deteccion a anchura por defecto (1.536 px), con coincidencia a IoU >= 50%:

| Panel de validacion | Paginas | Lineas de referencia | Precision Folio | Recall Folio | F1 Folio | F1 Tesseract |
|---|---:|---:|---:|---:|---:|---:|
| Austria | 13 | 4.810 | 83,21% | 84,37% | 83,78% | 71,40% |
| Francia | 8 | 5.481 | 56,38% | 64,90% | 60,34% | 80,62% |
| Finlandia, finlandes | 8 | 2.631 | 86,87% | 94,03% | 90,31% | 89,47% |
| Finlandia, sueco | 5 | 1.364 | 65,83% | 85,04% | 74,22% | 62,16% |

Resultados con anchura automatica:

| Panel | Paginas | Lineas de referencia | Recall | Precision | F1 |
|---|---:|---:|---:|---:|---:|
| Francia (auto) | 118 | 62.994 | 90,23% | 63,42% | 74,48% |

Rendimiento por longitud de linea en el panel austriaco:

| Longitud de linea | Folio (aciertos / total) | Tesseract (aciertos / total) |
|---|---:|---:|
| 1 a 8 caracteres | 595 / 1.235 | 36 / 1.235 |
| 40 o mas caracteres | 2.642 / 2.662 | 2.600 / 2.662 |

## Requisitos de hardware

- Inferencia en CPU exclusivamente; no requiere GPU ni VRAM dedicada.
- Pesos ONNX de 2,03 MB, lo que permite ejecucion en portatiles y entornos con recursos limitados.
- Python 3.10 o superior; dependencias en `requirements.txt` del repositorio.
- Despliegue mediante el script `detect_lines.py` o reutilizando una instancia de `LineDetector` sobre imagenes PIL.
- El ancho de 3.072 px tarda aproximadamente el triple que el de 1.536 px en el benchmark de deteccion en CPU.
- No se documentan cifras de latencia absoluta ni throughput mas alla de esa relacion de tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio Newspaper Line Detector | Detector de lineas CNN + ONNX | 507.875 | Deteccion de lineas en prensa historica | CC BY 4.0 | Hugging Face |
| Tesseract (segmentacion automatica) | Motor OCR con layout integrado | no disponible | Segmentacion de pagina + OCR | Apache 2.0 | Codigo abierto |
| folio-newspaper-fraktur | Lector OCR del mismo autor | no disponible | Transcripcion de lineas en fraktur | no disponible | Hugging Face |

La comparacion directa con Tesseract en modo de segmentacion automatica es la mas util: el detector supera a Tesseract en los paneles de Austria y Finlandia sueco, y queda por debajo en Francia y en Finlandia finlandes. No se dispone de datos sobre otros detectores de layout documental en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento desigual segun la coleccion: F1 de 60,34% en el panel frances frente a 90,31% en el finlandes; conviene validar sobre una muestra propia antes de desplegar.
- Dificultad con entradas cortas: solo detecto 595 de 1.235 lineas de una a ocho caracteres en el panel austriaco.
- Algunas cajas caen sobre ilustraciones o fragmentos en el borde del escaneo, segun los ejemplos de la model card.
- No resuelve fronteras de articulo ni orden de lectura en columnas adyacentes; esa logica debe implementarse aparte.
- El ancho mayor (3.072 px) puede reducir precision y recall en algunos paneles, como ocurrio en los dos paneles de la biblioteca finlandesa.
- No se documentan sesgos, tasas de alucinacion (no aplica a un detector) ni limitaciones idiomaticas formales; los idiomas evaluados son aleman, frances, finlandes y sueco.
- La licencia CC BY 4.0 permite uso comercial con atribucion; conviene revisar `NOTICE.md` para los derechos de las imagenes de ejemplo.
- No se especifican la arquitectura exacta, el dataset de entrenamiento ni el proceso de anotacion, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-newspaper-line-detector
- Lector OCR complementario: https://huggingface.co/foliokestrel/folio-newspaper-fraktur
- Evaluacion de anchura automatica: evaluation/automatic-width/README.md (en el repositorio)
- Evaluacion de anchura de trabajo: evaluation/working-width/README.md (en el repositorio)
- Comandos de reproduccion y registros de origen: evaluation/README.md (en el repositorio)
- Resultados austriacos por pagina y linea: evaluation/validation/pages.jsonl (en el repositorio)
- Comprobacion del flujo de trabajo: evaluation/page-workflow.json (en el repositorio)
- Aviso de derechos: NOTICE.md (en el repositorio)
