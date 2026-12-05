# CobuildX-AI/InDIM-small

## Resumen

InDIM-small es un encoder compacto de 32 millones de parámetros desarrollado por CobuildX-AI dentro de la familia InDIM (Indic Decision Intelligence Models), orientada a lenguas de la India. El modelo cubre doce idiomas índicos (asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, oriya, panyabí, tamil, telugu y urdu) además de inglés, y está diseñado para leer tanto escritura nativa como texto romanizado y code-mixed (mezcla de lenguas y alfabetos en una misma frase).

Se trata de un modelo base de tipo encoder, no un generador: su propósito es servir de punto de partida para ajuste fino en tareas de clasificación, etiquetado de tokens (NER, detección de PII) y recuperación semántica. Su relevancia radica en la relación entre tamaño y rendimiento: con unos 32M de parámetros supera a mmBERT-small (140M) en 11 de 14 benchmarks ajustados según el autor, corre aproximadamente tres veces más rápido en CPU y mantiene la calidad bajo cuantización int8.

La arquitectura es un encoder ModernBERT de 12 capas con embeddings factorizados y un tokenizador Unigram de 128.064 piezas. Está publicado con licencia Apache 2.0, lo que facilita su uso comercial, y se distribuye en safetensors y ONNX (fp32 e int8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder: 12 capas, hidden 384, FFN 576, 6 cabezas, RoPE, atención global cada tercera capa y atención local de 128 tokens en el resto |
| Parametros totales | 31,5M encoder + 0,3M cabeza masked-LM (31.816.512 en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de preentrenamiento (funciona con entradas más largas; ver resultados de PII) |
| Tipos de cuantizacion | fp32 (pesos originales), fp16 (inferencia exacta), int8 dinámica (ONNX incluido) |
| Idiomas soportados | as, bn, gu, hi, kn, ml, mr, or, pa, ta, te, ur, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8 dinámica) |

## Arquitectura y entrenamiento

InDIM-small es un encoder transformer de la familia ModernBERT con 12 capas, dimensión oculta de 384, FFN de 576 y 6 cabezas de atención. Incorpora codificación posicional rotatoria (RoPE) y un esquema de atención híbrida: una capa de atención global cada tres capas y atención local de ventana de 128 tokens en las demás, lo que reduce el coste computacional en secuencias largas. El vocabulario es un tokenizador Unigram de 128.064 piezas orientado a lenguas índicas e inglés, con embedding de palabra factorizado de 128 dimensiones atado a la capa de salida; esta factorización obliga a cargar el código del repositorio con `trust_remote_code=True`.

El modelo se preentrenó con objetivo masked language modeling sobre secuencias de 512 tokens. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del corpus, aunque indica que la evaluación sin ajuste fino procede de fuentes similares a las de preentrenamiento. No se menciona RLHF ni DPO, algo coherente con un encoder base. La innovación destacable es la combinación de vocabulario amplio, embedding factorizado y atención híbrida para lograr cobertura multilingüe y de texto romanizado con un coste de parámetros muy bajo.

## Capacidades

- Relleno de máscaras (fill-mask) y predicción de palabra enmascarada sobre texto índico nativo, romanizado y code-mixed.
- Generación de embeddings de frase (mean pooling) para recuperación semántica y búsqueda cross-lingüe.
- Clasificación de secuencias tras ajuste fino: intención, sentimiento, odio, abuso, paráfrasis, razonamiento causal.
- Etiquetado de tokens tras ajuste fino: NER, slot filling y detección de información personal identificable (PII) con 27 tipos.
- Lectura de escritura nativa, texto romanizado (hindi, tamil, etc. en letras latinas) y mezcla de lenguas.
- Soporte de cabezas estándar de ModernBERT (`AutoModelForSequenceClassification`, `AutoModelForTokenClassification`) con pooling "cls" o "mean".
- Exportación ONNX con entradas `input_ids` y `attention_mask` que devuelve el último estado oculto.
- No soporta tool calling, agentes ni generación de texto libre: es un encoder, no un modelo causal.

## Casos de uso

- Detección de PII en documentos índicos: ajustando la cabeza de etiquetado de tokens se obtiene un extractor de 27 tipos de datos personales con F1 tipado de 0,989 en Ylemis India-PII y 0,960 en IndiaPII-Bench, adecuado para cumplimiento normativo en texto multilingüe.
- Clasificación de intenciones en asistentes conversacionales: con 85,2 de accuracy en MASSIVE (60 intenciones, 7 idiomas) sirve como enrutador de consultas en centros de atención al cliente que operan en varias lenguas índicas.
- Análisis de sentimiento en redes sociales: maneja texto romanizado y code-mixed, frecuente en publicaciones reales, con macro F1 de 0,512 en fuentes de telugu, inglés y hindi romanizado.
- Moderación de contenido: detección de odio (PR-AUC 0,749 en Hindi HateCheck) y de abuso o blasfemias (macro F1 0,703) para filtrar comentarios en plataformas con audiencia índica.
- Reconocimiento de entidades nombradas: F1 de entidad de 0,704 en Naamapadam sobre 11 idiomas, útil para extracción de personas, organizaciones y lugares en pipelines de datos.
- Búsqueda semántica cross-lingüe: con embeddings mean-pooled alcanza 0,502 de accuracy@1 en inglés → escritura nativa sobre FLORES, lo que permite indexar documentos en una lengua y consultar en otra.
- Slot filling para asistentes de voz: span F1 de 0,700 en MASSIVE con 55 tipos de slot, para extraer parámetros de comandos de usuario.
- Despliegue en CPU o dispositivos edge: con 32M de parámetros y ONNX int8, encaja en entornos con recursos limitados donde un modelo de 140M no sería viable.

## Benchmarks y rendimiento

Resultados de ajuste fino frente a mmBERT-small (140M), según la model card. Media de 3 ejecuciones salvo indicación.

| Tarea | Conjunto de test | Métrica | InDIM-small (32M) | mmBERT-small (140M) |
|---|---|---|---|---|
| Intención (60 intenciones, 7 idiomas) | MASSIVE test | accuracy | 85,2 | 84,2 |
| Sentimiento | IndicSentiment (13 idiomas) | accuracy | 0,822 | 0,839 |
| Sentimiento | Telugu/inglés/hindi romanizado | macro F1 | 0,512 | 0,508 |
| Slot filling (55 tipos) | MASSIVE test | span F1 | 0,700 | 0,680 |
| PII (27 tipos) | test sintético propio | span F1 | 0,992 | 0,993 |
| PII | Ylemis India-PII | F1 tipado | 0,989 | 0,987 |
| PII | IndiaPII-Bench | F1 tipado | 0,960 | 0,950 |
| PII | IndicPIIDetX (14 tipos) | F1 tipado | 0,950 | 0,930 |
| PII | IndicPIIDetX (27 tipos) | F1 tipado | 0,906 | 0,894 |
| Abuso/blasfemia (5 etiquetas) | gold set 3.980 textos | macro F1 | 0,703 | 0,725 |
| Odio | Hindi HateCheck | PR-AUC | 0,749 | 0,742 |
| Razonamiento causal (solo inglés) | IndicCOPA, 18 idiomas | accuracy (1 ejecución) | 0,533 | 0,530 |
| Paráfrasis (solo inglés) | IndicXParaphrase, 10 idiomas | accuracy (1 ejecución) | 0,571 | 0,561 |
| Entidades nombradas | Naamapadam, 11 idiomas | entity F1 (1 ejecución) | 0,704 | 0,671 |

Sin ajuste fino, predicción de palabra enmascarada (bits por carácter, menor es mejor):

| Texto | InDIM-small | mmBERT-small |
|---|---|---|
| Todos los índicos (macro) | 1,571 | 2,314 |
| Escritura nativa | 1,263 | 1,737 |
| Romanizado natural | 1,856 | 3,051 |
| Romanizado transliterado | 1,410 | 2,907 |
| Code-mixed | 2,146 | 2,377 |
| Inglés | 0,986 | 0,731 |

Recuperación cross-lingüe (FLORES devtest, accuracy@1, media de 12 idiomas): inglés → nativo centrado 0,502 frente a 0,248 de mmBERT-small; nativo → inglés centrado 0,513 frente a 0,200.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en fp32 (pesos de ~127 MB) y alrededor de 130 MB en int8; el coste real lo marca el tamaño de lote y la longitud de secuencia.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090 o A100 queda sobredimensionada para este modelo y se aprovecharía solo con lotes muy grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más (GTX 1650, RTX 3060, etc.), e incluso en iGPU y CPU.
- Despliegue: transformers (con `trust_remote_code=True`), ONNX Runtime (fp32 e int8), y servidores de inferencia compatibles con modelos de transformers; no se mencionan integraciones específicas con vLLM, llama.cpp u Ollama, y al ser un encoder no aplican los formatos GGUF de decodificación.
- Latencia y throughput: el autor indica que corre aproximadamente 3 veces más rápido en CPU que mmBERT-small (140M); no se publican cifras absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| InDIM-small | 31,5M | 512 (preentrenamiento) | Apache 2.0 | Encoder índico + inglés, romanizado y code-mixed; gana en 11 de 14 tareas ajustadas |
| mmBERT-small | 140M | no disponible | no disponible | Comparable directo; mejor en sentimiento IndicSentiment, abuso y PII sintético; mucho peor en romanizado y recuperación |
| IndicBERT v2 | no disponible | no disponible | no disponible | Citado por el autor como comparación en los modelos ajustados; sin cifras en la información disponible |
| mmBERT-base | no disponible | no disponible | no disponible | Citado como comparación en los modelos ajustados; sin cifras en la información disponible |

## Limitaciones y advertencias

- El inglés es su punto más débil: en predicción de palabra enmascarada obtiene 0,986 bits por carácter frente a 0,731 de mmBERT-small.
- Pierde frente a mmBERT-small en sentimiento sobre IndicSentiment (−0,017 de accuracy) y en detección de abuso (−0,022 de macro F1).
- La transferencia desde entrenamiento solo en inglés es pobre: razonamiento causal y paráfrasis quedan cerca del azar (0,533 y 0,571) en ambos modelos.
- Los resultados de predicción de palabra enmascarada proceden de fuentes similares a las de preentrenamiento, lo que favorece al modelo; el propio autor advierte que no es una comparación justa de modelado de lenguaje.
- La longitud de preentrenamiento es de 512 tokens; aunque el autor reporta buen rendimiento en textos más largos para PII, no hay garantía general de calidad más allá de esa ventana.
- Es un modelo base: sin ajuste fino no realiza clasificación ni extracción; requiere cabezas de tarea y un learning rate relativamente alto (2e-4 a 8e-4).
- La factorización del embedding exige `trust_remote_code=True`, lo que implica ejecutar código del repositorio y debe revisarse en entornos de producción.
- Riesgo de alucinación bajo en tareas discriminativas, pero los clasificadores ajustados pueden producir falsos positivos o negativos en dominios alejados de los datos de entrenamiento.
- No se documentan sesgos específicos ni composición del corpus de preentrenamiento, lo que dificulta auditar el comportamiento en subgrupos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene verificar los términos de los datasets de ajuste fino empleados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/InDIM-small
- mmBERT-small (comparación): https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset IndicPIIDetX: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- Clasificador de intención ajustado: https://huggingface.co/CobuildX-AI/cbx-indim-intent-classifier-32M
- Clasificador de sentimiento ajustado: https://huggingface.co/CobuildX-AI/cbx-indim-sentiment-classifier-32M
- Extractor de PII ajustado: https://huggingface.co/CobuildX-AI/cbx-indim-pii-extractor-32M
- Detector de abuso ajustado: https://huggingface.co/CobuildX-AI/cbx-indim-profanity-detector-32M
- DOI: 10.57967/hf/11878
