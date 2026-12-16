# e-kitabu/SignoSpell-ASL

## Resumen

SignoSpell-ASL es un modelo de reconocimiento de deletreo manual (fingerspelling) en lengua de signos americana (ASL), desarrollado por Hassan Mansour en colaboración con eKitabu y Open Development & Education. Su tarea es transcribir a texto palabras y frases deletreadas letra a letra por una única persona ante la cámara, cubriendo un alfabeto de 59 caracteres que incluye letras minúsculas, dígitos, puntuación y espacios.

El modelo emplea una arquitectura Conformer (bloques de atención más convolución) adaptada con seis bloques de encoder y una cabeza CTC, con 7.570.812 parámetros en total. La entrada son puntos clave de mano extraídos con MediaPipe (formato OpenFS), no píxeles de vídeo, lo que reduce drásticamente el coste computacional frente a enfoques basados en vídeo. La longitud máxima de clip soportada es de 2.048 fotogramas.

Su relevancia radica en que combina un tamaño muy reducido (7,57 M de parámetros) con resultados competitivos frente a modelos mucho mayores: 81,85 % de precisión por letra en ChicagoFSWild y 76,11 % en ChicagoFSWild+, superando a OpenFS (8,81 M) y a HandReader (61,42 M / 58,24 M). Está pensado para accesibilidad y transcripción de deletreo, no para traducción de lengua de signos completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (6 bloques de encoder + cabeza CTC) |
| Parametros totales | 7.570.812 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clips de hasta 2.048 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ase (american sign language) |
| Licencia | propuesta CC BY-NC-SA 4.0 (sin licencia publica concedida) |
| Formato de pesos | safetensors |
| Libreria | mediapipe (extraccion de landmarks) / pytorch |
| Tamano del repo | 0,0 GB (metadatos del Hub) |
| Pipeline | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es una variante "Adapted C1" de Conformer: seis bloques de encoder que combinan mecanismos de auto-atención con convoluciones, seguidos de una cabeza de decodificación CTC. La entrada son landmarks de mano OpenFS extraídos con MediaPipe, y la decodificación es greedy, sin modelo de lenguaje externo ni diccionario. El vocabulario de salida abarca 59 caracteres (letras minúsculas, dígitos, puntuación y espacios).

El entrenamiento se realizó en dos fases: 80.000 actualizaciones sobre el conjunto FSboard y después 12.000 actualizaciones adicionales con una mezcla de 60 % FSboard, 10 % ChicagoFSWild y 30 % ChicagoFSWild+. No se indica uso de RLHF ni DPO. Para la evaluación en ChicagoFSWild+ se detectaron 57 clips con el mismo signante que en entrenamiento; excluyéndolos, la precisión por letra fue del 76,44 % sobre los 1.658 clips restantes. Para los clips de Chicago con múltiples signantes se desactivaron las señales de movimiento que asumen un origen de imagen compartido.

## Capacidades

- Transcripción de deletreo manual (fingerspelling) en ASL a texto, con 59 caracteres (letras minúsculas, dígitos, puntuación y espacios).
- Reconocimiento de palabras y frases completas deletreadas por un único signante.
- Procesamiento por lotes de vídeos (opción `--workers` y `--batch-size`) con salida en JSONL.
- Entrada alternativa mediante archivos `.npz` con landmarks de mano ya extraídos.
- Decodificación greedy CTC sin modelo de lenguaje externo.
- No traduce frases signadas completas: solo deletreo manual.
- No dispone de soporte de tool calling, agentes, visión directa sobre píxeles ni capacidades multilingües más allá de ASL.

## Casos de uso

