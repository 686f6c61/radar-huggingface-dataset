# dfordebarati/email-topic-roberta

## Resumen

`dfordebarati/email-topic-roberta` es un clasificador de texto en ingles que asigna correos electronicos laborales a una de nueve categorias tematicas: actualizacion de proyecto, reunion y planificacion, peticion, agradecimiento, cliente y negocio, escalado y queja, finanzas y presupuesto, incidencia tecnica, y recursos humanos y administracion. Lo desarrolla el usuario dfordebarati como parte de un analizador de correo de fin de carrera, en el que convive con modelos de sentimiento y de urgencia.

Tecnicamente es un fine-tuning parcial de `cardiffnlp/twitter-roberta-base-sentiment-latest`, un RoBERTa base de 124,7 millones de parametros, al que se le sustituye la cabeza de clasificacion binaria/ternaria de sentimiento por una nueva cabeza lineal de 9 clases. Solo se entrenaron las cuatro capas superiores del transformer y la cabeza, es decir, 28,9 millones de parametros, sobre 399 correos del corpus publico Enron y 100 de validacion.

Su relevancia es acotada pero concreta: demuestra que un fine-tuning ligero sobre un encoder de 125 millones de parametros puede triplicar aproximadamente el rendimiento de una linea base por similitud de embeddings en una tarea de enrutado de correo, con un coste de entrenamiento e inferencia muy bajo. No es un modelo generalista ni compite con LLM: es una pieza de clasificacion rapida para pipelines de triaje de bandeja de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) con cabeza de clasificacion de 9 clases |
| Parametros totales | 124.652.553 |
| Parametros activos | no aplica (no es MoE); 28,9 M entrenados en el fine-tuning |
| Longitud de contexto | 128 tokens (max_length de entrenamiento; el exceso se trunca) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizacion dinamica posible via PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `cardiffnlp/twitter-roberta-base-sentiment-latest`, un RoBERTa base entrenado originalmente sobre tweets, y reemplaza su cabeza por una nueva capa de clasificacion de 9 salidas. El entrenamiento congela la mayor parte del encoder y actualiza solo las cuatro capas superiores mas la cabeza (28,9 M de 124,7 M de parametros), lo que reduce el coste y actua como regularizacion frente al tamano reducido del dataset.

Los datos son 499 correos del corpus publico Enron, etiquetados con tema y urgencia: 399 para entrenamiento y 100 para validacion. El entrenamiento uso 10 epocas, batch size 8, learning rate 5e-5 y truncado a 128 tokens, con una funcion de perdida que pondera mas las clases raras. El mejor macro-F1 de validacion se alcanzo en la epoca 6. Las etiquetas se redactaron con un modelo de lenguaje y se revisaron manualmente contra una guia de etiquetado escrita. Segun el autor, el modelo supero a una regresion logistica sobre embeddings MiniLM y a un MiniLM con fine-tuning completo, y la seleccion del ganador se hizo unicamente sobre el conjunto de validacion.

## Capacidades

