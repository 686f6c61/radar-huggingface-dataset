# adityaaravi/TinySecLM-BERT-Small

## Resumen

TinySecLM-BERT-Small es un clasificador binario de phishing para correo electronico y SMS desarrollado por AdityaaRavi como parte del proyecto de investigacion TinySecLM. Se trata de un ajuste fino (finetune) del encoder google/bert_uncased_L-4_H-512_A-8, un BERT Small de 4 capas y 512 dimensiones ocultas, al que se le anade una cabeza de clasificacion binaria. El modelo resultante tiene 28,76 millones de parametros y se distribuye en safetensors en FP32.

El modelo aborda el problema de la deteccion de phishing en entornos con recursos muy limitados: el proyecto estudia hasta que punto puede reducirse un detector de phishing antes de perder el contexto que hace sospechoso a un mensaje, y evalua el resultado en un iPhone. Es relevante ahora porque demuestra que un clasificador de 28,8 M de parametros puede alcanzar un 99,39% de exactitud en el conjunto de validacion de correo (MeAJOR) y un 99,55% en SMS, aunque con un rendimiento muy pobre en un desafio de contexto sintetico (52,78% de exactitud, 88,89% de tasa de falsos negativos).

El modelo se publica con licencia Apache 2.0, solo soporta ingles (vocabulario uncased original de BERT) y esta pensado como investigacion y clasificacion asesora, no como unico mecanismo de bloqueo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT Small (transformer encoder) con cabeza de clasificacion binaria; base google/bert_uncased_L-4_H-512_A-8 (4 capas, 512 dimensiones ocultas, 8 cabezas de atencion) |
| Parametros totales | 28.764.674 (28,76 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible formalmente; el entrenamiento y la inferencia usan truncacion a 256 tokens (correo) y 128 tokens (SMS) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP32) |
| Idiomas soportados | Ingles (en), vocabulario uncased de BERT |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB, libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del encoder BERT Small `google/bert_uncased_L-4_H-512_A-8` (commit `606e4d55252882ac25ba1f1d1a182075830f5a90`) y le anade una cabeza de clasificacion binaria con nombres de etiqueta explicitos en la configuracion: clase 0 benigno y clase 1 phishing. Se mantiene el vocabulario uncased original y se ajusta el encoder completo junto con la nueva cabeza.

El entrenamiento fue un ajuste fino supervisado con etiquetas de los datasets: 87.012 correos de entrenamiento de MeAJOR v2.0 y 4.262 textos de entrenamiento de Mishra-Soni (403 de phishing). Por cada epoca se muestreaba el correo completo o solo su cuerpo con igual probabilidad, y cada SMS se repetia cuatro veces por epoca. Se usaron secuencias WordPiece uncased de hasta 256 tokens para correo y 128 para SMS con padding a cero. La configuracion fue: NVIDIA L4 con autocast BF16, PyTorch 2.8.0, Transformers 4.57.6, semilla 42, AdamW con learning rate 0,00004 y weight decay 0,01, 10% de warmup, decaimiento lineal, gradient clipping en 1 y tamano de lote 128 durante 3 epocas (2.439 pasos). El split de test protegido no se toco. No se menciona RLHF ni DPO: es ajuste fino supervisado puro.

## Capacidades

- Clasificacion binaria de texto en dos clases (benigno / phishing) con salida de logits.
- Deteccion de phishing en correo electronico y SMS en ingles.
- Procesamiento de mensajes truncados a 256 tokens (correo) o 128 tokens (SMS).
- Inferencia local sin dependencias de red, con tokenizador y modelo cargables desde snapshot local.
- No soporta tool calling, function calling ni modo agente.
- No dispone de modo de razonamiento explicito (thinking), vision, audio ni generacion de texto libre.
- Soporte multilingue limitado al ingles (vocabulario uncased de BERT).

## Casos de uso

- Filtrado previo de correo entrante en clientes de correo locales: el modelo clasifica el asunto y el cuerpo (hasta 256 tokens) y marca los mensajes con mayor probabilidad de phishing para revision, gracias a su tamano reducido y a que puede ejecutarse en CPU.
- Deteccion de smishing en aplicaciones de mensajeria: con truncacion a 128 tokens y un modelo de 28,8 M de parametros, puede integrarse en el pipeline de recepcion de SMS para senalar mensajes sospechosos a partir de las 4.262 muestras de entrenamiento SMS.
- Prototipado de investigacion sobre defensas ligeras: el modelo sirve como linea base reproducible (semilla 42, hiperparametros publicados, checksums SHA-256) para comparar tecnicas de deteccion de phishing en entornos con recursos limitados.
- Despliegue en dispositivos moviles: el proyecto evalua explicitamente el modelo en un iPhone, por lo que es adecuado para demostraciones de inferencia en el dispositivo sin enviar mensajes a la nube.
- Clasificacion asesora en herramientas de seguridad: el modelo puede aportar una senal adicional (logits de benigno/phishing) a un sistema de puntuacion de riesgo mayor, nunca como unico criterio de bloqueo.
- Analisis de corpus historicos: al ser un clasificador congelado y pequeno, puede ejecutarse en lote sobre archivos de correo (por ejemplo, el archivo de Jose Nazario o el corpus SpamAssassin) para estudiar tasas de deteccion y falsos positivos.

## Benchmarks y rendimiento

