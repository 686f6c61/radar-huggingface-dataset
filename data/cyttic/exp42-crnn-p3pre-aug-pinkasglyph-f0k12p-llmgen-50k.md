# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k

## Resumen

exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k es un modelo de reconocimiento óptico de caracteres (OCR) de manuscritos hebreos históricos, desarrollado por el autor cyttic bajo el identificador de experimento exp42. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de decodificación CTC, entrenada desde cero (pretrain from scratch) sobre un conjunto sintético de glifos hebreos denominado cyttic/heb-pinkasglyph-f0k12p-llmgen-50k, con semilla 42. No es un modelo de lenguaje generativo pese a la terminación "llmgen" del identificador del dataset, sino un lector de líneas de texto (line-level reader) orientado a la transcripción de páginas del corpus Pinkas.

El modelo tiene 5.329.926 parámetros totales (aproximadamente 5,3 millones) y se distribuye en formato safetensors con licencia MIT. Fue creado y actualizado el 4 de diciembre de 2026, cuenta con 0 descargas y 0 likes, y el tamaño del repositorio es de 0,0 GB. Su relevancia actual es acotada y de nicho: se enmarca en la investigación sobre digitalización y transcripción automática de manuscritos hebreos históricos, un dominio con escasez de datos anotados y donde el uso de datos sintéticos aumentados es una estrategia habitual.

La model card reporta un rendimiento sobre un conjunto de desarrollo de 3 páginas y 108 líneas, con normalización de contraste y decodificación greedy: CER de 0,2638 y WER de 0,7688. Estos valores indican un sistema en fase experimental, con un error de carácter superior al 26 %, adecuado para investigación y no para producción sin supervisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con capa de decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de line-level OCR, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es hebreo historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificacion CTC, un diseno clasico para reconocimiento de texto en imagen: una pila convolucional extrae caracteristicas visuales de la linea de texto, una capa recurrente modela la secuencia y la salida se alinea con la transcripcion mediante CTC, lo que evita la necesidad de segmentacion a nivel de caracter. El entrenamiento parte desde cero (pretrain from scratch), sin inicializacion a partir de un modelo previo, con semilla 42.

El conjunto de entrenamiento es sintetico: cyttic/heb-pinkasglyph-f0k12p-llmgen-50k, con 50.000 muestras segun el identificador. Se aplico aumento de datos en tiempo de entrenamiento mediante el modulo exp42_pinkas/pinkas_augment.py. La validacion se realizo con un esquema de rotacion (A1 rotation fold 0), reservando como paginas no vistas (held-out) las paginas pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. Los datos reales provienen del corpus Pinkas (Rabaev, Kurar Barakat y El-Sana, The Pinkas Dataset, Zenodo 2019, licencia CC-BY-4.0). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento de texto manuscrito hebreo a nivel de linea (line-level OCR) mediante decodificacion CTC.
- Transcripcion de paginas del corpus historico Pinkas, incluidas variantes con contraste estirado.
- Entrenamiento con datos sinteticos de glifos hebreos, lo que permite generar lineas de texto plausibles para aumento.
- Robustez parcial a variaciones introducidas por el aumento de datos en tiempo de entrenamiento (rotacion, entre otras transformaciones del modulo pinkas_augment.py).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo de razonamiento explicito.
- No se documenta capacidad multilingue; el dominio es el hebreo historico.

## Casos de uso

- Digitalizacion de archivos historicos hebreos: el modelo transcribe lineas de manuscritos del corpus Pinkas y puede integrarse en un pipeline de digitalizacion que procese pagina a pagina y genere transcripciones preliminares para revision humana.
- Investigacion en OCR de escritura manuscrita: sirve como linea base reproducible (semilla 42, rotacion A1 fold 0) para comparar estrategias de aumento de datos y entrenamiento sintetico en dominios con pocos datos anotados.
- Generacion de datos sinteticos de entrenamiento: el identificador del dataset asociado (heb-pinkasglyph-f0k12p-llmgen-50k) sugiere su uso para producir muestras sinteticas de glifos hebreos que alimenten modelos de OCR de mayor tamano.
- Anotacion asistida de corpus: dado su CER de 0,2638, puede emplearse para preanotar lineas y reducir el coste de transcripcion manual, con correccion posterior por parte de expertos.
- Estudio de robustez a transformaciones de imagen: el modulo de aumento permite evaluar como afectan rotaciones y cambios de contraste a la tasa de error de caracter en escritura historica.
- Prototipado academico de bajo coste: con 5,3 millones de parametros, el modelo puede entrenarse y ejecutarse en hardware modesto, lo que lo hace adecuado para laboratorios con recursos limitados que investiguen OCR historico.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,2638 |
| WER (dev) | 0,7688 |
| Paginas dev | 3 |
| Lineas dev | 108 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros sistemas de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5,3 millones de parametros, el modelo en precision completa ocupa del orden de decenas de megabytes, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo, RTX 3060, RTX 4090) es suficiente; tambien es viable en CPU para inferencia por lotes.
- Cabe en GPU consumer: si, sin restricciones practicas por tamano.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo CRNN+CTC y no un transformer generativo, requeriria un runtime de OCR especifico (por ejemplo, PyTorch con el codigo de pre/postprocesado del autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia cualitativa, los sistemas de OCR de manuscritos historicos habituales (Kraken, Calamari, OCRopus o modelos Transformer de vision como TrOCR) operan en rangos de parametros muy superiores y sobre dominios linguisticos distintos. La comparacion concreta con estos sistemas no puede establecerse sin resultados publicados del modelo evaluado sobre los mismos conjuntos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k | 5,3 M | no aplica (OCR de linea) | CER 0,2638 / WER 0,7688 en dev | MIT | Hugging Face |
| Alternativas de OCR historico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento experimental: CER de 0,2638 y WER de 0,7688 sobre solo 3 paginas de desarrollo; el error es elevado para uso automatico sin revision humana.
- Evaluacion limitada: el conjunto de desarrollo es muy pequeno (108 lineas) y no se reportan resultados sobre los conjuntos held-out completos ni sobre otros corpus.
- Dominio restringido: entrenado sobre glifos sinteticos y paginas del corpus Pinkas; es probable que generalice mal a otras manos, epocas o tradiciones de escritura hebrea.
- Dependencia de datos sinteticos: el entrenamiento desde cero sobre datos generados puede introducir sesgos hacia las particularidades del generador de glifos.
- Riesgo de alucinacion de caracteres: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas, especialmente en lineas con bajo contraste o deterioro.
- Idiomas: no se documenta soporte multilingue; el uso fuera del hebreo historico no esta validado.
- Licencia MIT: permite uso comercial, pero los datos de entrenamiento derivan del corpus Pinkas (CC-BY-4.0), por lo que deben respetarse las condiciones de atribucion de dicho corpus.
- Sin senales de adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por terceros.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, razonamiento, codigo ni tareas conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k
- Dataset sintetico asociado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-f0k12p-llmgen-50k (referenciado en la model card; disponibilidad no verificada)
- The Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, sin URL directa en la informacion disponible.