- Clasificacion de texto multi-clase en 9 categorias tematicas de correo laboral.
- Salida de etiqueta con puntuacion de confianza mediante el pipeline `text-classification` de transformers.
- Inferencia en CPU viable por tamano (125 M de parametros) y latencia baja en GPU.
- Compatible con Text Embeddings Inference y con endpoints de Hugging Face (tags `text-embeddings-inference` y `endpoints_compatible`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Triaje automatico de bandeja de entrada: clasificar cada correo entrante en una de las 9 categorias para enrutarlo a la cola, etiqueta o carpeta correspondiente; el modelo devuelve etiqueta y score en una sola pasada y cabe en CPU.
- Enrutado a equipos de soporte: los correos clasificados como "Technical Issue" o "Escalation & Complaint" se derivan a soporte de nivel 2, mientras que "Meeting & Scheduling" va a asistentes de agenda.
- Priorizacion combinada con el modelo de urgencia del mismo proyecto: al ser parte de un analizador con modelos de sentimiento y urgencia, permite construir un score compuesto (tema x urgencia) para ordenar la bandeja.
- Analitica de volumen por tema: agregar las predicciones sobre un buzon historico para medir que porcentaje del correo es administrativo, financiero o de incidencias, y detectar picos.
- Filtrado previo a un LLM: usar el clasificador como primera etapa barata que descarta o agrupa correos antes de enviar solo los relevantes a un modelo generativo, reduciendo coste por token.
- Etiquetado asistido en herramientas de correo: sugerir una etiqueta al redactar o al archivar, con intervencion humana, dado el bajo coste de inferencia.
- Deteccion de correos de RR. HH. o finanzas para aplicar reglas de cumplimiento o retencion documental.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 114 correos Enron excluidos de entrenamiento y validacion:

| Metodo | Accuracy | Macro-F1 |
|---|---|---|
| Metodo previo (frase de ejemplo mas cercana, embeddings MiniLM) | 33,3% | 0,327 |
| Este modelo | 66,7% | 0,637 |

Sobre un segundo conjunto de 90 correos redactados por el equipo del proyecto (10 por tema), la accuracy pasa de 56,7% a 61,1%. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no procede aplicarlos a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos mas activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- En fp16 el peso ronda los 250 MB; con cuantizacion dinamica int8, alrededor de 125 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso T4; no requiere A100 ni H100.
- Cabe en CPU: inferencia por correo en el orden de milisegundos a decenas de milisegundos segun hardware, aunque el autor no publica cifras de latencia ni throughput.
- Opciones de despliegue: pipeline de `transformers`, Text Embeddings Inference (soportado por tags), endpoints de Hugging Face, exportacion a ONNX Runtime para CPU.
- Para lotes grandes, el cuello de botella es el truncado a 128 tokens y el preprocesado del tokenizador, no la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dfordebarati/email-topic-roberta | 124,7 M | 128 tokens | Clasificacion de tema de correo (9 clases) | CC-BY-4.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest (base) | 124,7 M | 128 tokens | Sentimiento en tweets (3 clases) | no disponible en la informacion | Hugging Face |
| MiniLM con fine-tuning completo (referencia del autor) | no disponible | no disponible | Clasificacion de tema de correo | no disponible | no disponible |
| Regresion logistica sobre embeddings MiniLM (referencia del autor) | no disponible | no disponible | Clasificacion de tema de correo | no disponible | no disponible |

El autor reporta que este modelo supera a las dos alternativas MiniLM en el conjunto de validacion, pero no publica sus cifras de parametros ni de contexto. No se dispone de comparacion con clasificadores de correo comerciales o academicos de referencia.

## Limitaciones y advertencias

- Dataset muy pequeno: 499 correos para 9 clases; "Appreciation" y "Escalation & Complaint" solo tienen 4 correos de test cada una, por lo que sus metricas son estadisticamente fragiles.
- Dominio estrecho: los correos Enron provienen de una unica empresa de trading energetico de principios de los 2000; el vocabulario y los temas de otros sectores pueden no transferir.
- Etiquetas generadas con un modelo de lenguaje y revisadas a mano: existe riesgo de ruido en las anotaciones que limita el techo de rendimiento.
- Solo ingles; cualquier texto en otro idioma no esta soportado.
- Truncado a 128 tokens: los correos largos pierden informacion y la clasificacion puede degradarse en hilos extensos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea con alta confianza; conviene calibrar umbrales y mantener revision humana en decisiones criticas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no hay clausula de uso responsable especifica.
- Sin mantenimiento ni comunidad: 27 descargas y 0 likes en el momento de la consulta, sin issues ni documentacion adicional.
- No apto como modelo generativo ni para tareas fuera de la clasificacion tematica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dfordebarati/email-topic-roberta
- Modelo base: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
- Corpus Enron (referencia publica del dataset): no disponible enlace directo en la informacion proporcionada
- Paper, blog o demo del autor: no disponible
