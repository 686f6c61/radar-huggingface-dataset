# cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito, concretamente un lector CTC basado en redes neuronales convolucionales recurrentes (CRNN), desarrollado por el usuario `cyttic`. A pesar de que el identificador del repositorio incluye el sufijo `-llmgen`, no se trata de un modelo de lenguaje: es un modelo de visión entrenado para transcribir líneas de texto manuscrito hebreo del corpus histórico Pinkas.

El modelo se ha entrenado desde cero (pretrain from scratch, sin inicialización desde pesos preexistentes) sobre un conjunto sintético generado por el propio autor, `cyttic/heb-pinkasglyph-k12p-llmgen-50k`, y se ha evaluado sobre tres páginas de desarrollo del Pinkas Dataset de Rabaev et al. (Zenodo, 2019). Con 5.329.926 parámetros totales, es un modelo muy compacto, orientado a una tarea concreta de transcripción línea a línea.

Su relevancia es limitada y muy específica: se trata de un experimento piloto (exp42, run `crnn_p3pre_k12`, semilla 42) cuyos resultados publicados son modestos (CER 0,5416 y WER 0,9950 en el conjunto de desarrollo), por lo que debe interpretarse como una prueba de concepto más que como una herramienta lista para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no generativo) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible (el corpus de referencia es hebreo manuscrito histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC (Connectionist Temporal Classification), un esquema clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características visuales de la imagen de la línea de texto, una capa recurrente modela la secuencia y la cabeza CTC alinea la salida con la transcripción sin necesidad de segmentación explícita a nivel de carácter. El modelo se entrena desde cero sobre un conjunto sintético de 50.000 muestras (`heb-pinkasglyph-k12p-llmgen-50k`), generado a partir de glifos del dominio Pinkas.

No se dispone de información sobre el número exacto de tokens o muestras efectivamente consumidas, la composición detallada del dataset sintético, ni sobre si se aplicaron técnicas de aumento de datos o ajuste fino posterior. La evaluación publicada se realizó con decodificación greedy sobre tres páginas de desarrollo con estiramiento de contraste, obteniendo CER 0,5416 y WER 0,9950.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (OCR línea a línea) mediante decodificación CTC.
- Transcripción orientada al dominio de manuscritos históricos hebreos del corpus Pinkas.
- Decodificación greedy sobre imágenes preprocesadas con estiramiento de contraste.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de razonamiento (thinking) ni de capacidades de visión general más allá del OCR.
- Capacidades multilingües: no disponibles; el entrenamiento se circunscribe al dominio Pinkas.
- No es un modelo generativo de texto: no produce respuestas conversacionales.

## Casos de uso

- Prueba de concepto de OCR histórico: servir como base reproducible para experimentar con transcripción de manuscritos hebreos del Pinkas Dataset, dado que el CER publicado (0,5416) permite medir mejoras frente a futuras variantes.
- Generación de datos sintéticos para OCR: el pipeline empleado (conjunto `heb-pinkasglyph-k12p-llmgen-50k`) puede reutilizarse para producir corpus sintéticos de glifos y entrenar lectores CTC en dominios con pocos datos anotados.
- Investigación en arquitecturas CRNN-CTC: al ser un modelo pequeño (5,3 M de parámetros) y con licencia MIT, resulta adecuado para estudiar el comportamiento de decodificadores CTC en secuencias manuscritas.
- Baseline en competiciones o retos de transcripción histórica: puede emplearse como referencia mínima contra la que comparar modelos de mayor tamaño o preentrenados.
- Prototipado de digitalización de archivos: en entornos de investigación con colecciones Pinkas, el modelo puede integrarse en un pipeline de preprocesado (estiramiento de contraste) y transcripción para estimar el esfuerzo de anotación manual restante.
- Docencia y experimentación con datasets históricos: útil para ilustrar el flujo completo desde la generación sintética hasta la evaluación con CER/WER sobre páginas reales.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,5416 |
| WER (dev) | 0,9950 |
| Páginas evaluadas | 3 |
| Líneas evaluadas | 108 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 5,3 M de parámetros en safetensors, el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada son suficientes.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también es viable en CPU.
- Opciones de despliegue: al ser un CRNN-CTC en safetensors, requiere un runtime compatible con PyTorch o similar; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de OCR manuscrito ni con alternativas CRNN-CTC de referencia.

## Limitaciones y advertencias

- Rendimiento bajo en la evaluación publicada: CER 0,5416 y WER 0,9950 sobre solo 3 páginas de desarrollo indican que la transcripción es todavía muy imprecisa y no apta para producción.
- Evaluación muy reducida: 108 líneas y 3 páginas no permiten extrapolar el comportamiento a otras colecciones o estilos de escritura.
- Dominio restringido: entrenado sobre un conjunto sintético derivado de glifos Pinkas; probablemente no generaliza a otros manuscritos, idiomas o tipografías.
- Dependencia del preprocesado: los resultados se obtuvieron con estiramiento de contraste; sin ese paso, el rendimiento puede degradarse.
- Riesgo de alucinación: en OCR, el decodificador CTC puede producir sustituciones y omisiones de caracteres, especialmente en líneas densas o con tinta degradada.
- Sesgos conocidos: no documentados; al derivarse de un corpus histórico concreto, puede heredar sesgos de estilo y caligrafía del mismo.
- Licencia MIT: permite uso comercial, pero el corpus Pinkas subyacente está bajo CC-BY-4.0, por lo que debe respetarse la atribución correspondiente.
- Sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de soporte o actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k
- Dataset sintético: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k12p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la información proporcionada
