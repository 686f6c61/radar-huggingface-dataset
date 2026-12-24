# cyttic/exp43-crnn-exp35recipe-allreal-synpunct-s44

## Resumen

`exp43-crnn-exp35recipe-allreal-synpunct-s44` es un modelo de reconocimiento óptico de caracteres (OCR) para líneas de texto manuscrito en hebreo, desarrollado por el usuario de Hugging Face `cyttic` como parte de una serie experimental de modelos CRNN-CTC. El modelo combina una red convolucional de 5 bloques con una BiLSTM de 3 capas y decodificación CTC, con un total de 5,3 millones de parámetros, una arquitectura compacta orientada a la lectura de líneas manuscritas.

El modelo se entrenó con la receta experimental denominada "exp35", que combina los conjuntos de entrenamiento y test de HHD (conjunto de escritura manuscrita hebrea), SCE, Pinkas (datos reales) y un 20 % de líneas sintéticas de dígitos y puntuación por época, junto con aumentación de datos tipo Mishkefet. La selección de la mejor época se realizó sobre un 10 % de los escritores de HHD. Es relevante para desarrolladores e investigadores interesados en OCR de escritura manuscrita hebrea con modelos ligeros desplegables en entornos con pocos recursos.

La mejor época reportada (época 60) alcanza un CER de validación de 0,0530 en decodificación greedy y 0,0476 con beam search de tamaño 12 más un modelo de lenguaje de caracteres sobre el subconjunto de validación de HHD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN-CTC: 5 bloques convolucionales + BiLSTM de 3 capas |
| Parametros totales | 5.329.926 (5,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | No disponibles (el charset de 198 clases y los datasets HHD, Pinkas y SCE son de escritura manuscrita hebrea) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (además: charset.json, results.json, train_log.tsv) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (Convolutional Recurrent Neural Network) con cabeza CTC (Connectionist Temporal Classification): 5 bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de 3 capas que modela la secuencia temporal, y decodificación CTC sobre un vocabulario de 198 clases (con el índice 0 reservado para el blank). El modelo tiene 5,3 millones de parámetros, lo que lo sitúa en la categoría de modelos ligeros, y el repositorio incluye el archivo `charset.json` que define el mapeo de clases.

El entrenamiento siguió la receta "exp35": datos reales de HHD (train + test), SCE y Pinkas al 100 %, más un 20 % de líneas sintéticas de dígitos y puntuación generadas por época, con aumentación Mishkefet. La mejor época (60) se seleccionó evaluando sobre el 10 % de los escritores de HHD. La semilla utilizada fue 44. La decodificación reportada incluye greedy y beam search de tamaño 12 combinado con un modelo de lenguaje de caracteres, que reduce el CER de 0,0530 a 0,0476.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (OCR de línea completa) mediante decodificación CTC.
- Manejo de un vocabulario de 198 clases, que incluye caracteres hebreos, dígitos y puntuación (deducible del charset).
- Decodificación greedy y beam search; mejora con modelo de lenguaje de caracteres externo (CER 0,0476 con beam 12 + char LM).
- Robustez con mezcla de datos reales y sintéticos (20 % de líneas sintéticas de dígitos/puntuación por época).
- Aumentación de datos durante el entrenamiento (Mishkefet) para generalización entre escritores.
- No se reportan capacidades de tool calling, agentes, visión general, audio ni razonamiento multi-paso; es un modelo específico de OCR.

## Casos de uso

- Digitalización de manuscritos históricos en hebreo: el modelo procesa imágenes de líneas manuscritas y genera transcripciones con un CER de validación de ~0,0476 en HHD cuando se combina con beam search y modelo de lenguaje de caracteres, adecuado para corpus de archivo con revisión posterior.
- Extracción de campos en formularios manuscritos: gracias al entrenamiento con datos reales de HHD/Pinkas/SCE y dígitos/puntuación sintéticos, puede transcribir líneas con números y signos, útil en formularios administrativos escaneados.
- OCR embebido en dispositivos con recursos limitados: con 5,3 M de parámetros y pesos safetensors, cabe en CPUs y GPU de gama baja, lo que permite despliegue en aplicaciones móviles o de escritorio para lectura de notas manuscritas.
- Procesamiento por lotes de archivos escaneados: la arquitectura CRNN-CTC procesa líneas de forma secuencial y eficiente, adecuada para pipelines que segmentan documentos en líneas y transcriben en masa.
- Generación de datos etiquetados como apoyo a entrenamiento de OCR: sus salidas y la receta de aumentación Mishkefet pueden servir para pre-etiquetar imágenes y acelerar la anotación humana en proyectos de manuscritos hebreos.
- Investigación en OCR manuscrito de bajo recurso: el modelo y sus logs (`train_log.tsv`, `results.json`) documentan el efecto de la mezcla real/sintética y la decodificación con char LM, útil como línea base reproducible en experimentos con escritura hebrea.

## Benchmarks y rendimiento

Datos reportados en la model card sobre validación (10 % de escritores de HHD) en la mejor época (60):

| Metrica | Resultado |
|---|---|
| CER validación HHD (decodificación greedy) | 0,0530 |
| CER validación HHD (beam 12 + char LM) | 0,0476 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: moderada; con 5,3 M de parámetros, los pesos en float32 ocupan aproximadamente 21 MB (5,3 M × 4 bytes), y en float16 ~11 MB, por lo que la carga de pesos es despreciable. La memoria dominante será la de las activaciones de la BiLSTM de 3 capas y los mapas de características convolucionales, que dependen de la longitud de la línea de entrada.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer reciente (RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia de un modelo de 5,3 M.
- Cabe en GPU consumer: sí, con holgura, en cualquier GPU con al menos ~1 GB de VRAM libre (incluso iGPU o CPU).
- Opciones de despliegue: no se documentan opciones específicas; los pesos safetensors requieren el código de inferencia del autor (arquitectura CRNN CTC definida en Python/PyTorch o framework equivalente). No hay versiones GGUF/Ollama publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada (no se citan alternativas CRNN-CTC ni otras líneas base en la model card).

| Modelo | Parametros | Contexto | Rendimiento (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp43-crnn-exp35recipe-allreal-synpunct-s44 | 5,3 M | No disponible | 0,0530 greedy / 0,0476 beam+LM (val HHD) | CC BY-NC-SA 4.0 | Hugging Face (0 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial; obliga a atribución, compartir igual y no deriva en uso comercial. Revisar implicaciones antes de integrar en productos.
- Datos únicamente de líneas manuscritas hebreas (HHD, Pinkas, SCE y sintéticos); no hay evidencia de generalización a otros idiomas o a texto impreso, pese a que el campo "languages" no está declarado en el Hub.
- Modelo experimental con 0 descargas y 0 likes; no ha sido validado por la comunidad.
- Riesgo de alucinación y errores de transcripción inherente a OCR: un CER de ~5 % en validación implica errores frecuentes por línea; se recomienda revisión humana o char LM en producción.
- La selección de la mejor época se hizo sobre el 10 % de escritores de HHD, sin un conjunto de test independiente reportado, por lo que el rendimiento fuera de esa distribución no está cuantificado.
- El repositorio ocupa 0,0 GB según metadatos del Hub; comprobar que los archivos (`model.safetensors`, `charset.json`, `results.json`, `train_log.tsv`) estén correctamente subidos antes de usar.
- No se publican requisitos de software (versión de framework, dependencias) ni script de inferencia; el investigador deberá reimplementar la arquitectura o localizar el código del autor.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp43-crnn-exp35recipe-allreal-synpunct-s44
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
