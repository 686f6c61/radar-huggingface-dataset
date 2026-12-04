# cyttic/exp42-crnn-p3augft-aug-k6p

## Resumen

exp42-crnn-p3augft-aug-k6p es un modelo CRNN (red neuronal convolucional recurrente) con cabecera CTC para reconocimiento optico de escritura manuscrita (HTR), entrenado por el autor cyttic dentro de la serie experimental exp42. Se trata de un ajuste fino (finetune) del checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k`, especializado en la lectura de lineas manuscritas del corpus Pinkas (registros comunitarios judios historicos). No es un modelo de lenguaje generativo: su funcion es transcribir imagenes de lineas de texto manuscrito a secuencias de caracteres.

El modelo es de tamano muy reducido (5.329.926 parametros, aproximadamente 5,3 millones) y esta pensado como lector CTC de lineas, no como generador de texto. Se ha entrenado con 136 lineas reales del Pinkas repartidas en 6 paginas de adaptacion y con aumento de datos activado en tiempo de entrenamiento. Sobre las 3 paginas de desarrollo (108 lineas, con contraste estirado y decodificacion voraz) reporta un CER de 0,1459 y un WER de 0,4761.

Su relevancia es acotada y experimental: sirve como punto de control dentro de una cadencia de experimentos de HTR sobre documentos historicos, con licencia MIT y pesos en safetensors. Resulta util para quien investigue reconocimiento de manuscrito historico con recursos limitados y quiera reproducir o comparar la cadencia exp42.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (convolucional + recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision para lineas de texto, sin contexto de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre corpus Pinkas, escritura hebrea historica) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificacion CTC, el esquema clasico para HTR de lineas: una pila convolucional extrae rasgos visuales de la imagen de la linea y una capa recurrente modela la secuencia antes de la proyeccion a caracteres con perdida CTC. El modelo parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k` y se ajusta con semilla 42 sobre 136 lineas reales del Pinkas provenientes de 6 paginas de adaptacion, con aumento de datos activado mediante `exp42_pinkas/pinkas_augment.py`.

Los datos proceden del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, licencia CC-BY-4.0). El entrenamiento es de ajuste fino supervisado con CTC; la model card no menciona RLHF, DPO ni tecnicas de decodificacion especulativa. La evaluacion reportada se hace con decodificacion voraz (greedy) sobre 3 paginas de desarrollo con contraste estirado.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas (HTR) mediante CTC.
- Transcripcion de escritura historica del corpus Pinkas.
- Salida de secuencias de caracteres alineadas con la imagen de entrada.
- Aumento de datos en entrenamiento para robustez ante variaciones de trazo y contraste.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.
- Capacidades multilingues: no documentadas; el entrenamiento se limita al corpus Pinkas.

## Casos de uso

- Digitalizacion de registros comunitarios historicos: el modelo transcribe lineas manuscritas del Pinkas, lo que permite indexar y buscar contenido en archivos hasta ahora solo en papel.
- Investigacion en HTR historico: sirve como linea base reproducible (semilla 42, checkpoint previo identificado) para comparar variantes de aumento de datos y ajuste fino.
- Prototipado de pipelines de transcripcion con recursos minimos: sus 5,3 millones de parametros permiten ejecutarlo en CPU o en GPU de gama baja para pruebas de concepto.
- Etiquetado asistido de corpus: las predicciones sobre paginas de desarrollo (`dev_predictions.tsv`) pueden usarse como preanotacion para revision humana.
- Evaluacion de robustez ante contraste: al haberse evaluado con contraste estirado, sirve para estudiar como afecta el preprocesado a la tasa de error.
- Docencia y experimentacion en CTC: su tamano reducido y su licencia MIT lo hacen adecuado para practicas de reconocimiento de secuencias con CTC.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1459 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |
| WER | 0,4761 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) porque no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parametros, el modelo cabe holgadamente en menos de 1 GB en precision completa.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU de consumo: si, en practicamente todas, y tambien en CPU.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere el codigo de inferencia del autor (no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de HTR con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Modelo experimental de un unico autor, con 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion.
- Entrenado con solo 136 lineas reales de 6 paginas; la generalizacion a otras manos, epocas o estilos de escritura es incierta.
- El CER de 0,1459 y el WER de 0,4761 implican una tasa de error de palabra elevada; no es adecuado para transcripcion sin revision humana.
- El WER cercano al 48 % sugiere que la salida requiere correccion posterior en la mayoria de palabras.
- No hay informacion sobre sesgos; al operar sobre un corpus historico concreto, puede heredar sesgos de representacion del mismo.
- Riesgo de alucinacion: en CTC no hay generacion libre, pero el modelo puede producir caracteres espurios o saltarse segmentos en lineas degradadas.
- Restricciones de licencia: MIT para los pesos; el corpus Pinkas subyacente es CC-BY-4.0, por lo que conviene atribuir la fuente de datos.
- No se documentan idiomas soportados ni cuantizaciones; la integracion en produccion exige adaptar el codigo de inferencia del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k6p
- Checkpoint previo: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k
- Dataset Pinkas (Zenodo 2019): https://zenodo.org/records/3235201 (referencia citada en la model card; URL no verificada en la informacion disponible)
