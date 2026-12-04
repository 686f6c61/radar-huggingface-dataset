# cyttic/exp42-crnn-p3augft-aug-k12p-seed43

## Resumen

`cyttic/exp42-crnn-p3augft-aug-k12p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (Handwritten Text Recognition, HTR) basado en una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC. Lo desarrolla el grupo cyttic y forma parte de una serie de experimentos internos (exp42) orientados al reconocimiento de texto en documentos históricos hebreos, concretamente en manuscritos del tipo *Pinkas*.

El modelo es un ajuste fino (*fine-tuning*) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k`, realizado con la semilla 43 sobre 326 líneas reales de 12 páginas adaptadas del corpus Pinkas. Se trata de un modelo de nicho, de apenas 5,3 millones de parámetros, diseñado específicamente para transcribir líneas de manuscritos, no como un modelo de lenguaje general.

Su relevancia es limitada fuera del ámbito de la HTR histórica: no es un modelo conversacional ni generativo en el sentido de los LLM, sino un lector de líneas de imagen a texto. En las páginas de desarrollo reporta un CER de 0,1024 y un WER de 0,3467 con decodificación greedy sobre 3 páginas y 108 líneas con contraste estirado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos hebreos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico CRNN para HTR: una pila de capas convolucionales que extraen características visuales de la imagen de la línea de texto, seguidas de capas recurrentes que modelan la secuencia temporal de rasgos, y una capa de salida con pérdida CTC que permite alinear imagen y transcripción sin segmentación explícita a nivel de carácter. El número exacto de capas, canales y unidades recurrentes no se detalla en la información disponible.

El entrenamiento parte del checkpoint `exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` y se ajusta con 326 líneas reales de 12 páginas adaptadas del corpus Pinkas, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`) y semilla 43. El corpus Pinkas procede de Rabaev, Kurar Barakat y El-Sana (*The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0). No se especifican el número total de tokens, la composición completa del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo CTC de este tipo).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes de documentos históricos hebreos (tipo Pinkas).
- Transcripción de secuencias de caracteres mediante decodificación CTC (greedy en la evaluación reportada).
- Robustez frente a variaciones de contraste, gracias al preprocesamiento de contraste estirado usado en las páginas de desarrollo.
- Aumento de datos en tiempo de entrenamiento para mejorar la generalización sobre líneas reales.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües generales documentadas.
- No dispone de modo de razonamiento (*thinking*), visión general, audio ni otras capacidades especiales más allá de la HTR.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas de manuscritos tipo Pinkas, lo que permite convertir imágenes de páginas en texto indexable para catálogos y bases de datos de archivo.
- Proyectos de humanidades digitales: investigadores pueden usar el modelo como componente de un pipeline de HTR para generar transcripciones preliminares que luego se corrigen manualmente, reduciendo el esfuerzo de transcripción.
- Preservación y acceso a colecciones: bibliotecas y archivos pueden aplicar el modelo a lotes de imágenes para producir texto buscable y facilitar el acceso público a documentos que de otro modo solo existirían como imágenes.
- Investigación en HTR histórica: sirve como punto de partida (fine-tuning) para otros corpus de escritura hebrea, dado su bajo coste computacional y su licencia MIT.
- Anotación asistida: el modelo puede preanotar líneas para que transcriptores humanos validen y corrijan, acelerando la creación de nuevos conjuntos de datos etiquetados.
- Experimentación académica en CRNN/CTC: por su tamaño reducido (5,3 M de parámetros), es adecuado para reproducir experimentos de HTR en entornos con recursos limitados.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados corresponden a las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (dev) | 0,1024 |
| WER (dev) | 0,3467 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros el modelo cabe holgadamente en cualquier GPU consumer (incluso en CPU para lotes pequeños).
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060 o superior es más que suficiente, y también es viable en CPU para procesamiento por lotes de líneas.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un entorno de inferencia compatible con la arquitectura (por ejemplo, PyTorch con el código del proyecto cyttic); no es compatible de forma nativa con vLLM, llama.cpp, Ollama o TGI, que están orientados a LLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos HTR históricos comparables (por ejemplo, los basados en TrOCR o en arquitecturas Transformer para HTR) no aparecen referenciados en la información disponible, por lo que la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Modelo de nicho: entrenado específicamente sobre manuscritos Pinkas hebreos; su rendimiento fuera de ese dominio (otras escrituras, otros idiomas, documentos impresos) es desconocido y probablemente deficiente.
- Riesgo de error de transcripción: el CER de 0,1024 en desarrollo implica que aproximadamente 1 de cada 10 caracteres puede ser incorrecto; el WER de 0,3467 indica que cerca de un tercio de las palabras pueden contener errores. No es apto para transcripción sin revisión humana.
- Sesgos: al derivar de un corpus histórico concreto, puede reflejar las particularidades de escritura, vocabulario y ortografía de ese corpus.
- Alucinación: en modelos CTC la salida está restringida al vocabulario de caracteres aprendido, pero pueden producirse sustituciones y omisiones sistemáticas en zonas de baja calidad de imagen.
- Limitaciones de idioma: no hay información sobre idiomas soportados más allá del hebreo del corpus Pinkas.
- Licencia MIT: permite uso comercial y modificación, pero el corpus de origen (Pinkas Dataset) está bajo CC-BY-4.0, por lo que conviene revisar las obligaciones de atribución si se redistribuyen datos derivados.
- Para producción: requiere integrarse con el código de inferencia del proyecto cyttic y con un preprocesamiento de imagen adecuado (contraste estirado); no es un modelo listo para usar con herramientas estándar de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k12p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k
- Corpus Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/records/3231929 (referencia del dataset citado en la model card)
