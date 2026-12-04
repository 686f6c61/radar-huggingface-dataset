# cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k

## Resumen

`cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k` es un modelo de reconocimiento optico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con capa de decodificacion CTC. Lo desarrolla el usuario `cyttic` en el contexto de un experimento de investigacion etiquetado como "Pinkas pilot (exp42)", con la ejecucion concreta `crnn_p3pre_k3`. No es un modelo de lenguaje generativo pese a que el identificador incluya la cadena "llmgen": esa cadena forma parte del nombre del conjunto de datos sintetico utilizado para el preentrenamiento.

El modelo se ha entrenado desde cero ("pretrain from scratch") sobre el conjunto sintetico `cyttic/heb-pinkasglyph-k3p-llmgen-50k`, orientado a la lectura de escritura manuscrita hebrea historica del tipo *pinkas* (registros comunitarios judios). El objetivo es transcribir lineas de texto manuscrito a caracteres, una tarea de vision por computador con secuencia de salida, no de generacion de lenguaje.

La relevancia es acotada: se trata de un checkpoint experimental de investigacion con 5.329.926 parametros, cero descargas y cero likes en el momento de la consulta, y unos resultados de validacion muy preliminares (CER 0.5538 y WER 0.9975 sobre solo 3 paginas de desarrollo). No debe confundirse con un LLM ni usarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset de entrenamiento es de manuscrito hebreo, segun la referencia al Pinkas Dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Salida | secuencia de caracteres (CTC greedy) |
| Entrada | imagenes de lineas de texto manuscrito |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para reconocimiento de texto en imagen: un extractor convolucional que procesa la imagen de la linea, seguido de una capa recurrente que modela la secuencia temporal y una cabeza de salida CTC que permite alinear imagen y transcripcion sin segmentacion explicita a nivel de caracter. La decodificacion empleada en la evaluacion es greedy (la mas simple de CTC). No se dispone de detalles sobre el numero de capas, canales, dimension del estado recurrente ni funcion de perdida mas alla de CTC.

El entrenamiento parte de cero (sin pesos preentrenados) y usa el conjunto sintetico `cyttic/heb-pinkasglyph-k3p-llmgen-50k`, presumiblemente 50.000 muestras generadas de glifos de estilo pinkas. La evaluacion de desarrollo se realiza sobre 3 paginas del Pinkas Dataset real (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), con 108 lineas y contraste estirado. No se documentan fases de RLHF, DPO ni ajuste fino supervisado adicional.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas (OCR a nivel de linea).
- Transcripcion a nivel de caracter mediante decodificacion CTC greedy.
- Entrenado especificamente sobre glifos de estilo pinkas (manuscrito hebreo historico), segun la referencia del dataset.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo generativo de texto: no produce respuestas conversacionales.
- No dispone de modo thinking, vision general, audio ni capacidades multimodales mas alla de la lectura de imagen a texto.
- Capacidades multilingues: no disponible; el dominio apunta a hebreo manuscrito historico.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo puede procesar lineas recortadas de paginas de pinkas y devolver una transcripcion preliminar que un paleografo revise. Es adecuado por su entrenamiento especifico en ese estilo grafico, aunque el CER actual exige supervision humana.
- Preanotacion en proyectos de humanidades digitales: generar transcripciones iniciales sobre las que aplicar correccion manual, reduciendo el coste de tecleado en corpus manuscritos hebreos.
- Investigacion en reconocimiento de escritura historica: servir como linea base reproducible (seed 42, dataset sintetico publico) para comparar arquitecturas CRNN frente a modelos transformer de OCR.
- Generacion de datos sinteticos para aumento: el pipeline de glifos sinteticos asociado puede reutilizarse para crear muestras de entrenamiento de otros lectores CTC.
- Indexacion y busqueda en colecciones manuscritas: transcribir lineas para permitir busqueda por texto sobre fondos que hoy solo son imagenes, aceptando la tasa de error actual como filtro grueso.
- Evaluacion comparativa de decodificadores CTC: usar el checkpoint para medir el impacto de cambiar de decodificacion greedy a beam search o a un modelo de lenguaje externo, dado el alto WER de partida (0.9975).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0.5538 |
| WER (word error rate) | 0.9975 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no serian aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parametros, ~21 MB de pesos), mas el coste de activaciones de la parte convolucional, que depende de la resolucion de la imagen de entrada.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 o superior es mas que suficiente. Tambien cabe en CPU para lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquiera, incluidas integradas.
- Opciones de despliegue: al ser un checkpoint safetensors de una CRNN, requiere cargar la definicion de arquitectura del codigo del autor (no incluido en el repo segun la informacion disponible); no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos transformer generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k | 5,3 M | OCR manuscrito (CRNN-CTC) | no aplica | MIT | Hugging Face, 0 descargas |
| TrOCR (variantes base/large) | 62 M - 558 M | OCR manuscrito e impreso | no aplica | MIT | Hugging Face, ampliamente usado |
| Kraken / OCR-D (modelos CTC) | variable | OCR historico multiidioma | no aplica | MIT / Apache-2.0 | Repositorios publicos |
| Alternativas comparables especificas para pinkas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con TrOCR y con los modelos de Kraken es orientativa por categoria de tarea; no se dispone de resultados de benchmarks comunes que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Rendimiento muy bajo en la evaluacion de desarrollo: CER 0.5538 y WER 0.9975 implican que la transcripcion es practicamente inutilizable sin revision humana intensiva.
- Evaluacion sobre solo 3 paginas y 108 lineas: la muestra es demasiado pequena para extraer conclusiones robustas.
- Entrenado desde cero sobre datos sinteticos: probable brecha de dominio respecto a manuscritos reales, reflejada en el alto error.
- El nombre contiene "llmgen" pero el modelo no es un LLM; usarlo como generador de texto produciria resultados sin sentido.
- Sesgos conocidos: no documentados; al estar restringido a un estilo grafico concreto, el sesgo de dominio es severo (fallara fuera de pinkas).
- Riesgo de alucinacion de caracteres: la decodificacion CTC greedy puede emitir secuencias plausibles pero incorrectas sin senal de confianza calibrada.
- Restricciones de licencia: MIT permite uso comercial, pero el dataset Pinkas subyacente es CC-BY-4.0 y exige atribucion; conviene revisar la cadena de licencias antes de un uso en produccion.
- No hay informacion sobre idiomas soportados ni sobre el codigo de inferencia; sin la definicion de arquitectura, el checkpoint no es directamente cargable.
- Modelo experimental con cero descargas y cero likes: sin comunidad ni soporte, no apto para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k
- Dataset sintetico de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3234320 (referencia citada en la model card; URL exacta no confirmada en la informacion disponible)
