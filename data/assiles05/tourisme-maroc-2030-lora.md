# assiles05/tourisme-maroc-2030-lora

## Resumen

El modelo `assiles05/tourisme-maroc-2030-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Lo desarrolla el usuario assiles05 en el marco de un proyecto de master (IGOV-TAM, FSR Rabat) cuyo objetivo es construir un asistente turistico multilingue (frances, ingles y espanol) orientado al Mundial de Futbol 2030 en Marruecos (Rabat, Casablanca y Marrakech). El repositorio contiene unicamente los pesos del adaptador, no los del modelo base, y su tamano es de aproximadamente 0,1 GB.

La propuesta tecnica no consiste en ensenar hechos al modelo, sino en ensenarle la *forma* de la respuesta: responder a partir de pasajes recuperados por un sistema RAG (ChromaDB con el modelo de embeddings paraphrase-multilingual-MiniLM-L12-v2), citar la fuente y rechazar la respuesta cuando la informacion no aparece en los pasajes. Es, por tanto, un adaptador de alineamiento de comportamiento para un pipeline RAG, no un modelo de conocimiento factual autonomo.

El modelo es relevante como ejemplo de adaptacion ligera y de bajo coste: se entreno con QLoRA sobre una GPU T4 de Colab, con 179 ejemplos y 3 epocas, y se evaluo de forma comparativa contra el modelo base. Su licencia es la Qwen Research License, lo que restringe el uso a fines no comerciales, y su publico natural son desarrolladores e investigadores que quieran reproducir o evaluar tecnicas de fine-tuning para asistentes turisticos con RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | No disponible (solo se publica el adaptador, aprox. 0,1 GB); el modelo base tiene 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; existe una version fusionada en GGUF Q8_0 en el repo del proyecto |
| Idiomas soportados | Frances, ingles y espanol (la darija no esta soportada) |
| Licencia | Qwen Research License (uso no comercial, investigacion y evaluacion) |
| Formato de pesos | Safetensors (adaptador LoRA); GGUF Q8_0 en la version fusionada |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. La configuracion de LoRA es r = 16, alpha = 32, learning rate 2e-4 y 3 epocas, con modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, es decir, atencion completa y capas MLP del bloque transformer. El entrenamiento se ejecuto en una GPU T4 de Colab.

El dataset consta de 179 ejemplos (160 de entrenamiento y 19 de validacion) en frances, ingles y espanol. Cada ejemplo incluye en el prompt los pasajes recuperados por el RAG y ejemplos de rechazo explicito, de modo que el adaptador aprende el formato de respuesta con cita de fuente y la politica de abstenerse cuando falta informacion. La perdida de validacion final fue de 0,467. No se menciona el uso de RLHF ni DPO; el ajuste es puramente supervisado sobre el formato de respuesta. La darija no formo parte del entrenamiento.

## Capacidades

- Generacion de texto conversacional multilingue en frances, ingles y espanol.
- Respuesta fundamentada en pasajes RAG: el adaptador aprende a responder citando la fuente proporcionada en el prompt.
- Abstenerse o rechazar la respuesta cuando la informacion no aparece en los pasajes recuperados.
- Formato de respuesta orientado a asistencia turistica (atractivos, ciudades, recomendaciones) siempre que los hechos provengan del contexto recuperado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento explicito ni de vision o audio.
- No cubre la darija; ante entradas en ese idioma responde en frances.

## Casos de uso

- Asistente turistico para el Mundial 2030: integrado en un pipeline RAG que recupere informacion sobre Rabat, Casablanca y Marrakech, el adaptador genera respuestas en frances, ingles o espanol citando la fuente, lo que resulta adecuado para atender a visitantes internacionales.
- Chatbot de atencion al visitante en portales oficiales: el adaptador puede gestionar conversaciones multi-turno sobre alojamiento, transporte o puntos de interes, siempre que los hechos se inyecten desde la base documental y no se confie en la memoria del modelo.
- Demostracion academica de fine-tuning con QLoRA: sirve como caso reproducible de adaptacion de un modelo de 3B en una GPU T4, util para cursos y proyectos de master que quieran mostrar el ciclo completo de datos, entrenamiento y evaluacion.
- Evaluacion de politicas de abnegacion en RAG: dado que el adaptador incorpora ejemplos de rechazo, puede emplearse para estudiar como un modelo pequeno aprende a decir "no lo se" cuando la recuperacion falla, un problema central en asistentes de dominio.
- Prototipo de asistente sectorial con presupuesto reducido: al requerir solo un adaptador de 0,1 GB sobre un modelo de 3B, es viable desplegarlo en infraestructura modesta para pruebas de concepto de turismo, cultura o servicios locales.
- Base para experimentos de recuperacion multilingue: combinado con ChromaDB y paraphrase-multilingual-MiniLM-L12-v2, permite medir el impacto de la calidad de la recuperacion en la fidelidad de las respuestas, ya que el propio autor senala que la recuperacion es el principal factor limitante.

## Benchmarks y rendimiento

La model card reporta una evaluacion propia sobre 30 preguntas con notas de 0 a 2 en tres criterios (exactitud, cita de fuente y lengua), con un total maximo de 6 por pregunta y 180 en el conjunto.

| Metrica | Modelo fine-tuned | Qwen2.5:3b base |
|---|---|---|
| Puntuacion total (sobre 180) | 105 | 103 |
| Errores afirmados | 4 | 8 |
| Rechazos a torto | 11 | 8 |

Reservas declaradas por el autor: una sola ejecucion, un unico evaluador y comparacion entre el modelo base en Q4_K_M y el modelo fine-tuned en Q8_0, lo que introduce un sesgo de cuantizacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB, pero requiere cargar el modelo base Qwen2.5-3B-Instruct para inferencia.
- VRAM estimada para el modelo base en FP16: en torno a 6-7 GB; en cuantizacion de 8 bits, aproximadamente 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100 o H100 sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas de 6 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers con PEFT para el adaptador; la version fusionada en GGUF Q8_0 esta pensada para Ollama y llama.cpp; tambien es viable vLLM o TGI con el modelo fusionado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tourisme-maroc-2030-lora | Adaptador sobre 3B | No disponible | LoRA + RAG para turismo Marruecos 2030 | Qwen Research (no comercial) | Hugging Face, adaptador y GGUF Q8_0 |
| Qwen2.5-3B-Instruct | 3B | No disponible en esta ficha | Modelo instructivo generalista | Qwen Research / Apache 2.0 segun variante | Hugging Face |
| Adaptadores LoRA de dominio genericos | Variable | Depende del base | Fine-tuning ligero para un dominio concreto | Depende del base | Hugging Face |

La comparacion con alternativas de la misma categoria no puede completarse con datos de rendimiento porque la model card solo ofrece la evaluacion propia frente a Qwen2.5:3b. Cualquier otro adaptador LoRA de dominio requeriria una evaluacion homogenea que no esta disponible.

## Limitaciones y advertencias

- El adaptador no contiene conocimiento factual: sin pasajes RAG en el prompt, el modelo puede inventar respuestas.
- La darija no esta soportada; el modelo tiende a responder en frances ante entradas en ese idioma.
- Se producen rechazos a torto: en la evaluacion, 11 frente a 8 del modelo base, es decir, el adaptador se abstiene en ocasiones aunque la informacion exista.
- Los horarios de tren no son fiables segun el propio autor.
- La evaluacion es debil: una sola ejecucion, un unico evaluador y modelos comparados con cuantizaciones distintas (Q4_K_M frente a Q8_0).
- Licencia Qwen Research: uso no comercial unicamente, limitado a investigacion y evaluacion; no apta para produccion comercial sin autorizacion.
- El entrenamiento se hizo con solo 179 ejemplos, lo que limita la generalizacion del formato aprendido.
- No se documentan sesgos especificos, pero al ser un modelo pequeno y ajustado a un dominio concreto puede presentar sesgos derivados del corpus del modelo base y de los datos RAG utilizados.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/assiles05/tourisme-maroc-2030-lora
- Version fusionada GGUF Q8_0: https://huggingface.co/tourisme-maroc-2030/tourisme-maroc-2030-q8-gguf
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
