# Mitroshenkov87/voxprint-mirror-sage-fredt5-distilled-95m

## Resumen

voxprint-mirror-sage-fredt5-distilled-95m es un espejo (mirror) sin modificaciones del modelo ai-forever/sage-fredt5-distilled-95m, publicado por el usuario Mitroshenkov87 como fuente de descarga alternativa para la aplicación de clonación de voz y audiolibros Voxprint. No se trata de un modelo nuevo: los pesos son idénticos byte a byte al commit `ed51b4a46603931380951a3d8456685c9215864f` del repositorio original, y solo difiere la model card.

El modelo subyacente es un corrector ortográfico y de puntuación para ruso, destilado a partir de la arquitectura FRED-T5-1.7B. Su función es normalizar el texto llevando todas las palabras a la norma del ruso: corrige erratas, errores ortográficos, mayúsculas y puntuación. Con 95,6 millones de parámetros y un tamaño de repositorio de 0,4 GB, está pensado para ejecutarse en entornos con recursos limitados, como aplicaciones de escritorio o pipelines de preprocesado de texto.

Es relevante para desarrolladores que necesiten un corrector ruso ligero y autoalojado con licencia MIT, especialmente en flujos donde el texto se procesa antes de la síntesis de voz o de la generación de subtítulos, y donde no se quiere depender de APIs externas de modelos generativos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (FRED-T5, encoder-decoder), destilada |
| Parametros totales | 95.634.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF no publicada en el repo) |
| Idiomas soportados | ruso |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una versión destilada de la arquitectura FRED-T5-1.7B, un transformer encoder-decoder de tipo T5 adaptado al ruso. El modelo original de 1.700 millones de parámetros se comprime hasta 95,6 millones, lo que reduce el coste de inferencia en más de un orden de magnitud manteniendo la tarea especializada de corrección.

El corpus de entrenamiento se construyó a partir de la Wikipedia en ruso y de transcripciones de vídeos en ruso, sobre los que se introdujeron errores ortográficos y tipográficos de forma automática mediante la librería SAGE del propio equipo ai-forever. Este enfoque de generación sintética de errores permite cubrir una amplia variedad de tipos de fallo (ortografía, puntuación, mayúsculas) sin depender de corpus anotados manualmente. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Corrección ortográfica en ruso: normaliza erratas y errores de escritura.
- Corrección de puntuación: inserta y corrige comas, guiones y signos de cierre.
- Normalización de mayúsculas y minúsculas.
- Corrección de erratas en dominios específicos (textos médicos, commits de GitHub, redes sociales, subtítulos).
- Generación de texto condicionada a la tarea de corrección (modelo seq2seq, no chat).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al ruso según la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Preprocesado de texto para síntesis de voz: en la aplicación Voxprint, el modelo normaliza el texto de entrada antes de pasarlo al motor de TTS, evitando que erratas y puntuación incorrecta generen pronunciaciones erróneas.
- Corrección de subtítulos automáticos: los subtítulos generados por ASR en ruso suelen carecer de puntuación y mayúsculas; el modelo los restaura en una pasada con un coste de cómputo muy bajo.
- Limpieza de transcripciones de vídeo: útil para pipelines que procesan transcripciones de YouTube u otras plataformas y necesitan texto legible para indexación o búsqueda.
- Normalización de reseñas y redes sociales: el modelo está evaluado en MultidomainGold, que incluye reseñas y redes sociales, por lo que puede usarse para limpiar texto generado por usuarios antes de análisis de sentimiento o moderación.
- Corrección de documentación médica: con resultados evaluados en MedSpellChecker, puede asistir en la normalización de anamnesis y notas clínicas en ruso, siempre con revisión humana.
- Limpieza de mensajes de commit: evaluado en GitHubTypoCorpusRu, sirve para normalizar descripciones de commits y mensajes de issues antes de su publicación o análisis.
- Preprocesado en pipelines de datos: al ser un modelo de 95 M de parámetros, puede ejecutarse en CPU o GPU de gama baja para corregir grandes volúmenes de texto por lotes.

## Benchmarks y rendimiento

Los datos publicados en la model card original comparan el modelo con sage-ai-service, gpt-3.5-turbo y gpt-4. Se muestran las métricas F1 de ortografía, puntuación y mayúsculas.

