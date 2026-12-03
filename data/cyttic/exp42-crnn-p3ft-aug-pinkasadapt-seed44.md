# cyttic/exp42-crnn-p3ft-aug-pinkasadapt-seed44

## Resumen

exp42-crnn-p3ft-aug-pinkasadapt-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una arquitectura CRNN (red convolucional recurrente) con decodificación CTC, desarrollado por el grupo cyttic. Se trata de un ajuste fino (fine-tuning) del modelo `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k` sobre 564 líneas reales del corpus Pinkas, un conjunto de manuscritos históricos hebreos. El modelo no es un modelo de lenguaje generativo: es un lector de líneas de texto que transcribe imágenes de escritura manuscrita a secuencia de caracteres.

El modelo forma parte del piloto experimental exp42 del autor y se publica con la semilla 44 para garantizar reproducibilidad. Con 5.329.926 parámetros, es un modelo muy compacto orientado a una tarea especializada: la lectura de manuscritos del corpus Pinkas. Su relevancia radica en que aborda un problema clásico de las humanidades digitales, la transcripción automática de documentos históricos manuscritos, con un modelo ligero y entrenado sobre datos reales anotados.

La información disponible en la model card es limitada: no se especifican la arquitectura exacta más allá de "CRNN CTC reader", ni el contexto de entrenamiento completo, ni los idiomas soportados. Los resultados reportados en el conjunto de desarrollo son CER 0.1010 y WER 0.3549 sobre 108 líneas de 3 páginas, con preprocesado de contraste estirado y decodificación greedy.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con salida CTC, una arquitectura clásica en OCR de secuencias que combina capas convolucionales para la extracción de características visuales con capas recurrentes para modelar la secuencia de caracteres, y una capa de decodificación CTC que evita la necesidad de alineación carácter a carácter. El modelo parte del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k` y se ajusta finamente sobre 564 líneas reales del corpus Pinkas, distribuidas en 18 páginas de adaptación.

Durante el entrenamiento se aplicó aumento de datos (data augmentation) mediante el script `exp42_pinkas/pinkas_augment.py`. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset más allá del corpus Pinkas, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo OCR de este tipo). Los datos proceden del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019), publicado bajo licencia CC-BY-4.0.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de documentos históricos del corpus Pinkas.
- Transcripción a nivel de carácter y de palabra mediante decodificación CTC.
- Entrenado específicamente sobre escritura manuscrita hebrea del corpus Pinkas.
- No dispone de soporte de tool calling ni function calling (no es un modelo generativo conversacional).
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No se documentan capacidades multilingües más allá del dominio de entrenamiento.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Transcripción de manuscritos históricos del corpus Pinkas: el modelo lee líneas de escritura manuscrita hebrea y produce su transcripción, lo que permite digitalizar y hacer buscable documentación histórica que de otro modo requeriría transcripción manual.
- Humanidades digitales e investigación histórica: investigadores pueden procesar lotes de páginas del corpus Pinkas para construir corpus textuales anotados y facilitar análisis lingüísticos o históricos a gran escala.
- Digitalización de archivos con presupuesto limitado: al ser un modelo de 5,3 millones de parámetros, puede ejecutarse en hardware modesto, lo que lo hace adecuado para instituciones con recursos computacionales reducidos.
- Preprocesado para pipelines de OCR posteriores: las transcripciones generadas pueden servir como entrada para sistemas de búsqueda, indexación o corrección ortográfica posteriores.
- Evaluación y comparación de modelos OCR: sirve como referencia reproducible (semilla 44) para comparar el rendimiento de arquitecturas CRNN-CTC frente a modelos basados en transformers en la tarea de lectura de manuscritos.
- Prototipado de sistemas de lectura de manuscritos: su tamaño compacto y licencia MIT permiten integrarlo en prototipos y pruebas de concepto sin restricciones de licencia para uso comercial.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1010 |
| WER (Word Error Rate) | 0.3549 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 millones de parámetros, el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, por su tamaño reducido (5,3 M de parámetros).
- Opciones de despliegue: no se documentan explícitamente; al ser un modelo CRNN-CTC con pesos safetensors, requeriría un runtime compatible con la arquitectura (no se indica soporte de vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es un ajuste fino de `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k`, del mismo autor, pero no se aportan datos de rendimiento de ese checkpoint base para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto | CER | WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| exp42-crnn-p3ft-aug-pinkasadapt-seed44 | 5.329.926 | no disponible | 0.1010 | 0.3549 | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en lectura de manuscritos del corpus Pinkas; no es un modelo de propósito general y no debe esperarse de él generación de texto libre.
- El rendimiento reportado (CER 0.1010, WER 0.3549) se ha medido sobre solo 108 líneas de 3 páginas de desarrollo, por lo que la generalización a otras páginas o manuscritos no está garantizada.
- El preprocesado aplicado en evaluación (contraste estirado) condiciona los resultados; sin ese preprocesado el rendimiento podría degradarse.
- No se documentan sesgos conocidos, pero al entrenarse sobre un corpus histórico concreto, el modelo puede reflejar las particularidades de esa escritura y fallar en estilos caligráficos distintos.
- Riesgo de alucinación: en el contexto OCR, el equivalente es la producción de caracteres o palabras incorrectas, especialmente con WER de 0.3549, lo que implica que aproximadamente una de cada tres palabras puede contener errores.
- La licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que puede requerir atribución en productos derivados.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la evaluación de su aplicabilidad fuera del dominio de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-aug-pinkasadapt-seed44
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k
- Pinkas Dataset (Zenodo, 2019): no se proporciona URL directa en la información disponible; referencia bibliográfica: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0).
