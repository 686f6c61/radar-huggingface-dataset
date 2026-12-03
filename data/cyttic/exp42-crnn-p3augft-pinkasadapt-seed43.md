# cyttic/exp42-crnn-p3augft-pinkasadapt-seed43

## Resumen

exp42-crnn-p3augft-pinkasadapt-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, por sus siglas en inglés) desarrollado por el autor cyttic dentro de la serie experimental "exp42" y del "Pinkas pilot". Se trata de una red neuronal convolucional recurrente (CRNN) con cabecera CTC, especializada en la transcripción de líneas de texto manuscrito del corpus Pinkas, un conjunto de manuscritos históricos judíos. El modelo parte de un ajuste fino sobre el checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` y se ha entrenado con 564 líneas reales del Pinkas correspondientes a 18 páginas de adaptación, con semilla 43.

Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy concreta: la lectura de líneas manuscritas en hebreo histórico. No es un modelo generativo de propósito general ni un LLM, sino un transcriptor de imagen a secuencia. Su relevancia es acotada al ámbito de la investigación en humanidades digitales y preservación documental, donde los modelos especializados superan a los genéricos en dominios con escritura manuscrita y ortografía histórica.

El modelo no publica información sobre arquitectura detallada, idiomas soportados ni pipeline en la model card, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta. La licencia es MIT y los pesos se distribuyen en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia, no aplica ventana de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (por el corpus de entrenamiento, presumiblemente hebreo histórico; no confirmado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, un esquema clásico en reconocimiento de texto manuscrito: una pila de capas convolucionales extrae características de la imagen de la línea, una capa recurrente modela la secuencia temporal y una cabecera CTC produce la transcripción sin necesidad de alineamiento carácter a carácter. El entrenamiento parte de un ajuste fino sobre el checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k`, con semilla 43 y sin aumento de datos en tiempo de entrenamiento ("Train-time augmentation: off").

El conjunto de ajuste consta de 564 líneas reales del Pinkas, distribuidas en 18 páginas de adaptación. El corpus Pinkas proviene del conjunto publicado por Rabaev, Kurar Barakat y El-Sana (*The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0). La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo HTR). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR): transcribe imágenes de líneas manuscritas a secuencia de caracteres.
- Decodificación CTC codiciosa (greedy) reportada en la model card para la evaluación en páginas de desarrollo.
- Especialización en escritura manuscrita histórica del corpus Pinkas (hebreo histórico, según la fuente del dataset).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión general, audio ni capacidades multimodales más allá de la entrada de imagen de línea.
- Capacidades multilingües: no documentadas; el entrenamiento se limita al dominio Pinkas.

## Casos de uso

- Digitalización de manuscritos históricos: transcripción automática de líneas de documentos del corpus Pinkas para proyectos de humanidades digitales, aprovechando el ajuste específico sobre 564 líneas reales.
- Preservación documental en archivos y bibliotecas: generación de transcripciones preliminares que luego revisa un paleógrafo humano, reduciendo el tiempo de catalogación.
- Investigación en HTR histórico: el modelo sirve como punto de partida (fine-tuning) para otros corpus manuscritos con características gráficas similares, dado su reducido tamaño (5,3 M de parámetros) y licencia MIT.
- Búsqueda y recuperación de texto en colecciones manuscritas: una vez transcritas las líneas, el texto resultante puede indexarse para búsqueda full-text en archivos digitales.
- Evaluación comparativa de pipelines HTR: al publicar resultados.json y dev_predictions.tsv, el modelo facilita la reproducibilidad y la comparación con otros sistemas en el mismo conjunto de desarrollo.
- Prototipado en entornos con recursos limitados: sus 5,3 M de parámetros permiten ejecución en CPU o GPU de gama baja para pruebas de concepto en laboratorios sin infraestructura pesada.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1097 |
| WER (Word Error Rate) | 0,3744 |
| Conjunto de evaluación | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son benchmarks aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parámetros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para inferencia por lotes pequeños; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en CPU.
- Opciones de despliegue: no documentadas en la model card; al ser un modelo CRNN+CTC en safetensors, requeriría un runtime compatible con PyTorch y una capa de preprocesado de imagen específica del pipeline del autor. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (HTR sobre corpus Pinkas) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: entrenado y ajustado sobre el corpus Pinkas; su rendimiento fuera de ese dominio (otras escrituras, otros manuscritos, texto impreso) no está documentado y previsiblemente será deficiente.
- WER elevado en desarrollo (0,3744): casi cuatro de cada diez palabras presentan algún error, lo que exige revisión humana en producción.
- CER de 0,1097 sobre solo 108 líneas de desarrollo: muestra de evaluación pequeña, con incertidumbre estadística considerable.
- Sin aumento de datos en entrenamiento ("Train-time augmentation: off"), lo que puede limitar la robustez ante variaciones de contraste, ruido o estilo no vistas.
- Sesgos conocidos: no documentados; al entrenarse sobre un corpus histórico concreto, puede heredar sesgos de ese corpus (estilos caligráficos, vocabulario, ortografía).
- Riesgo de alucinación: en modelos CTC no aplica en el sentido generativo, pero sí puede producir transcripciones incorrectas plausibles en zonas degradadas de la imagen.
- Restricciones de licencia: MIT permite uso comercial, pero el corpus Pinkas subyacente es CC-BY-4.0; conviene verificar la atribución correspondiente al usar derivados.
- Repositorio con 0 descargas y 0 likes: sin validación externa de la comunidad; la model card es escasa en detalles de arquitectura y preprocesado.
- No se documentan idiomas soportados ni pipeline, lo que complica la integración directa en producción sin ingeniería adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-pinkasadapt-seed43
- Checkpoint base del ajuste fino: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/3233613 (referencia indicada en la model card como *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0)
