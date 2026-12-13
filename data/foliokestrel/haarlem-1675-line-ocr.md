# foliokestrel/haarlem-1675-line-ocr

## Resumen

Haarlem-1675-line-ocr es un modelo de reconocimiento óptico de caracteres (OCR) especializado en la transcripción de líneas de texto de periódicos históricos neerlandeses. Lo desarrolla el usuario foliokestrel y está afinado a partir de folio-dutch-newspaper-ocr, un lector general de prensa neerlandesa. El modelo resuelve un problema concreto: leer líneas recortadas de los escaneos del *Oprechte Haerlemsche courant* de 1675, conservando la ortografía histórica, las mayúsculas y la puntuación, y normalizando la s larga y las ligaduras habituales para facilitar la búsqueda.

Es relevante para proyectos de humanidades digitales y digitalización de archivos porque reduce el error de carácter de forma sustancial sobre el lector general en este título y año concretos, y porque funciona sin conexión en CPU. El modelo es de tamaño muy reducido (1.315.513 parámetros de pesos completos según los metadatos del Hub) y se distribuye tanto en ONNX para inferencia en CPU como en pesos PyTorch en safetensors. La tarea es image-to-text a nivel de línea, no de página completa: para transcribir una página hay que recortar previamente cada rectángulo de línea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de imagen a texto para OCR de línea; arquitectura base no detallada en la model card) |
| Parametros totales | 1.315.513 (pesos completos, metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de una sola línea de imagen; sin contexto de texto) |
| Tipos de cuantizacion | no disponible (exportación ONNX para CPU; no se detallan niveles de cuantización) |
| Idiomas soportados | neerlandés (nl), con ortografía histórica del siglo XVII |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 (código); CC BY 4.0 (ejemplo y registros de origen) |
| Formato de pesos | ONNX (lector de línea para CPU) y safetensors (PyTorch) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de describirlo como un lector de línea de imagen a texto. Se parte de los pesos iniciales del lector general neerlandés folio-dutch-newspaper-ocr y se afina sobre líneas del periódico de Haarlem de 1675. El conjunto de datos de entrenamiento se construyó a partir de los números corregidos del archivo, divididos dentro de meses naturales en 90 números de entrenamiento, 14 de desarrollo y 14 de evaluación. Se excluyeron cadenas objetivo normalizadas duplicadas compartidas con los números reservados.

Un filtro de acuerdo visual seleccionó 16.785 líneas de entrenamiento, favoreciendo los recortes más legibles, y se muestrearon 4.096 líneas repartidas por los 90 números de entrenamiento. Las etiquetas proceden de la transcripción corregida del archivo. El ajuste usó AdamW con tasa de aprendizaje 0,00005 y dos pasadas sobre las líneas seleccionadas. Los pesos fijos de la segunda época superaron la comprobación de desarrollo preespecificada sobre 560 líneas antes de la evaluación. La model card no menciona RLHF ni DPO; se trata de un ajuste supervisado sobre pares imagen-línea y transcripción.

## Capacidades

- Transcripción de una línea horizontal recortada de un escaneo de periódico histórico, preservando ortografía histórica, mayúsculas y puntuación.
- Normalización de la s larga y de ligaduras comunes para mejorar la recuperación en búsquedas.
- Procesamiento por lotes de varias líneas recortadas en orden de lectura dentro de un mismo proceso.
- Ejecución sin conexión en CPU mediante el export ONNX y onnxruntime.
- Disponibilidad de pesos PyTorch en safetensors además del export ONNX.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (modelo de OCR de una sola pasada).
- Capacidad multilingüe limitada al neerlandés de este título y época; no se documentan otros idiomas.
- No se documentan modos especiales como thinking, visión general, audio o vídeo.

## Casos de uso

