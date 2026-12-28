# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed44

## Resumen

`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed44` es un modelo CRNN (red convolucional recurrente) con cabecera CTC para reconocimiento de texto manuscrito en lineas de imagenes historicas, desarrollado por el usuario cyttic. Pertenece al conjunto de experimentos "Pinkas pilot" (exp42), ejecucion `new_k3p_pre_s44` con semilla 44, y se ha entrenado desde cero (pretrain from scratch) sobre un conjunto sintetico propio denominado `cyttic/heb-pinkasglyph-recut-k3p-llmgen-50k`.

El modelo resuelve el problema de lectura automatica (OCR de escritura manuscrita, HTR) de lineas procedentes del corpus historico Pinkas, con augmentation activada en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). No es un modelo de lenguaje generativo: es un lector de lineas basado en arquitectura convolucional-recurrente con decodificacion CTC greedy, sin pipeline declarado en el Hub y con 5.329.926 parametros segun los metadatos de pesos.

Es relevante porque documenta un punto de partida reproducible y de codigo abierto (licencia MIT) para HTR sobre datos Pinkas, con metricas de desarrollo publicadas (CER 0.2709 y WER 0.7657 sobre 3 paginas y 108 lineas) y trazabilidad completa de datos, augmentation y semilla. Su utilidad practica es acotada: sirve como referencia experimental y como base para afinar o comparar variantes dentro de la misma serie de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (convolucional-recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision sobre lineas de imagen, no secuencial de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; el dominio de datos es manuscrito historico del corpus Pinkas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, orientada al reconocimiento de lineas de texto manuscrito: extraccion de caracteristicas convolucionales sobre la imagen de linea, modelado secuencial recurrente y decodificacion CTC. El modelo se ha entrenado desde cero (pretrain from scratch), sin inicializacion desde un modelo previo, con semilla 44 en la ejecucion `new_k3p_pre_s44`.

El entrenamiento utiliza el conjunto sintetico `cyttic/heb-pinkasglyph-recut-k3p-llmgen-50k` (50.000 muestras segun el nombre) y augmentation en tiempo de entrenamiento definida en `exp42_pinkas/pinkas_augment.py`. Los datos de evaluacion y referencia proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). El autor publica el registro de entrenamiento (`train log`) y una `results.json`, pero no detalla en la model card el numero total de tokens, la composicion exacta del dataset ni si hubo etapas de refinamiento adicionales. La evaluacion en desarrollo se realiza en modo greedy sobre 3 paginas (108 lineas) con contraste estirado.

## Capacidades

- Reconocimiento de lineas de texto manuscrito (HTR) mediante decodificacion CTC greedy sobre imagenes de linea.
- Tratamiento de imagenes con contraste estirado, segun la configuracion de evaluacion publicada.
- Entrenamiento sobre glifos sinteticos generados especificamente para el dominio Pinkas, lo que permite adaptacion a un estilo caligrafico concreto.
- No dispone de generacion de texto libre, razonamiento, codigo ni matematicas: no es un modelo de lenguaje.
- No hay soporte documentado de tool calling, function calling ni comportamiento de agente.
- No hay capacidades de thinking mode, audio ni vision general mas alla del OCR de lineas.
- Capacidades multilingues: no disponibles; el entrenamiento se asocia al corpus Pinkas y a un conjunto sintetico derivado.

## Casos de uso

- Lectura de lineas manuscritas del corpus Pinkas: el modelo transcribe lineas individuales extraidas de paginas historicas, util como base para pipelines de digitalizacion de documentos comunitarios historicos.
- Linea base experimental para HTR: sirve como referencia reproducible (semilla 44, dataset documentado, metricas publicadas) para comparar en un estudio interno frente a variantes de arquitectura o esquemas de augmentation.
- Generacion de datos sinteticos para entrenamiento: el modelo puede usarse para comprobar la calidad de transcripcion sobre muestras producidas con el mismo generador sintetico que alimenta el conjunto de entrenamiento.
- Evaluacion de augmentation: permite medir el efecto de `exp42_pinkas/pinkas_augment.py` manteniendo fijas semilla y datos, comparando sus predicciones en `dev_predictions.tsv` con ejecuciones sin augmentation.
- Prototipado de transcripcion asistida: con CER 0.2709 en desarrollo, resulta adecuado para entornos de investigacion donde se requiere transcripcion inicial marcada como borrador y revision humana posterior, no para salida final sin supervision.
- Estudio de robustez frente a contraste: al estar evaluado con contraste estirado en desarrollo, permite analizar como varian las metricas CER/WER segun el preprocesado de imagen.

## Benchmarks y rendimiento

Metricas publicadas por el autor en la model card (desarrollo, 3 paginas, 108 lineas, decodificacion greedy, contraste estirado):

| Conjunto | Lineas | CER | WER |
|---|---|---|---|
| Dev (3 paginas) | 108 | 0.2709 | 0.7657 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K o similares) en la informacion disponible, dado que no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 5.329.926 parametros en safetensors, el peso en precision de 32 bits rondaria los 21 MB y en 16 bits unos 11 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer, incluso en modelos de gama media.
- GPU recomendadas: cualquier GPU con suficiente memoria para el lote de imagenes de entrada; no hay recomendaciones del autor. Por tamano, una GPU integrada o una RTX de gama media son suficientes.
- Cabe en GPU consumer: si, por el tamano de parametros indicado, aunque el consumo real dependera del preprocesado de imagenes y del tamano de lote.
- Opciones de despliegue: no documentadas por el autor (vLLM, llama.cpp, Ollama o TGI no aplican a una CRNN con CTC con salida safetensors; el despliegue seria en PyTorch o via conversion a ONNX/TensorRT).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed44 | CRNN + CTC | 5.329.926 | no aplica | CER 0.2709 / WER 0.7657 (dev) | MIT | Hugging Face |
| Alternativas HTR (CRNN+CTC, Kraken, modelos LoA) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma tarea para una tabla cuantitativa.

## Limitaciones y advertencias

- Calidad insuficiente para transcripcion final sin revision: CER 0.2709 y WER 0.7657 en desarrollo implican un alto numero de errores por linea, y la evaluacion se limita a 3 paginas y 108 lineas, muestra pequena para conclusiones robustas.
- Sesgo de dominio: entrenado sobre un conjunto sintetico derivado del corpus Pinkas, su generalizacion fuera de ese estilo caligrafico y de ese generador de glifos no esta documentada.
- La evaluacion en desarrollo se realizo con contraste estirado; el rendimiento con imagenes sin ese preprocesado no se reporta.
- Licencia MIT: permite uso comercial, pero el corpus de referencia Pinkas Dataset tiene licencia CC-BY-4.0, que exige atribucion a Rabaev, Kurar Barakat y El-Sana.
- Repositorio sin descargas ni likes y de creacion y actualizacion en la misma fecha, por lo que no hay validacion de la comunidad.
- No es un modelo de lenguaje: no puede usarse para generacion de texto, razonamiento, codigo ni agentes, ni dispone de contexto textual de tipo LLM.
- No se han publicado resultados de benchmarks comparativos, ni datos de calibracion de confianza para decidir que lineas requieren revision humana.
- El tamano del repo es de 0.0 GB en los metadatos del Hub, dato incoherente con los 5.329.926 parametros declarados; conviene verificar los archivos reales antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k-seed44
- Conjunto sintetico citado: `cyttic/heb-pinkasglyph-recut-k3p-llmgen-50k` (referencia en la model card; URL no disponible)
- Corpus de referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) (URL no disponible)
- Otros enlaces (paper, blog, repositorio de codigo, demos): no disponibles en la informacion proporcionada
