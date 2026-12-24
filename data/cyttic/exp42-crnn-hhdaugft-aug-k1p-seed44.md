# cyttic/exp42-crnn-hhdaugft-aug-k1p-seed44

## Resumen

`exp42-crnn-hhdaugft-aug-k1p-seed44` es un modelo de reconocimiento de texto en imágenes (lector OCR secuencial) desarrollado por el usuario `cyttic`, publicado en Hugging Face el 15 de diciembre de 2026. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, afinada desde un checkpoint anterior del mismo autor (`cyttic/optionb-crnn-hhdonly-aug-s42`), con semilla 44 y un conjunto de ajuste de solo 12 líneas reales extraídas de una página adaptada del corpus Pinkas.

El modelo pertenece a una línea experimental de trabajo centrada en documentos históricos manuscritos: el corpus Pinkas (libros de actas de comunidades judías) procede del dataset publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo en 2019. Con 5.329.926 parámetros, es un modelo pequeño pensado para leer líneas de texto completo, no para generación libre de lenguaje, y su relevancia radica en el enfoque de adaptación con muy pocos datos reales más aumento sintético en tiempo de entrenamiento.

Los resultados reportados por el autor son modestos: CER 0,3745 y WER 0,8819 sobre 3 páginas de desarrollo (108 líneas) con estirado de contraste y decodificación voraz. Es, por tanto, un checkpoint de investigación en fase temprana, sin descargas ni valoraciones en el Hub, y con licencia no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC para lectura de lineas de texto |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo secuencial por linea, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre el corpus Pinkas, texto manuscrito historico) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico CRNN: capas convolucionales que extraen características visuales de la imagen de una línea de texto, seguidas de una componente recurrente que modela la secuencia y una cabeza de salida entrenada con la función de pérdida CTC, lo que permite alinear las predicciones con el texto de referencia sin segmentación previa por carácter. La decodificación en la evaluación es voraz (greedy), es decir, sin búsqueda de haz ni corrección léxica posterior.

El entrenamiento parte del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` y aplica un ajuste fino con 12 líneas reales del corpus Pinkas procedentes de una única página adaptada, semilla 44, y con aumento de datos activado (script `exp42_pinkas/pinkas_augment.py`). Los datos de origen son los archivos del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El repositorio incluye, además del peso `model.safetensors`, el archivo `results.json`, las predicciones de desarrollo `dev_predictions.tsv` y el registro de entrenamiento. No se documentan en la información disponible el número de tokens ni la composición detallada del conjunto de entrenamiento, ni el uso de RLHF o DPO (no resultaría aplicable en un modelo CTC de reconocimiento).

## Capacidades

- Reconocimiento de líneas de texto en imágenes de documentos manuscritos, en particular del corpus Pinkas.
- Salida de secuencia alineada mediante CTC, con evaluación por CER (tasa de error de caracteres) y WER (tasa de error de palabras).
- Decodificación voraz en la evaluación reportada.
- Aumento de datos integrado en el entrenamiento para robustecer el ajuste con pocas muestras reales.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling.
- No se documenta soporte multilingüe ni capacidades de agente o razonamiento multi-paso.
- No dispone de modo de pensamiento ni de entrada de audio.

## Casos de uso

- Digitalización de libros de actas comunitarios manuscritos: el modelo se alimenta de imágenes recortadas por línea y produce transcripciones alineadas mediante CTC, lo que permite indexar y buscar en el contenido del Pinkas sin transcripción manual completa.
- Investigación en transcripción histórica de bajo recurso: con 12 líneas reales de una página y aumento sintético, sirve como banco de pruebas para medir cómo adapta un CRNN preentrenado a un dominio documental muy específico.
- Preetiquetado para anotación humana: las salidas de `dev_predictions.tsv` permiten priorizar la corrección manual de líneas con mayor probabilidad de error, acelerando la creación de corpus etiquetados.
- Evaluación comparativa de semillas: al ser la ejecución con semilla 44 de una familia de experimentos, permite medir la varianza entre semillas de un mismo procedimiento de ajuste fino.
- Prototipado de pipelines OCR para archivos judíos históricos dentro de proyectos académicos, siempre que no haya explotación comercial (licencia CC-BY-NC-SA-4.0).
- Análisis de errores en reconocimiento de escritura histórica: el registro de entrenamiento y el archivo de resultados permiten estudiar la evolución del CER y del WER por época y por línea.

## Benchmarks y rendimiento

| Conjunto | Metricas | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, estirado de contraste, greedy) | CER | 0,3745 |
| Dev (3 paginas, 108 lineas, estirado de contraste, greedy) | WER | 0,8819 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Al tratarse de 5.329.926 parámetros, la inferencia del modelo en precisión nativa (FP32) ocupa del orden de 21 MB de pesos, y en FP16 del orden de 10 MB; los requisitos de GPU son muy bajos.
- Cabe con holgura en cualquier GPU de consumo, incluidas tarjetas de gama baja y portátiles; también puede ejecutarse en CPU.
- Opciones de despliegue: no hay información de despliegue en el repositorio; el modelo se distribuye en safetensors, y no se documentan conversiones a GGUF, ONNX o configuraciones listas para vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponibles.
- El cuello de botella práctico no son los pesos, sino el preprocesado de imágenes (recorte de líneas, estirado de contraste) y el motor CTC de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `exp42-crnn-hhdaugft-aug-k1p-seed44` | 5.329.926 | no disponible | CC-BY-NC-SA-4.0 | Hugging Face, 0 descargas |
| `cyttic/optionb-crnn-hhdonly-aug-s42` (checkpoint base) | no disponible | no disponible | no disponible | Hugging Face |
| CRNN CTC clásico (Shi, Bai, Yao) | no disponible en esta ficha | no disponible | no disponible | literatura abierta |

No se dispone de datos públicos de rendimiento de los modelos comparables en esta ficha para establecer una comparativa cuantitativa más allá de la línea experimental del propio autor.

## Limitaciones y advertencias

- CER de 0,3745 y WER de 0,8819 en desarrollo: la tasa de error de palabra es muy alta y el modelo no está listo para transcripción desatendida.
- Ajuste realizado con 12 líneas reales de una sola página: alto riesgo de sobreajuste y escasa generalización a otras tipografías, escribas, tintas o calidades de escaneo.
- Evaluación con estirado de contraste y decodificación voraz: no hay resultados con búsqueda de haz ni con corrección léxica, por lo que el rendimiento real en producción sin ese preprocesado es incierto.
- Modelo sin evaluación multilingüe documentada; su dominio es el corpus Pinkas y no debe esperarse buen rendimiento fuera de él.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir derivados bajo la misma licencia hunta con atribución, es decir, prohíbe derivar productos cerrados.
- Los datos fuente Pinkas están bajo CC-BY-4.0, lo cual debe respetarse en cualquier redistribución de predicciones o transcripciones derivadas.
- Riesgo de alucinación en el sentido de inserciones, sustituciones y omisiones de caracteres, típico de los decodificadores CTC con modelos poco entrenados.
- Checkpoint experimental sin descargas ni valoraciones en el Hub; no hay pruebas de robustez ni soporte mantenido.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k1p-seed44
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- The Pinkas Dataset (Zenodo, 2019): https://zenodo.org/records/ (referencia citada en la model card sin URL directa)
