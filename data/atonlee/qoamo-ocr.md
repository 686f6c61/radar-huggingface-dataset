# atonlee/Qoamo-OCR

## Resumen

Qoamo-OCR es un sistema OCR ligero publicado por el desarrollador atonlee en Hugging Face, especializado en documentos que combinan coreano, chino (simplificado y tradicional), japones e ingles. No es un modelo unico, sino un pipeline de dos redes neuronales en formato ONNX: un detector de lineas de texto (3,0 M de parametros, 12,2 MB) que ademas corrige la orientacion de la pagina y establece el orden de lectura, y un reconocedor de lineas (6,7 M de parametros, 26,7 MB). En total, 9,7 M de parametros y 39 MB de pesos.

El modelo parte de los checkpoints PP-OCRv6_small_det y PP-OCRv6_small_rec de PaddlePaddle, sobre los que se ha hecho fine-tuning. Su propuesta de valor es cubrir el hueco de los OCR pequenos para textos CJK: segun la evaluacion del autor sobre 800 paginas de MDPBench, supera a PP-OCRv6 small, PP-OCRv5 Korean, OCRia-nano 1.0/1.5 e Indra 1.2.0 en puntuacion de texto, con 74,7 puntos globales frente a 54,9 del siguiente clasico.

Es relevante para despliegues en produccion con recursos limitados (CPU, edge, contenedores pequenos) que necesiten procesar documentos multilingues sin depender de modelos vision-language de gran tamano. Su licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas: detector de lineas (con orientacion y orden de lectura) + reconocedor de lineas, exportados a ONNX |
| Parametros totales | 9,7 M (3,0 M detector + 6,7 M reconocedor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa imagenes de pagina completa, no secuencias de texto) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Coreano, chino simplificado, chino tradicional, japones, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`Qoamo_det.onnx`, `Qoamo_rec.onnx`) |
| Tamano en disco | 39 MB (12,2 MB detector + 26,7 MB reconocedor) |
| Modelos base | PaddlePaddle/PP-OCRv6_small_det y PaddlePaddle/PP-OCRv6_small_rec (fine-tune) |
| Entrada / salida | Imagen de pagina a texto por lineas, en orden de lectura |
| Runtime | onnxruntime (CPU o GPU), con opencv-python-headless, numpy y pyclipper |

## Arquitectura y entrenamiento

La arquitectura es un pipeline clasico de OCR en dos fases. El detector localiza las lineas de texto en la imagen de la pagina, estima la orientacion (girando paginas inclinadas o boca abajo) y ordena las lineas en orden de lectura. El reconocedor procesa cada recorte de linea y devuelve su transcripcion. Ambos componentes derivan de los modelos pequenos de la familia PP-OCRv6 de PaddlePaddle, afinados para el dominio documental multilingue CJK.

No se detalla en la informacion disponible el volumen de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un OCR puro). Si se indica el origen de los datos: el autor atribuye el uso de tres conjuntos del Open AI Dataset Project de AI-Hub (Corea del Sur): datos OCR publicos, datos OCR multilingues y datos de generacion de documentos de oficina. La innovacion principal es la integracion en un solo reconocedor de cinco lenguas sin necesidad de configurar el idioma, junto con la correccion de orientacion y el orden de lectura dentro del propio detector.

## Capacidades

- Deteccion de lineas de texto en imagenes de documentos (digitales y fotografias).
- Reconocimiento de texto en coreano, chino simplificado, chino tradicional, japones e ingles, con mezcla de idiomas en la misma pagina y sin selector de idioma.
- Correccion automatica de orientacion de pagina (paginas giradas o boca abajo).
- Ordenacion de las lineas en orden de lectura.
- Salida estructurada por lineas (lista de objetos con el texto reconocido).
- Ejecucion en CPU mediante ONNX Runtime, con 0,86 paginas por segundo en 4 nucleos de CPU segun el autor.
- No soporta tablas: el autor indica explicitamente que el modelo no genera salida de tablas, lo que penaliza su puntuacion oficial en paginas con tablas.
- No se documentan capacidades de tool calling, agentes, vision general (mas alla de OCR) ni modo de razonamiento.

