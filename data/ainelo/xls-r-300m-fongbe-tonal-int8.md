# AInelo/xls-r-300m-fongbe-tonal-int8

## Resumen

xls-r-300m-fongbe-tonal-int8 es un modelo de reconocimiento automático del habla (ASR) para fongbe (fon, fɔ̀ngbè), la lengua más hablada de Benín, desarrollado por AInelo. Su particularidad es que transcribe el tono de cada sílaba, un rasgo fonémico esencial en fongbe que la mayoría de sistemas ASR descartan. Se construyó para el reto de Zindi «Frugal Tonal ASR for Fongbe» (diciembre de 2026) sobre el corpus J'aime Ma Langue.

El modelo deriva de facebook/wav2vec2-xls-r-300m (315,5 M de parámetros, 24 capas transformer), afinado con CTC sobre 134 horas de audio y cuantizado dinámicamente a int8 en formato ONNX. El sistema completo ocupa 372 MB (356 MB de modelo acústico int8 más 16 MB de modelo de lenguaje KenLM de 5-gramas sobre sílabas con tonos) y está diseñado para inferencia frugal: un único hilo de CPU, factor de tiempo real 0,56, pico de memoria de 1,5 GB y funcionamiento sin conexión.

Su relevancia radica en que demuestra que un ASR tonal de calidad competitiva (9,03 % de tasa de error de sílabas con tonos en la tabla pública del reto) puede ejecutarse en hardware muy limitado, lo que abre la puerta a aplicaciones de preservación lingüística y servicios de voz en contextos de conectividad y cómputo restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer) con cabeza CTC; 24 capas |
| Parametros totales | 315.477.670 (315,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo acústico; ventana de entrada no especificada en la información) |
| Tipos de cuantizacion | int8 dinámica (ONNX); pesos fp32 en safetensors |
| Idiomas soportados | fongbe (fon, fɔ̀ngbè) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (fp32), ONNX (int8), KenLM binario (5-gramas de sílabas) |

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2ForCTC derivado de facebook/wav2vec2-xls-r-300m, con 24 capas y 315,5 M de parámetros. La cabeza de salida produce 38 tokens: letras del alfabeto fongbe, dígitos de tono 1 a 5 (1 alto, 2 bajo, 3 ascendente, 4 descendente, 5 medio), espacio entre sílabas y «|» entre palabras. El entrenamiento se realizó con pérdida CTC sobre 134 horas de grabaciones del corpus J'aime Ma Langue (MTDI, ASIN, IIDiA, Benín), descrito por Laleye et al. (2026), y se llevó a cabo en GPU gratuitas de Kaggle (2 × T4).

La innovación principal es la representación de salida: los objetivos se construyen con el silabificador oficial del reto (`syllabify.py`), de modo que el modelo predice sílabas con su tono asociado. La decodificación combina el modelo acústico int8 con un modelo de lenguaje KenLM de 5-gramas sobre sílabas con tonos (16 MB) mediante beam search (parámetros por defecto: beam 64, alpha 0,5, beta 1,0). El modelo acústico también predice fronteras de palabra, pero el modelo de lenguaje no restaura dichas fronteras. No se menciona uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automático del habla en fongbe con transcripción del tono de cada sílaba.
- Salida en dos formatos: texto legible con acentos tonales y formato de sílabas con dígito de tono (1 alto, 2 bajo, 3 ascendente, 4 descendente, 5 medio).
- Decodificación greedy (solo modelo acústico, con fronteras de palabra) y decodificación con beam search y modelo de lenguaje KenLM.
- Inferencia en CPU con un solo hilo, sin GPU ni conexión a internet.
- Conversión de audio de cualquier formato si se dispone de ffmpeg.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de audio en comunidades rurales de Benín: el sistema completo (372 MB, 1,5 GB de RAM, un hilo de CPU) puede desplegarse en equipos modestos sin GPU ni internet, lo que permite digitalizar grabaciones de campo en condiciones de conectividad limitada.
- Preservación lingüística y documentación: la transcripción con tonos preserva información fonémica que los sistemas ASR estándar pierden, útil para corpus de investigación sobre fongbe.
- Subtitulado y accesibilidad de contenidos en fongbe: con un factor de tiempo real de 0,56 en un hilo de CPU, puede procesar audio aproximadamente al doble de velocidad que el tiempo real para generar transcripciones de programas de radio o vídeo.
- Evaluación y benchmarking de ASR tonal: el modelo sirve como referencia reproducible (formato de sílabas oficial del reto Zindi) para comparar sistemas de reconocimiento de lenguas tonales.
- Integración en aplicaciones de voz offline: mediante el script `transcribe.py` o la API Python `FongbeASR`, se puede incorporar la transcripción en herramientas locales de dictado o atención en fongbe sin dependencias de la nube.
- Investigación y ajuste fino: los pesos fp32 en safetensors permiten continuar el entrenamiento con Wav2Vec2ForCTC de Transformers sobre nuevos datos etiquetados con el silabificador oficial.
- Evaluación comparativa de modelos XLS-R: al derivar de wav2vec2-xls-r-300m, facilita contrastar el impacto del ajuste tonal frente al modelo base multilingüe.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de error de sílabas con tonos | 9,03 % | Tabla pública del reto Zindi, int8 + LM |
| Tasa de error de sílabas con tonos | 9,89 % | Validación reservada (14 hablantes + 2 libros de la Biblia), int8 + LM |
| Tasa de error de sílabas con tonos | 12,10 % | Validación reservada, int8, greedy, sin LM |

