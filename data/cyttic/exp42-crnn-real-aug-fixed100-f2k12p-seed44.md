# cyttic/exp42-crnn-real-aug-fixed100-f2k12p-seed44

## Resumen

El modelo `exp42-crnn-real-aug-fixed100-f2k12p-seed44`, publicado por el usuario `cyttic` en Hugging Face, es un lector OCR basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC. Se trata de una ejecucion piloto del proyecto interno "exp42" (run `crnn_f2k12p_real_aug_fixed100_s44`) entrenada con 326 lineas reales del dataset Pinkas, un corpus de manuscritos historicos en hebreo alojado en Zenodo (Rabaev, Kurar Barakat y El-Sana, 2019, licencia CC-BY-4.0).

El modelo se ha afinado desde cero (finetune from scratch) con semilla 44 sobre las paginas de adaptacion del split `12 adapt page(s)` y con aumentacion de datos activada en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py` (rotacion A1, pliegue 2). El entrenamiento siguio un calendario fijo de 100 epocas sin seleccion de modelo por pagina de desarrollo, lo que facilita la reproducibilidad del experimento: las paginas de dev (3 paginas, 108 lineas, con estirado de contraste y decodificacion voraz) no intervinieron en ninguna decision, y se mantuvieron reservadas 6 paginas de prueba (`Page 112_2`, `Page 127_2`, `Page 131_1`, `Page 116_2`, `Page 105_2` y `Page 113_1`).

Su relevancia es acotada pero util: sirve como referencia reproducible para tareas de reconocimiento de texto manuscrito en escrituras historicas con pocos datos anotados, y aporta metadatos concretos de calidad (CER y WER en dev) junto con el log de entrenamiento y las predicciones de dev en el repositorio. Con 5.329.926 parametros, es un modelo pequeno orientado a inferencia ligera, no a proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC para lectura de lineas de texto manuscrito |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision por lineas, no de lenguaje autoregresivo) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible en metadatos del Hub; la model card indica entrenamiento con manuscritos del dataset Pinkas (escritura hebrea historica) |
| Licencia | MIT |
| Formato de pesos | safetensors (acompanado de `results.json`, `dev_predictions.tsv` y train log en el repositorio) |

## Arquitectura y entrenamiento

El modelo es un CRNN clasico para reconocimiento de texto en imagenes de linea: una pila convolucional extrae caracteristicas visuales, una capa recurrente modela la secuencia y la salida se decodifica con CTC, lo que permite alinear la imagen con la transcripcion sin segmentacion explicita a nivel de caracter. El run corresponde a la variante `f2k12p` (posible referencia al split de 12 paginas de adaptacion), semilla 44 y "finetune from scratch" sobre 326 lineas reales del dataset Pinkas.

El entrenamiento uso aumentacion de datos activa en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) con rotacion A1 sobre el pliegue 2, y un calendario fijo de 100 epocas hasta el modelo final. No se aplico seleccion de hiperparametros ni de checkpoint a partir de las paginas de desarrollo, de modo que las 3 paginas de dev (108 lineas, procesadas con estirado de contraste y decodificacion voraz) funcionan como estimacion honesta de generalizacion. No se documentan en la model card el numero de tokens de entrenamiento (el modelo no es de lenguaje), la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO (no aplicables a un lector OCR).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en imagenes de lineas, con salida de transcripcion decodificada mediante CTC.
- Decodificacion voraz (greedy) documentada para la evaluacion en desarrollo.
- Entrada de imagenes monocromas con preprocesado simple (estirado de contraste) comprobado en las paginas de desarrollo.
- Inferencia ligera: 5,3 millones de parametros y pesos en `safetensors`.
- No soporta tool calling, function calling, modo agente ni razonamiento multi-paso: no es un modelo de lenguaje conversacional.
- Capacidades multilingues: no confirmadas; el entrenamiento se limita al dataset Pinkas de manuscritos historicos en escritura hebrea.
- Reproducibilidad: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento para auditar el run.

## Casos de uso

- Digitalizacion de archivos historicos en escritura hebrea: aplicar el CRNN sobre recortes de lineas de documentos escaneados (por ejemplo, registros de la comunidadjudia medieval o moderna) para obtener borradores de transcripcion que luego revisarian paleografos.
- Generacion de texto de borrador para catalogacion bibliotecaria: procesar lotes de imagenes de lineas y exportar las predicciones a un formato interoperable (TSV, JSON) como primer paso de un pipeline de indexacion.
- Investigacion en HTR con pocos datos: el run sirve como linea base reproducible (semilla fija, 100 epocas, paginas de prueba reservadas) para comparar tecnicas de aumentacion de datos o de arquitectura CRNN sobre Pinkas.
- Desarrollo de aplicaciones de busqueda en corpora manuscritos: combinar el OCR con un indice de texto para permitir consultas aproximadas sobre colecciones escaneadas donde no existe transcripcion previa.
- Evaluacion de tecnicas de aumentacion (rotacion A1, pliegue 2) y de estrategias de decodificacion (voraz vs. otras) en tareas de reconocimiento de lineas: el log de entrenamiento y las predicciones de dev permiten analizar el impacto de cada decision.
- Prototipado en entornos con recursos limitados: con unos 5,3 M de parametros, el modelo es adecuado para probar flujos de HTR en CPU o en GPU de gama de entrada antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (paginas de desarrollo: 3 paginas, 108 lineas, estirado de contraste, decodificacion voraz):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1617 |
| WER (Word Error Rate) | 0,5082 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No se dispone de comparaciones con modelos alternativos para este run.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,3 millones de parametros en `safetensors` (precision no especificada), el modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no es necesario un acelerador de gama alta; cualquier GPU con al menos unos pocos GB de VRAM es suficiente (no se documentan requisitos oficiales).
- Cabe en GPU consumer: si, cualquier GPU consumer reciente (por ejemplo, series RTX 20/30/40 o inferiores) e incluso en CPU.
- Opciones de despliegue: no se documenta ninguna integracion con vLLM, llama.cpp, Ollama o TGI; al ser un CRNN de vision para OCR, lo habitual seria cargarlo con PyTorch u ONNX Runtime (no confirmado en la informacion proporcionada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-real-aug-fixed100-f2k12p-seed44` | 5.329.926 | no aplica | CER 0,1617 / WER 0,5082 en dev (108 lineas) | MIT | Hugging Face (0 descargas, 0 likes) |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados sobre modelos comparables en la informacion proporcionada; la comparativa queda pendiente de datos.

