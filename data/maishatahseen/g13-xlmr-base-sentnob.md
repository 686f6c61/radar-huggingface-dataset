# maishatahseen/g13-xlmr-base-sentnob

## Resumen

g13-xlmr-base-sentnob es un ajuste fino de XLM-RoBERTa base sobre el corpus SentNoB para clasificación de sentimiento en bengalí con tres etiquetas (negativa, neutra y positiva). Lo desarrolla el autor de Hugging Face maishatahseen como proyecto de la asignatura CSC 4233 Natural Language Processing (AIUB, sección B, grupo G13), y está publicado con el pipeline text-classification y pesos en formato safetensors.

El modelo parte de FacebookAI/xlm-roberta-base, un transformer encoder de 278.045.955 parámetros totales, y se ha entrenado con una repartición estratificada 70/15/15 del corpus SentNoB deduplicado (8989/1926/1927 comentarios), lo que evita la fuga de datos entre particiones del conjunto original. El resultado es un clasificador de sentimiento de tres clases orientado a comentarios de redes sociales en bengalí, con un macro-F1 de 0,6285 y una exactitud de 0,6565 en el conjunto de test del checkpoint publicado.

Su relevancia es acotada pero clara: cubre una tarea de PLN en bengalí con un modelo abierto, reentrenable y ligero, útil como línea base reproducible para análisis de opinión agregada en redes sociales. No es un modelo generativo ni multimodal: es un encoder de clasificación con licencia no especificada y un uso previsto limitado a lectura humana de tendencias agregadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), ajuste fino para clasificacion de secuencias |
| Parametros totales | 278.045.955 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso max_length 88 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bengalí (bn) declarado en la model card; el modelo base XLM-RoBERTa es multilingue |
| Licencia | No disponible |
| Formato de pesos | Safetensors (tamano del repo: 2,2 GB) |

## Arquitectura y entrenamiento

El modelo es un XLM-RoBERTa base (transformer encoder de 12 capas, dimension oculta 768 y 12 cabezas de atención, con vocabulario SentencePiece multilingüe) al que se ha añadido una cabeza de clasificación de tres clases: negative, neutral y positive. El entrenamiento se realizó con AdamW a una tasa de aprendizaje de 1e-05, elegida por validación entre [3e-06, 5e-06, 1e-05, 2e-05, 3e-05], con tamaño de lote 32, hasta 5 épocas seleccionando el checkpoint con mejor macro-F1 en validación (época 4), entropía cruzada ponderada por clase y precisión mixta fp16. Los pesos publicados corresponden a la semilla 42.

El corpus de entrenamiento es SentNoB (Islam et al., 2021). Como los ficheros originales de train, validación y test compartían comentarios, el autor agrupó, deduplicó (eliminando comentarios con etiquetas en conflicto) y repartió de nuevo con 70/15/15 estratificado y semilla 42, obteniendo 8989, 1926 y 1927 comentarios respectivamente. El preprocesado aplicó limpieza ligera (normalización NFC, eliminación de caracteres de ancho cero y de URL) y truncado a 88 tokens. No se indica uso de RLHF, DPO ni técnicas de decodificación especulativa; tampoco se documenta la composición detallada del dataset ni el número de tokens de entrenamiento.

## Capacidades

- Clasificación de sentimiento en bengalí en tres clases: negative, neutral y positive.
- Inferencia sobre textos cortos de redes sociales (ventana de entrenamiento de 88 tokens), con limpieza previa de URL y caracteres invisibles.
- Clasificación por secuencia con puntuaciones por clase, apta para agregación de opiniones de forma programática.
- Soporte teórico multilingüe heredado de XLM-RoBERTa base, aunque el ajuste fino solo está validado en bengalí.
- No dispone de tool calling, function calling, modo thinking, visión ni audio.
- No está diseñado para agentes, razonamiento multi-paso ni generación de texto libre.

## Casos de uso

