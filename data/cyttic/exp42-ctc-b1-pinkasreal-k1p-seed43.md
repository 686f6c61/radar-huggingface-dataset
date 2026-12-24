# cyttic/exp42-ctc-b1-pinkasreal-k1p-seed43

## Resumen

`exp42-ctc-b1-pinkasreal-k1p-seed43` es un modelo de reconocimiento óptico de escritura manuscrita (lector CTC) publicado por el usuario cyttic en Hugging Face. Se trata de un experimento de fine-tuning desde cero sobre el dataset Pinkas (manuscritos históricos hebreos anotados en libros de actas de la comunidad judía de Rodas), con semilla 43 y entrenado con 12 líneas reales del dataset Pinkas correspondientes a una página adaptada.

El modelo sigue el paradigma CTC (Connectionist Temporal Classification) para transcripción de líneas de texto manuscrito, con un total de 87.279.756 parámetros almacenados en formato safetensors (0,3 GB de repositorio). El objetivo es explorar la adaptación a escritura histórica real con datos escasos, un escenario relevante para proyectos de preservación documental y humanidades digitales que necesitan modelos especializados fuera del dominio de escritura moderna.

La model card reporta métricas de desarrollo sobre 3 páginas (108 líneas, contraste estirado, decodificación greedy): CER 0,7720 y WER 1,0276. Son cifras altas que reflejan la dificultad del dominio y del régimen de entrenamiento (solo 12 líneas reales), por lo que el modelo debe considerarse un experimento de investigación más que un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC reader (transcripcion de lineas manuscritas; backbone no detallado) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se publican variantes GGUF) |
| Idiomas soportados | no disponible en metadatos; el dataset Pinkas contiene textos historicos en hebreo |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un "vit CTC reader", es decir, un lector de líneas basado en arquitectura de vision transformer combinada con una cabeza de clasificación CTC para producir secuencias de caracteres directamente a partir de la imagen de la línea. El backbone concreto, el número de capas, la dimensión oculta, el vocabulario de salida y el tamaño de entrada no están detallados en la información disponible.

El entrenamiento corresponde al experimento `exp42`, run `b1_k1_s43`: fine-tuning desde cero con semilla 43 y un conjunto de adaptación de 12 líneas reales de 1 página del dataset Pinkas. No se indica el número de tokens, la composición exacta del dataset de entrenamiento ni la aplicación de técnicas de alineamiento como RLHF o DPO (poco habituales en modelos de reconocimiento visual). La evaluación se realiza sobre 3 páginas de desarrollo con 108 líneas, aplicando contraste estirado a las imágenes y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (OCR/HTR) mediante decodificación CTC.
- Especialización en escritura histórica del dataset Pinkas (libros de actas manuscritos).
- Producción de predicciones línea a línea con métricas CER/WER evaluables.
- No dispone de generación de texto libre, razonamiento, código, matemáticas ni visión general.
- No soporta tool calling, function calling ni uso como agente.
- Capacidades multilingües no documentadas; el dominio observado es hebreo histórico.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Transcripción archivística de libros de actas históricos: el modelo puede procesar imágenes de líneas manuscritas de documentos como los registros comunitarios del dataset Pinkas para generar transcripciones preliminares que después revisa un paleógrafo. Es adecuado porque está entrenado específicamente sobre ese tipo de escritura, aunque las métricas actuales exigen corrección humana.
- Experimentación en HTR con datos escasos: sirve como punto de partida para investigar técnicas de adaptación de lectores CTC con muy pocas líneas reales (12 en este run), evaluando cómo varía el CER/WER al ampliar el conjunto de adaptación.
- Generación de líneas base en proyectos de humanidades digitales: permite obtener una primera transcripción automática de páginas manuscritas para priorizar el trabajo manual de los investigadores.
- Evaluación comparativa de semillas y configuraciones: al estar etiquetado con semilla 43 y run `b1_k1`, puede usarse junto con otros runs del mismo autor para analizar la varianza del proceso de entrenamiento.
- Preprocesado de corpus documentales: integrado en un pipeline que aplique estirado de contraste y segmentación de líneas, el modelo puede generar transcripciones candidatas para construir corpus de entrenamiento de modelos mayores.
- Docencia e investigación en OCR/HTR: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que lo convierte en material reproducible para estudiar decodificación CTC y métricas CER/WER en un dominio real.

## Benchmarks y rendimiento

Métricas reportadas en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0,7720 |
| WER | 1,0276 |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 millones de parámetros en safetensors de 0,3 GB, la inferencia en precisión completa (fp32) ronda los 0,35-0,5 GB de VRAM teniendo en cuenta activaciones; en fp16/bf16 aproximadamente 0,2-0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se ha diseñado como modelo de investigación, por lo que no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier tarjeta consumer reciente (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: al no publicarse pesos GGUF ni scripts de servicio, no está garantizada la compatibilidad con vLLM, llama.cpp, Ollama o TGI; sería necesaria una implementación propia del backbone ViT + cabeza CTC para servir el modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (lectores CTC especializados en el dataset Pinkas) en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-k1p-seed43 | 87,3 M | no disponible | CER 0,7720 / WER 1,0276 (dev) | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Métricas de desarrollo muy altas (CER 0,7720 y WER 1,0276): la transcripción automática no es fiable sin revisión humana.
- Entrenado con solo 12 líneas reales de 1 página adaptada: riesgo elevado de sobreajuste y baja generalización a otras páginas, escritores o estilos caligráficos.
- Sesgos conocidos: no documentados; al provenir de un único dataset (Pinkas) cabe esperar sesgo hacia el estilo caligráfico y la ortografía de ese corpus.
- Riesgo de alucinación: en CTC no hay generación libre, pero sí inserciones y sustituciones de caracteres que pueden distorsionar transcripciones históricas.
- Limitaciones de contexto e idioma: no se documenta el vocabulario de salida ni los idiomas soportados; el dominio observado es hebreo histórico manuscrito.
- Restricciones de licencia: CC-BY-NC-SA 4.0 prohíbe el uso comercial y exige atribución y compartir igual; cualquier producto comercial que quiera integrar el modelo necesita una licencia alternativa del autor.
- Caveat para producción: el repositorio carece de pipeline declarado (`Pipeline: no disponible`), no hay tarjetas de inferencia ni demos, y el formato safetensors requiere implementar el cargador específico del backbone CTC.
- Estado experimental: el nombre (`exp42`, run `b1_k1_s43`) indica que es un run de investigación, no un modelo estabilizado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k1p-seed43
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); el enlace directo a Zenodo no figura en la información proporcionada.
- Otros enlaces (paper, blog, repositorio, demo): no disponibles en la información proporcionada.