## Limitaciones y advertencias

- El modelo se ha entrenado solo con 326 lineas reales del dataset Pinkas y 12 paginas de adaptacion: su generalizacion fuera de ese dominio (otras escrituras, otras epocas, o incluso otras colecciones hebreas) es altamente incierta.
- El WER de desarrollo es 0,5082 (aproximadamente una de cada dos palabras con error) y el CER 0,1617; los resultados no son aptos para transcripcion sin revision humana.
- El modelo no es un modelo de lenguaje: no razona, no responde preguntas ni sigue instrucciones; solo transcribe imagenes de lineas.
- No hay datos publicados sobre sesgos, composicion exacta del dataset de entrenamiento ni comportamiento en idiomas distintos del hebreo.
- La licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas, Zenodo, CC-BY-4.0) imponen condiciones de atribucion que deben revisarse antes de usar el modelo en productos derivados.
- No se publican metricas en las paginas de prueba reservadas (6 paginas) en la model card; los resultados disponibles corresponden a dev y no deben interpretarse como rendimiento en produccion.
- El repositorio no incluye una version cuantizada ni documentacion de despliegue, por lo que la integracion depende del codigo del proyecto `exp42_pinkas` no publicado en el Hub.
- El modelo no cuenta con descargas ni likes (0 y 0) y fue creado el 27 de diciembre de 2026; su ecosistema de soporte es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f2k12p-seed44
- Dataset de referencia (citado en la model card): Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo, 2019, licencia CC-BY-4.0.
- Inclusiones del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log, `exp42_pinkas/pinkas_augment.py` (script de aumentacion, no enlazado).
