# EXAiStudio/EX-AI-SM-8.4M-Persian

## Resumen

EX-AI-SM-8.4M-Persian es un modelo de clasificacion de texto en persa (farsi) desarrollado por EXAiStudio, especializado en analisis de sentimiento con tres clases: negativo, neutro y positivo. Se trata de un transformer encoder con configuracion BERT de apenas 8,4 millones de parametros, disenado para ser extremadamente ligero y ejecutable en CPU sin necesidad de GPU.

El modelo se entrena completamente desde cero (sin pesos preentrenados) sobre comentarios de usuarios de Digikala, el principal marketplace irani, utilizando un tokenizador WordPiece propio de 20.000 tokens. Su relevancia radica en su caracter especializado: cubre una tarea concreta (analisis de sentimiento en persa) con un coste computacional minimo, lo que lo hace adecuado para despliegues a gran escala en entornos con recursos limitados.

La version 3 (final) introduce mejoras de regularizacion (dropout 0.2, label smoothing 0.1 y early stopping) que corrigen el sobreajuste observado en versiones anteriores y equilibran el rendimiento entre clases, especialmente en la clase neutra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Encoder (configuracion BERT) |
| Parametros totales | 8.379.395 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion ONNX/GGUF no documentada) |
| Idiomas soportados | Persa (fa) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Especificaciones adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Vocab size | 20.000 |
| Capas (layers) | 4 |
| Hidden size | 256 |
| Cabezas de atencion | 4 |
| Dropout | 0,2 |
| Etiquetas | 3 (Negative / Neutral / Positive) |
| Tokenizador | WordPiece entrenado desde cero |
| Tamano del repositorio | 0,0 GB (aproximado en metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer encoder con configuracion BERT reducida: 4 capas, hidden size de 256 y 4 cabezas de atencion, lo que da lugar a los 8,4 millones de parametros. El tokenizador WordPiece se entreno desde cero sobre los mismos datos de entrenamiento, con un vocabulario de 20.000 tokens. El modelo se entreno integramente desde cero, sin partir de pesos preentrenados, una decision que el autor justifica por el control total sobre tokenizador, arquitectura y datos, a costa de un entrenamiento mas lento y costoso.

Los datos provienen del dataset publico EhsanShahbazi/digikala-comments de Hugging Face, compuesto por comentarios de usuarios de Digikala. El etiquetado se deriva de las puntuaciones: 1-2 estrellas como negativo, 3 estrellas como neutro y 4-5 estrellas como positivo. Se eliminaron comentarios vacios, duplicados y muy cortos. La division de datos es de 150.000 muestras de entrenamiento (50.000 por clase), 3.000 de validacion (1.000 por clase) y 6.000 de test bloqueado (2.000 por clase), con el test fijado desde el inicio para evaluar las tres versiones sobre las mismas muestras. El entrenamiento utilizo AdamW, label smoothing de 0,1, dropout de 0,2 y early stopping, con PyTorch y Transformers.

## Capacidades

- Clasificacion de sentimiento en persa en tres clases: negativo, neutro y positivo.
- Salida de probabilidades por clase mediante softmax sobre los logits del modelo.
- Procesamiento por lotes (batch) con padding y truncado a 128 tokens.
- Ejecucion en CPU sin requerir GPU.
- Integracion directa con la libreria transformers mediante `AutoTokenizer` y `AutoModelForSequenceClassification`.
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags del Hub.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No es un modelo generativo: no produce texto, solo etiquetas y probabilidades.

## Casos de uso

- Analisis de comentarios de tienda online: clasificar automaticamente reseñas de productos en persa para medir satisfaccion del cliente, aprovechando su entrenamiento especifico sobre comentarios de Digikala.
- Procesamiento de reseñas de productos al estilo Digikala: el modelo esta calibrado sobre el mismo dominio y distribucion de etiquetas, por lo que la inferencia sobre reseñas de e-commerce persa es directa.
- Analisis de feedback de usuarios a escala: procesar lotes de miles de comentarios en CPU para generar resumenes de feedback positivo frente a negativo sin coste de GPU.
- Monitorizacion de reputacion en linea: clasificar menciones o comentarios en persa en tiempo casi real para detectar tendencias negativas.
- Enrutamiento de tickets de soporte: usar la etiqueta de sentimiento para priorizar conversaciones negativas en un sistema de atencion al cliente en persa.
- Filtrado previo en pipelines de datos: etiquetar grandes volumenes de texto persa antes de pasarlos a modelos mayores o a procesos de analisis mas costosos.
- Clasificacion en entornos con recursos limitados: al ejecutarse en CPU con 8,4 millones de parametros, es viable en dispositivos embebidos o servidores sin acelerador.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el test bloqueado de 6.000 muestras (2.000 por clase):

| Version | Overall | Negative | Neutral | Positive |
|---|---|---|---|---|
| v1 | 0,6855 | 0,7765 | 0,5305 | 0,7495 |
| v2 | 0,6993 | 0,8465 | 0,4735 | 0,7780 |
| v3 (final) | 0,6993 | 0,7300 | 0,5935 | 0,7745 |

La metrica parece corresponder a F1 por clase y exactitud o F1 macro en la columna Overall (el autor no especifica la metrica exacta). La version 3 equilibra las clases: la clase neutra sube de 0,4735 a 0,5935 respecto a v2, a costa de una ligera bajada en negativo.

Pruebas directas sobre 20 frases:

| Grupo | Aciertos |
|---|---|
| Positivo (7) | 7 / 7 |
| Negativo (7) | 6 / 7 |
| Neutro (6) | 4 / 6 |
| Total | 17 / 20 (85 %) |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (8,4 millones de parametros en fp32 rondan los 33 MB de pesos, mas overhead de activaciones); no requiere GPU.
- GPU recomendadas: ninguna en particular; el autor indica explicitamente que el modelo se ejecuta en CPU.
- Cabe en cualquier GPU consumer y en CPU convencional; tambien en dispositivos de baja memoria.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference y endpoints compatibles segun los tags del Hub. No se documentan integraciones con vLLM, llama.cpp u Ollama (no aplica a un encoder de clasificacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un encoder de 4 capas y contexto de 128 tokens, la inferencia en CPU es de milisegundos por muestra, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, un encoder BERT de 4 capas y hidden 256 con 8,4 millones de parametros es un orden de magnitud menor que BERT-base (110 millones) o ParsBERT (aproximadamente 110 millones), pero no se han aportado resultados de esos modelos en el mismo test bloqueado para una comparacion directa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EX-AI-SM-8.4M-Persian | 8,4 M | 128 | MIT | Hugging Face |
| BERT-base multilingue | ~110 M | 512 | Apache 2.0 | Hugging Face |
| ParsBERT | ~110 M | 512 | Apache 2.0 | Hugging Face |

Los datos de BERT-base y ParsBERT se incluyen solo como referencia de tamano y contexto; no hay comparacion de rendimiento disponible.

## Limitaciones y advertencias

- El autor declara fuera de alcance la deteccion de sarcasmo, los documentos largos y cualquier idioma distinto del persa.
- La longitud de contexto es de solo 128 tokens, por lo que los comentarios largos se truncan.
- El rendimiento en la clase neutra es el mas bajo (0,5935 en el test bloqueado), lo que puede generar confusiones entre neutro y las otras clases.
- El modelo se entreno desde cero sin preentrenamiento, lo que limita su capacidad de generalizacion frente a encoders preentrenados de mayor tamano.
- El dominio de entrenamiento son comentarios de Digikala; el rendimiento fuera de ese dominio (otros generos textuales en persa) no esta validado.
- Riesgo de alucinacion no aplica en sentido estricto al ser un clasificador, pero si existe riesgo de clasificaciones erroneas con alta confianza sobre entradas fuera de distribucion.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero conviene conservar el aviso de copyright.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y fue creado y actualizado en la misma fecha (15 de diciembre de 2026); no hay evidencia de uso en produccion ni validacion independiente.
- No se documentan sesgos especificos, pero al derivar las etiquetas de puntuaciones de estrellas, el modelo hereda los sesgos de los usuarios de Digikala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-SM-8.4M-Persian
- Dataset de entrenamiento: https://huggingface.co/datasets/EhsanShahbazi/digikala-comments