- Transcripción de nombres propios y siglas: en contextos de atención al público o registro de datos, el modelo convierte a texto deletreos manuales de nombres que no tienen signo propio, usando clips de hasta 2.048 fotogramas y decodificación greedy con CER del 3,842 % en FSboard.
- Herramientas de accesibilidad en tiempo real: integrado en una aplicación que capture landmarks de MediaPipe desde la webcam y los pase al modelo, permite a personas sordas deletrear palabras en interfaces donde no hay intérprete disponible.
- Generación de subtítulos para vídeos educativos: procesamiento por lotes de carpetas de vídeo con `--workers 4 --batch-size 2` y salida JSONL para transcribir deletreos en material didáctico.
- Investigación en reconocimiento de lengua de signos: el checkpoint sirve como línea base ligera (7,57 M) para comparar con modelos de vídeo como HandReader o Papadimitriou et al. en los benchmarks ChicagoFSWild y FSboard.
- Sistemas de evaluación de aprendices de ASL: el modelo puede puntuar automáticamente ejercicios de deletreo comparando la transcripción generada con la palabra objetivo, aprovechando el CER bajo en frases cortas.
- Integración en pipelines de datos: al aceptar archivos `.npz` con landmarks precalculados, permite anotar grandes corpus de vídeo de forma desacoplada de la extracción de características.
- Prototipado en dispositivos con recursos limitados: con 7,57 M de parámetros y entrada de landmarks (no píxeles), es viable ejecutarlo en CPU o GPU de gama baja para demos y validación rápida.

## Benchmarks y rendimiento

| Test set | Medida | SignoSpell-ASL |
|---|---|---|
| ChicagoFSWild | Precisión por letra | 81,85 % |
| ChicagoFSWild+ | Precisión por letra | 76,11 % |
| FSboard | Character error rate (CER) | 3,842 % |
| FSboard | Frases exactas | 65,58 % (8.211 de 12.521) |

Comparativa en ChicagoFSWild / ChicagoFSWild+:

| Modelo | ChicagoFSWild | ChicagoFSWild+ | Parametros |
|---|---:|---:|---:|
| SignoSpell-ASL | 81,85 % | 76,11 % | 7,57 M |
| OpenFS con datos sinteticos | 77,7 % | 74,6 % | 8,81 M |
| HandReader (video + keypoints) | 72,9 % | 75,6 % | 61,42 M / 58,24 M |
| Papadimitriou et al. | 67,10 % | 75,38 % | 65 M |

Comparativa en FSboard (CER y frases exactas):

| Modelo | CER | Frases exactas | Parametros |
|---|---:|---:|---:|
| SignoSpell-ASL | 3,842 % | 65,58 % | 7,57 M |
| Apple Conformer (split propio) | 4,9 % | — | — |
| Conformer previo de eKitabu | 5,67 % | 54,2 % | 6,09 M |
| Apple TCN + correccion con LLM (split propio) | 6,75 % | — | ~2 M + LLM |
| Apple TCN greedy (split propio) | 7,34 % | — | ~2 M |
| ByT5 con pretraining YouTube-ASL (Tanzer) | 8,9 % | 59,3 % | 300 M |
| ByT5 baseline (Georg et al.) | 11,1 % | 52,9 % | 300 M |
| OpenFS | — | 59,4 % | 8,81 M |

