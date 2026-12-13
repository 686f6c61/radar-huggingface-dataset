# atonlee/Qoamo-OCR

## Resumen

Qoamo-OCR es un sistema OCR ligero publicado por el desarrollador independiente atonlee, orientado a documentos que combinan coreano, chino (simplificado y tradicional), japones e ingles. No es un modelo unico, sino un pipeline de dos redes ONNX: un detector de lineas de texto (3,0 M de parametros, 12,2 MB) que ademas corrige la orientacion de la pagina y establece el orden de lectura, y un reconocedor de lineas (6,7 M de parametros, 26,7 MB) que transcribe cada recorte. En total, 9,7 M de parametros y 39 MB de pesos.

El modelo deriva de los checkpoints PaddlePaddle/PP-OCRv6_small_det y PaddlePaddle/PP-OCRv6_small_rec, sobre los que el autor ha construido un reconocedor multilingue CJK sin necesidad de seleccionar idioma en tiempo de inferencia. Su propuesta de valor es la relacion entre precision y coste: segun la model card, supera a PP-OCRv6 small, PP-OCRv5 Korean, OCRia-nano e Indra 1.2.0 en un benchmark de 800 paginas de cinco idiomas, manteniendo un consumo apto para CPU.

Es relevante ahora porque la mayoria de los OCR de alta precision para CJK exigen GPU o modelos de vision-lenguaje de gran tamano, mientras que este sistema funciona con onnxruntime en CPU (0,86 paginas/s con 4 nucleos) y se distribuye con licencia Apache-2.0, lo que facilita su integracion en pipelines de digitalizacion de documentos sin dependencias de infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos modelos ONNX: detector de lineas (deteccion, orientacion y orden de lectura) y reconocedor de lineas |
| Parametros totales | 9,7 M (3,0 M detector + 6,7 M reconocedor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa imagenes de pagina completa, no secuencias de texto) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Coreano, chino simplificado, chino tradicional, japones e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (Qoamo_det.onnx, Qoamo_rec.onnx) |

## Arquitectura y entrenamiento

El sistema sigue el esquema clasico de deteccion y reconocimiento en cascada. El detector recibe la imagen de la pagina, localiza las lineas de texto, estima la orientacion (gira paginas inclinadas o invertidas) y ordena las lineas segun el orden de lectura; el reconocedor procesa cada linea recortada y devuelve su transcripcion. Ambos modelos son variantes "small" de la familia PP-OCRv6 de PaddlePaddle, reentrenadas o adaptadas por el autor para cubrir de forma conjunta los cinco idiomas declarados sin ajuste de idioma en inferencia.

No se detalla en la informacion disponible el volumen de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o destilacion. La model card atribuye el uso de datos a The Open AI Dataset Project (AI-Hub, Corea del Sur): OCR publico, OCR multilingue y generacion de documentos de oficina. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal; la aportacion tecnica principal es la integracion de deteccion, orientacion, orden de lectura y reconocimiento multilingue en dos redes de muy bajo coste computacional.

## Capacidades

- Deteccion de lineas de texto en imagenes de documentos digitales y fotografias de paginas.
- Correccion de orientacion de pagina (paginas giradas o invertidas) antes de la deteccion.
- Ordenacion de las lineas detectadas segun el orden de lectura.
- Reconocimiento de texto en coreano, chino simplificado, chino tradicional, japones e ingles dentro de la misma pagina, sin configuracion de idioma.
- Procesamiento de documentos mixtos multilingue en una sola pasada.
- Inferencia en CPU mediante onnxruntime, con dependencias minimas (opencv-python-headless, numpy, pyclipper).
- No soporta tool calling ni function calling: es un modelo de imagen a texto, no un modelo de lenguaje conversacional.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.
- No genera tablas: la model card indica explicitamente que no produce salida de tablas.

## Casos de uso

