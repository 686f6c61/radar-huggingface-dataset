# JonusNattapong/thai-nlp-sent-base

## Resumen

thai-nlp-sent-base es un modelo de segmentación de frases en tailandés desarrollado por JonusNattapong para el proyecto thai-nlp. Se trata de un fine-tuning de intfloat/multilingual-e5-base (arquitectura XLM-RoBERTa) configurado como clasificador de tokens con una única etiqueta, que predice si dentro de cada token termina una frase. Resuelve un problema específico del tailandés: la ausencia de espacios entre palabras y la escritura continua sin puntuación clara, que complica la división en frases para pipelines de NLP.

El modelo se ha destilado a partir de thai-nlp-sent-large y se ofrece en dos formatos: un checkpoint fp16 de Hugging Face con 277 millones de parámetros y una versión podada de 122 millones de parámetros cuantizada a 8 bits (138 MB) para el runtime en Rust de thai-nlp. Está pensado para segmentar texto tal como se escribe, texto sin espacios y texto tipo reconocimiento automático del habla (ASR) sin espacios ni puntuación.

Su relevancia radica en que cubre una tarea de infraestructura poco atendida en tailandés con un modelo pequeño y desplegable en CPU, y publica resultados reproducibles sobre el benchmark OpenThai2.0-NLP-Core-Benchmark con umbral fijado previamente en conjuntos de desarrollo. La licencia CC BY-SA 4.0 permite uso comercial con atribución y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (XLMRobertaForTokenClassification, num_labels=1) |
| Parametros totales | 277.453.825 (122M tras poda del vocabulario) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (checkpoint Hugging Face), 8 bits (sentence-q8.model para el runtime Rust) |
| Idiomas soportados | tailandes (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (model.safetensors), sentence-q8.model (runtime Rust propio) |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-base, un transformer encoder XLM-RoBERTa, y se fine-tunea como clasificador de tokens con una sola salida logit por token que indica si la frase termina dentro de ese token. El entrenamiento se realizó en una NVIDIA L4 con batch 32 y precisión bf16, en dos etapas: tres épocas desde el modelo base con learning rate 3e-5 sobre los datos etiquetados (14,3 millones de tokens por época) y una época adicional con learning rate 2e-5 añadiendo 200.000 documentos tailandeses de FineWeb-2 etiquetados por thai-nlp-sent-large mediante destilación con umbrales (posiciones por encima de 0,5 son finales, por debajo de −3 no lo son, el resto no se entrena).

Los datos de entrenamiento incluyen UD Thai-TUD train, ALT Parallel Corpus train, 100.000 pares de una frase de scb-mt-en-th-2020, frases de Tatoeba agrupadas en documentos cortos, 7.686 documentos sintéticos en 24 registros generados con Qwen3-8B, y párrafos de Wikipedia tailandesa y wisesight-sentiment donde solo se conocen los finales de párrafo. Cada documento se presenta en tres formas (tal cual, frases unidas por un espacio y sin espacios ni puntuación). Se excluyeron datos de test del benchmark, corpus no comerciales (BEST, ORCHID, TED) y documentos que compartieran una secuencia de 16 caracteres con una frase de test.

## Capacidades

- Segmentación de frases en tailandés sobre texto tal como se escribe, con espacios.
- Segmentación de texto sin espacios entre frases.
- Segmentación de texto tipo ASR, sin espacios ni puntuación.
- Clasificación de tokens binaria (final de frase sí/no) por token.
- Ejecución en el runtime Rust de thai-nlp mediante el fichero sentence-q8.model.
- Inferencia en CPU sin GPU (unos 700 caracteres por segundo en un x86-64 de 4 núcleos con AVX2).
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso

- Preprocesado de corpus tailandeses: dividir documentos largos en frases antes de alimentar modelos de traducción, resumen o búsqueda, resolviendo la falta de puntuación del tailandés.
- Postprocesado de transcripciones ASR: el modelo está entrenado específicamente para texto sin espacios ni puntuación, de modo que puede reconstruir fronteras de frase en salidas de reconocimiento de voz.
- Tokenización para pipelines de TTS: segmentar el texto de entrada en frases para controlar prosodia y pausas en síntesis de voz.
- Indexación y recuperación de información: dividir documentos tailandeses en unidades de frase para un motor de búsqueda o un sistema RAG, mejorando la granularidad de los fragmentos.
- Análisis lingüístico y anotación: generar corpus anotados con fronteras de frase a partir de texto plano, útil para investigación en NLP tailandés.
- Despliegue en entornos sin GPU: la versión sentence-q8.model de 138 MB permite ejecutar la segmentación en servidores CPU o dispositivos con recursos limitados dentro del runtime Rust de thai-nlp.
- Limpieza de subtítulos y documentos legales: separar líneas y párrafos en frases para su publicación o procesamiento posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor (Boundary F1) sobre la parte de frases de OpenThai2.0-NLP-Core-Benchmark. El umbral −1,0 se eligió sobre 9 conjuntos de desarrollo antes de evaluar los conjuntos de test una sola vez.

| Sistema | Media de 12 | Tal como se escribe | Sin espacios | Tipo ASR |
|---|---:|---:|---:|---:|
| thai-nlp-sent-large | 81,7 | 84,4 | 81,1 | 79,7 |
| thai-nlp-sent-base (este modelo) | 79,1 | 83,7 | 77,4 | 76,2 |
| OpenThai2.0-NLP-Core-Lite (tabla del autor) | 78,6 | 84,2 | 76,6 | 75,1 |

Desglose por conjunto del modelo:

| Conjunto | Tal como se escribe | Sin espacios | Tipo ASR |
|---|---:|---:|---:|
| ALT | 92,0 | 88,3 | 85,1 |
| PUD | 89,2 | 83,2 | 82,4 |
| sukity | 78,8 | 74,2 | 72,6 |
| OPUS-100 | 74,8 | 64,0 | 64,6 |

En la validación de ALT sin espacios, la versión Rust cuantizada a 8 bits obtiene 87,7 F1 frente a 87,4 del checkpoint PyTorch.

## Requisitos de hardware

- VRAM estimada: el checkpoint fp16 de 277M parámetros ocupa aproximadamente 0,55 GB en memoria; con overhead de inferencia, menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; NVIDIA L4, T4, RTX 3060 o superiores son suficientes. Para entrenamiento se usó una L4.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más.
- Despliegue: Transformers (PyTorch) para el checkpoint safetensors; runtime Rust de thai-nlp con sentence-q8.model para CPU (138 MB, sin GPU).
- Rendimiento en CPU: unos 700 caracteres por segundo en un x86-64 de 4 núcleos con AVX2 (28.576 caracteres de texto ALT en 41 s tras 0,9 s de carga), 4,3 veces más rápido que el modelo large.
- Throughput en GPU: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (media de 12) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thai-nlp-sent-base | 277M (122M podado) | no disponible | 79,1 | CC BY-SA 4.0 | Hugging Face + runtime Rust |
| thai-nlp-sent-large | no disponible | no disponible | 81,7 | no disponible | Hugging Face |
| OpenThai2.0-NLP-Core-Lite | no disponible | no disponible | 78,6 | no disponible | Referenciado en la tabla del autor |

El modelo large ofrece la mejor precisión (81,7 de media) a costa de mayor tamaño y menor velocidad; la versión base prioriza despliegue ligero en CPU manteniendo una diferencia de 2,6 puntos en la media. Core-Lite queda ligeramente por debajo en la media (78,6) pero supera al base en texto tal como se escribe (84,2 frente a 83,7).

## Limitaciones y advertencias

- La poesía y las letras de canciones divididas línea a línea son el caso más débil (sukity tal como se escribe: 78,8).
- Los conjuntos OPUS-100 siguen líneas de subtítulos, por lo que sus puntuaciones son bajas para todos los sistemas (64,0-74,8 en este modelo).
- El modelo está limitado al tailandés; no procesa otros idiomas.
- Es un modelo de clasificación de tokens, no generativo: no produce texto ni razona.
- Riesgo de error en fronteras de frase en texto muy ruidoso o sin puntuación, especialmente en dominios poco representados en el entrenamiento.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false).
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia.
- La versión sentence-q8.model está podada a 48.221 piezas de vocabulario, por lo que puede no cubrir términos fuera del tailandés habitual.
- No se han documentado sesgos específicos más allá de los derivados de los corpus de entrenamiento (Wikipedia, Tatoeba, FineWeb-2).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JonusNattapong/thai-nlp-sent-base
- Modelo large del que se destila: https://huggingface.co/JonusNattapong/thai-nlp-sent-large
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Repositorio del proyecto thai-nlp: https://github.com/dek1billiontoken/thai-nlp
- Benchmark OpenThai2.0-NLP-Core-Benchmark: https://huggingface.co/datasets/iapp/OpenThai2.0-NLP-Core-Benchmark
- Corpus OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
