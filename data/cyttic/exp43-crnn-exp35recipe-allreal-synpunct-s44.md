# cyttic/exp43-crnn-exp35recipe-allreal-synpunct-s44

## Resumen

exp43-crnn-exp35recipe-allreal-synpunct-s44 es un modelo de reconocimiento óptico de caracteres (OCR) de línea manuscrita desarrollado por cyttic, un autor que publica en Hugging Face una serie de experimentos numerados (exp35, exp43) centrados en lectura de líneas de texto manuscrito hebreo. Se trata de una red neuronal convolucional recurrente (CRNN) con 5 bloques convolucionales y una BiLSTM de 3 capas, con 5.329.926 parámetros totales, entrenada con CTC como función de pérdida para transcripción de secuencias de longitud variable.

El modelo resuelve el problema de convertir imágenes de líneas de texto manuscrito en cadenas de caracteres, con un vocabulario de 198 clases (incluida la clase blank 0). La receta de entrenamiento, denominada exp35, combina datos reales del dataset HHD (train y test), pérdida SCE, líneas Pinkas reales y un 20% de líneas sintéticas de dígitos y puntuación por época, junto con aumento de datos Mishkefet. El checkpoint publicado corresponde a la mejor época (60) según validación sobre un 10% de los escritores de HHD.

Es relevante ahora por su carácter de experimento reproducible y abierto: publica pesos en safetensors, el charset, el results.json y el train_log.tsv, con licencia MIT y un CER codicioso de 0,0530 y 0,0476 con beam search 12 más modelo de lenguaje de caracteres sobre validación HHD. No obstante, es un modelo de nicho, sin descargas ni likes, orientado a investigación en OCR de hebreo manuscrito y no a uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por línea, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (por la receta y el dataset HHD, orientado a hebreo manuscrito) |
| Licencia | MIT |
| Formato de pesos | safetensors (con charset.json, results.json y train_log.tsv) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para OCR de líneas: 5 bloques convolucionales que extraen características espaciales de la imagen de entrada, seguidos de una BiLSTM de 3 capas que modela la secuencia temporal y una capa de salida con CTC sobre un vocabulario de 198 clases (blank en la posición 0). El modelo tiene 5,3 millones de parámetros, un tamaño muy contenido que permite inferencia en CPU o GPU de gama baja.

El entrenamiento sigue la receta exp35: datos reales del dataset HHD (train y test), función de pérdida SCE (según la model card), líneas Pinkas reales y un 20% de líneas sintéticas de dígitos y puntuación generadas por época, con aumento de datos Mishkefet. La selección del mejor checkpoint se hizo sobre un 10% de los escritores de HHD. La semilla es 44 y la mejor época fue la 60, con un CER codicioso de 0,0530 y un CER de 0,0476 usando beam search de 12 con modelo de lenguaje de caracteres. No se especifica el número total de tokens ni la composición exacta del dataset más allá de estas indicaciones.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción de imagen a secuencia de caracteres).
- Vocabulario de 198 clases, incluyendo dígitos y signos de puntuación según la receta de datos sintéticos.
- Decodificación CTC codiciosa y decodificación con beam search (beam 12) combinada con un modelo de lenguaje de caracteres.
- Entrenamiento con datos reales y sintéticos, lo que aporta robustez ante variabilidad de escritura y ruido.
- Aumento de datos Mishkefet durante el entrenamiento para mejorar la generalización entre escritores.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni multimodalidad más allá de la entrada de imagen.
- Capacidades multilingües no documentadas; el modelo está orientado al dataset HHD de escritura manuscrita hebrea.

## Casos de uso

- Digitalización de archivos manuscritos hebreos: el modelo transcribe líneas de imágenes escaneadas, adecuado para proyectos de preservación documental con escritura manuscrita del dataset HHD.
- Investigación en OCR de escritura manuscrita: sirve como línea base reproducible (receta, semilla, log de entrenamiento y resultados publicados) para comparar variantes de CRNN y estrategias de aumento de datos.
- Extracción de texto en formularios y documentos con campos manuscritos: al incluir dígitos y puntuación en el entrenamiento sintético, puede emplearse en la lectura de líneas con números y símbolos.
- Preprocesado en pipelines de búsqueda documental: la transcripción de líneas alimenta índices de texto para búsqueda sobre corpus manuscritos digitalizados.
- Evaluación de decodificación CTC: el modelo permite comparar decodificación codiciosa frente a beam search con modelo de lenguaje de caracteres (0,0530 frente a 0,0476 de CER), útil para estudiar el impacto del decodificador.
- Prototipado en entornos con recursos limitados: con 5,3 millones de parámetros, puede ejecutarse en CPU o en GPU de gama baja para pruebas de concepto de lectura de líneas.
- Fine-tuning sobre dominios específicos: al publicarse pesos en safetensors con licencia MIT, puede adaptarse a otros estilos de escritura o vocabularios mediante reentrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre validación HHD (mejor época 60):

| Metrica | Valor |
|---|---|
| CER con decodificación codiciosa | 0,0530 |
| CER con beam search 12 + LM de caracteres | 0,0476 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros, los pesos en precisión completa ocupan del orden de 20 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo CRNN de OCR, el despliegue habitual sería mediante PyTorch con los pesos safetensors y un script de inferencia propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, se trata de un CRNN de 5,3 millones de parámetros para OCR de líneas manuscritas, una categoría en la que existen arquitecturas como TrOCR o CRNN con atención, pero no se dispone de datos verificables para establecer una comparación numérica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp43-crnn-exp35recipe-allreal-synpunct-s44 | 5,3 M | no aplica (OCR por línea) | MIT | Hugging Face (cyttic) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de nicho con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación externa.
- El CER de 0,0476–0,0530 se midió sobre validación HHD (10% de escritores); el rendimiento fuera de ese dominio puede degradarse notablemente.
- El vocabulario de 198 clases está fijado en charset.json; cualquier carácter fuera de ese conjunto no podrá transcribirse.
- El modelo está orientado a escritura manuscrita hebrea según la receta y el dataset; no hay datos que respalden otros idiomas o escrituras.
- Riesgo de alucinación inherente a la decodificación CTC con modelo de lenguaje: el LM de caracteres puede corregir hacia secuencias plausibles pero incorrectas.
- Sesgos derivados de los escritores presentes en HHD y de la proporción de datos sintéticos (20% por época), que puede no representar la distribución real de otros corpus.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se documentan requisitos de preprocesado de imagen (normalización, altura de línea, etc.), lo que puede afectar a la reproducibilidad de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp43-crnn-exp35recipe-allreal-synpunct-s44
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