Notas del autor: los resultados de Apple usan un split 70/15/15 estratificado por signante y no son directamente comparables con los resultados oficiales de FSboard. En ChicagoFSWild, SignoSpell supera a OpenFS en 4,15 puntos porcentuales (IC 95 %: 79,31 %–84,36 %); en ChicagoFSWild+, la diferencia de 0,51 puntos frente a HandReader tiene un IC (72,40 %–79,80 %) que incluye el resultado de HandReader. El archivo de OpenFS carecía de 8 de los 12.529 clips de test de FSboard. Con media de CER por clip (en lugar de CER agrupado), SignoSpell obtiene 3,975 % y el modelo previo de eKitabu 5,87 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 7,57 M de parámetros en safetensors, el peso del modelo ocupa decenas de MB en precisión completa.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) sería sobrada para el modelo, aunque el cuello de botella real es la extracción de landmarks con MediaPipe.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido número de parámetros.
- Opciones de despliegue: el repositorio proporciona `inference.py` con PyTorch y MediaPipe (`--workers`, `--batch-size`, entrada de vídeo o `.npz`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el modelo admite procesamiento por lotes y paralelismo en la extracción de landmarks (`--workers 4 --batch-size 2`).

## Comparativa con modelos similares

| Modelo | Parametros | ChicagoFSWild | ChicagoFSWild+ | FSboard CER | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| SignoSpell-ASL | 7,57 M | 81,85 % | 76,11 % | 3,842 % | propuesta CC BY-NC-SA 4.0 | Hugging Face (e-kitabu/SignoSpell-ASL) |
| OpenFS | 8,81 M | 77,7 % | 74,6 % | no disponible | no disponible | referencia en paper |
| HandReader | 61,42 M / 58,24 M | 72,9 % | 75,6 % | no disponible | no disponible | referencia en paper |
| Apple Conformer / TCN | ~2 M (TCN) | no disponible | no disponible | 4,9 % (Conformer) / 7,34 % (TCN greedy) | no disponible | referencia en paper |
| ByT5 baseline (Georg et al.) | 300 M | no disponible | no disponible | 11,1 % | no disponible | referencia en paper |

SignoSpell-ASL destaca por ofrecer el mejor resultado publicado en ChicagoFSWild con el menor tamaño de checkpoint entre los modelos comparados, aunque su licencia propuesta es no comercial y no está concedida formalmente.

## Limitaciones y advertencias

- Solo reconoce deletreo manual (fingerspelling); no traduce frases signadas completas.
- Diseñado para un único signante por clip; los clips con múltiples signantes requieren desactivar señales de movimiento que asumen origen de imagen compartido.
- Entrada limitada a clips de 2.048 fotogramas como máximo.
- La licencia propuesta es CC BY-NC-SA 4.0 y el autor indica explícitamente que la propuesta no concede licencia pública: el uso comercial queda sujeto a aclaración con el autor.
- Los datos de entrenamiento (FSboard, ChicagoFSWild, ChicagoFSWild+) tienen licencias propias (FSboard bajo CC BY 4.0), lo que conviene revisar antes de redistribuir derivados.
- En ChicagoFSWild+ se detectaron 57 clips con signante presente en entrenamiento; la métrica sin ellos (76,44 %) es la referencia más conservadora.
- El CER de 3,842 % es agrupado; con media por clip asciende a 3,975 %.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible; al ser decodificación greedy sin modelo de lenguaje, los errores tienden a ser sustituciones, inserciones y omisiones de caracteres.
- La evaluación en FSboard no incluyó 8 de los 12.529 clips del archivo de OpenFS.
- No se dispone de información sobre cuantizaciones, latencia ni despliegue en servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/e-kitabu/SignoSpell-ASL
- Perfil del autor en GitHub: https://github.com/suzuya1331
- eKitabu: https://www.ekitabu.com/
- Open Development & Education: https://www.opendeved.net/
- Paper OpenFS con datos sinteticos: https://arxiv.org/pdf/2602.22949
- Paper Apple (Lea et al.) sobre anotaciones de lengua de signos: https://machinelearning.apple.com/research/sign-language-annotations
- Paper Apple Conformer/TCN: https://arxiv.org/pdf/2604.07606
- Paper FSboard (Georg et al.): https://arxiv.org/abs/2407.15806
- Dataset FSboard en Kaggle: https://www.kaggle.com/datasets/googleai/fsboard
- Paper HandReader: https://aclanthology.org/2026.wslp-1.19.pdf
- Paper Papadimitriou et al. (ICCV 2025W): https://openaccess.thecvf.com/content/ICCV2025W/CV4A11y/papers/Papadimitriou_Seeing_in_2D_Thinking_in_3D_3D_Hand_Mesh-Guided_Feature_ICCVW_2025_paper.pdf
- Paper ByT5 con pretraining YouTube-ASL (Tanzer): https://aclanthology.org/2025.naacl-long.19.pdf
- Checkpoint previo de eKitabu (lengua de signos keniata): https://huggingface.co/e-kitabu/kenyan-sign-language-fingerspelling
- DOI del modelo previo de eKitabu: https://doi.org/10.53832/ekitabu.1032
- DOI del modelo en el Hub: https://doi.org/10.57967/hf/12502
- Referencias arXiv adicionales listadas en los tags: arxiv:1810.11438, arxiv:1908.10546
