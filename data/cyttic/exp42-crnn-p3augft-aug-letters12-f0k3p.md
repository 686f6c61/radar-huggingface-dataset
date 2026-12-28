# cyttic/exp42-crnn-p3augft-aug-letters12-f0k3p

## Resumen

El modelo `cyttic/exp42-crnn-p3augft-aug-letters12-f0k3p` es un reconocedor de texto manuscrito basado en una red neuronal recurrente convolucional (CRNN) con capa de decodificacion CTC, desarrollado por el usuario `cyttic` dentro de su serie de experimentos "exp42". Está especializado en la transcripcion automatica de líneas manuscritas del corpus Pinkas, un conjunto de registros históricos hebreos publicados por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0).

Este run concreto (`ceil_f0_s42`) es un ajuste fino (*finetune*) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k`, entrenado con 108 líneas reales de Pinkas procedentes de 3 páginas de adaptación, con aumento de datos activado durante el entrenamiento y un *fold* de rotacion (A1 rotation fold 0). En las 3 páginas de desarrollo (108 líneas, estirado de contraste, decodificacion greedy) obtiene un CER de 0,1285 y un WER de 0,4328.

El repositorio tiene 0 descargas y 0 *likes* en el momento de la consulta y fue creado el 28 de diciembre de 2026. Por sus características (más de 5 millones de parametros, licencia MIT, pesos en safetensors) es un modelo de investigación de tamano pequeno orientado exclusivamente a OCR manuscrito, no un modelo de lenguaje generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre escritura manuscrita del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN con salida CTC, disenada para el reconocimiento de líneas de texto manuscrito. La arquitectura combina capas convolucionales para extraer caracteristicas visuales de la imagen de la línea con capas recurrentes que modelan la secuencia horizontal, y finaliza con una cabeza CTC que permite alinear la imagen con la transcripcion sin segmentacion previa a nivel de caracter. Los pesos ocupan 5.329.926 parametros.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k` y realiza un ajuste fino con semilla 42 sobre 108 líneas reales de Pinkas pertenecientes a 3 páginas de adaptacion. Durante el entrenamiento se aplica aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`, con rotacion A1 en el *fold* 0. Las páginas mantenidas fuera (*held-out*) son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. Los datos proceden del conjunto Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0).

## Capacidades

- Reconocimiento de líneas de texto manuscrito sobre imagenes, con transcribionalmente sin segmentacion previa de caracteres gracias a la decodificacion CTC.
- Manejo de scripts manuscritos del corpus Pinkas (registros históricos hebreos).
- Robustez parcial frente a variaciones moderadas de rotacion y al estirado de contraste (*contrast-stretched*) en las imagenes de entrada, al haberse entrenado con aumento de datos y evaluado sobre paginas con contraste estirado.
- No soporta generacion de texto libre, razonamiento, codigo, matematicas, vision general ni *tool calling*: su unica tarea es OCR de líneas manuscritas.
- No se documentan capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Digitalizacion de archivos históricos: transcripcion automatica de líneas manuscritas del corpus Pinkas para proyectos de preservacion documental y humanidades digitales, aprovechando su entrenamiento especifico sobre ese conjunto.
- Extraccion de texto de registros comunales: procesar paginas escaneadas de libros de actas y registros históricos para obtener texto indexable y buscable.
- Construccion de corpus de investigacion: generar transcripciones preliminares que investigadores revisan y corrigen, reduciendo el coste de transcripcion manual de cientos de líneas.
- Busqueda sobre documentos históricos: aplicar el OCR a colecciones digitalizadas para habilitar busqueda por texto y análisis estadistico del contenido.
- Control de calidad de pipelines de OCR general: usar el modelo como referencia especializada en escritura del corpus Pinkas para comparar y calibrar sistemas de mayor alcance.
- Integracion en proyectos de humanidades digitales basados en Zenodo: al compartir licencia MIT y el origen de los datos (CC-BY-4.0), es sencillo incorporarlo a repositorios abiertos y pipelines de citacion academica.
- Investigacion en reconocimiento de escritura historica: servir como punto de partida para *finetuning* adicional o como checkpoint intermedio de una cadena de experimentos (`exp42`).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 3 páginas de desarrollo (108 líneas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0,1285 |
| WER (word error rate) | 0,4328 |
| Páginas de desarrollo | 3 (108 líneas) |

No se han publicado mas resultados de benchmarks ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 5.329.926 parametros los pesos en punto flotante ocupan aproximadamente 21 MB en FP32 y unos 10 MB en FP16, una vez fijado el tamano de la imagen de entrada y la memoria de activaciones (no especificada).
- GPU recomendadas: no disponible; por el reducido tamano del modelo puede ejecutarse en CPU en una gran cantidad de escenarios de inferencia por linea.
- Cabe en GPU de consumo: si, cualquier GPU moderna con al menos unos cientos de MB libres; incluso CPU es viable para transcripcion de una sola linea a la vez, aunque no se publican medidas de latencia.
- Opciones de despliegue: no disponible; la model card solo indica que los pesos estan en `model.safetensors` y que se incluyen `results.json`, `dev_predictions.tsv` y el log de entrenamiento, sin referenciar vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han incluido en la informacion disponible datos sobre modelos comparables. Se puede indicar que este checkpoint pertenece a la misma serie experimental que `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k`, del que deriva por *finetuning*, pero no se proporcionan sus metricas ni las de otras alternativas de OCR manuscrito.

| Modelo | Parametros | Contexto / entrada | Rendimiento (CER/WER) | Licencia |
|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-letters12-f0k3p | 5.329.926 | no disponible | 0,1285 / 0,4328 en dev | MIT |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k | no disponible | no disponible | no disponible | no disponible |
| Alternativas de OCR de líneas manuscritas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especializacion extrema: entrenado sobre 108 líneas reales de Pinkas, su rendimiento fuera de ese dominio documental (otras colecciones, otras épocas o lenguas) no esta medido y previsiblemente sera peor.
- WER alto (0,4328): aunque el CER es moderado (0,1285), el error a nivel de palabra es elevado, por lo que las transcripciones requieren revision humana en usos finales.
- Evaluacion reducida: las metricas proceden de solo 3 páginas (108 líneas) y de paginas con estirado de contraste, sin evidencia de generalizacion a otras condiciones de imagen.
- Sin documentacion de sesgos ni de comportamiento sobre escritores no vistos; la model card no detalla la composicion de los datos de preentrenamiento.
- Licencia MIT para el modelo, pero los datos fuente (Pinkas, Zenodo 2019) estan bajo CC-BY-4.0; respetar las obligaciones de atribucion de los datos usados en el ajuste fino.
- No es un modelo de lenguaje: no debe esperarse generacion de texto libre, instrucciones ni razonamiento; solo produce transcripciones CTC de imágenes de lineas.
- Repositorio sin uso publico (0 descargas, 0 *likes*) y creado recientemente; sin garantias de mantenimiento.
- No se publican requisitos de hardware ni formatos de despliegue estandar; sera necesario portar los pesos safetensors a un runtime de inferencia propio o wrapper de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-letters12-f0k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k
- Conjunto de datos Pinkas (Rabaev, Kurar Barakat, El-Sana): Zenodo 2019, referencia CC-BY-4.0, sin URL concreta en la informacion proporcionada.
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
