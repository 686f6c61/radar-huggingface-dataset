# ENC-PSL/stemma2graph-compact

## Resumen

stemma2graph-compact es una cadena de tres modelos ONNX de pequeno tamano (22 MB y 6,5 millones de parametros en total) desarrollada por ENC-PSL para convertir una imagen de un *stemma codicum* impreso en un grafo dirigido editable en formato DOT, siguiendo las convenciones del proyecto Open Stemmata. Un *stemma codicum* es el arbol genealogico que la critica textual reconstruye para representar las relaciones de dependencia entre los testimonios (manuscritos, ediciones) de una obra; hasta ahora su transcripcion a formato digital se hacia a mano.

El sistema encadena un detector de objetos (YOLO26n), un reconocedor de texto (CRNN con CTC) y una red de relaciones (MobileNetV4 mas un transformer) que puntua cada par de nodos como arista o no, solida o discontinua, y con su direccion. Un decodificador determinista posterior filtra el ruido, conserva el mejor arbol y anade las contaminaciones. Todo el pipeline esta pensado para ejecutarse en el navegador sobre CPU mediante onnxruntime-web, lo que elimina la necesidad de infraestructura de servidor.

El modelo se publica como *research preview* (v0.2.0, 7 de diciembre de 2026) y esta orientado a filologia y humanidades digitales. Su relevancia actual es acotada: solo el 12 % de las figuras del conjunto de test se convierten sin error (23 % si se toleran siglas mal leidas), por lo que su utilidad real es generar un primer borrador que el investigador revisa y corrige, no sustituir la transcripcion manual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cadena de tres modelos: detector YOLO26n, reconocedor CRNN con CTC y red de relaciones MobileNetV4 + transformer, mas decodificador determinista |
| Parametros totales | 6,5 M en total (los tres modelos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | No disponible (reconoce siglas latinas y griegas presentes en los stemmata; la model card no declara idiomas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, opset 17, FP32 (22 MB en total) |

## Arquitectura y entrenamiento

La cadena tiene cuatro etapas. Primero, `detector.onnx` (YOLO26n) redimensiona la imagen a 960 px en su lado largo con relleno gris hasta un multiplo de 32 y localiza dos tipos de nodos: siglas escritas y uniones sin nombre (puntos donde se cruzan lineas sin sigla, habituales en stemmata diagonales y dendrogramas). Segundo, `ocr_ctc.onnx` lee cada sigla; es el unico modelo entrenado desde cero. Tercero, `relnet.onnx` (MobileNetV4-conv-small mas un transformer) puntua cada par de nodos y decide si hay arista, si es solida o discontinua y en que direccion. Cuarto, un decodificador determinista descarta el texto que no corresponde a un nodo, conserva el mejor arbol y anade las contaminaciones, emitiendo JSON y despues DOT.

Los pesos de partida son Ultralytics YOLO26n preentrenado en COCO para el detector y timm MobileNetV4-conv-small preentrenado en ImageNet para la red de relaciones. El entrenamiento se hizo exclusivamente con figuras sinteticas del dataset `lterriel/stemma2graph-synthetic` v1.0.0, no con figuras reales. La model card no indica el numero de tokens ni de ejemplos de entrenamiento, ni si hubo RLHF o DPO (no procede en un modelo de vision de este tipo).

## Capacidades

- Extraccion de la estructura de un stemma codicum a partir de una imagen recortada de la figura (PNG o JPEG).
- Deteccion de siglas escritas y de uniones sin nombre.
- Reconocimiento optico de caracteres sobre las siglas mediante CRNN con CTC.
- Clasificacion de relaciones entre nodos: arista presente o ausente, solida o discontinua, y direccion.
- Generacion de un grafo dirigido en formato DOT (`.gv`) conforme a las convenciones de Open Stemmata, previa salida intermedia en JSON.
- Ejecucion integra en el navegador sobre CPU con onnxruntime-web, sin backend.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de un modelo de lenguaje.

## Casos de uso

- Digitalizacion de fondos filologicos: un departamento de filologia clasica o romanica puede procesar lotes de figuras escaneadas de ediciones criticas y obtener borradores DOT que despues revisa un especialista, reduciendo el trabajo de transcripcion manual.
- Edicion critica asistida: el investigador parte del grafo generado, corrige siglas mal leidas y aristas erroneas, y lo integra en su aparato critico digital sin teclear la estructura desde cero.
- Enriquecimiento de bases de datos como Open Stemmata: el pipeline sirve para prellenar entradas a partir de imagenes de articulos y monografias, con revision humana obligatoria dado el bajo porcentaje de conversiones limpias.
- Herramienta docente: en asignaturas de critica textual, el estudiante sube una figura y compara el grafo generado con el correcto para entender la estructura de la tradicion.
- Despliegue ligero en web: al ejecutarse en el navegador con onnxruntime-web y solo 22 MB de pesos, puede integrarse en un Space de Hugging Face o en una pagina estatica sin coste de GPU ni servidor de inferencia.
- Preprocesado para pipelines de humanidades digitales: la salida JSON intermedia puede alimentar herramientas de analisis de tradiciones textuales, visualizacion con Graphviz o comparacion automatica de stemmata.
- Prototipado de investigacion: como *research preview*, sirve para medir la viabilidad de la extraccion automatica de grafos en corpus concretos antes de invertir en anotacion manual o en un modelo mayor.

## Benchmarks y rendimiento

La model card reporta una unica metrica de evaluacion sobre el conjunto de test retenido: el 12 % de las figuras se convierten sin error, y el 23 % si se toleran siglas mal leidas. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar de vision (mAP, CER), por lo que no se ofrece tabla comparativa de rendimiento.

| Metrica | Resultado |
|---|---|
| Figuras convertidas sin error (test retenido) | 12 % |
| Figuras convertidas sin error tolerando siglas mal leidas | 23 % |

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia esta disenada para CPU. Los 22 MB de pesos FP32 caben en memoria RAM de cualquier equipo.
- GPU recomendadas: ninguna necesaria. El pipeline se ejecuta en CPU mediante onnxruntime-web.
- Cabe en cualquier equipo consumer: el requisito practico es un navegador con soporte de onnxruntime-web y memoria suficiente para procesar imagenes de hasta 960 px de lado largo.
- Opciones de despliegue: onnxruntime-web en navegador (via prevista), onnxruntime en Python o C++ para ejecucion local, y el Space de Hugging Face `lterriel/stemma2graph` como demo alojada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de extraccion de stemmata a grafo. La comparativa se limita a contrastar el enfoque con alternativas genericas de digitalizacion de diagramas, sin datos de rendimiento publicados para ninguna de ellas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stemma2graph-compact | 6,5 M | No aplica | 12 % sin error (23 % tolerando siglas) | AGPL-3.0 | Hugging Face, ONNX |
| Herramientas OCR genericas | No disponible | No disponible | No disponible | Variable | Amplia |
| Transcripcion manual | No aplica | No aplica | Referencia humana | No aplica | No aplica |

## Limitaciones y advertencias

- Estado de investigacion: es un *research preview*; el 88 % de las figuras del test no se convierten sin error, por lo que la salida requiere revision humana obligatoria.
- Entrenado solo con figuras sinteticas: la brecha con figuras reales impresas explica en parte el bajo porcentaje de exito; puede fallar con tipografias, ruido de escaneo o convenciones graficas no representadas en el dataset sintetico.
- Riesgo de siglas mal leidas: el reconocedor CTC puede confundir caracteres, y el 23 % de exito tolerando errores indica que la confusion de siglas es una fuente relevante de fallo.
- Sesgos conocidos: no se documentan sesgos especificos, pero el sesgo de dominio hacia el dataset sintetico y hacia las convenciones de Open Stemmata es evidente.
- Limitaciones de idioma: la model card no declara idiomas soportados; el reconocimiento se limita a las siglas presentes en el entrenamiento sintetico.
- Licencia AGPL-3.0: el uso comercial o la integracion en servicios en red obliga a liberar el codigo derivado bajo la misma licencia; conviene revisar las implicaciones antes de desplegarlo en produccion.
- Dependencia de la calidad del recorte: la entrada debe ser una figura recortada de la pagina; imagenes con varias figuras o con texto circundante pueden degradar el resultado.
- Trazabilidad del codigo: la model card indica que el enlace al codigo de entrenamiento, evaluacion y `stemmaconvert` esta pendiente ("link to come"), lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ENC-PSL/stemma2graph-compact
- Space de demostracion: https://huggingface.co/spaces/lterriel/stemma2graph
- Dataset sintetico de entrenamiento: https://huggingface.co/datasets/lterriel/stemma2graph-synthetic
- Directrices de Open Stemmata: https://openstemmata.github.io/guidelines.html
- Base de datos de Open Stemmata: https://github.com/OpenStemmata/database
- Documentacion de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