- Digitalización de archivos de prensa histórica neerlandesa: recortar cada línea de un escaneo y pasarla al modelo para obtener texto buscable, aprovechando la normalización de s larga y ligaduras que mejora la recuperación.
- Construcción de índices de búsqueda full-text sobre colecciones del *Oprechte Haerlemsche courant*: el modelo conserva la grafía original pero normaliza variantes tipográficas, lo que reduce falsos negativos en búsquedas de nombres y términos.
- Verificación de citas y extracción de nombres, cifras o pasajes: la model card recomienda contrastar contra el escaneo cualquier dato crítico, por lo que el modelo encaja como primer paso de un flujo con revisión humana.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con ONNX, permite transcribir miles de líneas en infraestructura modesta; la verificación del autor procesó 4.757 recortes de evaluación en el lector de CPU.
- Investigación en humanidades digitales: generar transcripciones de referencia para estudios lingüísticos de ortografía del siglo XVII, con la advertencia de que las métricas miden acuerdo con transcripciones corregidas de este título y año.
- Integración en pipelines de archivo con revisión por muestreo: dado el error de carácter medio por número del 10,49%, el modelo es adecuado para producción asistida donde se revisan las líneas de baja confianza contra la imagen.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan el lector general neerlandés con la adaptación de Haarlem sobre las mismas 4.757 líneas elegibles de 14 números reservados por número. Las referencias contienen 293.187 caracteres y cada número recibe el mismo peso en la media por número del error de carácter.

| Lector | Error de caracter medio por número | Ediciones de carácter | Líneas exactas |
|---|---:|---:|---:|
| Lector general de prensa neerlandesa | 17,76% | 52.252 | 103 |
| Adaptación Haarlem | 10,49% | 30.813 | 569 |

El error de carácter descendió en los 14 números. Las referencias son transcripciones corregidas y normalizadas del archivo, y algunos rectángulos de origen recortan parte de una línea de referencia. El lector de CPU descargado se probó sobre los 4.757 recortes de evaluación: su texto coincidió con la lectura por lotes en PyTorch en las 4.757 líneas y su error de carácter medio por número fue del 10,49%.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la ruta ONNX, que se ejecuta en CPU; con 1.315.513 parámetros el modelo es muy pequeño y no requiere GPU.
- GPU recomendadas: no se especifican; cualquier GPU compatible con PyTorch podría ejecutar los pesos safetensors, pero el caso de uso documentado es CPU.
- Cabe en GPU de consumo: sí, con enorme holgura, dado el reducido número de parámetros; no se documentan requisitos concretos.
- Opciones de despliegue: ONNX Runtime en CPU (ruta verificada por el autor) y PyTorch con pesos safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo confirma que la verificación en CPU cubrió los 4.757 recortes de evaluación sin indicar tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haarlem-1675-line-ocr | 1.315.513 | no aplica (línea de imagen) | 10,49% CER medio por número en este título | CC BY-SA 4.0 (pesos) | Hugging Face, ONNX y safetensors |
| folio-dutch-newspaper-ocr (modelo base) | no disponible | no aplica | 17,76% CER medio por número en el mismo conjunto | no disponible en la información | Hugging Face |
| Otros lectores OCR históricos | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es contra el modelo base, que sirve de referencia directa. No se dispone de datos de otros lectores OCR históricos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en un título y año concretos (*Oprechte Haerlemsche courant*, 1675); la recuperación en búsquedas y el rendimiento en otros títulos requieren evaluación separada, según la propia model card.
- El error de carácter medio por número es del 10,49%, por lo que para trabajos que dependan de un nombre, una cifra o una cita hay que contrastar el resultado contra el escaneo.
- Las métricas miden acuerdo con transcripciones corregidas y normalizadas del archivo, no exactitud absoluta frente a la fuente original; algunos rectángulos de origen recortan parte de la línea de referencia.
- Solo soporta neerlandés; no se documentan otros idiomas ni variantes dialectales.
- La licencia de los pesos es CC BY-SA 4.0, lo que impone obligaciones de atribución y de compartir bajo la misma licencia las obras derivadas; el código usa Apache 2.0 y el ejemplo y los registros de origen CC BY 4.0.
- Riesgo de alucinación en líneas dañadas o poco legibles: el modelo puede generar texto plausible no presente en el escaneo, por lo que se recomienda revisión por muestreo en producción.
- No se documentan sesgos específicos más allá de los derivados del corpus de entrenamiento (prensa neerlandesa del siglo XVII).
- Requiere recortar previamente cada línea; no procesa páginas completas de forma directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr
- Dataset de imágenes y cajas de línea: https://huggingface.co/datasets/foliokestrel/haarlem-1675-newspaper-ocr
- Registro de ejemplo (example.json): https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/example.json
- Atribución y colección de origen (NOTICE.md): https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/NOTICE.md
- Resumen de evaluación por número: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/evaluation-summary.json
- Predicciones emparejadas y cajas de recorte: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/evaluation.jsonl
- Protocolo de selección: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/trial.txt
- Identificadores de líneas de entrenamiento: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/training-keys.json
- Resultados de desarrollo: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/development-summary.json
- Verificación del export de CPU: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/cpu-export.json
