# Jsaniole/t5-base-squad-question-generation

## Resumen

T5-base-squad-question-generation es un modelo de generacion de preguntas de respuesta corta desarrollado por Jsaniole como parte de su proyecto de fin de grado en Ciencias de la Computacion en la Covenant University. Se trata de un fine-tuning de google-t5/t5-base sobre el split de entrenamiento de SQuAD v1.1, cuyo objetivo es generar preguntas tipo test a partir de un pasaje de texto. El caso de uso original es una aplicacion web que convierte apuntes de clase en cuestionarios de autoevaluacion.

El modelo emplea la arquitectura encoder-decoder estandar de T5, con 222,9 millones de parametros y un contexto de entrada de 512 tokens. A diferencia de los modelos de question answering, que reciben pregunta y contexto, este modelo recibe unicamente el pasaje y genera una pregunta cuya respuesta se encuentra en el propio texto. Es relevante para flujos de generacion automatica de material educativo y evaluacion, aunque su alcance es limitado: dominio ingles, estilo SQuAD y un unico checkpoint entrenado durante una epoca.

El proyecto tiene un caracter marcadamente academico y experimental, con solo 42 descargas y ningun "like" en el momento de redactar esta ficha. No obstante, su licencia Apache 2.0 y su tamano contenido lo hacen accesible para prototipos y para integraciones en pipelines de generacion de contenido educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) |
| Parametros totales | 222.903.552 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (truncado en entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | google-t5/t5-base |
| Dataset de entrenamiento | rajpurkar/squad (SQuAD v1.1) |
| Tamano del repositorio | 0,9 GB |
| Libreria | transformers |
| Fecha de creacion | 2026-11-23 |

## Arquitectura y entrenamiento

El modelo es un T5-base estandar, es decir, un transformer encoder-decoder con atencion completa y mecanismo de relative position bias, sin innovaciones arquitectonicas adicionales. El fine-tuning se realizo sobre 20.000 pares pasaje-pregunta extraidos del split de entrenamiento de SQuAD v1.1, filtrando pasajes de al menos 500 caracteres y preguntas de al menos 20 caracteres.

El entrenamiento consistio en una unica epoca (2.500 pasos) con batch size 8, learning rate 4e-5, weight decay 0.01 y precision fp16 sobre una GPU Colab T4. Se conservo el checkpoint con mejor ROUGE-1 en validacion. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El autor indica que el modelo no recibe la respuesta objetivo, por lo que aprende a formular preguntas plausibles sobre cualquier hecho del pasaje en lugar de apuntar a un span concreto.

## Capacidades

- Generacion de preguntas factuales de respuesta corta en ingles a partir de un pasaje de texto.
- Formulacion de preguntas sobre hechos unicos presentes en el pasaje, siguiendo el estilo de SQuAD.
- Generacion de multiples preguntas distintas mediante muestreo (do_sample, top_p=0.95, num_return_sequences).
- Funcionamiento con beam search (num_beams=4) para preguntas mas deterministas.
- Requiere el prefijo "generate question: " al inicio de cada entrada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue no documentada; la model card limita el uso al ingles.

## Casos de uso

- Generacion automatica de cuestionarios educativos: a partir de apuntes o articulos, el modelo produce preguntas de respuesta corta para autoevaluacion, que es el escenario original del proyecto.
- Plataformas de e-learning: integracion en un pipeline que recibe el temario en texto y devuelve preguntas para bancos de ejercicios, con revision humana posterior.
- Generacion de datasets sinteticos de QA: uso del modelo para crear pares pregunta-respuesta que alimenten el entrenamiento de otros modelos de question answering.
- Evaluacion de comprension lectora: creacion de pruebas de lectura en ingles donde el alumno debe responder a preguntas generadas sobre un texto dado.
- Prototipado rapido en investigacion educativa: su tamano (222,9 M de parametros) y licencia Apache 2.0 permiten desplegarlo en entornos academicos sin coste de licencia.
- Aplicaciones de repaso espaciado: generacion de tarjetas de memoria (flashcards) a partir de material de estudio en ingles, con filtrado manual de preguntas mal formadas.
- Herramientas de anotacion asistida: propuesta de preguntas candidatas para que un anotador humano las valide, reduciendo el tiempo de creacion de conjuntos de datos de QA.

## Benchmarks y rendimiento

Evaluacion del autor sobre 1.000 preguntas de 24 articulos del split de validacion de SQuAD no vistos en entrenamiento (F1, escala 0-100):

| Metrica | Puntuacion |
|---|---|
| ROUGE-1 | 27,65 |
| ROUGE-2 | 9,57 |
| ROUGE-L | 24,68 |

El autor senala que cada pregunta generada se compara con una unica referencia humana y que el modelo no recibe la respuesta objetivo, lo que explica las puntuaciones moderadas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,5 GB para los pesos, mas memoria para activaciones y cache; en la practica cabe en GPUs con 2 GB o mas.
- VRAM estimada en fp32: aproximadamente 0,9 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090), T4, A100 o H100; el modelo se entreno en una T4 de Colab.
- Cabe sobradamente en GPU consumer, incluidas GPUs de gama baja y portatiles.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), vLLM, TGI y llama.cpp (previa conversion a GGUF, no documentada por el autor); Ollama requeriria conversion a formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la inferencia en GPU consumer deberia ser de decenas de milisegundos por secuencia, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jsaniole/t5-base-squad-question-generation | 222,9 M | 512 | Generacion de preguntas (SQuAD) | Apache 2.0 | Hugging Face, 42 descargas |
| google-t5/t5-base | 222,9 M | 512 | Modelo base multiuso | Apache 2.0 | Hugging Face, ampliamente usado |
| google/flan-t5-base | 222,9 M | 512 | Instrucciones y QA | Apache 2.0 | Hugging Face, ampliamente usado |
| valhalla/t5-base-qg-hl | 222,9 M | 512 | Generacion de preguntas con respuesta resaltada | Apache 2.0 | Hugging Face, mas descargas |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto, tarea y licencia.

## Limitaciones y advertencias

- El estilo de las preguntas esta sesgado hacia SQuAD: preguntas factuales sobre un unico hecho en textos de estilo Wikipedia en ingles.
- Las preguntas generadas por muestreo pueden repetirse, presentar errores gramaticales o preguntar sobre informacion ausente en el pasaje; el autor recomienda revision humana antes de su uso.
- Las entradas de mas de 512 tokens se truncan, lo que puede eliminar informacion relevante en pasajes largos.
- El modelo no recibe la respuesta objetivo, por lo que puede formular preguntas sobre hechos distintos al que el usuario espera.
- Solo se documenta soporte de ingles; no hay evaluacion multilingue.
- Riesgo de alucinacion: puede generar preguntas cuya respuesta no aparece en el pasaje.
- Entrenado con una sola epoca y 20.000 pares, lo que limita la robustez frente a dominios distintos de SQuAD.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantias del autor; el modelo se publico como proyecto academico.
- El repositorio de GitHub enlazado en la model card contiene un marcador de posicion ("<your-username>"), por lo que el enlace al codigo no es funcional tal como aparece.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jsaniole/t5-base-squad-question-generation
- Modelo base: https://huggingface.co/google-t5/t5-base
- Dataset SQuAD v1.1: https://huggingface.co/datasets/rajpurkar/squad
- Repositorio de codigo y aplicacion web (enlace con marcador de posicion en la model card): https://github.com/<your-username>/short-answer-question-generator
