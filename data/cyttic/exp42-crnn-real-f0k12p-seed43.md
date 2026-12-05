# cyttic/exp42-crnn-real-f0k12p-seed43

## Resumen

exp42-crnn-real-f0k12p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario cyttic en el marco de un proyecto experimental denominado "Pinkas pilot" (exp42). El modelo se ha entrenado desde cero (finetune from scratch) sobre 428 líneas reales del corpus Pinkas, un conjunto de manuscritos hebreos históricos, con la semilla 43 como identificador de la ejecución. Su propósito es transcribir texto manuscrito en imágenes de páginas de manuscritos, no generar texto libre.

Se trata de un modelo muy pequeño, con 5.329.926 parámetros totales, empaquetado en formato safetensors y distribuido bajo licencia MIT. No dispone de información publicada sobre arquitectura detallada, longitud de contexto, idiomas soportados ni pipeline de Hugging Face, lo que limita su evaluación fuera del entorno experimental para el que fue creado. Su relevancia es acotada: sirve como artefacto reproducible de un experimento de investigación sobre OCR de manuscritos históricos, no como modelo de propósito general.

La model card reporta métricas de desarrollo sobre tres páginas retenidas (108 líneas, con contraste estirado y decodificación greedy): CER de 0,1735 y WER de 0,5402. Estos valores sitúan al modelo en un régimen de error alto para producción, coherente con un experimento piloto de pocas líneas de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (corpus Pinkas en hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, típica de los sistemas de reconocimiento de texto en imagen: una pila convolucional extrae características visuales de la línea de texto, una capa recurrente modela la secuencia y una cabeza CTC produce la transcripción alineada sin segmentación explícita. El autor indica "finetune from scratch", es decir, entrenamiento desde inicialización aleatoria, con semilla 43 y sin aumento de datos en tiempo de entrenamiento (train-time augmentation: off). Se aplicó una rotación A1 y un pliegue de validación cruzada (fold 0).

El conjunto de entrenamiento consta de 428 líneas reales extraídas de 12 páginas adaptadas del corpus Pinkas. Las páginas retenidas para evaluación son pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. El conjunto de desarrollo empleado para las métricas reportadas comprende 3 páginas y 108 líneas, con preprocesado de contraste estirado y decodificación greedy. No se documentan número de tokens de entrenamiento, composición del dataset más allá de las líneas Pinkas, ni uso de RLHF o DPO (no aplicables a un modelo OCR).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas o páginas de manuscritos históricos (corpus Pinkas).
- Transcripción condicionada al dominio: el modelo está especializado en el estilo caligráfico y el layout de las páginas de entrenamiento.
- Decodificación CTC greedy, sin necesidad de segmentación previa de caracteres.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del OCR.
- Capacidades multilingües: no disponibles; el entrenamiento se limita a líneas del corpus Pinkas.
- No es un modelo generativo de texto libre: su salida es una secuencia de caracteres transcrita.

## Casos de uso

- Transcripción asistida de manuscritos históricos del corpus Pinkas: el modelo puede procesar líneas de páginas del mismo dominio y generar una transcripción preliminar que un paleógrafo revise y corrija, reduciendo el trabajo manual de tecleado.
- Investigación en OCR de escritura manuscrita: sirve como línea base reproducible (semilla 43, sin aumento de datos) para comparar variantes de arquitectura CRNN o estrategias de preprocesado sobre el mismo conjunto de páginas.
- Generación de datos de entrenamiento preliminares: las transcripciones del modelo, tras corrección humana, pueden alimentar iteraciones posteriores con más líneas o con aumento de datos activado.
- Evaluación de pipelines de preprocesado de imagen: dado que la model card especifica contraste estirado y rotación A1, el modelo permite medir el impacto de distintas normalizaciones sobre el CER en las páginas retenidas.
- Docencia y demostración de sistemas CTC: por su tamaño reducido (5,3 M de parámetros), es adecuado para ilustrar el funcionamiento de una CRNN con CTC en un entorno controlado.
- Indexación aproximada de fondos documentales: para búsqueda por palabras clave sobre grandes colecciones, las transcripciones ruidosas pueden servir para recuperación preliminar, siempre con verificación humana dado el WER de 0,5402.
- Reproducibilidad de experimentos: los artefactos incluidos (results.json, dev_predictions.tsv, train log) permiten replicar la evaluación sobre las páginas de desarrollo indicadas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de desarrollo del propio autor:

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1735 | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |
| WER | 0,5402 | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros sistemas OCR sobre el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 5,3 M de parámetros; en la práctica, el cuello de botella es la imagen de entrada, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.), e incluso en CPU para volúmenes pequeños.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un runtime compatible con la arquitectura del autor (PyTorch); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-f0k12p-seed43 | 5,3 M | no disponible | CER 0,1735 / WER 0,5402 en dev propio | MIT | Hugging Face |
| Tesseract (OCR clásico) | no aplica (motor LSTM) | no aplica | no comparable directamente | Apache 2.0 | ampliamente disponible |
| TrOCR (variantes base/large) | 62 M – 558 M | 512 tokens de imagen | no disponible en esta ficha | MIT | Hugging Face |
| Kraken / OCR-D (modelos históricos) | variable | no aplica | no disponible en esta ficha | variable | repositorios académicos |

La comparación es orientativa: no se han publicado evaluaciones cruzadas entre este modelo y las alternativas sobre el mismo conjunto de páginas Pinkas, por lo que los valores de rendimiento de los otros sistemas no son directamente contrastables.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se ha entrenado exclusivamente con 428 líneas de 12 páginas del corpus Pinkas; generalizará mal a otras manos, estilos caligráficos, layouts o idiomas.
- Riesgo de alucinación: en OCR, el equivalente es la sustitución o invención de caracteres; con un WER de 0,5402 en desarrollo, la tasa de error a nivel de palabra es muy alta y exige revisión humana.
- Limitaciones de contexto e idioma: no se documenta ventana de contexto ni idiomas soportados; el dominio efectivo es el hebreo histórico del corpus Pinkas.
- Restricciones de licencia: los pesos se distribuyen bajo MIT, lo que permite uso comercial, pero el corpus Pinkas subyacente está bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019), por lo que debe respetarse la atribución de los datos.
- Caveat para producción: el modelo está marcado como experimento piloto (exp42), sin pipeline declarado, sin descargas ni validación externa; no es adecuado para despliegue en producción sin un conjunto de evaluación propio y un proceso de corrección humana.
- El preprocesado importa: las métricas reportadas se obtuvieron con contraste estirado y decodificación greedy; otros preprocesados pueden degradar el rendimiento de forma significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f0k12p-seed43
- Corpus Pinkas (Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