## Casos de uso

- Digitalizacion de archivos administrativos multilingues: el pipeline detecta lineas, corrige orientacion y devuelve el texto en orden de lectura, adecuado para lotes de documentos escaneados con mezcla de coreano, japones, chino e ingles.
- Extraccion de texto en aplicaciones moviles o edge: con 39 MB en ONNX y 0,86 paginas/s en 4 nucleos de CPU, cabe en dispositivos sin GPU y permite OCR local sin enviar documentos a la nube.
- Procesamiento de documentos fotografiados: la puntuacion en paginas fotografiadas (72,1 en texto) supera a la de los OCR pequenos comparados, por lo que es util para capturas con movil en lugar de escaneos limpios.
- Indexacion y busqueda full-text de repositorios documentales: la salida por lineas en orden de lectura se puede volcar directamente a un motor de busqueda o a un pipeline RAG.
- Preprocesado para pipelines de NLP: servir como etapa de OCR previa a modelos de lenguaje o clasificadores, extrayendo texto de facturas, formularios e informes en los idiomas cubiertos.
- Automatizacion de back-office en entornos con restricciones de licencia: al ser Apache-2.0, se puede integrar en productos comerciales sin obligaciones de copyleft.
- Procesamiento por lotes en contenedores pequenos: el bajo consumo de memoria y el runtime ONNX facilitan el despliegue en Kubernetes o funciones serverless con CPU.

## Benchmarks y rendimiento

Evaluacion del autor sobre 800 paginas de MDPBench (200 digitales, 600 fotografiadas). Puntuacion de texto: 100 × (1 − distancia de edicion); mayor es mejor. Velocidad en paginas por segundo con 4 nucleos de CPU.

| Modelo | Global | Digital | Foto | Coreano | Japones | Ingles | Chino simpl. | Chino trad. | Velocidad (pag/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qoamo-OCR | 74,7 | 82,4 | 72,1 | 87,1 | 64,0 | 81,4 | 71,6 | 69,3 | 0,86 |
| PP-OCRv6 small | 54,9 | 60,5 | 53,1 | - | 52,8 | 51,1 | 59,0 | 56,8 | 0,14 |
| PP-OCRv5 Korean | 54,1 | 59,5 | 52,4 | 57,7 | - | 50,4 | - | - | 0,08 |
| OCRia-nano 1.0 | 43,2 | 63,5 | 36,5 | 44,3 | 37,2 | 59,4 | 36,5 | 39,1 | 2,11 |
| OCRia-nano 1.5 | 47,3 | 69,5 | 39,9 | 38,9 | 43,1 | 63,1 | 45,2 | 46,6 | 1,13 |
| Indra 1.2.0 | 43,3 | 75,3 | 32,6 | 47,0 | 31,1 | 61,0 | 40,9 | 37,1 | 0,67 |

Puntuacion oficial global (texto + tablas; Qoamo-OCR no genera tablas, por lo que su puntuacion de tabla es 0 en paginas con tablas):

| Modelo | Global | Digital | Foto |
|---|---:|---:|---:|
| Qoamo-OCR | 62,8 | 69,1 | 60,8 |
| PP-OCRv6 small | 45,6 | 49,8 | 44,3 |
| PP-OCRv5 Korean | 45,0 | 49,8 | 43,5 |
| OCRia-nano 1.0 | 39,0 | 58,5 | 32,5 |
| OCRia-nano 1.5 | 43,1 | 65,3 | 35,7 |
| Indra 1.2.0 | 41,1 | 71,1 | 31,1 |

Notas del autor: las puntuaciones de PP-OCRv6 small se calculan sobre las 623 paginas no coreanas (en esas paginas Qoamo-OCR obtiene 71,5 / 79,3 / 68,9 en global / digital / foto) y las de PP-OCRv5 Korean sobre las 312 paginas coreanas e inglesas (Qoamo-OCR: 84,3 / 92,6 / 81,6). En la puntuacion oficial, PP-OCRv6 small se evalua sobre 640 paginas no coreanas (Qoamo-OCR: 59,0 / 65,1 / 57,0) y PP-OCRv5 Korean sobre 320 paginas coreanas e inglesas (Qoamo-OCR: 71,2 / 78,3 / 68,8). En velocidad, OCRia-nano 1.0 es mas rapido (2,11 pag/s) pero con menor precision.

## Requisitos de hardware

- VRAM estimada: el modelo opera en CPU; en GPU el consumo de memoria es minimo (pesos totales de 39 MB), aunque no se publican cifras exactas de VRAM.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede ejecutarlo, aunque el modelo esta disenado para CPU.
- Cabe en GPU de consumo: si, con amplio margen, dado el tamano de 39 MB; tambien en dispositivos de borde y contenedores con poca memoria.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) como runtime principal, con `opencv-python-headless==4.10.0.84`, `numpy`, `pyclipper` y `huggingface_hub` para la descarga. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un OCR ONNX).
- Rendimiento: 0,86 paginas/s con 4 nucleos de CPU segun el autor; no se publican cifras de latencia por pagina ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Puntuacion texto (global) | Velocidad (pag/s, 4 CPU) | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Qoamo-OCR | 9,7 M | ko, zh, ja, en | 74,7 | 0,86 | Apache-2.0 | ONNX |
| PP-OCRv6 small | No disponible | ja, en, zh (sin coreano) | 54,9 | 0,14 | No disponible en la informacion | PaddlePaddle |
| PP-OCRv5 Korean | No disponible | ko, en | 54,1 | 0,08 | No disponible en la informacion | PaddlePaddle |
| OCRia-nano 1.0 | No disponible | ko, zh, ja, en | 43,2 | 2,11 | No disponible en la informacion | No disponible |
| Indra 1.2.0 | No disponible | ko, zh, ja, en | 43,3 | 0,67 | No disponible en la informacion | No disponible |

