# cyttic/exp42-crnn-hhdaugft-aug-f1k12p

## Resumen

`exp42-crnn-hhdaugft-aug-f1k12p` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Se trata de un fine-tuning del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` (semilla 42) orientado a la lectura de líneas de manuscritos históricos del dataset Pinkas, con 374 líneas reales procedentes de 12 páginas adaptadas.

El modelo está pensado para la transcripción de texto manuscrito en documentos históricos, un problema relevante en humanidades digitales y archivos patrimoniales donde los OCR genéricos fallan por la variabilidad de la escritura manual. Con 5.329.926 parámetros, es un modelo compacto, entrenado con aumento de datos en tiempo de entrenamiento (rotación, pliegue A1) y validado sobre tres páginas de desarrollo (108 líneas) con un CER de 0,1092 y un WER de 0,3555.

Su interés radica en que demuestra un flujo de trabajo reproducible para adaptar un lector CTC a un corpus manuscrito concreto con recursos limitados, y se distribuye con licencia MIT junto con artefactos de evaluación (`results.json`, `dev_predictions.tsv` y el log de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision para lineas de texto, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con decodificacion CTC, el esquema clasico para reconocimiento de texto en imagen: un extractor de caracteristicas convolucional procesa la imagen de la linea manuscrita, una capa recurrente modela la secuencia y la cabeza CTC produce la transcripcion sin necesidad de segmentacion previa a nivel de caracter. El checkpoint es un fine-tuning de `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 42, entrenado sobre 374 lineas reales del dataset Pinkas correspondientes a 12 paginas adaptadas.

El entrenamiento incorpora aumento de datos en tiempo de entrenamiento mediante el modulo `exp42_pinkas/pinkas_augment.py`, con una transformacion de rotacion ("A1 rotation fold 1"). Las paginas retenidas para evaluacion son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se dispone de informacion sobre el numero total de tokens o muestras de entrenamiento, la composicion completa del dataset ni el uso de tecnicas de refinamiento como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (transcripcion OCR a nivel de linea).
- Decodificacion CTC greedy, utilizada en la evaluacion de desarrollo.
- Adaptacion a un dominio especifico: manuscritos historicos del corpus Pinkas.
- Aumento de datos integrado en el pipeline de entrenamiento (rotacion A1 fold 1).
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni vision general.
- No soporta tool calling, function calling ni comportamiento de agente.
- No hay informacion sobre capacidades multilingues ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Transcripcion de archivos historicos: el modelo puede procesar lineas segmentadas de manuscritos del corpus Pinkas para generar transcripciones automaticas, reduciendo el trabajo manual de paleografos en proyectos de digitalizacion patrimonial.
- Humanidades digitales y corpus linguisticos: integrado en pipelines de indexacion de documentos historicos, permite convertir imagenes de lineas en texto buscable para analisis posterior con herramientas de procesamiento del lenguaje.
- Evaluacion de pipelines OCR sobre manuscritos: al incluir `dev_predictions.tsv` y `results.json`, sirve como referencia reproducible para comparar estrategias de aumento de datos o arquitecturas CRNN en el mismo dominio.
- Prototipado de lectores CTC para nuevos corpus: el flujo de fine-tuning desde `optionb-crnn-hhdonly-aug-s42` puede replicarse con otras colecciones manuscritas etiquetadas a nivel de linea.
- Sistemas de bajo coste en archivos locales: con 5,3 millones de parametros, el modelo puede ejecutarse en CPU o en GPU consumer para digitalizacion en instalaciones con recursos limitados.
- Investigacion en reconocimiento de escritura historica: sirve como baseline para estudiar el efecto de la rotacion A1 y otras aumentaciones sobre el CER y el WER en manuscritos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1092 | Dev: 3 paginas, 108 lineas, contrast-stretched, greedy |
| WER | 0,3555 | Dev: 3 paginas, 108 lineas, contrast-stretched, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 5,3 millones de parametros, el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: si, por el reducido numero de parametros.
- Opciones de despliegue: no se indican en la model card; al estar en formato safetensors, requiere cargar los pesos con PyTorch u otro framework compatible. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia del mismo autor, el checkpoint base `cyttic/optionb-crnn-hhdonly-aug-s42` es el punto de partida del fine-tuning, pero no se han facilitado sus metricas para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-f1k12p | 5.329.926 | no aplica | CER 0,1092 / WER 0,3555 (dev) | MIT | Hugging Face |
| cyttic/optionb-crnn-hhdonly-aug-s42 | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros modelos CRNN/OCR | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en lineas manuscritas del corpus Pinkas; su rendimiento fuera de ese dominio no esta documentado.
- El WER de 0,3555 en desarrollo indica un margen de error considerable en la transcripcion a nivel de palabra, por lo que se recomienda revision humana en usos criticos.
- La evaluacion se realizo sobre solo 3 paginas y 108 lineas, una muestra pequena que limita la generalizacion de las metricas.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento con escrituras distintas a la del corpus de entrenamiento.
- La licencia MIT permite uso comercial, pero el dataset Pinkas subyacente se distribuye bajo CC-BY-4.0, lo que exige atribucion en productos derivados.
- No se especifican requisitos de preprocesado (segmentacion de lineas, contraste) mas alla de la nota "contrast-stretched" usada en la evaluacion.
- No hay informacion sobre cuantizacion ni formatos de despliegue alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f1k12p
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.