- Análisis de opinión agregada en redes sociales bengalíes: clasificar comentarios en negative, neutral y positive y agregar los resultados por tema o período en un panel de monitorización, que es el uso previsto por el autor.
- Moderación asistida de contenido: extraer la proporción de comentarios negativos en hilos públicos para priorizar la revisión humana, aprovechando el ajuste sobre datos sociales de SentNoB.
- Investigación en PLN para bengalí: usar el checkpoint como línea base reproducible en experimentos de clasificación de tres clases, con los datos y la semilla documentados.
- Estudio de sentimiento electoral o de eventos: analizar reacciones a anuncios o noticias a partir de corpus de comentarios y calcular tendencias, siempre con lectura humana de los agregados.
- Filtrado previo en pipelines de analítica de cliente: reducir el volumen de comentarios que llegan a revisores humanos mediante una primera etiqueta de sentimiento.
- Evaluación de sesgos y robustez en bengalí: el modelo puede servir como caso de análisis de errores en sarcasmo, opiniones mixtas y dialectos, documentados en la model card.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test del checkpoint:

| Metrica | Valor |
|---|---|
| Macro-F1 (semilla 42, checkpoint publicado) | 0,6285 |
| Accuracy (semilla 42, checkpoint publicado) | 0,6565 |
| Macro-F1 medio en semillas [42, 43, 44] | 0,6393 ± 0,0094 |

No se publican comparaciones con modelos similares ni resultados en otros conjuntos de evaluación.

## Requisitos de hardware

- Los pesos ocupan aproximadamente 2,2 GB en el repositorio (safetensors en precisión de 32 bits; el modelo base tiene 278 millones de parámetros).
- En inferencia con fp16 la huella ronda 0,6 GB de pesos, más el estado de activaciones; es viable en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070 o superiores.
- Cabe con holgura en GPUs de centro de datos como A100, H100 o L4, y puede ejecutarse en CPU para lotes pequeños, aunque la latencia será mayor.
- Despliegue compatible con la librería transformers; también es posible exportarlo a ONNX o cuantizarlo con herramientas estándar (no se documenta soporte GGUF ni Ollama).
- No se han publicado datos de latencia ni throughput. La ventana de entrada de 88 tokens mantenida en entrenamiento sugiere una inferencia rápida, pero no hay medidas documentadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| g13-xlmr-base-sentnob | 278 M | No disponible (entrenado a 88 tokens) | Macro-F1 0,6285; accuracy 0,6565 en SentNoB | No disponible | Hugging Face (50 descargas, 0 likes) |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens nominales | No disponible como clasificador de sentimiento en bengalí | MIT | Hugging Face |
| Modelos específicos de sentimiento en bengalí | No disponible | No disponible | No disponible en la información suministrada | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado con un único conjunto de comentarios públicos de redes sociales (SentNoB); la generalización a otros dominios no está evaluada.
- La clase neutral es la más débil; el sarcasmo, las opiniones mixtas, los dialectos y los comentarios muy cortos se clasifican erróneamente con frecuencia.
- Pensado para apoyar la lectura humana de opiniones agregadas, no para tomar decisiones sobre comentarios o personas individuales.
- La licencia no está especificada, lo que impide confirmar las condiciones de uso comercial o de redistribución.
- La model card no detalla posibles sesgos demográficos o temáticos derivados del corpus de origen.
- No se documentan los datos de entrenamiento en detalle ni los idiomas chequeados; el ajuste está validado únicamente en bengalí.
- Riesgo de alucinación mínimo por ser un clasificador, pero la salida de etiquetas puede ser errónea y confiablemente presentada; conviene añadir validación humana y umbrales de confianza.
- La ventana de 88 tokens limita el análisis de comentarios largos, que se truncarán.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maishatahseen/g13-xlmr-base-sentnob
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper de XLM-RoBERTa: no disponible en la información suministrada
- Paper de SentNoB (Islam et al., 2021): no disponible en la información suministrada
- Repositorio de código: no disponible en la información suministrada
- Demo: no disponible en la información suministrada
