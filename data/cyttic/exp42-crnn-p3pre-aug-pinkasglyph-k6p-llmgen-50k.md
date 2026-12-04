# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k`, publicado por el autor `cyttic` en Hugging Face, es un reconocedor de texto manuscrito basado en una red neuronal convolucional recurrente (CRNN) con capa de decodificacion CTC. No es un modelo de lenguaje generativo pese a lo que sugiere el sufijo "llmgen" del identificador: se trata de un experimento (exp42, run `crnn_p3pre_aug_k6`) orientado al reconocimiento optico de caracteres (OCR) sobre escritura manuscrita historica, en concreto sobre el dataset Pinkas.

El modelo se ha entrenado desde cero (pretrain from scratch) con semilla 42 sobre un conjunto sintetico denominado `cyttic/heb-pinkasglyph-k6p-llmgen-50k`, con aumentacion de datos activada durante el entrenamiento. El objetivo del experimento es evaluar la viabilidad de un lector CTC sobre glifos sinteticos derivados del corpus Pinkas, un conjunto de registros manuscritos hebreos historicos publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019).

Con 5.329.926 parametros, es un modelo muy pequeno, disenado para una tarea de vision por computador especializada y no para generacion de texto general. Su relevancia es acotada al ambito de la investigacion en reconocimiento de escritura historica y a la validacion de pipelines de datos sinteticos para OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes publicadas) |
| Idiomas soportados | no disponible (orientado a escritura manuscrita hebrea historica segun el dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, un esquema clasico en reconocimiento de texto en imagen: capas convolucionales para extraer rasgos visuales de la linea de texto, seguidas de capas recurrentes que modelan la secuencia y una capa de decodificacion CTC que alinea la salida con la transcripcion sin necesidad de segmentacion explicita a nivel de caracter.

El entrenamiento parte desde cero (sin pesos preentrenados) con semilla 42 sobre el conjunto sintetico `cyttic/heb-pinkasglyph-k6p-llmgen-50k`, compuesto por glifos generados a partir del corpus Pinkas. Se aplico aumentacion de datos en tiempo de entrenamiento mediante el modulo `exp42_pinkas/pinkas_augment.py`. Los datos fuente originales proceden del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se dispone de informacion sobre el numero de tokens o muestras de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO, que no aplican a una tarea de OCR supervisado.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas de texto (OCR a nivel de linea).
- Transcripcion de glifos de escritura hebrea historica derivados del corpus Pinkas.
- Decodificacion greedy CTC sobre imagenes de entrada.
- Robustez parcial ante variaciones mediante el entrenamiento con aumentacion de datos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo multilingue de generacion de texto.
- No dispone de modo de razonamiento (thinking), vision general ni audio.

## Casos de uso

- Digitalizacion de registros manuscritos historicos: el modelo puede transcribir lineas de texto de documentos del corpus Pinkas, facilitando la conversion de archivos historicos a texto consultable.
- Investigacion en OCR historico: sirve como linea base reproducible (semilla fija, datos sinteticos documentados) para comparar variantes de arquitectura CRNN y estrategias de aumentacion.
- Validacion de pipelines de datos sinteticos: permite medir hasta que punto glifos generados sinteticamente (`heb-pinkasglyph-k6p-llmgen-50k`) son utiles para entrenar un lector CTC real.
- Prototipado academico de bajo coste: con 5,3 millones de parametros puede ejecutarse en hardware modesto para experimentos exploratorios.
- Analisis de genealogia y archivos comunitarios: transcripcion asistida de libros de registro (pinkasim) para su indexacion y busqueda.
- Estudio de robustez mediante aumentacion: el modulo de aumentacion permite analizar el impacto de transformaciones de imagen en la tasa de error de caracteres.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas sobre el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0,3275 |
| WER (word error rate) | 0,8448 |
| Conjunto de evaluacion | 3 paginas / 108 lineas (dev) |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en safetensors de 32 bits, dado el tamano de 5,3 millones de parametros.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien puede ejecutarse en CPU para inferencia por lotes.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090, etc.) y en entornos sin GPU dedicada.
- Opciones de despliegue: carga directa con PyTorch o via `transformers` si el autor expone la configuracion; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un CRNN CTC).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, podria compararse con otros lectores CTC para escritura historica (por ejemplo, variantes CRNN entrenadas sobre IAM o READ), pero no se han aportado metricas que permitan una comparacion rigurosa.

| Modelo | Parametros | Tarea | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k | 5.329.926 | OCR manuscrito (Pinkas) | MIT | CER 0,3275 / WER 0,8448 (dev) |
| Alternativas CRNN para escritura historica | no disponible | OCR manuscrito | no disponible | no disponible |

## Limitaciones y advertencias

- El CER de 0,3275 y el WER de 0,8448 sobre solo 108 lineas indican un rendimiento bajo y una evaluacion estadisticamente fragil; no debe considerarse listo para produccion.
- El modelo se entrena exclusivamente sobre glifos sinteticos derivados del corpus Pinkas; su generalizacion a otros dominios, idiomas o estilos de escritura es muy limitada.
- No es un modelo de lenguaje: el sufijo "llmgen" del identificador hace referencia al generador de datos sinteticos, no a capacidades generativas de texto.
- Riesgo de alucinacion en el sentido de transcripciones incorrectas sin señal de confianza calibrada; la decodificacion greedy no aporta puntuaciones fiables.
- Sesgos potenciales derivados del corpus de entrenamiento (periodo historico, caligrafia concreta, convenciones ortograficas del hebreo historico).
- Licencia MIT permite uso comercial, pero los datos fuente Pinkas estan bajo CC-BY-4.0 y deben atribuirse a Rabaev, Kurar Barakat y El-Sana (2019).
- No se documentan limitaciones de contexto ni de idioma mas alla de las derivadas de la tarea de OCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k
- Dataset sintetico referenciado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k6p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.
