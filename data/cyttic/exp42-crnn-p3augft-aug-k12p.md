# cyttic/exp42-crnn-p3augft-aug-k12p

## Resumen

exp42-crnn-p3augft-aug-k12p es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito desarrollado por el grupo cyttic, especializado en la lectura de texto hebreo histórico manuscrito del denominado corpus Pinkas. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, no de un modelo de lenguaje generativo: su función es transcribir imágenes de líneas de texto manuscrito a secuencias de caracteres. El modelo es un fine-tuning del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k`, entrenado con 326 líneas reales del Pinkas Dataset sobre 12 páginas adaptadas, con aumento de datos activado durante el entrenamiento.

Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy específica dentro del ámbito de las humanidades digitales: la transcripción automática de manuscritos hebreos históricos. Su relevancia radica en que aborda un problema de nicho (paleografía hebrea manuscrita) donde los modelos OCR genéricos rinden mal, y lo hace con un coste computacional mínimo. La licencia MIT permite uso comercial sin restricciones, aunque el modelo hereda las limitaciones del corpus de entrenamiento.

La información disponible es escasa: no se publican detalles sobre arquitectura interna más allá de la designación CRNN+CTC, ni sobre composición exacta del dataset de preentrenamiento, ni benchmarks comparativos con otros sistemas OCR. Los únicos datos de rendimiento son los de validación en el conjunto de desarrollo del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolutional recurrent neural network) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR, no generativo; procesa lineas de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | hebreo manuscrito historico (corpus Pinkas); no se declaran otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN con decodificación CTC, una arquitectura clásica en OCR de secuencias: una pila de capas convolucionales extrae características visuales de la imagen de la línea de texto, una capa recurrente modela la secuencia temporal de esas características y la cabeza CTC produce la transcripción sin necesidad de segmentación explícita a nivel de carácter. El identificador del run (`crnn_p3augft_aug_k12_s42`) indica fine-tuning con aumento de datos activado, semilla 42 y configuración de 12 páginas adaptadas.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` y se ajusta con 326 líneas reales de 12 páginas adaptadas del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). El aumento de datos se aplica mediante el script `exp42_pinkas/pinkas_augment.py`. No se especifican en la información disponible el número de épocas, la tasa de aprendizaje, el tamaño del lote ni la composición del corpus de preentrenamiento más allá de su nombre. No se menciona uso de RLHF ni DPO, lo cual es coherente con una tarea de transcripción supervisada.

## Capacidades

- Transcripción de líneas de texto manuscrito hebreo histórico a secuencia de caracteres mediante decodificación CTC.
- Reconocimiento de glifos del corpus Pinkas (paleografía hebrea manuscrita) en imágenes de línea preprocesadas.
- Funciona sobre imágenes con contraste estirado (contrast-stretched), según la configuración de evaluación reportada.
- Decodificación greedy CTC para inferencia.
- No soporta tool calling ni function calling (no es un modelo generativo).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües declaradas más allá del hebreo del corpus.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera del OCR.

## Casos de uso

- Digitalización de archivos históricos hebreos: transcripción automática de líneas manuscritas del corpus Pinkas para proyectos de humanidades digitales, aprovechando el ajuste específico al estilo caligráfico de estos documentos.
- Creación de índices buscables en bibliotecas de manuscritos: el modelo convierte imágenes de línea en texto que puede indexarse y consultarse, reduciendo el trabajo manual de catalogación.
- Investigación paleográfica asistida: generación de transcripciones preliminares que el investigador corrige, acelerando el estudio de variantes gráficas en manuscritos hebreos.
- Preservación digital de patrimonio documental: procesamiento por lotes de colecciones escaneadas con un modelo de 5,3 M de parámetros que puede ejecutarse en CPU o GPU modesta.
- Entrenamiento de pipelines OCR especializados: uso como componente de reconocimiento en un sistema mayor (detección de líneas + reconocimiento) para documentos históricos hebreos.
- Fine-tuning posterior sobre nuevos corpus: al ser un checkpoint pequeño con licencia MIT, sirve como base para adaptar el reconocimiento a otras colecciones manuscritas hebreas con pocos datos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de validación en el conjunto de desarrollo del autor (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0.1032 |
| WER (word error rate) | 0.3499 |
| Conjunto de evaluacion | 3 paginas de desarrollo, 108 lineas |
| Decodificacion | greedy CTC |

No se han publicado resultados comparativos con otros sistemas OCR (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parámetros); en la práctica, el cuello de botella es la memoria de activaciones de las capas convolucionales sobre imágenes de línea, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: al ser un modelo CRNN en safetensors, requiere el código de inferencia del autor (no se publican scripts en la información disponible); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos transformer generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera procesamiento en tiempo real o superior por línea en GPU consumer.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los sistemas OCR de referencia para manuscritos históricos (como Kraken, Transkribus o Calamari) no aparecen mencionados ni comparados en la model card. No disponible.

## Limitaciones y advertencias

- El modelo está entrenado específicamente sobre el corpus Pinkas (hebreo manuscrito histórico); su rendimiento fuera de ese dominio caligráfico y de ese idioma es desconocido y probablemente deficiente.
- El CER de 0,1032 y el WER de 0,3499 se midieron sobre solo 3 páginas de desarrollo (108 líneas) del propio autor, lo que supone una muestra pequeña y un posible sesgo de selección; no hay validación externa.
- El WER de aproximadamente 0,35 implica que más de un tercio de las palabras contienen algún error, lo que exige revisión humana en aplicaciones de producción.
- La evaluación se realizó con imágenes de contraste estirado y decodificación greedy; el comportamiento con otros preprocesados o decodificadores no está documentado.
- No se declaran sesgos conocidos ni evaluación de robustez frente a ruido, rotaciones o variaciones de escritor.
- Riesgo de alucinación: en OCR CTC el modelo puede producir caracteres espurios o suprimir glifos en zonas de baja legibilidad, sin señal de confianza documentada.
- La licencia MIT permite uso comercial, pero el corpus Pinkas subyacente es CC-BY-4.0, lo que conviene verificar para la redistribución de transcripciones derivadas.
- No se publican scripts de inferencia ni instrucciones de uso en la información disponible, lo que dificulta la reproducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k12p
- Checkpoint base del fine-tuning: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no se proporciona URL directa en la información disponible; referencia Zenodo 2019, licencia CC-BY-4.0.
