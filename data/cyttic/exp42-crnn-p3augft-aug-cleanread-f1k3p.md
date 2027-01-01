# cyttic/exp42-crnn-p3augft-aug-cleanread-f1k3p

## Resumen

El modelo `exp42-crnn-p3augft-aug-cleanread-f1k3p` es un modelo de reconocimiento óptico de caracteres (OCR) para texto manuscrito histórico, desarrollado por el usuario `cyttic` en el contexto del proyecto Pinkas (exp42). Se trata de un modelo CRNN (red neuronal convolucional recurrente) con decodificación CTC, especializado en la lectura de líneas manuscritas del dataset Pinkas. El modelo se obtiene mediante fine-tuning con semilla 42 a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k`, entrenado con 83 líneas reales de 3 páginas de adaptación.

El modelo resuelve la transcripción de líneas de escritura manuscrita histórica, un caso de uso relevante para digitalización de archivos, investigación humanística y preservación documental. Con un total de 5.329.926 parámetros, es un modelo compacto de propósito específico, diseñado para ejecutarse en infraestructura muy modesta. Su licencia MIT permite uso comercial sin restricciones atribucionales significativas.

El modelo se publica con los ficheros `model.safetensors`, `results.json`, `dev_predictions.tsv` y un log de entrenamiento. Las métricas de desarrollo publicadas son CER 0.1429 y WER 0.4692 sobre 3 páginas (108 líneas) de dev con contraste estirado y decodificación greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (convolucional recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (red neuronal convolucional recurrente) con decodificacion CTC para transcripción a nivel de línea: la componente convolucional extrae características visuales de la imagen de la línea manuscrita y la componente recurrente modela la secuencia de caracteres, que se decodifica sin necesidad de segmentación previa mediante CTC. El modelo tiene 5.329.926 parámetros.

El entrenamiento consiste en un fine-tuning (`read_f1_ft_s42`) con semilla 42 a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k`. Se utilizaron 83 líneas reales de 3 páginas de adaptación del corpus Pinkas. Se aplicó aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, concretamente la augmentación A1 (plegado/rotación) en la partición 1. Las páginas retenidas (held-out) son: pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). No se indica en la información disponible si se emplearon RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Reconocimiento de texto manuscrito histórico a nivel de línea (OCR de escritura cursiva/histórica) mediante CRNN + CTC.
- Transcripción sin segmentación explícita de caracteres gracias a la decodificación CTC.
- Tolerancia a variaciones de contraste mediante preprocesado (contraste estirado, según la evaluación publicada).
- Robustez frente a variaciones geométricas gracias al aumento de datos A1 (plegado/rotación).
- Fine-tuning ligero de adaptación a nuevas páginas o estilos con pocos datos (83 líneas de 3 páginas en este fine-tuning).
- No dispone de capacidad de generación de texto libre, razonamiento, código, matemáticas ni visión general: es un modelo especializado de OCR de líneas manuscritas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible (el corpus Pinkas es de manuscritos históricos en hebreo, pero la model card no declara idiomas y el tag de idiomas del Hub no está disponible).

## Casos de uso

- Digitalización de archivos históricos manuscritos: el modelo transcribe líneas de documentos del corpus Pinkas u otros manuscritos similares, permitiendo construir texto buscable a partir de imágenes escaneadas de archivos y bibliotecas.
- Investigación humanística y estudios documentales: transcripción automatizada de manuscritos para análisis filológico o histórico, sirviendo como primera pasada que después revisa un investigador.
- Preservación documental a gran escala: con solo ~5,3 M de parámetros, permite procesar lots de líneas segmentadas en entornos de bajo coste, ejecutando inferencia sobre CPU o GPU modestas sin depender de grandes API.
- Adaptación rápida a nuevos corpus: el flujo de fine-tuning con pocas líneas (83 líneas de 3 páginas) permite reentrenar el modelo para un archivo o escriba concreto en cuestión de minutos u horas, sin gran infraestructura.
- Automatización de pipelines de OCR para colecciones específicas: el modelo puede integrarse como componente de reconocimiento de líneas en un pipeline mayor donde la detección de líneas se haga con un modelo separado, reduciendo costes en volúmenes grandes.
- Baseline de investigación y experimentación: sirve como punto de partida reproducible (semilla 42, artefactos de evaluación `results.json`, `dev_predictions.tsv` y log de entrenamiento) para comparar arquitecturas CRNN frente a modelos de visión-lenguaje en OCR histórico.
- Evaluación comparativa de augmentation en OCR: el repo documenta las particiones y la augmentación A1, lo que permite reproducir y comparar el impacto del aumento de datos y del fine-tuning en CER/WER.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto evaluado |
|---|---|---|
| CER | 0.1429 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0.4692 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 5.329.926 parámetros, el modelo pesa del orden de decenas de megabytes en fp32/fp16; la VRAM necesaria es mínima y viene dominada por la imagen de entrada y los buffers de activación, no por los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100, H100 ni RTX 4090. Una GPU integrada o una GPU consumer de gama baja (por ejemplo, RTX 3050, GTX 1650) es más que suficiente.
- ¿Cabe en consumer GPU? Sí, con margen muy amplio; el modelo es apto incluso para inferencia en CPU.
- Opciones de despliegue: no disponible en la model card. Al publicarse en `safetensors`, la carga se haría con un framework compatible con safetensors (por ejemplo, PyTorch), integrando el pipeline de preprocesado y decodificación CTC del proyecto `exp42_pinkas`. No consta soporte empaquetado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-cleanread-f1k3p | 5.329.926 | no disponible | 0.1429 (dev propio) | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base del fine-tuning) |
| Modelos CRNN-CNN+CTC genericos (no disponibles en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de terceros en la información proporcionada para construir comparativas cuantitativas más allá del propio modelo base del fine-tuning.

## Limitaciones y advertencias

- Especialización muy estrecha: es un OCR CRNN de líneas manuscritas; no genera texto libre, no razona y no sirve para tareas de lenguaje general.
- Evaluación limitada: las métricas CER/WER se calculan sobre solo 3 páginas de dev (108 líneas) y con preprocesado específico (contraste estirado, decodificación greedy); el rendimiento real puede degradarse fuera de ese régimen.
- Corpus reducido: el clustering o la cobertura de estilos es reducido (83 líneas reales en el fine-tuning), lo que limita la generalización a otros escribas o formatos no presentes en el corpus Pinkas.
- Riesgo de alucinación de caracteres/ palabras: en OCR, la decodificación CTC greedy puede introducir sustituciones y omisiones; con WER 0.4692, la tasa de error a nivel de palabra es alta y se requiere revisión humana en producción.
- Idiomas: no disponibles en los metadatos ni en la model card; no se puede asumir cobertura multilingüe.
- Dependencia del preprocesado: el pipeline de adaptación (`exp42_pinkas/pinkas_augment.py`) y las condiciones de evaluación (contraste estirado) forman parte del rendimiento publicado; cambios en el preprocesado pueden alterar el resultado.
- Licencia: MIT en el modelo; los datos Pinkas son CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), con obligaciones de atribución sobre el corpus.
- Advertencia de producción: los artefactos de evaluación (`results.json`, `dev_predictions.tsv`, log de entrenamiento) son la única referencia de rendimiento; no existen informes independientes.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleanread-f1k3p
- Modelo base del fine-tuning: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f1k3p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/ (referencia citada en la model card; no se proporciona URL directa)