| Dataset | Modelo | F1 (spell) | F1 (punc) | F1 (case) |
|---|---|---|---|---|
| RUSpellRU | sage-fredt5-distilled-95m | 78,9 | 83,6 | 93,5 |
| RUSpellRU | sage-ai-service | 88,2 | 88,4 | 95,6 |
| RUSpellRU | gpt-3.5-turbo | 42,7 | 73,7 | 79,0 |
| RUSpellRU | gpt-4 | 64,0 | 83,2 | 90,9 |
| MultidomainGold | sage-fredt5-distilled-95m | 73,4 | 65,0 | 77,9 |
| MultidomainGold | sage-ai-service | 79,6 | 68,8 | 80,5 |
| MultidomainGold | gpt-3.5-turbo | 27,1 | 36,2 | 49,1 |
| MultidomainGold | gpt-4 | 37,0 | 56,0 | 60,0 |
| MedSpellChecker | sage-fredt5-distilled-95m | 64,9 | 70,0 | 68,7 |
| MedSpellChecker | sage-ai-service | 72,4 | 72,0 | 76,6 |
| MedSpellChecker | gpt-3.5-turbo | 22,3 | 59,8 | 32,3 |
| MedSpellChecker | gpt-4 | 49,6 | 71,9 | 67,1 |
| GitHubTypoCorpusRu | sage-fredt5-distilled-95m | 52,7 | 42,1 | 36,3 |
| GitHubTypoCorpusRu | sage-ai-service | 62,7 | 41,4 | 38,1 |
| GitHubTypoCorpusRu | gpt-3.5-turbo | 29,4 | 28,7 | 25,3 |
| GitHubTypoCorpusRu | gpt-4 | 35,7 | 38,2 | 30,2 |

El modelo destilado supera a gpt-3.5-turbo y a gpt-4 en F1 de ortografía en los cuatro conjuntos, y queda por debajo de sage-ai-service, que es el servicio completo del que se destila. En GitHubTypoCorpusRu el rendimiento es el más bajo de los cuatro conjuntos, especialmente en mayúsculas (F1 de 36,3).

## Requisitos de hardware

- VRAM estimada para inferencia: con 95,6 M de parámetros en fp32, los pesos ocupan aproximadamente 0,38 GB; en fp16, unos 0,19 GB. La memoria total depende de la longitud de secuencia y del batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en CPU con latencia aceptable para lotes pequeños.
- Opciones de despliegue: transformers (AutoTokenizer/AutoModelForSeq2SeqLM), ONNX Runtime, y potencialmente llama.cpp si se convierte a GGUF, aunque no se publican pesos GGUF en el repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 spell (RUSpellRU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sage-fredt5-distilled-95m (este mirror) | 95,6 M | no disponible | 78,9 | MIT | Hugging Face |
| ai-forever/sage-fredt5-distilled-95m (original) | 95,6 M | no disponible | 78,9 | MIT | Hugging Face |
| sage-ai-service | no disponible | no disponible | 88,2 | no disponible | servicio de ai-forever |
| gpt-4 | no disponible | no disponible | 64,0 | propietaria | API de OpenAI |
| gpt-3.5-turbo | no disponible | no disponible | 42,7 | propietaria | API de OpenAI |

No se dispone de información sobre otros correctores rusos open source comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso; no está entrenado para otros idiomas.
- El rendimiento cae en textos muy ruidosos o con jerga técnica: en GitHubTypoCorpusRu el F1 de mayúsculas es de 36,3.
- Riesgo de sobrecorrección: al normalizar a la norma del ruso, puede alterar nombres propios, extranjerismos o términos técnicos que no sigan la norma.
- Riesgo de alucinación: como modelo generativo seq2seq, puede introducir palabras o cambiar el sentido en fragmentos ambiguos, especialmente en entradas muy degradadas.
- Es un espejo no oficial: el autor del mirror no está afiliado a ai-forever y no garantiza actualizaciones. Los pesos son idénticos al commit indicado, pero cualquier cambio posterior en el original no se reflejará aquí.
- La licencia MIT permite uso comercial, pero la atribución corresponde a los autores originales de ai-forever.
- No se especifican la longitud máxima de contexto ni los límites de tokens de entrada/salida en la información disponible; conviene validar el comportamiento con secuencias largas antes de usarlo en producción.
- No dispone de tool calling ni de modo agente; es un modelo de tarea única (corrección de texto).

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/Mitroshenkov87/voxprint-mirror-sage-fredt5-distilled-95m
- Modelo original: https://huggingface.co/ai-forever/sage-fredt5-distilled-95m
- Repositorio Voxprint: https://github.com/Mitroshenkov87/voxprint
- Arquitectura base FRED-T5-1.7B: https://huggingface.co/ai-forever/FRED-T5-1.7B
- Librería SAGE: https://github.com/ai-forever/sage
- Anuncio de SAGE en DataFest 2023: https://youtu.be/yFfkV0Qjuu0
- Paper sobre generación sintética de errores (Dialogue 2023): https://www.dialog-21.ru/media/5914/martynovnplusetal056.pdf
- Paper SAGE en EACL 2024: https://aclanthology.org/2024.findings-eacl.10/
