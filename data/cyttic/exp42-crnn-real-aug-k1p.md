# cyttic/exp42-crnn-real-aug-k1p

## Resumen

exp42-crnn-real-aug-k1p es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, publicado por el usuario cyttic en Hugging Face. Se trata de un experimento piloto (exp42, run `crnn_real_aug_k1_s42`) entrenado desde cero con semilla 42 sobre 12 líneas reales del dataset Pinkas, un corpus de manuscritos hebreos históricos procedentes de libros de registro comunitarios (pinkasim).

El modelo no es un modelo de lenguaje generativo, sino un lector de líneas de texto: recibe una imagen de una línea manuscrita y produce la transcripción de caracteres correspondiente mediante decodificación CTC. Su relevancia es acotada y experimental: se trata de un artefacto de investigación con un conjunto de entrenamiento mínimo (12 líneas reales de una única página de adaptación), pensado para validar una tubería de aumento de datos aplicada al reconocimiento de escritura hebrea histórica.

Con 5.329.926 parámetros, es un modelo muy pequeño y ligero, distribuido en formato safetensors bajo licencia MIT. No dispone de pipeline declarado ni de idiomas especificados en los metadatos. Sus resultados de desarrollo (CER 0,6981 y WER 1,0465 sobre 108 líneas de 3 páginas) indican un rendimiento bajo, coherente con el reducido volumen de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito historico por el dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con CTC, el esquema clasico para reconocimiento de texto en imagen: un extractor convolucional de caracteristicas seguido de una capa recurrente que modela la secuencia horizontal de la linea y una cabeza de clasificacion de caracteres entrenada con la funcion de perdida Connectionist Temporal Classification, que permite alinear imagenes y transcripciones sin segmentacion previa a nivel de caracter.

El entrenamiento se realizo desde cero (finetune from scratch) con semilla 42 sobre 12 lineas reales del dataset Pinkas, correspondientes a una unica pagina de adaptacion. Se aplico aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. El dataset Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019), publicado bajo licencia CC-BY-4.0. El repositorio incluye, ademas de los pesos, el fichero `results.json`, las predicciones de desarrollo `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas completas (lectura de linea a transcripcion de caracteres).
- Decodificacion CTC codiciosa (greedy) para la generacion de la secuencia de salida.
- Entrenamiento con aumento de datos, lo que aporta cierta robustez frente a variaciones de contraste y presentacion de la imagen.
- Orientado especificamente a escritura hebrea historica de libros de registro (pinkasim).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento (thinking mode), vision general, audio ni generacion de texto libre.
- Capacidades multilingues: no disponibles; el modelo esta especializado en el dominio del dataset Pinkas.

## Casos de uso

- Investigacion en OCR de manuscritos hebreos historicos: el modelo sirve como linea base reproducible (semilla fija, log y predicciones publicadas) para comparar tecnicas de aumento de datos en reconocimiento de escritura historica.
- Validacion de tuberias de aumento de datos: al incluir el script de augmentacion y el log de entrenamiento, permite evaluar el efecto de la augmentacion sobre un corpus minimo de 12 lineas reales.
- Prototipado de transcripcion asistida en proyectos de humanidades digitales: puede integrarse como primer paso de una cadena de transcripcion de lineas de pinkasim, siempre con revision humana dada su tasa de error.
- Reproduccion de experimentos: el repositorio incluye `results.json` y `dev_predictions.tsv`, lo que facilita replicar la evaluacion de desarrollo (CER 0,6981, WER 1,0465 sobre 108 lineas).
- Estudio comparativo de arquitecturas CRNN-CTC en dominios de bajo recurso: con solo 5,3 millones de parametros, es adecuado para analizar el comportamiento de este tipo de redes con datos escasos.
- Docencia y formacion: por su tamano reducido y su licencia MIT, puede usarse como ejemplo didactico de entrenamiento CRNN-CTC con decodificacion greedy sobre imagenes de texto.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de desarrollo del propio autor:

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev, 3 paginas, 108 lineas, contraste estirado, greedy | 0,6981 |
| WER | Dev, 3 paginas, 108 lineas, contraste estirado, greedy | 1,0465 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 5,3 millones de parametros (aproximadamente 21 MB en fp32).
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere hardware de datacenter (A100, H100) para la inferencia.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: al ser un modelo CRNN-CTC personalizado con pesos safetensors, requiere cargar la arquitectura definida por el autor; no es compatible de forma directa con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje. El despliegue habitual seria mediante PyTorch y un script de inferencia propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-k1p | 5.329.926 | no aplica | CER 0,6981 / WER 1,0465 en dev propio | MIT | Hugging Face |
| Alternativas CRNN-CTC para OCR historico | no disponible | no aplica | no disponible | no disponible | no disponible |
| Modelos OCR generativos multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Rendimiento bajo: CER de 0,6981 y WER superior a 1,0 en el conjunto de desarrollo indican que la mayoria de caracteres y palabras se transcriben incorrectamente; no es apto para produccion sin revision humana.
- Entrenamiento extremadamente limitado: solo 12 lineas reales de una unica pagina de adaptacion, lo que limita severamente la generalizacion a otras paginas, escribanos o estilos.
- Sesgo de dominio: el modelo esta ajustado al corpus Pinkas (manuscritos hebreos historicos); su comportamiento fuera de ese dominio es desconocido.
- Riesgo de alucinacion de caracteres: la decodificacion CTC puede producir secuencias plausibles pero incorrectas, especialmente con imagenes de bajo contraste o ruido.
- Limitaciones de idioma: no se declaran idiomas en los metadatos; no hay evidencia de soporte para otras escrituras o lenguas.
- Restricciones de licencia: los pesos se distribuyen bajo MIT, pero el dataset Pinkas subyacente es CC-BY-4.0, por lo que debe respetarse la atribucion correspondiente al reutilizar datos derivados.
- Estado experimental: se trata de un piloto (exp42) con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento ni soporte.
- Ausencia de pipeline declarado: no se puede cargar con `pipeline()` de forma estandar; requiere codigo propio para instanciar la arquitectura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k1p
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la informacion proporcionada.
