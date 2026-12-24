# cyttic/exp42-crnn-real-f1k12p-seed44

## Resumen

El modelo `cyttic/exp42-crnn-real-f1k12p-seed44` es una red neuronal convolucional recurrente (CRNN) para reconocimiento óptico de escritura manuscrita histórica, concretamente para el dataset Pinkas. Lo publica el autor `cyttic` como parte de los experimentos de su tesis o proyecto denominado "Pinkas pilot" (experimento 42, ejecución `crnn_f1k12p_real_s44`). El modelo resuelve el problema de transcribir líneas de texto manuscrito antiguo a texto, y se entrena mediante CTC (Connectionist Temporal Classification) para alinear secuencias de longitud variable.

La versión publicada corresponde a un finetune desde cero con semilla 44 sobre 374 líneas reales de Pinkas procedentes de 12 páginas del adaptador, con augmentación de datos desactivada durante el entrenamiento. El estado del repositorio y su tamaño son mínimos (0,0 GB en el Hub), y no se aportan datos sobre número de capas, arquitectura exacta, o idiomas, más allá del identificador del pipeline. Su relevancia es limitada fuera del dominio concreto del reconocimiento de manuscritos históricos y de los experimentos de investigación del autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolutional recurrent neural network) con decodificación CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se proporciona el detalle interno de la arquitectura CRNN empleada (número de capas convolucionales, celdas LSTM/GRU, tamaño de los mapas de características o resolución de las imágenes de entrada). El modelo sigue el esquema clásico de las redes neuronales convolucionales recurrentes para OCR: un extractor convolucional de características sobre la imagen de la línea manuscrita, seguido de una capa recurrente que modela la secuencia y una proyección final entrenada con pérdida CTC, que permite alinear la secuencia de predicciones con el texto de referencia sin segmentación a nivel de carácter. La decodificación indicada en el propio autor es greedy.

El entrenamiento es un finetune desde cero (no se aclara si se reinicia o se parte de algún checkpoint previo), con semilla 44, sobre 374 líneas reales de Pinkas correspondientes a 12 páginas del adaptador. No se aplica augmentación de datos. La división de entrenamiento usa la fold 1 de la "A1 rotation fold", y se reservan páginas de evaluación concretas de Pinkas: `Page 130_2`, `Page 115_1`, `Page 121_2`, `Page 130_1`, `Page 107_1` y `Page 122_1`. Sobre el conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado) el autor reporta CER 0,1653 y WER 0,5138. Los datos de Pinkas provienen de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, con licencia CC-BY-4.0.

## Capacidades

- Reconocimiento de líneas de escritura manuscrita histórica (transcripción imagen a texto) mediante CTC.
- Decodificación greedy sobre predicciones de la capa recurrente.
- Salida de transcripción a nivel de línea; no se documenta soporte de segmentación por palabras o por caracteres.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo "thinking".
- No se documenta capacidad multimodal en sentido amplio salvo la entrada de imagen de línea y la salida de texto.
- No se documenta soporte multilingüe explícito; los idiomas están marcados como "no disponibles" en el Hub.
- Capacidad específica: el modelo está entrenado y evaluado sobre el dataset Pinkas, por lo que su utilidad se restringe al dominio de los manuscritos que componen dicho corpus.

## Casos de uso

- Transcripción de páginas históricas del corpus Pinkas: el modelo se aplica línea a línea sobre recortes de imagen de las páginas del dataset, y se ensambla la transcripción completa de la página en un pipeline de OCR de manuscritos.
- Investigación en reconocimiento de escritura histórica: permite reproducir el experimento 42 del proyecto del autor con la misma semilla y división de datos, sirviendo como línea base reproducible para comparar variantes de CRNN y CTC.
- Evaluación metodológica de splits y semillas: el modelo forma parte de una matriz de experimentos (A1 rotation fold 1, semilla 44) que permite medir la varianza por semilla y la robustez de la división de páginas.
- Integración en pipelines de OCR para documentos de archivo: al ser un CRNN con CTC, puede combinarse con un detector de líneas de texto (por ejemplo, un modelo de detección de regiones) para reconstruir documentos completos a partir de imágenes de páginas.
- Análisis de errores en transcripción: los ficheros `dev_predictions.tsv` y `results.json` permiten analizar los casos confundidos y calibrar umbrales de confianza en la salida del modelo.
- Generación de metadatos y búsqueda sobre archivos: la transcripción resultante puede indexarse para búsqueda textual en colecciones digitalizadas de manuscritos históricos.
- Prototipado de lectura de textos en hebreo manuscrito: Pinkas recopila manuscritos históricos de comunidades judías, por lo que el modelo puede usarse como prototipo para tareas de lectura en ese tipo de documentos.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los reportados por el autor en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1653 | dev (3 páginas, 108 líneas) |
| WER | 0,5138 | dev (3 páginas, 108 líneas) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 5,33 millones de parámetros, la inferencia en precisión completa ocuparía aproximadamente 21 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer, incluso en iGPU o CPU.
- GPU recomendadas: no se documentan. Dado el tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente y probablemente sobrada; también sería viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: no se documenta ninguna; el repositorio solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento. Sería necesario escribir el código de inferencia CRNN/CTC para cargar los pesos con PyTorch o una librería compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencia, el propio autor menciona que este modelo pertenece a una familia de experimentos ("Pinkas pilot", exp42, run `crnn_f1k12p_real_s44`), pero no se aportan resultados de los otros runs ni de modelos alternativos de OCR de manuscritos históricos. Por tanto, la comparativa con otros modelos de la misma categoría es "no disponible" en la información suministrada.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,1653 y, especialmente, WER de 0,5138 sobre el conjunto de desarrollo indican que aproximadamente la mitad de las palabras presentan algún error; no es adecuado para transcripción de alta fidelidad sin postprocesado o revisión humana.
- Dominio muy restringido: el modelo se entrena y evalúa exclusivamente sobre líneas del dataset Pinkas; no hay evidencia de generalización a otros corpus, autores, idiomas o estilos de escritura.
- Evaluación sobre un conjunto pequeño: el dev set tiene 3 páginas y 108 líneas, por lo que las métricas tienen una incertidumbre considerable.
- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia, lo que limita su uso en productos o servicios comerciales.
- El dataset fuente, Pinkas, tiene licencia CC-BY-4.0; las condiciones del modelo derivado son más restrictivas que las del dataset original, lo que debe tenerse en cuenta al redistribuir transcripciones.
- No se documenta la arquitectura interna (capas, hyperparámetros, preprocesado) en la model card, lo que dificulta su reproducción exacta.
- Riesgo de alucinación no evaluado formalmente; en OCR con CTC, los errores se manifiestan como sustituciones, inserciones y omisiones de caracteres, no como texto inventado semánticamente, pero el modelo puede producir transcripciones plausibles incorrectas.
- No se documentan sesgos conocidos ni comportamiento fuera del dominio de entrenamiento.
- El modelo se publica con 0 descargas y 0 likes y el repositorio indica 0,0 GB de tamaño, lo que puede indicar un artefacto de publicación incompleto o una ficha recién creada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f1k12p-seed44
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*): no se proporciona la URL directa en la información disponible.
