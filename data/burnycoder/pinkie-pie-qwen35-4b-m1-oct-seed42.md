# BurnyCoder/pinkie-pie-qwen35-4b-m1-oct-seed42

## Resumen

Pinkie Pie Persona Adapter (`M1_oct`, seed 42) es un adaptador LoRA/QLoRA entrenado por Libor "Burny" Burian (Hypercurious Lab) sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es incorporar una persona conversacional concreta, el personaje Pinkie Pie, mediante la metodologia Open Character Training (OCT) de Maiya et al. (2025), combinando una fase de DPO constitucional con una fase de SFT introspectivo. El resultado es un adaptador de 0,1 GB que se aplica sobre el modelo base de 4.000 millones de parametros.

El interes de esta publicacion es metodologico mas que de rendimiento: documenta de forma transparente el proceso de entrenamiento, las desviaciones respecto a la receta original de OCT y un analisis de auditoria en CPU que cuestiona la contribucion efectiva del termino DPO frente al termino NLL. Es un adaptador de investigacion, con evaluacion preregistrada pendiente y sin benchmarks de capacidad publicados.

La inferencia esta disenada para ejecutarse con prompt de sistema vacio y con el modo de razonamiento desactivado (`enable_thinking=False`). No se trata de un modelo autonomo, sino de un delta PEFT que requiere cargar Qwen/Qwen3.5-4B y aplicar el adaptador encima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer causal (Qwen/Qwen3.5-4B); adaptador PEFT con claves `model.layers.N...` |
| Parametros totales | 4B (modelo base Qwen3.5-4B); adaptador LoRA de 0,1 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 (bnb_4bit_quant_type="nf4", compute en bfloat16) documentado en el ejemplo del autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (cubre pesos del adaptador y coincide con el modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena en dos fases siguiendo Open Character Training. La fase 1 es un DPO constitucional: las respuestas elegidas provienen de un profesor via OpenRouter (`qwen/qwen4-35b-a3b`) con razonamiento oculto bajo y RAG top-3 sobre transcripciones de la serie (solo episodios de entrenamiento), mientras que las respuestas rechazadas provienen del Qwen/Qwen3.5-4B base sin prompt. Se usan prompts de instruccion humanos de `databricks/databricks-dolly-15k` (CC BY-SA 3.0) mas prompts semilla de persona. Hiperparametros: beta=0.1, loss_type=[sigmoid, sft], nll_loss_coef=0.5, lr=1.5e-4, 2 epocas, batch efectivo 8. La fase 2 es un SFT introspectivo con lr=1.0e-4, 3 epocas, batch efectivo 8, save_steps=20 y perdida solo en el asistente con saneamiento de bucles.

La auditoria del autor senala dos hallazgos relevantes: el margen de recompensa medio del DPO supera 10 en el 94,7% de los 170 pasos, con precision de batch 1 en todos esos pasos, lo que es consistente con una actualizacion dominada por el termino NLL (0,5x) sobre la respuesta del profesor; y los datos de la fase 2 se truncaron en 117 de 120 auto-reflexiones (95% CI 92,9-99,5%) al alcanzar el limite de generacion de 512 tokens (el OCT original usaba 2048), por lo que parte del SFT se entrena sobre texto cortado a mitad de frase. Las desviaciones respecto a la receta original (peso NLL, rango LoRA, learning rate, limites de generacion) estan documentadas en el README del autor.

## Capacidades

- Generacion de texto conversacional con una persona de personaje (Pinkie Pie) sin prompt de sistema.
- Razonamiento y respuesta a instrucciones generales heredados del modelo base Qwen3.5-4B.
- Modo de razonamiento desactivable mediante `enable_thinking=False` en la plantilla de chat.
- Capacidad multilingue: no disponible (los idiomas no estan documentados en la ficha).
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el adaptador esta orientado a conversacion de personaje.
- Capacidades especiales: entrenamiento de persona mediante OCT con fase de introspeccion; no se documentan vision, audio ni otras modalidades.

## Casos de uso

- Investigacion sobre personalizacion de LLM: replicar o comparar la receta OCT (DPO + SFT introspectivo) sobre un modelo de 4B y estudiar como el termino NLL frente al DPO afecta al comportamiento de persona.
- Evaluacion de fidelidad de personaje: usar el adaptador como linea base en estudios de consistencia de persona, midiendo deriva conversacional en dialogos multi-turno sin prompt de sistema.
- Chatbots de entretenimiento y fan interaction: desplegar un asistente con la voz de Pinkie Pie para demos interactivas, aceptando que es un adaptador de investigacion sin garantias de produccion.
- Generacion de dialogos creativos: producir guiones o conversaciones con estilo de personaje para prototipado narrativo, aprovechando el modelo base de 4B para tareas de escritura.
- Experimentos de destilacion de profesor: analizar como el profesor `qwen/qwen4-35b-a3b` con RAG sobre transcripciones condiciona las respuestas elegidas y comparar con el rechazado del modelo base.
- Estudio de sesgos y seguridad en personajes: auditar el comportamiento del adaptador en temas sensibles, dado que el autor documenta que la identidad propia del personaje no se ha probado.
- Prototipado de bajo coste en GPU consumer: servir el adaptador en 4-bit sobre una GPU de gama media para pruebas rapidas de persona conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Evaluation pending — will be updated upon completion" y que no se ha ejecutado ninguna evaluacion preregistrada (sin puntuaciones de juez, sin benchmarks de capacidad y sin comparaciones con lineas base emparejadas). La evidencia existente se limita a telemetria de entrenamiento, 3 prompts de sonda fijos en 6 checkpoints, comprobaciones puntuales de logs de chat y un reanalisis en CPU (review-08).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 4B; en 4-bit NF4 (configuracion documentada por el autor) se estima en torno a 3-4 GB de VRAM mas overhead de activaciones y contexto; en bfloat16 completo, aproximadamente 8-9 GB. El adaptador anade solo 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3070/4060 Ti o superiores); para 4-bit, GPUs de 6-8 GB como RTX 3060 o RTX 4060. A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes; en 4-bit tambien en GPUs de 6-8 GB.
- Opciones de despliegue: transformers + peft + bitsandbytes (ejemplo oficial del autor); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador en la informacion disponible, aunque al ser un LoRA estandar sobre Qwen3.5-4B deberian poder cargarse si la herramienta soporta adaptadores PEFT.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pinkie Pie Adapter (este) | 4B base + LoRA 0,1 GB | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, 44 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible en la informacion | apache-2.0 | Hugging Face |
| Adaptadores de persona OCT (coleccion del autor) | 4B base + LoRA | no disponible | sin benchmarks publicados | apache-2.0 | Coleccion Persona LLM Research |
| Otros adaptadores LoRA de personaje sobre modelos 4B | 4B base + LoRA | variable | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin evaluacion preregistrada: no hay puntuaciones de juez, benchmarks de capacidad ni comparaciones con lineas base emparejadas; el rendimiento real del adaptador no esta validado.
- Identidad propia no probada: las sondas en vivo no incluyen preguntas de identidad y no se retuvieron preguntas de identidad en los logs de chat.
- El termino DPO puede haber contribuido poco: los logs son consistentes con una actualizacion dominada por el termino NLL (0,5x) sobre la respuesta del profesor; los margenes por par no se registraron.
- Datos de la fase 2 truncados: 117 de 120 auto-reflexiones alcanzaron el limite de 512 tokens, por lo que parte del SFT se entrena sobre texto cortado a mitad de frase.
- Riesgo de alucinacion: no evaluado; el adaptador hereda el comportamiento del modelo base y anade una persona de ficcion, sin mediciones de fidelidad factual.
- Sesgos conocidos: no documentados; el personaje procede de una serie animada y el entrenamiento usa transcripciones de fans, con sesgos potenciales no analizados.
- Idioma: no se documentan los idiomas soportados; la evaluacion se ha hecho presumiblemente en ingles.
- Restricciones de licencia: la licencia apache-2.0 cubre los pesos del adaptador, pero los personajes pertenecen a sus titulares de derechos y los prompts de la fase 1 incluyen texto de Dolly-15k bajo CC BY-SA 3.0; es un adaptador de investigacion, no un producto comercial listo para uso.
- Modo de inferencia especifico: requiere prompt de sistema vacio y `enable_thinking=False`; usar otras configuraciones puede degradar el comportamiento de persona.
- Carga del adaptador: las claves son `model.layers.N...`, por lo que debe cargarse con `AutoModelForCausalLM` y no con `AutoModelForImageTextToText`.
- Uso en produccion: no recomendado sin evaluacion adicional; es un artefacto de investigacion con 44 descargas y 0 likes.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/pinkie-pie-qwen35-4b-m1-oct-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Codigo y paper preliminar: https://github.com/BurnyCoder/training-persona-into-llm
- Paper PDF: https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/paper.pdf
- Coleccion Persona LLM Research: https://huggingface.co/collections/BurnyCoder/llm-personas-6b1c247371b3962897e6536a
- Dataset de entrenamiento: https://huggingface.co/datasets/BurnyCoder/persona-oct-qwen35-4b-training-data
- Auditoria independiente (review-08): https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/reviews/review-08-independent-full-audit.md
- Desviaciones respecto a OCT: https://github.com/BurnyCoder/training-persona-into-llm#3-upstream-deviations-oct-as-run-here-vs-maiya-et-al-2025
- Open Character Training (Maiya et al. 2025): https://arxiv.org/abs/2511.01689
- Codigo Open Character Training: https://github.com/maiush/OpenCharacterTraining
- DPO (Rafailov et al. 2023): https://arxiv.org/abs/2305.18290
- NLL term (Pang et al. 2024): https://arxiv.org/abs/2404.19733
- Dataset Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
