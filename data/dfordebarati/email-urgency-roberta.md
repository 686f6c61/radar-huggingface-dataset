# dfordebarati/email-urgency-roberta

## Resumen

Email urgency (RoBERTa) es un clasificador de texto en ingles que asigna a un correo electronico laboral uno de tres niveles de urgencia: `HIGH`, `MEDIUM` o `LOW`. Lo desarrolla el usuario dfordebarati como parte de un analizador de correo de fin de carrera, y se publica bajo licencia CC-BY-4.0 en Hugging Face. Se trata de un fine-tuning de `cardiffnlp/twitter-roberta-base-sentiment-latest` con una nueva cabeza de clasificacion de tres clases.

El modelo resuelve un problema acotado y practico: priorizar bandejas de entrada sin reglas heuristicas fragiles. Frente al metodo anterior basado en palabras clave ("urgent", "ASAP"), mejora la exactitud del 63,2 % al 80,7 % en un conjunto de test de 114 correos de Enron, aunque la mejora en macro-F1 es mas modesta (0,523 a 0,559).

Es relevante por su tamano contenido (124,6 M de parametros, unos 0,5 GB de repo) y por documentar con honestidad sus limitaciones: el desequilibrio de clases del conjunto de evaluacion, el dominio restringido (una sola empresa, principios de los 2000) y el truncado a 128 tokens. No es un modelo generalista, sino un componente especializado para pipelines de triaje de correo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) con cabeza de clasificacion de 3 clases |
| Parametros totales | 124.647.939 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado; el maximo se fija en el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion estandar via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `cardiffnlp/twitter-roberta-base-sentiment-latest`, un RoBERTa base preentrenado y afinado para sentimiento en tuits, y sustituye su cabeza por una clasificacion lineal de tres salidas (HIGH, MEDIUM, LOW). El ajuste es parcial: solo se entrenan las 4 capas superiores del transformer y la nueva cabeza, es decir, 28,9 M de los 124,6 M de parametros. La configuracion de entrenamiento es de 10 epocas, batch size 8, learning rate 5e-5 y maximo de 128 tokens, con una funcion de perdida que pondera mas las clases raras. El mejor macro-F1 de validacion se alcanzo en la epoca 8.

Los datos son 499 correos de Enron etiquetados a mano, divididos en 399 para entrenamiento y 100 para validacion; el test final usa 114 correos reservados. Las etiquetas se redactaron inicialmente con un modelo de lenguaje y se revisaron manualmente contra una guia de etiquetado escrita. El autor probo ademas una regla de anulacion por palabras clave que forzaba HIGH ante terminos como "urgent" o "ASAP", pero el modelo sin esa regla obtuvo mejor validacion, por lo que no se incorporo. No se documenta uso de RLHF ni DPO, algo esperable en un clasificador de este tipo.

## Capacidades

- Clasificacion de texto multietiqueta excluyente en tres niveles de urgencia (`HIGH`, `MEDIUM`, `LOW`) sobre correos en ingles.
- Inferencia directa mediante `pipeline("text-classification")` de transformers.
- Compatible con Text Embeddings Inference y con endpoints compatibles (tags de la model card).
- Entrada de hasta 128 tokens; el texto excedente se trunca.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Triaje de bandeja de entrada: clasificar correos entrantes por urgencia para ordenar la cola de atencion o disparar notificaciones, aprovechando que el modelo distingue tres niveles con una latencia muy baja por su tamano.
- Enrutamiento a equipos de soporte: enviar los correos marcados como `HIGH` a un canal prioritario y dejar el resto en cola estandar, integrándolo como paso previo a un sistema de ticketing.
- Filtrado en asistentes de correo: resaltar mensajes urgentes en un cliente de correo o en una extension, usando el pipeline de transformers directamente sobre el cuerpo del mensaje.
- Priorizacion en bandejas compartidas: en buzones de equipo (ventas, operaciones), ordenar por urgencia antes de la revision humana para reducir el tiempo de respuesta en incidencias.
- Senal auxiliar en pipelines de analisis: combinarlo con modelos de sentimiento y topic (como en el proyecto original del autor) para enriquecer un analizador de correo con una dimension de prioridad.
- Prototipado y evaluacion de heuristicas: usarlo como baseline medible frente a reglas por palabras clave en experimentos internos, dado que el autor publica la comparacion directa entre ambos enfoques.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Metodo | Exactitud | Macro-F1 |
|---|---|---|
| Metodo anterior (reglas por palabras clave) | 63,2 % | 0,523 |
| Este modelo (test Enron, 114 correos) | 80,7 % | 0,559 |
| Metodo anterior (test propio, 90 correos) | 73,3 % | 0,572 |
| Este modelo (test propio, 90 correos) | 76,7 % | 0,611 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (124,6 M de parametros); en fp16 o int8 se reduce a unos cientos de MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables para lotes pequenos.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: transformers (`pipeline`), Text Embeddings Inference (soportado segun tags), y servidores de inferencia compatibles con endpoints; tambien es exportable a ONNX o cuantificable con bitsandbytes, aunque el autor no lo documenta.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera del orden de milisegundos por correo en GPU y decenas de milisegundos en CPU para secuencias de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| email-urgency-roberta | 124,6 M | 128 tokens | Urgencia de correo (3 clases) | CC-BY-4.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 128 tokens | Sentimiento (3 clases) | no disponible en la informacion | Hugging Face |
| Reglas por palabras clave (baseline del autor) | no aplica | no aplica | Urgencia | no aplica | Implementacion propia |

No se dispone de datos de otros clasificadores de urgencia de correo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases en el test: 91 de los 114 correos son `LOW` y solo 7 son `HIGH`, por lo que la exactitud del 80,7 % sobrestima el rendimiento real; el macro-F1 (0,559) es la metrica mas justa.
- Dominio muy restringido: 499 correos de una sola empresa (Enron) de principios de los 2000; otras organizaciones formulan la urgencia de forma distinta y el modelo puede degradarse fuera de ese estilo.
- Etiquetas generadas con ayuda de un modelo de lenguaje y revisadas a mano: pueden contener errores residuales que afecten al entrenamiento y a la evaluacion.
- Solo ingles; cualquier texto en otro idioma queda fuera de su alcance.
- Truncado a 128 tokens: los correos largos pierden informacion y la urgencia suele aparecer al final del mensaje.
- Riesgo de falsos negativos en correos urgentes redactados sin marcadores lexicos tipicos, ya que el autor descarto la regla de anulacion por palabras clave.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos del modelo base por si imponen condiciones adicionales.
- El modelo base se entreno originalmente con tuits, un dominio linguistico alejado del correo formal, lo que puede introducir sesgos de estilo.
- No apto como unico criterio de priorizacion en produccion sin validacion sobre datos propios y supervision humana en los casos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dfordebarati/email-urgency-roberta
- Modelo base: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