Datos declarados por el autor en el model-index; no verificados de forma independiente. El autor no publica comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU. Pico de memoria RAM de 1,5 GB.
- GPU recomendadas: no aplica para el despliegue frugal (ONNX int8 en CPU). El entrenamiento se realizó en 2 × T4.
- Cabe en cualquier equipo con 1,5 GB de RAM libre y un núcleo de CPU; no necesita GPU de consumo.
- Velocidad: factor de tiempo real de 0,56 en un hilo de CPU (0,56 s de cómputo por segundo de audio); el ejemplo de la model card reporta 5,46 s de proceso para un clip con RTF 0,531.
- Tamaño del sistema: 372 MB (modelo acústico int8 de 356 MB + LM de 16 MB).
- Opciones de despliegue: ONNX Runtime + pyctcdecode + kenlm mediante `inference/transcribe.py`; pesos fp32 con Transformers (Wav2Vec2ForCTC). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Restricciones del reto que cumple: 1 hilo de CPU, RTF ≤ 1, RAM ≤ 2 GB, tamaño total ≤ 1000 MB con LM, offline.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia estructural, el modelo deriva de facebook/wav2vec2-xls-r-300m (315,5 M de parámetros, licencia y contexto no disponibles en esta ficha), pero no hay datos de rendimiento de ese modelo base en fongbe tonal para comparar.

| Modelo | Parametros | Contexto | Rendimiento en fongbe tonal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AInelo/xls-r-300m-fongbe-tonal-int8 | 315,5 M | no disponible | 9,03 % SER (tabla pública Zindi) | cc-by-sa-4.0 | Hugging Face, demo online |
| facebook/wav2vec2-xls-r-300m | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos ASR para fongbe | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- El modelo de lenguaje no restaura fronteras de palabra: tras el beam search, la salida queda segmentada por sílabas (el modelo acústico greedy sí predice fronteras).
- El alcance lingüístico se limita a fongbe; no hay soporte multilingüe.
- No se documentan sesgos específicos, pero al entrenarse sobre 134 horas de un corpus concreto (incluyendo 2 libros de la Biblia en la validación) puede presentar menor precisión en dominios, acentos o hablantes alejados de esa distribución.
- Riesgo de alucinación propio de modelos CTC con LM: el modelo de lenguaje puede sesgar la decodificación hacia secuencias más probables del corpus de entrenamiento.
- Licencia cc-by-sa-4.0: permite uso comercial pero exige atribución y compartir obras derivadas bajo la misma licencia; conviene revisar las implicaciones para productos propietarios.
- La cuantización int8 introduce una penalización de error (12,10 % greedy sin LM frente a 9,89 % con LM en la validación reservada); para máxima precisión puede requerirse el checkpoint fp32.
- No hay información sobre el rango de frecuencia de muestreo ni sobre el preprocesado exacto más allá de la normalización a media cero y varianza unitaria indicada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AInelo/xls-r-300m-fongbe-tonal-int8
- Demo online: https://totonlionel.com/asr-fongbe/
- Artículo sobre el corpus JML (Laleye et al., 2026): https://arxiv.org/abs/2612.00019
- Artículo de XLS-R (referenciado en los tags): https://arxiv.org/abs/2103.07762
- Dataset: https://huggingface.co/datasets/JaimeMaLangue/JML-Hackathon-fon-asr-data
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