- Digitalizacion de archivos administrativos coreanos: el modelo transcribe documentos escaneados con mezcla de hangul, hanja y terminos en ingles, y su detector corrige paginas mal orientadas, frecuentes en escaneos masivos de papel.
- Procesamiento de expedientes japoneses y chinos en una misma organizacion: al no requerir seleccion de idioma, un unico pipeline puede procesar lotes heterogeneos de documentos sin enrutamiento previo por idioma.
- Extraccion de texto de fotografias de documentos con movil: el benchmark incluye 600 paginas fotografiadas y el modelo obtiene 72,1 de puntuacion de texto en esa categoria, por lo que es adecuado para aplicaciones de captura movil de facturas o formularios.
- Indexacion y busqueda full-text de repositorios documentales: la salida en orden de lectura permite reconstruir el texto de cada pagina para alimentar motores de busqueda o sistemas RAG sin necesidad de GPU.
- Preprocesado OCR en entornos con recursos limitados: con 39 MB de pesos y ejecucion en CPU, puede desplegarse en servidores sin GPU, contenedores pequenos o dispositivos edge para tareas de digitalizacion continua.
- Normalizacion de lotes de escaneos con orientacion variable: el detector endereza paginas giradas o invertidas antes del reconocimiento, lo que reduce los fallos en digitalizaciones realizadas con alimentadores automaticos.
- Extraccion de lineas de texto para anotacion o revision humana: la salida estructurada por lineas facilita la correccion manual en flujos de control de calidad.

## Benchmarks y rendimiento

Evaluacion sobre 800 paginas de cinco idiomas de MDPBench (200 digitales, 600 fotografiadas). Puntuacion de texto del scorer oficial: 100 × (1 − distancia de edicion); mayor es mejor.

| Modelo | Global | Digital | Foto | Coreano | Japones | Ingles | Chino simpl. | Chino trad. | Velocidad (pag/s, 4 nucleos CPU) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qoamo-OCR | 74,7 | 82,4 | 72,1 | 87,1 | 64,0 | 81,4 | 71,6 | 69,3 | 0,86 |
| PP-OCRv6 small | 54,9¹ | 60,5¹ | 53,1¹ | - | 52,8 | 51,1 | 59,0 | 56,8 | 0,14 |
| PP-OCRv5 Korean | 54,1² | 59,5² | 52,4² | 57,7 | - | 50,4 | - | - | 0,08 |
| OCRia-nano 1.0 | 43,2 | 63,5 | 36,5 | 44,3 | 37,2 | 59,4 | 36,5 | 39,1 | 2,11 |
| OCRia-nano 1.5 | 47,3 | 69,5 | 39,9 | 38,9 | 43,1 | 63,1 | 45,2 | 46,6 | 1,13 |
| Indra 1.2.0 | 43,3 | 75,3 | 32,6 | 47,0 | 31,1 | 61,0 | 40,9 | 37,1 | 0,67 |

¹ Sobre las 623 paginas no coreanas; en ese subconjunto Qoamo-OCR obtiene 71,5 / 79,3 / 68,9 (global / digital / foto).
² Sobre las 312 paginas coreanas e inglesas; en ese subconjunto Qoamo-OCR obtiene 84,3 / 92,6 / 81,6.

Puntuacion global oficial (combina texto y tablas, formulas excluidas). Qoamo-OCR no genera tablas, por lo que su puntuacion de tabla es 0 en paginas con tablas.

| Modelo | Global | Digital | Foto |
|---|---:|---:|---:|
| Qoamo-OCR | 62,8 | 69,1 | 60,8 |
| PP-OCRv6 small | 45,6³ | 49,8³ | 44,3³ |
| PP-OCRv5 Korean | 45,0⁴ | 49,8⁴ | 43,5⁴ |
| OCRia-nano 1.0 | 39,0 | 58,5 | 32,5 |
| OCRia-nano 1.5 | 43,1 | 65,3 | 35,7 |
| Indra 1.2.0 | 41,1 | 71,1 | 31,1 |

³ Sobre las 640 paginas no coreanas; Qoamo-OCR obtiene 59,0 / 65,1 / 57,0 en ese subconjunto.
⁴ Sobre las 320 paginas coreanas e inglesas; Qoamo-OCR obtiene 71,2 / 78,3 / 68,8 en ese subconjunto.

## Requisitos de hardware

