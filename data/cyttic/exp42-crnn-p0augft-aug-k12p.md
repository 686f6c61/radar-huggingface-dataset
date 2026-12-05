# cyttic/exp42-crnn-p0augft-aug-k12p

## Resumen

exp42-crnn-p0augft-aug-k12p es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea histórica, concretamente en las anotaciones de los registros comunitarios conocidos como Pinkas. Lo desarrolla el usuario cyttic dentro de una serie experimental denominada exp42 (pilot Pinkas), y esta ejecución concreta corresponde al run `crnn_k12p_p0augft_aug_s42`. Se trata de un modelo de tipo CRNN (red convolucional recurrente) con decodificación CTC, pensado para transcribir líneas de texto manuscrito a secuencia de caracteres.

El modelo no es un modelo de lenguaje generativo ni un transformer de gran escala: es un lector OCR de aproximadamente 5,33 millones de parámetros, afinado a partir de un checkpoint previo del mismo autor (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`). Su relevancia es acotada y muy específica: demuestra un flujo de fine-tuning sobre 326 líneas reales de 12 páginas del corpus Pinkas, con aumento de datos activado en tiempo de entrenamiento, y publica métricas de validación (CER 0,1206 y WER 0,4033 sobre 3 páginas de desarrollo).

Por su tamaño y naturaleza, no compite en la categoría de los modelos fundacionales, sino en la de los lectores OCR históricos. Resulta útil como referencia reproducible para investigadores que trabajan en transcripción de manuscritos hebreos, y como ejemplo de pipeline de fine-tuning con pocos datos y aumento agresivo. La ficha refleja únicamente los datos disponibles en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (lector de lineas OCR) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa lineas de imagen, no secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; el corpus de entrenamiento es hebreo manuscrito historico |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clasico para reconocimiento de texto en imagen: una pila convolucional extrae rasgos visuales de la linea de escritura, una capa recurrente modela la secuencia temporal y la cabeza CTC alinea la salida con la transcripcion sin necesidad de segmentacion a nivel de caracter. El modelo se inicializa desde el checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se afina durante este run con semilla 42.

El entrenamiento utiliza 326 lineas reales del corpus Pinkas distribuidas en 12 paginas adaptadas, con aumento de datos activado en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. No se documentan en la informacion disponible el numero de tokens, la composicion completa del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un lector CTC). La validacion se realiza sobre 3 paginas de desarrollo (108 lineas) con contraste estirado y decodificacion greedy.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen: transcribe lineas completas a secuencia de caracteres mediante decodificacion CTC.
- Especializacion en escritura hebrea historica de registros Pinkas.
- Entrenamiento con aumento de datos, lo que aporta cierta robustez frente a variaciones de trazo y contraste.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues documentadas.
- No incorpora modo de razonamiento, vision general, audio ni otras capacidades especiales mas alla del OCR.

## Casos de uso

- Transcripcion asistida de manuscritos hebreos historicos: el modelo convierte lineas de imagen de registros Pinkas en texto, reduciendo el trabajo manual de paleografos e investigadores.
- Digitalizacion de archivos comunitarios: integrado en un pipeline de segmentacion de lineas previo, permite procesar paginas completas de registros historicos y generar transcripciones borrador.
- Investigacion en humanidades digitales: sirve como linea base reproducible (semilla 42, checkpoint y datos publicados) para comparar tecnicas de aumento de datos en OCR historico.
- Fine-tuning sobre nuevos corpus: al ser un modelo pequeno (5,33 M de parametros) y con licencia MIT, es viable reentrenarlo o afinarlo con pocas lineas anotadas de otro estilo manuscrito.
- Indexacion y busqueda de contenido en archivos: las transcripciones generadas permiten construir indices de texto sobre colecciones manuscritas que antes solo existian como imagen.
- Despliegue en entornos con recursos limitados: su tamano reducido permite ejecucion en CPU o GPU de gama baja dentro de flujos de digitalizacion por lotes.

## Benchmarks y rendimiento

| Metrica | Conjunto de evaluacion | Valor |
|---|---|---|
| CER | 3 paginas de desarrollo (108 lineas, contraste estirado, greedy) | 0,1206 |
| WER | 3 paginas de desarrollo (108 lineas, contraste estirado, greedy) | 0,4033 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB dado el tamano de 5,33 M de parametros (no se publica una cifra oficial).
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada resulta sobredimensionada.
- Cabe en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un CRNN con pesos safetensors, requiere el codigo de inferencia del autor o una implementacion propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de OCR historico con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenado con solo 326 lineas reales de 12 paginas: la cobertura de estilos, manos y calidades de escaneo es muy limitada, con riesgo alto de degradacion fuera de dominio.
- El WER de 0,4033 sobre el conjunto de desarrollo indica una tasa de error por palabra elevada; el CER de 0,1206 implica que aproximadamente uno de cada ocho caracteres se transcribe mal.
- Las metricas se obtuvieron con contraste estirado y decodificacion greedy, condiciones que conviene replicar para comparaciones justas.
- No hay datos publicados sobre sesgos, pero al tratarse de un corpus historico puede heredar sesgos de la coleccion original.
- Riesgo de alucinacion entendido como sustituciones o inserciones erroneas de caracteres propias de la decodificacion CTC.
- No se documentan los idiomas soportados mas alla del hebreo del corpus Pinkas.
- Licencia MIT: permite uso comercial y modificacion, pero el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0 y requiere atribucion a Rabaev, Kurar Barakat y El-Sana (2019).
- Para produccion se recomienda validacion humana de las transcripciones y un pipeline de preprocesado de imagen coherente con el usado en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k12p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la informacion proporcionada.
