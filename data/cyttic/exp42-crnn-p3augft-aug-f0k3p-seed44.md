# cyttic/exp42-crnn-p3augft-aug-f0k3p-seed44

## Resumen

El modelo `exp42-crnn-p3augft-aug-f0k3p-seed44`, publicado por el usuario cyttic en Hugging Face, es un reconocedor de texto manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC. Forma parte de una serie de experimentos (prefijo `exp42`) orientados al reconocimiento de escritura manuscrita hebrea historica, concretamente sobre el corpus Pinkas, un conjunto de manuscritos de registro comunitario judio del periodo moderno temprano. El modelo es un ajuste fino (finetune) del checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`, entrenado con la semilla 44 sobre 108 lineas reales de 3 paginas del corpus.

Se trata de un modelo pequeno y especializado: 5.329.926 parametros (aproximadamente 5,3 millones), almacenados en formato safetensors y distribuidos bajo licencia MIT. No es un modelo de lenguaje generativo ni un modelo multimodal de proposito general, sino un componente de vision por computador para transcripcion linea a linea de manuscritos. Su relevancia es acotada pero concreta: demuestra un flujo de trabajo de ajuste fino con aumento de datos (augmentation) sobre un corpus historico de bajo recurso, reportando metricas de error a nivel de caracter (CER) y de palabra (WER) sobre un conjunto de desarrollo.

El modelo no dispone de model card extendida, pipeline declarado ni informacion sobre idiomas en los metadatos de Hugging Face. La informacion disponible se limita al README del autor, que documenta el origen del checkpoint, la configuracion de entrenamiento y los resultados sobre el conjunto de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a escritura manuscrita hebrea historica) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clasico para reconocimiento de texto en imagen: una pila de capas convolucionales extrae caracteristicas visuales de la imagen de la linea de texto, una capa recurrente modela la secuencia temporal de esas caracteristicas y una cabeza de clasificacion con perdida CTC produce la transcripcion sin necesidad de alineamiento explicito caracter a caracter. El modelo es un ajuste fino del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`, que a su vez parece derivar de un entrenamiento previo con datos sinteticos generados por un LLM (`llmgen-50k` en el nombre).

El ajuste fino se realizo con la semilla 44 sobre 108 lineas reales de 3 paginas del corpus Pinkas, con aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`. El README menciona una "A1 rotation fold 0", lo que sugiere una estrategia de validacion cruzada por pliegues con rotacion como parte del aumento. Las paginas retenidas para evaluacion (held-out) son `pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`. El corpus de origen es el Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019), publicado bajo CC-BY-4.0. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset, dado que se trata de un corpus de imagenes y transcripciones, no de texto plano.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea sobre imagenes de manuscritos historicos en escritura hebrea.
- Transcripcion con decodificacion CTC greedy (el README indica evaluacion con decodificacion greedy).
- Ajuste fino sobre un corpus especifico de bajo recurso (Pinkas) con aumento de datos geometrico (rotacion).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la lectura de imagenes de texto.
- Capacidades multilingues: no documentadas; el modelo esta especializado en un unico corpus y una unica tradicion escrituraria.
- Salida: secuencia de caracteres transcritos, sin puntuacion ni estructura documental adicional documentada.

## Casos de uso

- Digitalizacion de archivos historicos judios: el modelo puede transcribir lineas de manuscritos del corpus Pinkas, adecuado porque ha sido ajustado especificamente sobre ese estilo de escritura y ese tipo de pagina.
- Investigacion en humanidades digitales: permite generar transcripciones preliminares de paginas de registro comunitario para su posterior revision paleografica, reduciendo el trabajo manual de transcripcion inicial.
- Construccion de pipelines de OCR historico: se puede integrar como modulo de reconocimiento de linea dentro de un sistema mayor que incluya deteccion de lineas y segmentacion de pagina.
- Generacion de datos de entrenamiento para modelos mayores: las transcripciones producidas pueden servir como pseudoetiquetas para ampliar corpus anotados, dado el bajo coste computacional del modelo.
- Evaluacion comparativa de estrategias de aumento de datos: al ser un checkpoint de una serie experimental con semilla fija, sirve para reproducir y comparar variantes de augmentation en reconocimiento de escritura.
- Prototipado en entornos con recursos limitados: con 5,3 millones de parametros, el modelo puede ejecutarse en CPU o en GPU de gama baja para pruebas rapidas de transcripcion.
- Analisis de calidad de corpus: medir CER y WER sobre subconjuntos de paginas permite detectar paginas problematicas o estilos de escritura que el modelo no cubre bien.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,1589 |
| WER (dev) | 0,5163 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (5,3 millones de parametros, aproximadamente 21 MB en fp32); cabe holgadamente en cualquier GPU moderna e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) es mas que suficiente; el modelo no aprovecha GPUs de datacenter como A100 o H100 por su tamano minimo.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, y tambien en CPU.
- Opciones de despliegue: al ser un modelo CRNN+CTC especifico, no es compatible con vLLM, TGI ni Ollama; requiere un script de inferencia propio que cargue los pesos safetensors y aplique el mismo preprocesado que en entrenamiento.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por linea en GPU y decenas de milisegundos en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El modelo esta ajustado sobre solo 108 lineas de 3 paginas del corpus Pinkas; la generalizacion a otras paginas, otros escribas u otras tradiciones escriturarias es incierta.
- El WER de 0,5163 en desarrollo indica que aproximadamente la mitad de las palabras contienen algun error; no es adecuado para transcripcion automatica sin revision humana.
- El CER de 0,1589 implica que alrededor del 16 % de los caracteres son incorrectos en el conjunto de evaluacion.
- Riesgo de alucinacion: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas en zonas de bajo contraste o escritura degradada.
- Sesgos conocidos: no documentados, pero el corpus de entrenamiento es muy reducido y de una unica tradicion manuscrita, lo que limita su aplicabilidad fuera de ese dominio.
- Limitaciones de idioma: no hay informacion sobre idiomas en los metadatos; el modelo esta orientado a escritura hebrea historica y no se ha validado en otras lenguas.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; el corpus de origen (Pinkas Dataset) es CC-BY-4.0, por lo que conviene verificar la atribucion si se redistribuyen derivados.
- Para produccion: requiere un pipeline completo de deteccion y segmentacion de lineas, preprocesado identico al de entrenamiento y revision humana de las transcripciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f0k3p-seed44
- Checkpoint base del ajuste fino: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k
- Pinkas Dataset (Zenodo, 2019): https://zenodo.org/records/3231732 (referencia citada en la model card; URL exacta no verificada en la informacion disponible)
