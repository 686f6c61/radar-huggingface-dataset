# cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k` es un modelo de reconocimiento automatico de escritura manuscrita (HTR, *handwritten text recognition*) publicado por el usuario cyttic en Hugging Face. Se trata de un lector CRNN con capa CTC, entrenado desde cero (sin pesos preentrenados) sobre un conjunto sintetico propio denominado `cyttic/heb-pinkasglyph-k3p-llmgen-50k`, generado a partir del alfabeto y las peculiaridades graficas del corpus Pinkas.

El modelo pertenece a la familia de experimentos «Pinkas pilot» (run `crnn_p3pre_k3`, semilla 42) y esta orientado a la transcripcion de texto manuscrito en documentos historicos del tipo Pinkas (registros comunitarios judios), con alfabeto hebreo segun la descripcion del dataset de referencia. Con apenas 5,3 millones de parametros, es un modelo pequeno pensado para investigacion y validacion de pipelines HTR, no para produccion generalista.

Su relevancia actual es limitada: se trata de un checkpoint experimental con metricas de desarrollo muy pobres (CER 0,5538 y WER 0,9975 sobre 3 paginas y 108 lineas), lo que indica que el entrenamiento aun no ha convergido a un nivel util. Resulta interesante como referencia reproducible de un pipeline sintetico de datos y como punto de partida para experimentos comparativos de HTR, no como herramienta operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con capa CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el corpus de referencia es de alfabeto hebreo; no declarado en la model card) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN con decodificacion CTC clasico: una pila convolucional extrae caracteristicas de la imagen de la linea o pagina manuscrita y una capa recurrente modela la secuencia antes de la salida CTC. El checkpoint corresponde al run `crnn_p3pre_k3`, con preentrenamiento desde cero (*pretrain from scratch*) y semilla 42. No se detalla en la informacion disponible el numero de capas, el tamano de los filtros, la dimension oculta de la capa recurrente ni la resolucion de entrada.

El entrenamiento utiliza el conjunto sintetico `cyttic/heb-pinkasglyph-k3p-llmgen-50k`, generado por el propio autor a partir de glifos y estadisticas del corpus Pinkas, con 50.000 muestras segun el nombre del dataset. Los datos reales de referencia provienen de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). No se declara el uso de RLHF, DPO ni tecnicas avanzadas de decodificacion especulativa; la evaluacion utiliza decodificacion greedy sobre paginas con contraste estirado (*contrast-stretched*).

## Capacidades

- Reconocimiento de texto manuscrito (*handwriting recognition*) mediante OCR secuencial con salida CTC.
- Transcripcion de lineas o regiones de texto a partir de imagenes de documentos historicos.
- Entrenamiento y evaluacion sobre datos sinteticos generados a partir de glifos del corpus Pinkas.
- Decodificacion CTC greedy, con soporte para salida alineada a nivel de caracter.
- Capacidad multilingue: no disponible; la model card no declara idiomas y el corpus de referencia es de alfabeto hebreo.
- Tool calling / function calling: no soportado (no es un modelo de lenguaje generativo general).
- Razonamiento multi-paso, agentes y modo thinking: no aplicable.
- Vision: si, en el sentido estricto de entrada de imagen para OCR; no es un VLM generativo.

## Casos de uso

- Digitalizacion de registros comunitarios historicos (Pinkas): el modelo puede transcribir imagenes de paginas a texto plano mediante decodificacion CTC, aunque las metricas actuales (CER 0,5538) solo lo hacen viable como prototipo de investigacion.
- Generacion de datos sinteticos de entrenamiento: el pipeline `heb-pinkasglyph-k3p-llmgen-50k` sirve para producir pares imagen-texto etiquetados que alimenten otros modelos HTR mas grandes.
- Estudio de transferencia desde datos sinteticos a reales: comparar el rendimiento del modelo entrenado solo con sintetico frente a checkpoints entrenados con datos reales de Pinkas permite cuantificar el dominio gap.
- Linea base de referencia en HTR de alfabeto hebreo: por su tamano reducido (5,3 M de parametros) es util como *baseline* ligero para comparar arquitecturas CRNN frente a transformers de vision o enfoques hibridos.
- Investigacion academica reproducible: el run documenta semilla, dataset, log de entrenamiento y predicciones de desarrollo (`dev_predictions.tsv`), lo que permite replicar el experimento de forma exacta.
- Prototipado de segmentacion y preprocesado: las paginas con «contrast-stretched» indican un pipeline de normalizacion de contraste que puede reutilizarse en tareas previas de OCR documental.
- Analisis de errores y depuracion de tokenizadores CTC: el WER de 0,9975 sugiere que el modelo apenas emite palabras validas, lo que lo convierte en un caso de estudio sobre fallos de convergencia en entrenamiento sintetico.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,5538 | Conjunto de desarrollo: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |
| WER | 0,9975 | Mismas condiciones |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; estas metricas no son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 5,3 M de parametros (aproximadamente 21 MB en FP32 y unos 10 MB en FP16), por lo que la inferencia cabe holgadamente en cualquier GPU o incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer (incluso integrada) es suficiente. Una RTX 4090 o A100 esta sobredimensionada para este modelo.
- Compatibilidad con GPU consumer: si, cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: no se especifican frameworks en la model card; al ser safetensors, se puede cargar con PyTorch, pero no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI (ninguno aplica de forma natural a un CRNN).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k | 5,3 M | no disponible | CER 0,5538 / WER 0,9975 (dev) | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas) |
| Alternativas HTR para hebreo historico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria; la comparativa queda incompleta por falta de datos.

## Limitaciones y advertencias

- Metricas de desarrollo muy bajas: CER del 55 % y WER del 99,75 % sobre solo 3 paginas, lo que evidencia que el modelo no produce transcripciones utilizables fuera de un contexto experimental.
- Evaluacion sesgada por el tamano de la muestra: 108 lineas de desarrollo son insuficientes para extraer conclusiones fiables de generalizacion.
- Sin idiomas declarados: aunque el corpus de referencia es de alfabeto hebreo, la model card no confirma la cobertura linguistica real.
- Dependencia de preprocesado especifico: las predicciones se han generado con imagenes «contrast-stretched»; no se garantiza el rendimiento sobre imagenes originales sin ese paso.
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial; obliga a atribucion, a compartir derivados bajo la misma licencia y no permite uso lucrativo, lo que restringe su integracion en productos.
- Riesgo de alucinacion: no aplica en sentido generativo, pero en OCR se traduce en sustituciones y omisiones de caracteres frecuentes con este nivel de CER.
- Sin soporte declarado de cuantizacion ni formatos de despliegue estandar (GGUF, ONNX), lo que complica su integracion en produccion.
- Modelo experimental con 0 descargas y sin documentacion de pipeline: `pipeline` no disponible en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k
- Dataset de referencia sintetico: `cyttic/heb-pinkasglyph-k3p-llmgen-50k` (en el Hub, sin URL directa en la informacion proporcionada)
- *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia bibliografica sin URL directa en la informacion proporcionada
- Ficheros incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv` y log de entrenamiento