| Conjunto de validacion | Muestras | Exactitud | Precision | Recall | F1 | FPR | FNR | Validos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MeAJOR email | 4574 | 99,39% | 99,55% | 99,20% | 0,9938 | 0,43% | 0,80% | 4574/4574 |
| SMS | 1100 | 99,55% | 96,15% | 100,00% | 0,9804 | 0,51% | 0,00% | 1100/1100 |
| Context challenge | 72 | 52,78% | 66,67% | 11,11% | 0,1905 | 5,56% | 88,89% | 72/72 |
| Fuentes externas (Nazario 2023 + SpamAssassin easy_ham_2) | 128 | 77,34% | 88,89% | 62,50% | 0,7339 | 7,81% | 37,50% | 128/128 |

Notas sobre los resultados: los 1.100 textos de validacion SMS incluyen 125 intentos de phishing. En el desafio de contexto sintetico el clasificador acerto ambos mensajes en solo 2 de 36 pares y fallo 32 de 36 casos de phishing, especialmente cuando la intencion dependia del contexto. En las fuentes externas (64 correos de phishing del archivo de Jose Nazario y 64 correos legitimos de SpamAssassin) detecto 40 de 64 intentos de phishing y marco 5 de 64 correos legitimos, con PyTorch en CPU y limite de 256 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 28,76 M de parametros en FP32, los pesos ocupan aproximadamente 115 MB; con overhead de activaciones y tokenizador, el consumo es inferior a 500 MB.
- GPU recomendadas: cualquier GPU consumer es suficiente; el propio autor entreno en una NVIDIA L4, pero el modelo tambien se ha validado en CPU con PyTorch.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification` (probado con Python 3.11, Transformers 4.57.6 y PyTorch 2.8.0); al estar en safetensors y ser un BERT estandar, es compatible con vLLM y TGI, aunque el autor solo documenta la ejecucion local con transformers. No se documenta conversion a GGUF ni uso con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor menciona ejecucion en CPU y demostracion en iPhone, sin cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| TinySecLM-BERT-Small | 28,76 M | 256 tokens (truncacion) | Clasificacion phishing correo/SMS (ingles) | Apache 2.0 | Hugging Face (adityaaravi/TinySecLM-BERT-Small) |
| google/bert_uncased_L-4_H-512_A-8 (base) | ~28,8 M | 512 tokens | Encoder generalista en ingles; no clasifica phishing sin ajuste | Apache 2.0 | Hugging Face |
| google/bert_uncased_L-12_H-768_A-12 (BERT-Base) | ~110 M | 512 tokens | Encoder generalista en ingles; no clasifica phishing sin ajuste | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmark de modelos comparables de deteccion de phishing que permitan una comparativa directa de rendimiento. Los datos de la tabla de la seccion de benchmarks deben interpretarse solo para TinySecLM-BERT-Small.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena en ingles con vocabulario uncased; los cambios de idioma y las variantes de redaccion pueden degradar el rendimiento. Las cifras externas (77,34% de exactitud) provienen de fuentes y periodos distintos, por lo que pueden reflejar diferencias de estilo.
- Riesgo de alucinacion: no aplica generacion de texto, pero la clasificacion puede ser incorrecta; los logits no deben interpretarse como riesgos calibrados.
- Limitaciones de contexto: la truncacion a 256 tokens puede ocultar la parte del mensaje que cambia su significado. En el desafio de contexto sintetico el modelo alcanzo solo un 52,78% de exactitud y un 11,11% de recall, con un 88,89% de falsos negativos.
- Limitaciones de idioma: solo ingles (vocabulario uncased).
- Restricciones de licencia: Apache 2.0, con permisos comerciales y obligacion de atribucion segun la licencia; el modelo declara ser de investigacion y el autor incluye documentos de atribucion y permisos de datos (ATTRIBUTION.md, SHA256SUMS).
- Caveats de produccion: los resultados de validacion no garantizan seguridad en una bandeja de entrada real; campanas actuales, contexto del remitente, historial ausente, redaccion adversarial y cambios de idioma pueden alterar el rendimiento. El autor advierte de que nunca debe usarse una prediccion aislada para bloquear un mensaje, autorizar un pago o confiar en un enlace, y de que una clasificacion benigna no descarta una estafa.
- Privacidad: el modelo puede retener informacion de entrenamiento; se recomienda inferencia local con consentimiento y evitar registrar mensajes o salidas.

## Enlaces

- Hugging Face: https://huggingface.co/adityaaravi/TinySecLM-BERT-Small
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-512_A-8/tree/606e4d55252882ac25ba1f1d1a182075830f5a90
- Repositorio GitHub: https://github.com/AdityaaRavi/TinySecLM
- Sitio del proyecto: https://adityaaravi.com/TinySecLM/
- Resultados de investigacion: https://adityaaravi.com/TinySecLM/#training
- Demo en iPhone: https://adityaaravi.com/TinySecLM/#phone
- Estudio y limitaciones: https://github.com/AdityaaRavi/TinySecLM/blob/main/docs/research/bert_scale.md
- Codigo de entrenamiento: https://github.com/AdityaaRavi/TinySecLM/tree/b644d670ac4d51dd1b3682d765cf088573f96514
- Archivo de phishing de Jose Nazario: https://monkey.org/~jose/phishing/
- Corpus SpamAssassin: https://spamassassin.apache.org/old/publiccorpus/