- VRAM: no requiere GPU; el pipeline esta disenado para onnxruntime en CPU.
- Memoria RAM: no documentada; con 39 MB de pesos, el consumo dominante es el de las imagenes de pagina y las dependencias de OpenCV.
- GPU recomendadas: no aplica; el autor no documenta aceleracion por GPU.
- GPU de consumo: irrelevante para el caso de uso previsto; el modelo cabe holgadamente en cualquier equipo, incluidos portatiles modestos.
- Despliegue: onnxruntime (CPU) con opencv-python-headless 4.10.0.84, numpy, pyclipper y huggingface_hub; el autor proporciona el script qoamo_ocr.py con la clase QoamoOCR.
- Latencia y throughput: 0,86 paginas/s con 4 nucleos de CPU en el benchmark del autor; OCRia-nano 1.0 alcanza 2,11 paginas/s y PP-OCRv6 small 0,14 paginas/s en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Puntuacion de texto (global) | Velocidad (pag/s, 4 nucleos CPU) | Licencia | Salida de tablas |
|---|---|---:|---:|---:|---|---|
| Qoamo-OCR | 9,7 M / 39 MB | ko, zh, ja, en | 74,7 | 0,86 | Apache-2.0 | No |
| PP-OCRv6 small | No disponible el total; derivado de PP-OCRv6 small | Multilingue (sin coreano en el benchmark) | 54,9¹ | 0,14 | No disponible en la informacion | No disponible |
| PP-OCRv5 Korean | No disponible | Coreano e ingles | 54,1² | 0,08 | No disponible en la informacion | No disponible |
| OCRia-nano 1.0 | No disponible | ko, zh, ja, en | 43,2 | 2,11 | No disponible en la informacion | No disponible |
| Indra 1.2.0 | No disponible | ko, zh, ja, en | 43,3 | 0,67 | No disponible en la informacion | No disponible |

Qoamo-OCR lidera en precision de texto en el benchmark del autor, con una ventaja de casi 20 puntos sobre PP-OCRv6 small y de mas de 27 sobre Indra 1.2.0, a costa de ser mas lento que OCRia-nano 1.0 (0,86 frente a 2,11 paginas/s). En la puntuacion global oficial, Indra 1.2.0 supera a Qoamo-OCR en paginas digitales (71,1 frente a 69,1), probablemente por su capacidad de tablas, mientras que Qoamo-OCR domina en paginas fotografiadas (60,8 frente a 31,1).

## Limitaciones y advertencias

- No genera tablas: la puntuacion de tabla es 0 en paginas con tablas, lo que penaliza la puntuacion global oficial (62,8 frente a 69,1 en digital).
- El rendimiento en japones es el mas bajo de los idiomas evaluados (64,0), seguido del chino tradicional (69,3); el coreano es el idioma mejor cubierto (87,1).
- Solo cubre cinco idiomas; no hay soporte documentado para arabe, cirilico, hindi ni lenguas europeas distintas del ingles.
- No se documentan sesgos especificos, pero al entrenar con datos de AI-Hub (Corea del Sur) el rendimiento puede estar sesgado hacia dominios y estilos documentales coreanos.
- Riesgo de alucinacion en el reconocimiento: como todo OCR, puede producir sustituciones o inserciones en texto de baja calidad, especialmente en fotografias con ruido; la puntuacion en foto (72,1) es inferior a la de documentos digitales (82,4).
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier tarea posterior requiere un LLM separado.
- La licencia Apache-2.0 permite uso comercial, pero la model card no detalla restricciones derivadas de los datos de AI-Hub; conviene verificar las condiciones de esos datasets para usos comerciales.
- El repositorio tiene 74 descargas y 0 likes en el momento de la consulta, y el modelo se creo el 10 de diciembre de 2026; la validacion externa es practicamente inexistente.
- La velocidad en CPU (0,86 paginas/s) puede ser insuficiente para volumenes altos; no se documenta aceleracion por GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atonlee/Qoamo-OCR
- MDPBench (benchmark utilizado): https://github.com/Yuliang-Liu/MultimodalOCR/tree/main/MDPBench
- Modelo base detector: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det
- Modelo base reconocedor: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- AI-Hub, datos OCR publicos: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71299
- AI-Hub, datos OCR multilingues: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71730
- AI-Hub, datos de generacion de documentos de oficina: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71811