Qoamo-OCR lidera en precision de texto en la comparativa del autor, a costa de ser mas lento que OCRia-nano 1.0 (0,86 frente a 2,11 pag/s). Los datos de parametros y licencia de los competidores no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- No genera salida de tablas; en paginas con tablas su puntuacion oficial cae a 0 en ese apartado, lo que lastra el resultado global (62,8 frente a 69,1 en digitales).
- Rendimiento mas debil en japones (64,0) que en coreano (87,1) o ingles (81,4), segun la evaluacion del autor.
- Solo cubre cinco lenguas (ko, zh simplificado y tradicional, ja, en); no hay soporte documentado para otras lenguas, como el espanol.
- No se documentan sesgos especificos, pero al entrenarse con datos de AI-Hub (Corea del Sur) el rendimiento puede estar sesgado hacia documentos de ese origen.
- Riesgo de alucinacion y errores de reconocimiento inherente a todo OCR, especialmente en fotografias de baja calidad; la puntuacion en foto (72,1) es inferior a la de digital (82,4).
- No se documentan variantes cuantizadas ni requisitos exactos de memoria; conviene validar el rendimiento en el hardware objetivo antes de produccion.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y el modelo se creo el 2026-12-10, por lo que la validacion externa es practicamente inexistente.
- La licencia Apache-2.0 permite uso comercial, pero el autor atribuye el entrenamiento a datos de AI-Hub; conviene revisar las condiciones de esos conjuntos para usos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atonlee/Qoamo-OCR
- Modelo base detector: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det
- Modelo base reconocedor: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- Benchmark MDPBench (MultimodalOCR): https://github.com/Yuliang-Liu/MultimodalOCR/tree/main/MDPBench
- AI-Hub, datos OCR publicos: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71299
- AI-Hub, datos OCR multilingues: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71730
- AI-Hub, datos de generacion de documentos de oficina: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71811
