# cyttic/exp44-crnn-mishneh-pre-k9-f0

## Resumen

`cyttic/exp44-crnn-mishneh-pre-k9-f0` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en una arquitectura CRNN con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face bajo licencia MIT. Se trata de un experimento de investigación (`exp44`, ejecución `d_f0_pre_s42`) orientado a la lectura de páginas no etiquetadas de un manuscrito hebreo medieval: el *Mishneh Torah* conservado en la British Library (Or. 10037, siglo XV, escritura sefardí).

El modelo se ha preentrenado desde cero con 50.000 líneas sintéticas generadas localmente (conjunto `mt_glyph_d_f0_50k`) y se corresponde con el pliegue 0 (*fold 0*) de una validación cruzada con semilla 42. Sus pesos ocupan 5.329.926 parámetros y el repositorio no incluye datos de entrenamiento ni imágenes del manuscrito.

Su relevancia es acotada pero clara: documenta un enfoque reproducible para entrenar lectores HTR cuando no existen transcripciones etiquetadas del manuscrito objetivo, empleando datos sintéticos y transcripciones de referencia liberadas por la HTR Winter School 2025. El rendimiento en las páginas de desarrollo es aún bajo (CER 0,3059 y WER 0,9446 en decodificación greedy), por lo que debe considerarse un artefacto experimental y no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp32/fp16 segun el Hub) |
| Idiomas soportados | no disponible en metadatos; el entrenamiento se centra en escritura hebrea sefardi |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de un lector HTR: una pila de capas convolucionales que extrae caracteristicas visuales de la imagen de la linea, seguida de capas recurrentes que modelan la secuencia y una cabeza de salida entrenada con la funcion de perdida CTC (*Connectionist Temporal Classification*), que permite alinear secuencias de caracteres sin segmentacion previa a nivel de glifo. La decodificacion empleada en la evaluacion es greedy.

El entrenamiento parte de cero (*pretrain from scratch*) sobre 50.000 lineas sinteticas del conjunto `mt_glyph_d_f0_50k`, generadas a partir de glifos del propio manuscrito. La ejecucion corresponde al pliegue 0 con semilla 42 de un esquema de validacion cruzada. No se documenta en la informacion disponible el numero de epocas, el optimizador, la tasa de aprendizaje ni si hubo tecnicas de aumento de datos adicionales (elastic distortion, ruido, etc.). Tampoco se indica el uso de RLHF, DPO ni fine-tuning supervisado con transcripciones reales.

## Capacidades

- Reconocimiento de texto manuscrito sobre imagenes de linea (HTR offline) en escritura hebrea sefardi del siglo XV.
- Transcripcion secuencia-a-secuencia mediante CTC, sin necesidad de segmentacion manual de caracteres.
- Entrenamiento desde datos sinteticos: no requiere transcripciones etiquetadas del manuscrito objetivo.
- No soporta tool calling ni function calling.
- No dispone de modo agente ni razonamiento multi-paso.
- No es un modelo generativo de lenguaje: no produce texto libre, solo transcribe imagenes.
- No dispone de capacidad de vision general (no es un VLM); su entrada es una imagen de linea de texto manuscrito.

## Casos de uso

- Digitalizacion asistida del *Mishneh Torah* (Or. 10037): el modelo transcribe lineas del manuscrito para acelerar la revision manual por parte de paleografos hebreos.
- Investigacion en HTR con datos sinteticos: sirve como punto de partida reproducible para estudiar si el preentrenamiento sintetico reduce la necesidad de transcripciones etiquetadas en manuscritos historicos.
- Linea base para experimentos comparativos: al estar entrenado con una semilla y un pliegue concretos (`d_f0_pre_s42`, fold 0), se puede comparar frente a otros pliegues o variantes del mismo esquema `exp44`.
- Generacion de transcripciones preliminares para indexacion: pese al CER alto (0,3059), puede producir borradores utiles para busqueda aproximada o anotacion asistida.
- Validacion de pipelines HTR: integrable como etapa de un pipeline de segmentacion de lineas y transcripcion para pruebas de extremo a extremo.
- Educacion y formacion en paleografia hebrea: permite mostrar automaticamente primeras lecturas de un manuscrito sefardi y contrastarlas con la transcripcion de referencia.
- Estudio de transferencia entre manuscritos: el modelo puede utilizarse como base para fine-tuning sobre otros manuscritos hebreos con pocas lineas etiquetadas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy) | 0,3059 | Paginas de desarrollo (2 paginas, 152 lineas) |
| WER (greedy) | 0,9446 | Paginas de desarrollo (2 paginas, 152 lineas) |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni datos comparativos frente a otros modelos HTR).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con 5,3 M de parametros en fp32; muy por debajo de 500 MB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: requiere un entorno de inferencia compatible con el codigo del autor (no se documenta en el Hub); no hay conversiones oficiales a GGUF, ONNX ni integraciones en Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp44-crnn-mishneh-pre-k9-f0` | 5,3 M | HTR linea hebrea sefardi | Imagen de linea | MIT | Hugging Face (0 descargas, 0 likes) |
| Otros pliegues/variantes de `exp44` | no disponible | HTR linea hebrea | Imagen de linea | no disponible | no disponible |
| Kraken / modelos HTR hebreos | no disponible | HTR linea | Imagen de linea | MIT (Kraken) / variable | Repos publicos de HTR |
| Transkribus (modelos hebreos) | no disponible | HTR documento | Imagen de pagina/linea | Propietaria | Servicio comercial |

No se dispone de datos numericos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo en desarrollo: CER 0,3059 y WER 0,9446 indican que aproximadamente un tercio de los caracteres y la practica totalidad de las palabras presentan errores. No es apto para transcripcion automatica sin revision humana.
- Evaluacion muy limitada: solo 2 paginas y 152 lineas de desarrollo, insuficiente para estimar el comportamiento en otros manuscritos, escribas o siglos.
- Sesgo hacia el manuscrito concreto: entrenado con glifos sinteticos derivados del *Mishneh Torah* Or. 10037; su generalizacion a otros manuscritos hebreos es desconocida.
- Datos de entrenamiento no publicados: las imagenes de lineas y los conjuntos sinteticos no se distribuyen en el Hub, lo que dificulta la reproducibilidad completa.
- Dependencias de atribucion: las transcripciones de la HTR Winter School 2025 estan bajo CC BY-SA 4.0 y las imagenes pertenecen a la British Library y a la National Library of Israel (proyecto Ktiv); su uso debe respetar esas condiciones.
- Restricciones de licencia: los pesos son MIT, pero el autor no indica si el modelo puede aplicarse libremente a otras colecciones de imagenes sujetas a derechos de terceros.
- No es un modelo de lenguaje ni un VLM: no acepta prompts textuales ni realiza tareas de razonamiento, generacion de codigo o matematicas.
- Determinismo: fijado a la semilla 42 y al pliegue 0; otros pliegues o semillas pueden ofrecer resultados distintos.

## Enlaces

- Hugging Face: <https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f0>
- Repositorio de transcripciones: <https://github.com/HTR-School-Vienna/2025-hebrew>
- Proyecto Ktiv (imagenes del manuscrito): The British Library / The National Library of Israel.
