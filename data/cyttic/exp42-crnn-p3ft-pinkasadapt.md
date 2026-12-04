# cyttic/exp42-crnn-p3ft-pinkasadapt

## Resumen

exp42-crnn-p3ft-pinkasadapt es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic dentro de la serie experimental "exp42". Se trata de un ajuste fino (fine-tuning) del modelo `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k` sobre 564 líneas reales del corpus Pinkas, distribuidas en 18 páginas de adaptación, con semilla 42.

El modelo no es un modelo de lenguaje generativo ni un transformer: es un lector de líneas de manuscritos históricos, entrenado específicamente para transcribir texto de documentos del corpus Pinkas (manuscritos hebreos históricos recopilados por Rabaev, Kurar Barakat y El-Sana). Su relevancia es acotada y experimental: se trata de un checkpoint de investigación con 5,3 millones de parámetros, sin descargas ni validación externa, orientado a tareas de transcripción de manuscritos dentro de un pipeline de investigación concreto.

Por su tamaño (5,3 M de parámetros) y su naturaleza CRNN-CTC, no compite con modelos de lenguaje generales; su utilidad está restringida a la transcripción de líneas del dominio Pinkas y a la experimentación académica en reconocimiento de escritura histórica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por lineas, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: manuscritos historicos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clasica para OCR de lineas: un extractor de caracteristicas convolucional seguido de capas recurrentes y una cabeza de salida con funcion de perdida CTC (Connectionist Temporal Classification), que permite alinear secuencias de imagenes con transcripciones sin segmentacion explicita a nivel de caracter. El checkpoint parte de un modelo preentrenado (`exp42-crnn-p3pre-pinkasglyph-llmgen-50k`) y se ajusta con 564 lineas reales del corpus Pinkas repartidas en 18 paginas de adaptacion.

El entrenamiento se realizo con semilla 42 y el autor reporta un conjunto de desarrollo de 3 paginas (108 lineas) con preprocesado de contraste estirado y decodificacion greedy. No se especifican en la informacion disponible el numero de tokens, la composicion completa del dataset de entrenamiento, ni si se aplicaron tecnicas de aumento de datos o regularizacion mas alla del ajuste fino. Los datos proceden del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0).

## Capacidades

- Reconocimiento de texto en lineas de manuscritos historicos del corpus Pinkas.
- Transcripcion de secuencias completas de linea mediante decodificacion CTC (greedy).
- Ajuste especifico al dominio Pinkas gracias al fine-tuning sobre 564 lineas reales.
- Trabajo con imagenes de linea preprocesadas (el autor reporta contraste estirado en el conjunto de desarrollo).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingues declaradas.
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Transcripcion de manuscritos historicos del corpus Pinkas: el modelo esta ajustado especificamente sobre lineas de este corpus, por lo que es adecuado para digitalizar paginas de este dominio concreto con un CER de referencia de 0,1223 en el conjunto de desarrollo.
- Investigacion en reconocimiento de escritura historica: sirve como checkpoint base para experimentos de adaptacion de dominio y comparacion de arquitecturas CRNN-CTC en documentos historicos.
- Pipeline de digitalizacion academica: puede integrarse como etapa de reconocimiento de lineas dentro de un flujo de segmentacion + transcripcion de paginas Pinkas.
- Evaluacion de preprocesado: el autor reporta resultados con contraste estirado, por lo que el modelo es util para estudiar el impacto del preprocesado de imagen en la tasa de error.
- Reproducibilidad experimental: al estar publicado con semilla 42, resultados y predicciones de desarrollo, permite reproducir y auditar el experimento.
- Punto de partida para fine-tuning posterior: al ser un ajuste fino de un modelo previo, puede servir como inicializacion para nuevas adaptaciones sobre subconjuntos del corpus.
- Docencia y prototipado en OCR historico: su tamano reducido (5,3 M de parametros) facilita su ejecucion en entornos con recursos limitados para pruebas academicas.

## Benchmarks y rendimiento

El autor reporta en la model card los siguientes resultados sobre el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1223 |
| WER (Word Error Rate) | 0,4265 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 5,3 M de parametros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en fp32).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una GTX 1650 o superior es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no se especifican en la informacion disponible; al ser un CRNN-CTC con pesos safetensors, requeriria un runtime compatible con la arquitectura (por ejemplo, PyTorch) y no es compatible con vLLM, llama.cpp ni Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (OCR de manuscritos historicos con arquitectura CRNN-CTC) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo experimental de investigacion: 0 descargas y 0 likes en Hugging Face; sin validacion externa.
- Dominio muy restringido: ajustado exclusivamente sobre lineas del corpus Pinkas; el rendimiento fuera de ese dominio no esta caracterizado.
- WER elevado (0,4265) en el conjunto de desarrollo, lo que implica que casi la mitad de las palabras presentan algun error; el CER de 0,1223 indica errores a nivel de caracter.
- Resultados medidos sobre solo 3 paginas (108 lineas) de desarrollo, por lo que la varianza estadistica es alta.
- No es un modelo de lenguaje: no genera texto libre, no razona y no soporta tool calling ni agentes.
- Idiomas soportados no declarados; no debe asumirse capacidad multilingue.
- Licencia MIT para el modelo, pero los datos de entrenamiento proceden del Pinkas Dataset con licencia CC-BY-4.0, lo que puede requerir atribucion en usos derivados.
- Riesgo de alucinacion en el sentido de transcripciones incorrectas o caracteres espurios, inherente a la decodificacion CTC greedy.
- No se especifican limitaciones de contexto porque el modelo opera sobre imagenes de linea, no sobre secuencias de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-pinkasadapt
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/3234345 (referencia citada en la model card; no se proporciona URL exacta en la informacion disponible)
