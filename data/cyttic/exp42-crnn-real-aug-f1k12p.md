# cyttic/exp42-crnn-real-aug-f1k12p

## Resumen

El modelo `cyttic/exp42-crnn-real-aug-f1k12p` es un lector CRNN con decodificación CTC desarrollado por el usuario cyttic dentro del proyecto «Pinkas pilot» (experimento 42), una línea de trabajo orientada al reconocimiento de texto manuscrito en documentos históricos hebreos. El modelo ha sido entrenado desde cero («finetune from scratch») con semilla 42 sobre 374 líneas reales de 12 páginas del conjunto de datos Pinkas, aplicando aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`.

Su relevancia es acotada pero específica: se trata de un modelo de OCR manuscrito (manuscript text line recognition) de pequeño tamaño —5.329.926 parámetros según los metadatos del Hub— diseñado para líneas individuales, no para texto general. En las páginas de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) alcanza un CER de 0,1418 y un WER de 0,4661. Es un artefacto de investigación reproducible (incluye resultados, predicciones de dev y registro de entrenamiento) más que un modelo listo para producción.

La información pública disponible es escasa: el repositorio ocupa 0,0 GB, no se declaran idiomas, no hay pipeline asignado y no consta ningún resultado de benchmarks estándar. La licencia es CC-BY-NC-SA-4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de linea de texto, sin ventana de contexto autoregresiva) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (datos de entrenamiento procedentes del dataset Pinkas, escritura manuscrita hebrea) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (convolutional recurrent neural network) con cabeza CTC para el reconocimiento de líneas de texto manuscrito: las capas convolucionales extraen características de la imagen de la línea y las recurrentes modelan la secuencia antes de la decodificación CTC, que permite alinear secuencia de imagen y transcripción sin segmentación a nivel de carácter. No hay datos disponibles sobre el número de capas, canales, tipo de celda recurrente (LSTM/GRU) ni resolución de entrada.

El entrenamiento parte de cero («from scratch») con semilla 42 y utiliza 374 líneas reales procedentes de 12 páginas del corpus Pinkas. Se aplica aumento de datos en entrenamiento, descrito en la model card como «A1 rotation fold 1». Las páginas reservadas para evaluación («held-out pages») son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`; las páginas de desarrollo son 3 páginas con 108 líneas. No se documenta el uso de RLHF, DPO ni ninguna técnica de optimización posterior al entrenamiento supervisado.

## Capacidades

- Reconocimiento de texto manuscrito (OCR de líneas) sobre imágenes de documentos históricos.
- Decodificación CTC con estrategia greedy en la evaluación publicada (CER 0,1418, WER 0,4661 sobre el conjunto de desarrollo).
- Robustez parcial a transformaciones geométricas mediante aumento de datos en entrenamiento (rotación, «A1 rotation fold 1»).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el entrenamiento se limita al dominio Pinkas.
- Modo «thinking» o capacidades especiales: no disponibles.

## Casos de uso

- Digitalización de registros históricos comunitarios: el modelo recibe recortes de líneas manuscritas del corpus Pinkas y devuelve la transcripción; su entrenamiento específico sobre 374 líneas reales de estos documentos lo hace adecuado para experimentos de transcripción asistida en ese dominio concreto.
- Investigación en reconocimiento de escritura histórica: sirve como línea base reproducible (semilla 42, aumento A1, partición de páginas documentada) para comparar frente a otros lectores CTC o modelos de visión-lenguaje en el mismo conjunto de evaluación.
- Evaluación de técnicas de aumento de datos: al aislar el efecto de la rotación A1 sobre un lector CRNN pequeño, permite medir la ganancia del aumento en CER y WER con solo ~5,3 M de parámetros.
- Prototipado de pipelines de OCR en entornos con recursos limitados: con 5,3 M de parámetros y pesos en safetensors, el modelo puede integrarse en flujos de preprocesado de imágenes (estiramiento de contraste, recorte de líneas) y validación de transcripciones en una máquina de investigación sin GPU de gran capacidad.
- Generación de transcripciones preliminares para revisión humana: dado el WER de 0,4661 en desarrollo, los resultados son útiles como borrador que un transcriptor corrige, no como salida final.
- Análisis comparativo de particiones de datos (held-out frente a dev): la model card documenta explícitamente las páginas de cada conjunto, lo que permite reproducir y auditar experimentos de generalización entre páginas.
- Benchmarking interno de nuevos lectores: el par CER/WER sobre 108 líneas de desarrollo ofrece una referencia cuantitativa para medir mejoras de modelos posteriores del mismo proyecto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1418 | Dev (3 paginas, 108 lineas) |
| WER | 0,4661 | Dev (3 paginas, 108 lineas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se ofrecen métricas sobre el conjunto de páginas held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.329.926 parámetros en precisión completa (float32) los pesos ocupan aproximadamente 21 MB; en float16, unos 11 MB. No se dispone de datos sobre cuantización ni sobre memoria adicional de activaciones para la entrada de imagen.
- GPU recomendadas: no disponible. Por tamaño, el modelo es ejecutable en CPU y en cualquier GPU consumer; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos cientos de MB de VRAM; también en CPU.
- Opciones de despliegue: no disponible. El repositorio solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (opciones orientadas a modelos de lenguaje, no a lectores CRNN).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cyttic/exp42-crnn-real-aug-f1k12p | 5.329.926 | CRNN + CTC (OCR de lineas) | no aplica | CER 0,1418 / WER 0,4661 en dev | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas CRNN/CTC para manuscrito historico | no disponible | CRNN/SVTR + CTC | no aplica | no disponible | no disponible | no disponible |
| Modelos de vision-lenguaje para OCR (p. ej. familia Qwen2-VL, Florence-2) | no disponible en esta ficha | VLM | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables en la informacion proporcionada; la comparativa queda limitada a la categoría funcional.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El entrenamiento se limita a 374 líneas reales de 12 páginas del corpus Pinkas, por lo que la generalización a otras manos, épocas o tipos documentales es incierta.
- Riesgo de alucinación: en un decodificador CTC no aplica la alucinación generativa, pero sí la sustitución y omisión de caracteres, reflejada en un WER de 0,4661 en desarrollo.
- Limitaciones de contexto o idioma: opera sobre líneas individuales, no sobre documentos completos; no se declaran idiomas soportados y el dominio es la escritura manuscrita hebrea del dataset Pinkas.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige atribución y compartir bajo la misma licencia las obras derivadas; además, el dataset Pinkas es CC-BY-4.0.
- Caveats para producción: el modelo es un artefacto de investigación con 0 descargas y 0 likes, sin pipeline declarado, sin datos de cuantización y sin métricas sobre el conjunto held-out; no debe desplegarse en producción sin validación adicional.
- Reproducibilidad: la model card detalla las páginas de entrenamiento, desarrollo y held-out, pero no la configuración completa de entrenamiento (épocas, optimizador, tasa de aprendizaje) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f1k12p
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). No se proporciona URL directa en la informacion disponible.
- Repositorio de código (`exp42_pinkas/pinkas_augment.py`): referencia en la model card sin URL disponible.
