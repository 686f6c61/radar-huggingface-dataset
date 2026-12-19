# fdd27-gr3/qa-user-distilbert-base-uncased-r1a57be7c-9af7-4f5a-a8c1-bdad2e9f3dee

## Resumen

`qa-user-distilbert-base-uncased-r1a57be7c-9af7-4f5a-a8c1-bdad2e9f3dee` es un clasificador binario de discurso de odio (hate speech) en ingles, obtenido mediante ajuste fino (fine-tuning) de `distilbert/distilbert-base-uncased`. Lo publica el usuario `fdd27-gr3`, identificado en la model card como el grupo 3 de FDD (UDC, curso 2026/2027), y se enmarca en una tarea academica de clasificacion de texto.

El modelo resuelve una tarea concreta: dada una frase o comentario en ingles, devuelve una etiqueta binaria (`0` = no hate speech, `1` = hate speech). Se entrenó con LoRA sobre 4000 filas de un dataset interno y se evaluó sobre un split de test de 500 filas, con una accuracy de 0.7820 y un F1 macro de 0.7325.

Su relevancia es limitada pero clara: es un ejemplo reproducible de pipeline de fine-tuning ligero (LoRA + merge de pesos) sobre un encoder compacto de 66,9 M de parametros, con licencia Apache 2.0 y formato safetensors, listo para inferencia con `transformers` o `text-embeddings-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en inferencia segun la model card); limite arquitectonico de DistilBERT: 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura base es DistilBERT, un transformer encoder de 6 capas y 66,9 M de parametros obtenido por destilacion de BERT-base (12 capas, 110 M). El modelo se ajustó sobre la revision `12040accade4e8a0f71eabdb258fecc2e7e948be` de `distilbert/distilbert-base-uncased`, con una cabeza de clasificacion binaria (dos clases: `0` no hate speech, `1` hate speech).

El entrenamiento consistió en fine-tuning con LoRA y posterior merge de los pesos en el modelo base. Hiperparametros declarados: 3 epocas, learning rate 2e-05, uso del 80 % de las filas para entrenamiento. El dataset es interno, identificado como `1c89b843-98da-4ac6-be88-acb6cad5807c` version `v3`, con 4000 filas de entrenamiento. No se documenta composicion del dataset, proceso de anotacion, ni uso de tecnicas adicionales como RLHF o DPO (no aplicables en un encoder de clasificacion). La evaluacion se realizo sobre un split de test de 500 filas que no se uso ni para entrenar ni para seleccionar la mejor epoca.

## Capacidades

- Clasificacion binaria de texto en ingles: devuelve `0` (no hate speech) o `1` (hate speech) con una puntuacion de confianza.
- Entrada de texto truncada a 256 tokens.
- Inferencia via `transformers` (`pipeline("text-classification", ...)`) y compatibilidad declarada con `text-embeddings-inference` y endpoints.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni agentes multi-paso.
- Capacidad multilingue: no (solo ingles).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderacion de comentarios en foros y redes: el modelo clasifica cada comentario en ingles como hate speech o no hate speech, con un coste de inferencia muy bajo (66,9 M de parametros) que permite procesar volumen alto en CPU.
- Filtrado previo en pipelines de contenido generado por usuarios: como primera capa de triaje antes de una revision humana, usando la puntuacion de confianza para derivar los casos dudosos a revision manual.
- Analisis de toxicidad en datasets academicos: etiquetado automatico de corpus en ingles para estudios de sesgo o de prevalencia de discurso de odio, siempre con validacion muestral.
- Deteccion de comentarios abusivos en sistemas de atencion al cliente basados en texto: integrado como clasificador auxiliar que marca conversaciones para escalado.
- Clasificacion de resenas o respuestas de encuestas: separar respuestas hostiles de las neutras en estudios de opinion en ingles.
- Prototipado y docencia: ejemplo reproducible de fine-tuning con LoRA sobre un encoder compacto, util como referencia en cursos de NLP y como baseline para comparar con modelos mas grandes.

## Benchmarks y rendimiento

Metricas publicadas en la model card, evaluadas sobre un split de test de 500 filas no usado en entrenamiento ni en seleccion de epoca:

| Metrica | Valor |
|---|---|
| Accuracy | 0.7820 |
| F1 (macro) | 0.7325 |
| F1 clase 1 (hate speech) | 0.6175 |
| Precision clase 1 | 0.6519 |
| Recall clase 1 | 0.5867 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, HateXplain, etc.) en la informacion disponible. No hay comparacion con modelos de referencia en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66,9 M de parametros, repo de 0,3 GB); en la practica cabe en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, RTX 3060, RTX 4090, A100 o H100 sin problemas de memoria.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de VRAM libre (o directamente en CPU).
- Opciones de despliegue: `transformers` (pipeline de text-classification), `text-embeddings-inference` (segun tags), endpoints compatibles; no se han publicado variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por tamano del modelo, se espera inferencia de milisegundos por muestra en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (distilbert-base-uncased fine-tuned) | 66,9 M | 256 tokens (truncado) / 512 arquitectonico | Clasificacion binaria hate speech (en) | Apache 2.0 | Hugging Face, 0 descargas |
| distilbert-base-uncased (base) | 66,9 M | 512 tokens | Representaciones / clasificacion generica | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased (base) | 110 M | 512 tokens | Representaciones / clasificacion generica | Apache 2.0 | Hugging Face, ampliamente usado |
| RoBERTa-base (base) | 125 M | 512 tokens | Representaciones / clasificacion generica | MIT | Hugging Face, ampliamente usado |

La comparativa se limita a los modelos base de la misma familia y tamano, ya que no se han publicado referencias a clasificadores de hate speech concretos en la informacion disponible. Frente a `distilbert-base-uncased`, este modelo anade la cabeza binaria y el ajuste especifico de la tarea; frente a BERT-base y RoBERTa-base, ofrece menor tamano (66,9 M frente a 110-125 M) a costa de capacidad representacional y de un contexto truncado a 256 tokens en la configuracion de entrenamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo por genero, raza, religion u orientacion sexual; el dataset de entrenamiento es interno y su composicion no se publica, por lo que el sesgo es desconocido.
- Riesgo de alucinacion: no aplica en sentido generativo (es un clasificador), pero si existe riesgo de falsos positivos y falsos negativos; el recall de la clase 1 es 0.5867, lo que implica que aproximadamente el 41 % de los casos de hate speech del test no se detectan.
- Limitaciones de contexto e idioma: solo ingles; entradas truncadas a 256 tokens, por lo que comentarios largos pierden informacion; no apto para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no hay restricciones adicionales declaradas.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, sin validacion externa; las metricas provienen de un unico split de 500 filas; la model card no documenta calibracion de probabilidades ni umbrales recomendados; el identificador del modelo incluye un UUID y el autor es un grupo academico, sin mantenimiento declarado. No debe usarse como unico mecanismo de moderacion sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fdd27-gr3/qa-user-distilbert-base-uncased-r1a57be7c-9af7-4f5a-a8c1-bdad2e9f3dee
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Revision del modelo base citada en la model card: `12040accade4e8a0f71eabdb258fecc2e7e948be`
